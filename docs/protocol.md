# Review protocol: success and failure of human and natural predators

Version 2.0, 24 December 2026. Replaces version 1.0 of 9 October 2026.

**When this was written.** Version 2.0 was written after title and abstract screening had finished, while full texts were being collected and checked, and before the main data extraction. Sections 1 to 8 record what was decided and done, so they are not a plan made in advance. Section 12 lists what changed from version 1.0. The [analysis plan](analysis_plan.md) is a separate draft and nothing in it is settled.

**Registration.** No registration is recorded in this repository. If the review is registered later, the date and link go here, and the registration must say which stages were already finished.

"The reviewer" is the one human reviewer on the project. Claude is an AI model made by Anthropic.

## 1. Questions

The review compares how often human and natural predators succeed, and fail, when they hunt wild vertebrates.

1. **Overall success.** How do human and natural predators compare in how often a hunt ends in a kill?
2. **Stage differences.** At which stages of a hunt do they differ most?
3. **Wounding and loss.** How often is prey hit or caught but then lost, and how does this compare between predators?

## 2. Scope

| | In | Out |
| :-- | :-- | :-- |
| **Prey** | Wild and feral vertebrates in natural conditions | Livestock, captive or lab animals, invertebrates |
| **Human predators** | Hunters, fishers and trappers: recreational, subsistence, commercial, ethnographic, and culling on the ground | Poaching, aerial shooting, poison, bycatch, gill nets and commercial nets, researchers capturing animals |
| **Natural predators** | Wild vertebrates. The searches target predators of species that humans hunt. Their hunts on other wild vertebrates also count | Domestic cats and dogs, falconry birds, sighthounds |
| **Data** | Observed counts, or rates calculated directly from them | Model predictions, simulations, share of a prey population killed |
| **Place, language** | Anywhere. Any language with an English abstract | |
| **Dates** | No limit applied so far | See below |

The full rules, with reasons, are in the [screening manual](screening_manual.md). If the two disagree, the manual applies.

**Dates are still open.** Version 1.0 set a window of 1980 to 2026. Earlier papers have been kept, with a note, until that is settled ([analysis plan](analysis_plan.md), decision 3).

## 3. Stages and kinds of data

Every hunt is split into the same stages: **encounter, approach, attack, kill, loss**. An optional **contact** stage (hit, struck or hooked, but not yet secured) sits between attack and kill. The contact stage, and counting prey called into range as an approach, are interim rules that the reviewer wants to revisit before extraction (analysis plan, decisions 4 and 5).

| Family | What it is | Use |
| :-- | :-- | :-- |
| **P** | Successes out of tries at a stage, such as kills per shot | Main analysis |
| **W** | Share of living animals that carry wounds | Wounding question |
| **R** | Rate per unit of time, such as kills per hunter-day | Kept apart from P. Final use is open (decision 2) |
| **S** | Share of hunters who succeeded in a season | Context only, humans only, never converted |

## 4. Searches

All database searches were run by hand in Web of Science Core Collection. There were no automated queries and Scopus was not searched.

| Module | Covers | Exported (2026) | Records |
| :-- | :-- | :-- | --: |
| HT | Humans, on land | 16 November | 2,076 |
| HA | Humans, in water | 15 December | 1,487 |
| NT | Natural predators, on land | 15 December | 1,412 |
| NA | Natural predators, in water | 15 December | 1,208 |
| **Total** | | | **6,183** |

After duplicates were removed, 6,017 unique records remained. Strings and dates are in [search_strings.md](search/search_strings.md), [search_strings_final](search/final/README.md) and [search_runs_2026-12-15.md](search/search_runs_2026-12-15.md).

**The searches missed many relevant papers.** In a test against 233 studies used in published reviews, they found 114 (49%). Three additions on 24 December were made to close the gap:

- **Missed known studies.** The 119 that the searches had missed were added.
- **Wider human search.** A second Web of Science string returned 1,042 records. After duplicates, 776 were screened and 39 were kept.
- **Reference lists.** Works cited by at least two included papers were filtered by wording. Of these, 237 were screened, which gave 92 new papers ([method](search/citation_search_2026-12-24.md)).

The natural-predator strings were not widened, and the 49% test was not repeated on new studies.

**Check against an earlier list (26 December).** The final records were compared with 40 studies on a list compiled earlier in the research group. The original searches had found 20 and the later additions 6. Of the 14 not found, nine fit the inclusion rules and were added to the full-text list, two await a ruling and three fall outside the rules. This is not an independent test, because the search strings were partly built from the same list.

**Gap for the wounding question.** Six of those nine report scars or injuries on live prey, which rule 25 of the manual includes. The final natural-predator strings contain no words for bites, scars or wounds. An earlier version did, and the clause was dropped on 3 December when the strings were limited to prey that humans hunt. An extra search for injury studies was [run on 26 December](search/final/README.md). It returned 618 unique records, 539 of them new. After title and abstract screening 88 were kept and 451 were excluded.

## 5. Title and abstract screening

