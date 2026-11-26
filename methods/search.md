# How the discovery search works

The discovery file is a reading queue. Each row identifies a publication and links to PubMed, PubMed Central, the DOI, or an individual Europe PMC metadata record. A title or abstract mentioning autism, ADHD and adults can describe three different groups. Someone has to read the methods to establish who participated and the results to see what a study can support. [Download or browse the queue](../data/discovery.csv).

## What the search covers

The search includes records that Europe PMC lists as first published **and** first indexed by November 26, 2026. A journal issue can carry a later year than its article's first online publication. Europe PMC can also assign a date when the source supplies only a month or year. A date in the export is the date recorded by the index. [Europe PMC reference guide](https://europepmc.org/docs/EBI_Europe_PMC_Web_Service_Reference.pdf).

| Search ID | Where the terms had to appear | Purpose |
| --- | --- | --- |
| `title` | The title contains terms for both conditions, or the word AuDHD, and an adult or university/college student term. | Find papers that name the populations in the title, including older work. |
| `daily_life` | The title or abstract contains terms for both conditions or AuDHD, an adult or student term, and at least one topic term. | Find work on day-to-day functioning, sensory experiences, burnout, health, support and treatment. |
| `recent` | Since January 1, 2024, an adult or student term appears in the title or abstract. Either the title names both conditions (or AuDHD), or the title/abstract contains the condition terms and a term for co-occurrence. | Catch recent papers even when their topic uses unfamiliar terms. |

The title query returned **159** records, the daily-life query **1,069**, and the recent query **238**. Of the 1,466 hits, 321 repeated an identifier from another query. Two PubMed entries also shared a DOI, journal, date and pages, leaving **1,144 distinct records**. Of these, 455 have a first publication date on or after January 1, 2024. The most recent first publication date returned was November 23, 2026. [Counts and overlap](../data/search-log.json).

The two all-years searches start on January 1, 1800. The queries include historical terms such as *Asperger* and *hyperkinetic disorder* to retrieve older records. Search terms are in English. The queries apply no language, open-access, country, publication-type or study-design filter. The log gives the literal search strings, parameters and per-page counts. [Search log](../data/search-log.json).

## What the results can tell us

**False positives.** A parent of autistic children can be the adult in a study. A trial can exclude people with one condition while mentioning both. Some papers compare autism and ADHD groups, study traits measured by a questionnaire, or enroll students under 18. The abbreviation ASD also has other medical meanings. Search membership alone establishes none of the population, study design, effect or applicability.

**Missed work.** An author may describe a subgroup only in the paper's methods or a supplement. Records can lack abstracts, use different terminology, arrive in the index later, or appear only in another database. This search does not query PsycINFO, CINAHL, Embase, trial registries, reference lists, or the full text. English retrieval terms and a biomedical index can underrepresent non-English work, social science and lived experience. Topic reviewers can find pertinent papers through other routes.

**Study status.** The queue includes 147 records from the Europe PMC preprint index and eight patent records. For example, all three searches retrieved a 2026 paper about quitting smoking that names both conditions. The authors describe a planned Cochrane review. Their protocol specifies outcomes but gives no treatment results. [Milne and colleagues](https://pubmed.ncbi.nlm.nih.gov/42910616/).

A record can also be a review, correction, or another report from a previously studied cohort. The discovery search counted metadata records. The separate [adult-title screen](title-screen.md) reviewed its 159 title hits. Most of the broader queue still awaits screening. Retrieval alone provides no eligibility, risk-of-bias or retraction assessment. Before using a paper for a manual recommendation, check its publication status, age range, ascertainment of each condition, subgroup size, comparison group and measured outcome.

## Run it again

From the repository root, use Python 3.8 or newer and an internet connection. This command writes a fresh copy to a separate directory.

```sh
python3 methods/search.py --cutoff 2026-11-26 --output-dir /tmp/audhd-search
```

The script requests the `lite` metadata response from the production API, with automatic synonym expansion disabled. It follows cursor marks in pages of 250 and checks that it retrieved every reported hit for each query. It stops if the count changes or a source record repeats within one query. The output includes citation metadata only. [Europe PMC REST API documentation](https://europepmc.org/RestfulWebService).

The script combines repeated `source:id` identifiers, then groups exact DOI matches after trimming whitespace and folding case. When multiple source records share a DOI, it prefers the PubMed (`MED`) record, retains all identifiers in `source_ids` and records their individual query memberships in the log. Publications with different identifiers and different DOIs, including separately registered preprints and journal papers, can remain as separate rows. There is no fuzzy title matching or deduplication by participant cohort.

`query_ids` lists each search that found the record. `first_publication_date` and `first_index_date` enforce the cutoff. `issue_year`, `publication_types`, authors, journal and identifiers are as supplied by the index and can be blank. The CSV is sorted by first publication date, most recent first. The log records a SHA-256 checksum. A second live run on November 26 produced a byte-for-byte identical CSV. Records can be corrected or withdrawn after a run, even with the same cutoff. The committed CSV preserves the original retrieval.
