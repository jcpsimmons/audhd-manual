"""Download a dated, metadata-only discovery set from the Europe PMC REST API."""

import argparse
import csv
import hashlib
import json
import time
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen


ENDPOINT = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
SNAPSHOT = date(2026, 11, 26)
PAGE_SIZE = 250
REQUEST = {"format": "json", "resultType": "lite", "synonym": "false",
           "sort": "P_PDATE_D desc", "pageSize": PAGE_SIZE}
AUTISM = ("autis*", "Asperger*", "ASD")
ADHD = ("ADHD", "attention deficit hyperactivity", "attention-deficit/hyperactivity disorder",
        "attention deficit disorder", "hyperkinetic disorder")
ADULT = ("adult*", "college student", "college students", "university student", "university students")
TOPICS = ("daily life", "daily living", "everyday", "executive function", "executive functions",
          "executive functioning", "executive dysfunction", "self-management", "quality of life",
          "time management", "camouflag*", "masking", "burnout", "fatigue", "overload", "sleep",
          "sensory", "interocept*", "feeding", "eating", "employment", "workplace", "accommodation*",
          "relationship*", "healthcare", "health care", "self-care", "medicat*", "pharmacotherap*",
          "psychotherap*", "cognitive behavioral therapy", "cognitive behavioural therapy",
          "intervention*", "depression", "anxiety", "emotion regulation", "support*")
CO_OCCURRENCE = ("AuDHD", "co-occurring", "co-occurrence", "cooccur*", "coexist*", "co-existing",
                 "comorbid*", "co-morbid", "co-morbidity", "dual diagnosis", "dual diagnoses")


def any_term(field, terms):
    return "(" + " OR ".join(f'{field}:"{t}"' if " " in t or "-" in t else f"{field}:{t}"
                             for t in terms) + ")"


def both(field):
    return f"(({any_term(field, AUTISM)} AND {any_term(field, ADHD)}) OR {field}:AuDHD)"


def queries(cutoff):
    recent_start = date(2024, 1, 1)
    if cutoff < recent_start:
        raise ValueError("The recent search starts on 2024-01-01. Choose a cutoff on or after that date.")
    title, abstract = "TITLE", "TITLE_ABS"
    title_terms = both(title)
    adult_terms = any_term(abstract, ADULT)
    common = f" AND FIRST_IDATE:[1800-01-01 TO {cutoff}]"
    all_years = f" AND FIRST_PDATE:[1800-01-01 TO {cutoff}]" + common
    recent = f" AND FIRST_PDATE:[{recent_start} TO {cutoff}]" + common
    return {
        "title": f"{title_terms} AND {any_term(title, ADULT)}" + all_years,
        "daily_life": f"{both(abstract)} AND {adult_terms} AND {any_term(abstract, TOPICS)}" + all_years,
        "recent": (f"({title_terms} OR ({both(abstract)} AND {any_term(abstract, CO_OCCURRENCE)}))"
                   f" AND {adult_terms}" + recent),
    }


def get_page(query, cursor):
    url = ENDPOINT + "?" + urlencode({**REQUEST, "query": query, "cursorMark": cursor})
    request = Request(url, headers={"User-Agent": "audhd-manual-literature-search/1.0"})
    for attempt in range(5):
        try:
            with urlopen(request, timeout=90) as page:
                return json.load(page)
        except (HTTPError, URLError, TimeoutError) as exc:
            if isinstance(exc, HTTPError) and exc.code not in (408, 429, 500, 502, 503, 504):
                raise
            if attempt == 4:
                raise
            time.sleep(2 ** (attempt + 1))


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def collect(query, cutoff):
    records, page_counts, cursors = {}, [], set()
    start, cursor, expected = timestamp(), "*", None
    while cursor not in cursors:
        cursors.add(cursor)
        page = get_page(query, cursor)
        if expected is None:
            expected = page["hitCount"]
        if expected != page["hitCount"]:
            raise RuntimeError("The result count changed during paging. Repeat the search.")
        batch = page["resultList"]["result"]
        page_counts.append(len(batch))
        for item in batch:
            key = f"{item['source']}:{item['id']}"
            if key in records:
                raise RuntimeError(f"Europe PMC repeated {key} within one query.")
            for field in ("firstPublicationDate", "firstIndexDate"):
                if date.fromisoformat(item[field]) > cutoff:
                    raise RuntimeError(f"{key} has {field} beyond the cutoff.")
            records[key] = item
        if len(records) == expected:
            return records, {"query": query, "started_utc": start, "finished_utc": timestamp(),
                             "api_version": page["version"], "reported_hits": expected,
                             "retrieved": len(records), "page_lengths": page_counts}
        cursor = page.get("nextCursorMark")
        if not cursor or not batch:
            break
    raise RuntimeError(f"Paging stopped after {len(records)} of {expected} records.")