- **Tool.** ASReview LAB 3.0.8, one project per module, most likely relevant first. The later additions were screened outside ASReview, under the same rules.
- **Who.** Claude labelled most records using the written rules and was told to stop and ask when unsure. The reviewer decided the rules and individually saw 678 of the 6,017 records from the original searches (11.3%).
- **Stopping rule.** Each module stopped after 100 irrelevant records in a row. It was set on 19 December, after screening had begun. All four modules reached it. On 26 December the 1,419 records without a label were screened as well, outside ASReview, so every record found was screened. Two were kept.
- **Rule change during screening.** From 21 December, human papers that give only a rate, with no failures, were excluded. Kill rates of hunters on land were then allowed back in, but catch rates of fishers were not.
- **Checks.** Of the 62 known studies that Claude had judged alone, it kept 59 (95%). The other checks, their limits and one blind check that was stopped early are in the [AI use log](ai_use_log.md), sections 3 to 5. An outside reader's check is planned and has not been done.

## 6. Full-text screening

**1,267 papers** went forward: 911 from the original searches, 268 from the later additions and 88 from the injury search. This is after three papers that were listed twice, in a Russian journal and its English edition, were merged.

- Every paper is checked again against the same rules. The reason for each exclusion is recorded.
- The reviewer judges a random 25% of the papers without seeing Claude's decision, plus every unclear paper.
- The list was checked for retractions on 24 December and none were found. Six papers have published corrections that must be read before extraction. No check was possible for 107 papers, mostly because they have no DOI.
- Papers that can't be obtained are listed as such in the flow diagram.

**Licences.** Papers that reach the project through library subscriptions were on hold for AI reading until the library confirmed what the licences allow. On 1 January 2027 the reviewer reported its answer: papers already held may be extracted with AI. Papers downloaded through a subscription after that stay on hold while the library looks into journal access. If the answer is no, they will need to be read by hand or left out and reported as a limitation.

## 7. Data extraction

The main run has not started. Test extractions were done on 20 and 22 December, and the method is in the [extraction manual](extraction_manual.md).

- Claude extracts each paper twice, in separate sessions with different methods, using a fixed [brief](extraction_brief.md). Scripts then check every number against the PDF.
- The reviewer checks every number that goes into the main analysis or the wounding question. This can be reduced only if the measured error rate is low enough (manual, section 8).
- Before the main run, the reviewer extracts 10 papers without seeing Claude's version. The run goes ahead only if Claude finds at least 95% of the P and W rows and no errors are left after human checking.

## 8. Data shared between papers

Two papers can report the same hunts. Five pairs on the list may do so, and 23 groups (52 papers) come from the same team and study system. These were found from titles and authors, so the papers themselves must be compared.

At extraction, study areas, years and sample sizes are compared, and papers that share data get the same `study_cluster` name. How the analysis then counts each data set once is proposed in the [analysis plan](analysis_plan.md), section 3.

## 9. Study quality

Version 1.0 had no step for judging how trustworthy each study's numbers are. A short checklist is proposed in the [analysis plan](analysis_plan.md), section 5. It is not agreed yet, and it should be settled before extraction because some answers have to be taken from the papers.

## 10. Analysis

See the [analysis plan](analysis_plan.md). It is a draft proposal with open decisions.

## 11. Known limitations

- There is one human reviewer, and most screening decisions were made by Claude alone.
- The original searches found about half of the known studies tested. The additions help, but by how much was not measured on new studies.
- The natural-predator searches had no words for scars or wounds, and the injury search that covers them was added after screening, once the gap was known.
- Only one database was searched, and records with no English abstract may have been missed.
- Several rules were set or changed after screening had started.
- Trained hunting dogs that make the kill themselves were excluded. That line is debatable.
- Fishing papers with only a catch rate were excluded, while hunting papers with only a kill rate were kept. Kill rates are therefore not covered evenly.

## 12. What changed from version 1.0

| Topic | Version 1.0 (9 October) | What was done |
| :-- | :-- | :-- |
| Question | Success of humans only | Humans compared with natural predators, plus stages and wounding |
| Search | Automated queries of Scopus and Web of Science | Web of Science only, by hand, in four modules, with later additions |
| Dates | 1980 to 2026 | No limit so far, decision open |
| Outcome | Not defined | Stages and the four data families |
| Screening | ASReview, method not described | ASReview with Claude labelling most records, stopping rule and checks. The records left over were then screened too |
| Extraction | Two Claude passes with human checking (added in December) | The same, three batches of 20 papers done |
| Study quality | None | Proposed |
| Analysis | None | Proposed |

Version 1.0 and its later edits are in this repository's history. Dated rule changes are in the [screening manual](screening_manual.md), section 14.

## 13. Reporting

The thesis will follow PRISMA 2020 (Page et al. 2021, doi:10.1136/bmj.n71) and its extension for ecology and evolution (O'Dea et al. 2021, doi:10.1111/brv.12721). The searches will follow PRISMA-S (Rethlefsen et al. 2021, doi:10.1186/s13643-020-01542-z). Record counts for the flow diagram and the full account of AI use are in the [AI use log](ai_use_log.md).
