# What the adult-title search found

**159 records, 159 decisions.** The adult-title search looks for adults or college or university students and for both autism and ADHD (or the term *AuDHD*) in the title. This is one of the three searches that produced the larger bibliography. [All decisions and reasons](../data/title-screen.csv)

| Decision | Records | Meaning for this review |
| --- | ---: | --- |
| Include | 36 | The record reports original evidence about an identifiable group with both conditions on adult life, health, care, participation or assessment. A mixed study could qualify when adults with both were identifiable. Some reports pool their results. Case reports, preprints or conference abstracts can be retained for further reading. |
| Context | 91 | The record concerns related symptoms or conditions, a mixed or younger population, a review, a protocol, or a measure with an indirect connection to adult life. |
| Exclude | 31 | The population or outcome fell outside scope, or a later publication or another indexed version covered the same work. Individual reasons include laboratory measures with little relevance to daily functioning. |
| Unclear | 1 | The available publisher record for a questionnaire-validation study left the relevance of its combined-diagnosis results uncertain. The citation remains available for follow-up. [Questionnaire study](https://pubmed.ncbi.nlm.nih.gov/39153150/) |

## What was read

The November 26, 2026 search produced 159 records with `title` in the `query_ids` field of the [discovery CSV](../data/discovery.csv). The same Europe PMC query requested full citation and abstract metadata. It returned 159 records, 150 with indexed abstracts. The [machine-readable log](../data/search-log.json) preserves the search dates and the exact query under `queries.title.query`. Historical terms such as *Asperger* were included.

Four AI reviewers received disjoint batches of 40, 40, 40 and 39 records in the order of the discovery file. Each read the records and assigned one decision with a short reason. The decision-basis column records the most informative material used. Reviewers based 123 decisions on the title and abstract, 22 on full text and 14 on a publisher record. At integration, a clinical neuropsychological study was classified as context because its outcomes were test scores. No everyday or treatment outcome was measured. [Study record](https://pubmed.ncbi.nlm.nih.gov/20537859/)

The four reviewers did not independently review the same records. The decisions are first-pass judgments and an invitation to inspect the sources. For example, a case report can identify an experience worth studying, but it cannot estimate how frequently a treatment helps. A study with an adult subgroup can still combine that subgroup's outcomes with adolescents' outcomes. Each decision is limited to what the row describes.

## How the three files overlap

- Four records appeared in both this screen and the separate [23-record literal-term screen](term-screen.md). Both screens retained all four. Together the screens cover **178 distinct source-record identifiers**. Of these, 165 occur in the 1,144-record broad discovery file. The remaining 13 came from the independent literal-term search.
- The [evidence table](../data/evidence.csv) draws from topic searches as well as the two screens. Eighteen of the 159 title-screen records match the extracted library by DOI or PMID. Fourteen of those 18 were classified as *include* here. A context paper can also be worth extracting, for example if it reports daily outcomes measured using ADHD trait scores.
- Most records marked *include* still await a full extraction. The CSV's `source_id_if_extracted` field links an exact DOI or PMID match to the reference library. A blank field means this match was absent. It does not imply that two reports used different people.

## What the broader wording added

Searching for both conditions by name surfaced an adult Italian medication cohort and a UK study of ADHD questionnaires in autistic young adults. The cohort had only seven people with confirmed autism among 67 patients. The screening study tested three questionnaires against an interview-informed ADHD classification. The first study informs the discussion of treatment response. The second helps explain what to do when a screening questionnaire leaves a question open. [Medication cohort](https://doi.org/10.3390/jcm15072688) and [questionnaire study](https://doi.org/10.1007/s10803-023-06146-9)