def source_url(item):
    if item.get("pmid"):
        return f"https://pubmed.ncbi.nlm.nih.gov/{item['pmid']}/"
    if item.get("pmcid"):
        return f"https://pmc.ncbi.nlm.nih.gov/articles/{item['pmcid']}/"
    if item.get("doi"):
        return "https://doi.org/" + quote(item["doi"], safe="/")
    query = f"EXT_ID:{item['id']} AND SRC:{item['source']}"
    return ENDPOINT + "?" + urlencode({"query": query, "resultType": "lite", "format": "json"})


def bibliographic_row(items, membership):
    # Prefer a PubMed citation when two indexes supply records for the same DOI.
    ids = sorted(items, key=lambda k: (not k.startswith("MED:"), k))
    item = items[ids[0]]
    return {"record_id": ids[0], "source_ids": "|".join(ids), "query_ids": "|".join(sorted(membership)),
            "title": item.get("title", ""), "authors": item.get("authorString", ""),
            "journal": item.get("journalTitle", ""), "publication_types": item.get("pubType", ""),
            "first_publication_date": item["firstPublicationDate"], "first_index_date": item["firstIndexDate"],
            "issue_year": item.get("pubYear", ""), "pmid": item.get("pmid", ""),
            "pmcid": item.get("pmcid", ""), "doi": item.get("doi", ""),
            "url": source_url(item)}


def run(cutoff, output):
    started = timestamp()
    query_logs, all_records, membership = {}, {}, defaultdict(set)
    for name, query in queries(cutoff).items():
        records, query_logs[name] = collect(query, cutoff)
        all_records.update(records)
        for key in records:
            membership[key].add(name)

    groups = defaultdict(dict)
    for key, item in all_records.items():
        doi = item.get("doi", "").strip().lower()
        groups[("doi", doi) if doi else ("source_id", key)][key] = item
    rows = [bibliographic_row(group, set.union(*(membership[key] for key in group))) for group in groups.values()]
    rows.sort(key=lambda row: (row["first_publication_date"], row["record_id"]), reverse=True)
    if not rows:
        raise RuntimeError("Three empty queries. The existing snapshot was preserved.")

    output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output) as stage:
        csv_file, log_file = Path(stage) / "discovery.csv", Path(stage) / "search-log.json"
        with csv_file.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=rows[0].keys(), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        hits = sum(q["retrieved"] for q in query_logs.values())
        log = {"database": "Europe PMC", "endpoint": ENDPOINT, "started_utc": started,
               "finished_utc": timestamp(), "inclusive_cutoff": str(cutoff), "request_parameters": REQUEST,
               "paging": "cursorMark=* followed by nextCursorMark until the reported count is reached",
               "queries": query_logs, "query_hits_summed": hits, "unique_source_ids": len(all_records),
               "repeated_across_queries": hits - len(all_records),
               "additional_ids_collapsed_by_doi": len(all_records) - len(rows), "csv_rows": len(rows),
               "groups_with_multiple_source_ids": {key: sorted(membership[key]) for group in groups.values()
                                                   if len(group) > 1 for key in group},
               "exclusive_query_membership_after_dedup": dict(sorted(Counter(r["query_ids"] for r in rows).items())),
               "csv_sha256": hashlib.sha256(csv_file.read_bytes()).hexdigest()}
        log_file.write_text(json.dumps(log, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        csv_file.replace(output / csv_file.name)
        log_file.replace(output / log_file.name)
    print(f"{hits} search hits, {len(rows)} distinct bibliographic records in {output}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cutoff", type=date.fromisoformat, default=SNAPSHOT, help="Inclusive YYYY-MM-DD cutoff")
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parents[1] / "data")
    args = parser.parse_args()
    run(args.cutoff, args.output_dir)
