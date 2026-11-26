# Which papers use the word AuDHD?

Europe PMC returned 23 records with the word *AuDHD* in the title or abstract. All 23 received a decision. Nine reported original human research relevant to adult daily life or care, six provide context, and eight fell outside this screen. Two pairs among the nine share participants. None of the nine tested a treatment or support against a comparator. The [screening log](../data/audhd-term-screen.csv) links each decision to the original publication.

## Reproduce the search

The Europe PMC REST API (version 6.9) returned the snapshot on **2026-11-26 at 22:11:07 UTC**. The search covered all ages and publication types. It used the database's first-publication date, including both endpoints. [Open the exact API request](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE_ABS%3AAuDHD+AND+FIRST_PDATE%3A%5B1900-01-01+TO+2026-11-26%5D&resultType=core&pageSize=1000&format=json&cursorMark=%2A).

```text
TITLE_ABS:AuDHD AND FIRST_PDATE:[1900-01-01 TO 2026-11-26]
```

The API returned all 23 hits on one page, up to a requested limit of 1,000. The total reported by the database matched the number of distinct source-and-record IDs. A case-insensitive whole-word check found *AuDHD* in the title or abstract of every returned record. Sixteen came through the PubMed source in Europe PMC, six through its preprint source and one through PubMed Central. The CSV preserves both versions of a school-attendance preprint so readers can reproduce the count. The date column reproduces the index field. It can differ from the publisher's online date. Rerunning the same query later can return items indexed after the snapshot.

## How records were read

One AI reviewer examined all 23 titles and all 20 available abstracts. For the three records without an indexed abstract, the reviewer opened the published material. These were a [conference abstract](https://doi.org/10.1192/j.eurpsy.2026.10751), a [book review](https://doi.org/10.3399/bjgp25x742833) and a [first-person essay](https://doi.org/10.1089/aut.2024.0074). Other methods sections or companion papers were consulted when needed to identify the study population or shared samples. Each CSV row records the material used. Every record could be classified. Some extraction details remain open, including the size of the AuDHD subgroup in the [intuitive eating study](https://doi.org/10.1016/j.bodyim.2026.102140).

| Decision | Records | Rule applied |
| --- | ---: | --- |
| Include | 9 | Original research with adults identified as having both conditions, addressing everyday function, lived experience, service use, or health. A mixed study could qualify if the authors explicitly included AuDHD adults. Pooled themes and suspected or self-identified diagnoses are labeled in the log. |
| Context | 6 | Adjacent laboratory research, an editorial, a research-methods framework, a secondary preprint or a personal narrative relevant to interpretation. Each reason describes what readers can infer. |
| Exclude | 8 | Pediatric reports without separate adult findings, an earlier preprint version of one such report, and a book review without original research. |

The two reports by Craddock draw on the same six UK women. The two Kennedy reports draw on the same Australian and New Zealand student survey and use different comparison groups. The authors describe these connections in their methods publications. Treating each report as independent confirmation would misrepresent the evidence. [Craddock's account of the interview study](https://doi.org/10.1177/14687941251390808) and [Kennedy and colleagues' description of the student survey](https://doi.org/10.1177/27546330251352326).

## What this search can answer

This screen documents what one database returned for a particular word. Authors often spell out both diagnoses or use earlier diagnostic terms. Some journals and community publications sit outside Europe PMC. The nine selections identify material to examine alongside the [broader search](search.md). They cannot establish how much research on a given support exists, how often the conditions co-occur, or whether the support works. Independent duplicate screening, a formal risk-of-bias assessment and an across-database systematic review remain outside this subsearch.
