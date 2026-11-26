# How the review works

**Research question.** For adults living with both autism and attention-deficit/hyperactivity disorder (ADHD), what makes everyday life easier, what outcomes have researchers measured, and how closely do their participants resemble the people using this manual?

## Scope

The first edition prioritizes starting and switching tasks, sensory demands, burnout and recovery. It also covers sleep, emotional health, treatment, relationships, work and access to care. Readers include adults who manage tasks independently and adults who use assistance. The research is international. Practical service and access information emphasizes the United States.

The search cutoff is **November 26, 2026**. The date a paper first appeared online can differ from its issue year. A search run on that date can miss a paper awaiting indexing. The bibliography retains the cited source's year. Newer work can improve our understanding of a problem without establishing an effective treatment.

## How publications entered the review

1. The broad [database search](search.md) collects citation metadata. A hit earns a place in a reading queue. The query can match a paper that mentions both conditions but studies them separately.
2. Two focused screens document a reason for every decision. The [adult-title screen](title-screen.md) covers the 159 title hits in the broad search. The [literal-term screen](term-screen.md) checks every record in a separate exact query for *AuDHD*. Older studies often use other terminology.
3. Targeted topic searches of PubMed, Europe PMC, journals and source bibliographies look for direct adult evidence, important earlier studies and comparisons. Official agencies, professional guidance and trial registries answer separate questions about access, practice and ongoing work. These targeted searches are selective. Their sources can overlap the searches above.
4. Each topic reports the relevant population, design, finding and a limitation. Studies could enter through any of these routes. A paper retained for follow-up in a search does not automatically contribute a finding to the [extracted evidence](../data/evidence.csv).

## What qualifies as evidence here?

A treatment trial must report a result before it can support an efficacy claim. We look for a comparator, an outcome the reader cares about, the time of measurement, loss to follow-up and uncertainty. A change on an attention scale can matter while leaving a person's ability to prepare dinner unanswered. Studies comparing two active treatments need a between-group result to establish an advantage.

A diagnosis from clinical records, an adult reporting a professional diagnosis, self-identification and a high score on a trait questionnaire answer different questions. The population field records how the investigators identified participants when the source provides that information. If a sample included adults with both diagnoses but the authors pooled their results with other participants, the pooled result cannot establish a separate AuDHD effect.

Qualitative research can identify what people experience, what they want to change, and why a proposed intervention might be burdensome. People describing a quieter room as helpful provide a reason to offer that option. Their accounts cannot tell us the percentage of adults who would benefit. Likewise, an administrative database can cover people left out of internet surveys, but a billing record cannot describe an individual's experience.

## How to read the evidence file

| Scope value | How to read it |
| --- | --- |
| `adult-dual` | The paper identifies adults with both conditions and reports a finding about them. Read the population field for how the study established this. A direct interview study and a direct randomized trial support different claims. |
| `mixed` | Different populations or ages contribute to the reported result. A dual group may be present without a separate estimate for adults with both. |
| `traits` | At least one condition is represented by measured traits or symptoms. |
| `autism`, `ADHD`, `child` | Evidence concerns a single-condition population, or children. Read the topic for the limits on transfer to adults with both. |
| `synthesis`, `guidance`, `registry` | A published review, guidance/resource, or trial record. The population and design fields give its reach. A registration with no results describes what investigators planned. A record with posted results can also report outcomes and implementation problems. |

Scope describes who or what a source covers. Study design and limitations describe what it can establish. When a source fits two labels, the accompanying text gives the detail. An adjacent trial may have a credible effect for its own participants even when transfer to AuDHD is uncertain.

## What is in the files?

The [evidence table](../data/evidence.csv) stores one extraction per source and topic. The [reference library](../data/references.csv) stores one citation per work and links to indexed correction notices where found. Join them using `source_id`. Download the [RIS file](../data/references.ris) to import the citations into a reference manager. The extraction preserves the year and URL used by the topic reviewer. A library record can use a different online or issue year for the same article.

Of the 128 sources with extracted findings or guidance, 33 also match a record in the broad discovery file by exact DOI or PMID. This intersection helps explain why the topic searches matter. A survey may report an ADHD subgroup deep in the article. A US government resource may have neither identifier. The search, screening and extraction totals describe overlapping sets and cannot be added together.

The 138 extraction rows include 31 directly about adults with both conditions, representing 25 distinct sources. Other rows cover mixed groups (22), autism populations (26), ADHD populations (10), trait measures (8), children (6), research syntheses (11), guidance or practical resources (19), and trial registers (5). All of these labels describe the material being cited. The design field distinguishes an interview, personal perspective, study without a control group or trial.

## Limits and next research questions

This is an AI-assisted rapid evidence map and narrative review. There was no prospective registration, independent human double-screening, formal risk-of-bias assessment of every paper, or new statistical pooling. Access varies by paper. Numerical claims drawn from an abstract are limited to the details its authors report there. Topic searches favored sources accessible in English. Large citation counts describe the size of the reading queue, not the strength of a finding. Participants can appear in multiple publications. Do not sum study sample sizes across files.

Before turning these working notes into a clinical or public-facing handbook, useful next work includes an independent check of intervention estimates and adverse effects, searches in psychology and allied-health databases, and accessibility review by adults with varied communication and support needs. The unresolved questions include whether benefits last, how much effort a support costs, who stops using it, and whose goals the outcome measures reflect.
