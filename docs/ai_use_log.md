# How AI was used and checked

Started 24 December 2026. This is the dated record of what Claude (an AI model made by Anthropic) did in this review, how its work was checked, and what a reader needs to repeat it. Add new entries at the end of section 6. Do not rewrite old ones.

**The counts of human input are as of 26 December 2026, and the rest as of 24 December.** They can still change, because the outside check may bring papers back.

"The reviewer" is the one human reviewer on the project.

## 1. Who did what

| Stage | Claude | The reviewer |
| :-- | :-- | :-- |
| Searches | Drafted and tested the HA, NT and NA strings and the wider human string of 24 December | Wrote the HT search, set the scope, approved the final strings |
| Rules and flowchart | Drafted them | Decided the rules, item by item, and later rulings as cases came up |
| Title and abstract screening | Labelled most records in ASReview using the [screening manual](screening_manual.md). Screened the wider search and the reference lists outside ASReview | See section 2 |
| Checks after screening | Ran them | Decided every label change that followed |
| Full-text screening | Read 260 papers, and each excluded one twice. The rest wait for access or licence answers | Judged 78 papers blind, 70 of them from a random 25% sample, and settled every open paper |
| Data extraction | Tested, then three batches of 20 papers extracted twice (two on 27 December, one on 1 January). The rest of the main run has not started | Checks every number in the main analysis ([extraction manual](extraction_manual.md), section 10) |

## 2. How many screening decisions had human input

| | Records screened | Individually seen by the reviewer | Kept | Kept, seen by the reviewer |
| :-- | --: | --: | --: | --: |
| Original searches, screened in ASReview | 4,598 | **613 (13.3%)** | 912 | 253 (27.7%) |
| Original searches, records ASReview never reached, 26 Dec | 1,419 | 65 (4.6%) | 2 | 2 |
| Wider human search, 24 Dec | 776 | 82 (10.6%) | 39 | 10 (25.6%) |
| **All database searches** | **6,793** | **760 (11.2%)** | **953** | **265 (27.8%)** |

**The 1,419 records ASReview never reached** were screened outside it on 26 December (section 9). Of these, 53 have no abstract and had been ruled out by the reviewer on 22 December. Claude read the other 1,366. The reviewer decided two of them, and both were kept. The reviewer also checked the 10 closest exclusions Claude had listed, with its reasons, and agreed with all 10. That is confirmation, not a blind check. Claude alone excluded the other 1,354.

**The 82 from the wider search are confirmation, not a blind check.** They are the 78 records with no abstract and the 4 unclear ones. The reviewer approved Claude's suggested split as a group, then answered each title, and every answer matched the split. The answers were saved within about two minutes, mostly on titles that were plainly off topic. They say nothing about Claude's accuracy. Claude alone decided the other 694.

Papers from reference lists and from the known-papers list are not in this table (section 5).

**Records screened in ASReview, in detail.** Each labelled record is counted once, in the strongest category that applies.

| How the decision was made | Records | % of 4,598 | Included | % of 912 |
| :-- | --: | --: | --: | --: |
| Labelled by the reviewer | 69 | 1.5% | 41 | 4.5% |
| Starting labels drafted by Claude and approved by the reviewer | 225 | 4.9% | 86 | 9.4% |
| Reviewer answered a question about that paper | 139 | 3.0% | 60 | 6.6% |
| Paper was in a list the reviewer went through | 112 | 2.4% | 51 | 5.6% |
| Judged blind by the reviewer in a practice set | 30 | 0.7% | 4 | 0.4% |
| Covered by a group question without titles, looked up by the reviewer | 28 | 0.6% | 11 | 1.2% |
| No abstract, labelled by Claude alone, then judged by the reviewer on 26 December (section 7) | 10 | 0.2% | 0 | 0.0% |
| **Individually seen by the reviewer** | **613** | **13.3%** | **253** | **27.7%** |
| Changed or confirmed only through a rule the reviewer approved | 478 | 10.4% | 112 | 12.3% |
| Claude alone, applying the written rules | 3,506 | 76.3% | 547 | 60.0% |
| Source not recorded | 1 | 0.0% | 0 | 0.0% |

The list and group-question rows rest on the reviewer's own account that each paper in those batches was looked at. The reviewer answered about 180 questions during screening. The 1,415 records left when the stopping rule was met, and the 4 hidden by ASReview as duplicates, are not in this table.

The reviewer also spot-checked Claude's decisions during screening. Those checks were not logged, so they are not in these tables (section 7).

**So most screening decisions, and most inclusions, were made by Claude with no logged human look at that record.** The checks below exist because of this.

## 3. Checks

| Check | Date | Result | Independent of Claude? |
| :-- | :-- | :-- | :-- |
| 25-record pilot (NT) | 15 Dec | Labels approved by the reviewer | No. The reviewer saw Claude's labels first |
| Held-back known studies | 22 Dec | Searches found 6 of 13. Screening kept 5 of the 6; the other was rate-only (rule 41) | Partly |
| Second ranking model and replay | 22 Dec | 3 papers added. Details in the [manual](screening_manual.md), section 14 | Partly. The model learned from the same labels |
| 145 random unscreened records | 22 Dec | No clear miss | No. Read by Claude |
| 371 random exclusions | 22 Dec | 3 changed (0.8%) | No. Read by Claude |
| Spot checks by the reviewer | 18 to 22 Dec | Borderline exclusions confirmed, plus roughly 3% of other abstracts, by the reviewer's own conservative estimate. Not logged (section 7) | Partly. The reviewer could see Claude's labels |
| All records left after the stopping rule | 26 Dec | 2 of 1,419 kept (section 9) | No. Abstracts read by Claude |
| Second read of those exclusions: 70 at random, the borderline ones, and 76 that mention success, kills or wounding | 26 Dec | None changed | No. Read by Claude in the same session |
| Two blind practice sets | 24 Dec | 22 of 30 matched (section 4) | Yes, but small and not a counted check |
| Known-papers test | 24 Dec | 59 of 62 kept (section 5) | Partly. Reviews chose the studies, but Claude built the list |
| Outside reader | Planned | **Not done.** No reader found yet (section 5) | Yes |
| Blind full-text check | 24 Dec to 1 Jan | 27 of 36 firm pairs matched, in the random sample (end of section 5) | Yes |

## 4. The blind check that was stopped

**Plan.** On 24 December a random sample of 300 exclusions and 100 inclusions was drawn from records Claude had decided alone. The reviewer was to judge them blind.

**What happened.** The reviewer answered the first 20, then asked for the score before going on. That set became practice, and a second set of 10 was drawn outside the 400. The other 380 records were never opened.

| Practice set | Records | Matched | Did not match | Unsure | Of the papers Claude kept, also kept blind |
| :-- | --: | --: | --: | --: | --: |
| 1 | 20 | 14 | 4 | 2 | 0 of 3 |
| 2 | 10 | 8 | 1 | 1 | 1 of 1 |
| Both | 30 | 22 (73%) | 5 | 3 | 1 of 4 |

All 8 that did not match were then discussed with Claude's decision visible, and all 8 ended the way Claude had labelled them. No rule or label changed. **Report the blind score of 22 of 30. The later agreement is not evidence of accuracy**, because the reviewer had seen Claude's answers and reasons.

**Why it was dropped.** The reviewer put several mismatches down to reading too fast. In a larger sample those slips would have been hard to tell apart from Claude's errors, and finding no misses would have shown little. The decision was made after seeing the practice scores, so it has to be reported as a change of plan. The checks in section 5 replace it.

## 5. The checks that replaced it

**Known-papers test (done).** It asks what share of the studies used in published reviews our screening kept. This adapts relative recall (Sampson et al. 2006, PMC1557524), which was designed to test searches. The list of 233 clearly eligible studies from 50 reviews was locked before any screening decision was looked up.

| | Result | 95% interval |
| :-- | --: | --: |
| Kept, of the found studies Claude decided alone | 59 of 62 (95%) | 87% to 98% |
| Found by our searches | 114 of 233 (49%) | 43% to 55% |

The three exclusions appear to follow the written rules, but the score was not adjusted for that. No found study was lost to the stopping rule. By module the searches found NT 74 of 133, NA 14 of 40, HT 11 of 36 and HA 15 of 24. **The searches are the weaker step.** Web of Science holds at least 102 of the 119 missed studies (86%), so the gap comes mostly from the search wording and scope. The next two steps were run to close it.

Limits: 62 is below the 100 or so the method's authors suggest, only 18 of the 62 are on human hunting or fishing, 48 unclear studies were set aside, 53 were judged from the title alone, and Claude built the list as well as doing the screening.

**Reference lists of included papers (done, 24 December).** This is backward citation searching. The references of the 921 papers then going to full text were pooled. A work was screened if at least two of those papers cite it and it matches a fixed wording filter ([citation_search_2026-12-24.md](search/citation_search_2026-12-24.md)). Claude screened 237 new records under manual v1.5: 76 kept, 133 excluded, 19 passed to the reviewer and 9 theses set aside. The 119 missed known studies were added at the same time. The reviewer sent all 48 undecided papers from both groups to full text as a group, not one by one. After duplicates, 210 new papers were added.

**Wider human search (done, 24 December).** A second Web of Science string targets wording the first human searches lacked, such as embedded shot, culling, foragers and baited hooks ([string](search/final/human_wider_2026-12-24_wos.txt)).

| Step | Records |
| :-- | --: |
| Returned by the string | 1,042 |
| Left after removing earlier results inside Web of Science, all exported | 804 |
| Duplicates found after export | 28 |
| Screened | 776 |
| Kept by Claude | 29 |
| Sent to full text by the reviewer | 10 |
| Excluded by Claude | 665 |
| Left out by the reviewer | 72 |

Claude read every title and about 250 abstracts. The other abstracts were only searched for key words, because the titles were plainly off topic.

**Papers going to full text on 24 December: 1,171, then 1,168 after three duplicates were merged. Section 9 has the current total.** The 1,171 is 921 from before, 210 from the reference lists and the known-papers list, 39 from the wider search, and 1 found earlier through a reference list and screened on 24 December. In the flow diagram, the wider search counts as a database search and the reference-list and known-papers additions count as other methods.

Limits: both steps were designed after seeing which known studies had been missed. The reference step alone would have found 47 of the 119, raising the share found from 49% to 69%, and the wider string returns 20 of the 34 missed human studies. Both figures are therefore optimistic. The test was not repeated on new studies. The natural-predator strings were not widened. The checks in section 3 cover the original searches only, so no independent check covers the exclusions made in these two steps.

**Outside reader (planned, not done).** Someone who took no part in the screening reads the excluded records from the original searches that rank as most likely to be relevant, without seeing any decision. This follows phase 4 of the SAFE procedure (Boetje and van de Schoot 2024, PMC10908130), with some changes. The ranking, the sets and the stopping rule were fixed on 24 December, before anyone read a record. The full method stays outside this repository until the check is finished, so the reader stays blind. The fingerprint (SHA-256) of the answer key is `1f9f1dc278343b4d8280525c325ba5264905b3ef9a3e95ec2b7c97cf0919c627`. Two entries were replaced on 24 December, before anyone was sent a set, because they could be recognised from public project files. The fingerprint before that change was `2074ff36d06fe6f706f0dbbd4ce050ab44575e1e982c120292b2eec86f88b0f7`.

**Disagreements (planned).** The reviewer judges what the outside reader marks, without knowing who gave which answer.

**Blind full-text check (done, 1 January 2027).** The reviewer read 78 papers without seeing Claude's decision. Of these, 70 came from a random 25% sample (107 drawn, 37 not judged because their licences did not allow AI reading). The other 8 were added because Claude had not settled them. Only answers given before any suggestion are counted.

| Random sample, first answers | Papers |
| :-- | :-- |
| Judged | 70 |
| Reviewer unsure | 29 |
| Reviewer firm, Claude not settled | 5 |
| Both firm | 36 |
| Same answer on in or out | 27 (75%, exact 95% interval 58 to 88%; Cohen's kappa 0.34) |
| Same category too | 20 |

- **Where they differed.** Of the 9 opposite answers, Claude kept 8 and the reviewer 1. Seven of the 8 are papers with kill or attempt rates and no failures. Of 19 papers Claude placed in the main data, the reviewer kept 18.
- **Claude's errors.** After a second look, Claude's suggestion moved to the reviewer's answer for 3 of the 9 (NA 589, NA 603, NT 1227). Claude's reason for excluding HT 658 was wrong, though the paper stayed out as a review.
- **Unsure answers.** After seeing the scores, the reviewer said that many of the unsure papers had leaned towards exclude. Counting all 29 as exclusions would give 29 of 58 (50%). After discussion, 22 of the 29 were included and 7 excluded.
- **Limits.** Only 5 firm exclusions by Claude met a firm answer, and 4 matched, so this says little about papers wrongly excluded. Both of Claude's readings of an excluded paper came from the same model. Later agreement is not evidence of accuracy, because the reviewer had seen Claude's suggestion.

## 6. Dated log

| Date (2026) | Entry |
| :-- | :-- |
| 25 to 30 Nov | The reviewer labels the first 63 HT records |
| 15 Dec | Manual v1.0 and v1.1. 63 HT labels rechecked against it, 18 changed with the reviewer's approval. Starting labels approved in all four modules |
| 18 Dec | Claude starts labelling in ASReview, on the reviewer's decision |
| 19 Dec | Claude must stop and ask when unsure, instead of including the record. Stopping rule set to 100 irrelevant in a row |
| 21 Dec | Rule 41 (success-or-failure rule) applied to HT and HA. NA and NT reach the stopping rule |
| 22 Dec | HA and HT reach the stopping rule. Checks run, 21 papers brought back. Manual v1.5 |
| 24 Dec | Full-text screening starts, with a blind sample drawn first |
| 24 Dec | Blind check of 400 drawn, two practice sets answered, check dropped |
| 24 Dec | Known-papers test run. Outside check written and prepared |
| 24 Dec | Human input counted. 10 records without an abstract found to have been labelled by Claude alone, and given to the reviewer |
| 24 Dec | Reference lists of included papers screened, and the missed known studies added. 210 new papers |
| 24 Dec | Wider human search run and screened. 39 papers kept. The reviewer confirmed 82 of its records one by one |
| 24 Dec | Rulings on model-predicted kills, hunting dogs and fishing gear added to the manual (v1.6, section 14) |
| 24 Dec | Full-text list checked by Claude for retractions, corrections and duplicates, from bibliographic details only. No retractions found, six papers with corrections, 107 papers could not be checked. Three papers listed twice were merged at the reviewer's request, leaving 1,168 |
| 24 Dec | Protocol rewritten as version 2.0 and a first analysis plan drafted, both by Claude. This was after screening and before the main extraction. The analysis plan is a proposal for the reviewer and supervisor to settle |
| 24 Dec | Outside check: two entries replaced before anyone was sent a set, and the key fingerprint updated (section 5) |
| 26 Dec | The reviewer judged the 10 records without an abstract that Claude had labelled alone. Nine answers matched the label. The tenth was changed after discussion, so no label changed (section 7). Human input is now 613 of 4,598 records, up from 603 |
| 26 Dec | All 1,419 records from the original searches without a label were screened on title and abstract, at the reviewer's request, after the library confirmed that Web of Science exports may be used with AI. Two were kept by the reviewer's decision: HT 1111 (embedded shotgun pellets in live eiders, a small sample) and NA 1082 (capture success of largemouth bass in two wetlands; full text must show whether the fish were enclosed). The reviewer checked the 10 closest exclusions and agreed that all stay out: HT 353, 648, 903 and 1083, HA 29 and 65, NT 391, 892 and 1193, and NA 71. Every record from the original searches has now been screened |
| 26 Dec | Claude compared the records with 40 studies on a list compiled earlier in the research group: 20 found by the original searches, 6 by later additions, 14 not found. The reviewer had the nine that fit the rules added to the full-text list. One of them (HA X273) was added without its abstract being seen, so full text must show whether it fits. Claude then wrote two search strings for injury studies, which the reviewer approved. They returned 561 and 61 records, 618 unique, of which 539 were new |
| 26 Dec | Claude screened the 539 new injury records on title and abstract with manual v1.6. The first 100, drawn at random, were read in full (title and abstract). Nine were unclear, and the reviewer accepted Claude's suggestion for all nine: 5 kept, 4 excluded. The other 439 were then read in full in two passes: first the 190 whose title could be relevant, then the 249 with off-topic titles, which in the first pass had only been searched for injury and attack words. Twelve were unclear. The reviewer accepted Claude's suggestion for all twelve (5 kept, 7 excluded), two of which have no abstract. Result: 88 kept, 451 excluded. The 78 kept without a question were decided by Claude alone |
| 27 Dec | Blind extraction test. The reviewer extracted ten papers and the answers were frozen. Claude Opus 5.6 (`claude-opus-5-6`) then extracted each paper twice, in 20 fresh sessions given only brief v0.10 and the PDF. Claude compared the results and wrote up 18 disagreements with the papers' own words; the reviewer decided all of them without being told which reading came from whom, four after discussing Claude's suggestion. By content, each pass found 48 of the 51 stage results that stood after the decisions. Claude wrote the decisions into brief v0.11. For one paper Claude recounted hunts from the authors' open data (figshare, 10.6084/m9.figshare.28319720.v1), which matched neither printed total. Details in the extraction manual, section 10. The reviewer then checked the 111 further stage results that only Claude had found, seeing Claude's rows and the page images. None was marked wrong; two had been corrected by Claude before the check. The reviewer left out one as not useful, after discussing Claude's suggestion, and those decisions are in brief v0.12 |
| 27 Dec | Repeat of the blind extraction test on five new papers. The reviewer extracted them and reports finding and pulling the numbers personally; Claude copied the answers from chat into the form unchanged, and they were frozen. Claude Opus 5.6 then extracted each paper twice with brief v0.12. Each pass matched 42 of 43 stage results before any ruling; the reviewer corrected the other one after Claude pointed to the paper's table. Two papers had to be run again from a separate thread, because the first sessions had been handed the reviewer's answers from chat. The same probably happened to five papers in the first test. The reviewer decided four open points, all as Claude suggested, and checked three further results that only Claude had found against the paper; all three were right. Claude wrote the decisions into brief v0.13. Details in the extraction manual, section 10 |
| 27 Dec | First batch of the main extraction, 20 papers. Claude Opus 5.6 (`claude-opus-5-6`) extracted each paper twice in fresh sessions with brief v1.0, compared the passes and built a checking page that shows each value beside its source. The reviewer answered all 209 screens: none of the 195 values was marked wrong, and nine were marked not sure about where to use them. The reviewer also settled 14 questions, each as Claude suggested. Claude noticed from the save times that 44 screens had been answered within seconds, and the reviewer checked those again; all were right. Claude wrote the final records from these answers. The results Claude left out are still to be checked. Details in the extraction manual, section 10 |
| 27 Dec | Two additions to the first batch. The reviewer supplied the online supplement of one paper (NA_0073), and Claude Opus 5.6 (`claude-opus-5-6`) extracted that paper twice more with it, in fresh sessions with brief v1.0. The passes agreed on all 12 results. The reviewer checked these and the last 13 rates from the scanned paper (NT_X59) beside their sources and marked all 25 right, and kept the 12 outside the main averages, as Claude suggested. Claude updated the final records |
| 27 Dec | Second batch of the main extraction, 20 papers. Claude Opus 5.6 (`claude-opus-5-6`) extracted each paper twice in fresh sessions with brief v1.0, compared the passes and built the same kind of checking page. The page held no planted errors, by the reviewer's decision. The reviewer answered all 256 screens: 211 of 217 values were marked right, four wrong and two not sure. Claude went back to the papers and explained its reading of those six, and the reviewer agreed to keep every number. The reviewer also settled 10 questions, each as Claude suggested, and agreed with what Claude had left out of both batches. Claude then wrote the final records. Details in the extraction manual, section 10 |
| 1 Jan 2027 | Blind full-text check finished (section 5). Claude Opus 5.6 (`claude-opus-5-6`) had read 260 papers between 24 and 26 December, and its decisions on the form papers stayed sealed until the last blind answer was saved. The reviewer then settled the open papers after seeing Claude's suggestions, the last 25 in one approval of the whole list. Rules 60 to 62 added (manual v1.7). Result: 199 papers included (107 main, 65 rates, 27 context) and 61 excluded. No person has looked at the full text of 35 of the 61 |
| 1 Jan 2027 | Draft analysis plan changed to version 0.2 by Claude Opus 5.6 (`claude-opus-5-6`), at the reviewer's request. It now centres on comparing kinds of hunters. The reviewer calls it a direction and not a final decision. Three extraction batches were done by then. Claude had seen a few single-paper numbers in the extraction manual, but no pooled results or comparisons |
| 1 Jan 2027 | Third batch of the main extraction, 20 papers. Claude Opus 5.6 (`claude-opus-5-6`) extracted each paper twice in fresh sessions with brief v1.0, started from a thread that held no extracted answers, then compared the passes and built the same kind of checking page, again with no planted errors. The reviewer answered all 107 screens: 76 of 78 values were marked right, none wrong and two not sure. Claude reread the two papers behind the unsure answers (two values and two lists of results left out), and the reviewer agreed to keep all four as they were. The reviewer also settled 10 questions, each as Claude suggested. Claude then wrote the final records. Three sessions handled files outside the agreed steps, and this is described in the extraction manual, section 10 |
| 1 Jan 2027 | Review database built (extraction manual, section 15). Claude Opus 5.6 (`claude-opus-5-6`) asked the reviewer about storage, standard names, loss reasons and viewing, then wrote the scripts. It also turned the 15 papers of the two blind tests into final records, using the reviewer's rulings and checks from December. The database holds 75 papers and 1,900 results, 829 of them for the main averages, from 51 papers. Checks: the build compared 47,500 values with the records and a separate comparison covered every row. The only differences were two percentages without counts (NT_X59, r77 and r78), which Claude moved out of the main averages under the rule of 27 December and logged as corrections. Claude suggested standard names, prey groups and loss reasons. **No person has confirmed them yet** |
| 2 Jan 2027 | One rule for what counts as an attack. Claude Opus 5.6 (`claude-opus-5-6`) compared how the extracted papers count attacks, listed the ones that differ and suggested one rule; the reviewer agreed. Claude had seen the single-paper counts, but no averages or comparisons between kinds of hunters. It moved 46 results in six papers out of the main averages and renamed the start stage of the leopard chase rows, each logged in `corrections.csv`. No number changed. The main averages now hold 783 results from 49 papers. Checks: the database was rebuilt and compared with the records, and a comparison with the earlier version showed only these changes. Details in the extraction manual, section 6 |
| 2 Jan 2027 | Fourth batch of the main extraction, 33 papers. Claude Opus 5.6 (`claude-opus-5-6`) extracted each paper twice in fresh sessions with brief v1.0, started from a separate thread, then compared the passes and built the same kind of checking page, with no planted errors. One paper (NT_1265) was not fully blind, because the brief uses one of its results as an example. The reviewer answered all 147 screens: all 97 values were marked right, and all 33 lists of left-out results stay out. The reviewer took the suggested option for 16 of 17 questions and settled the other with a note. Claude wrote the final records, moved two sailfish results (NA_0185) out of the main averages because NA_0982 seems to report the same schools, and added the papers to the database. It now holds 108 papers and 2,545 results, 1,000 of them for the main averages, from 70 papers. Checks: the build compared 63,625 values with the records. Claude suggested the standard names for these papers, and they are not confirmed yet. Seven screens answered very quickly were put up for a second look. Details in the extraction manual, section 10 |
| 2 Jan 2027 | Fifth and sixth batches of the main extraction, 44 and 21 papers. Claude Opus 5.6 (`claude-opus-5-6`) extracted each paper twice in fresh sessions with brief v1.0, started from separate threads, then compared the passes and built two checking pages, with no planted errors. One paper (HT_2011) was not fully blind, because it was used while developing the method. The reviewer answered all 280 screens: 181 of 182 value screens were marked right and one wrong. Claude reread that graph and kept the two values, which are outside the main averages. The reviewer took the suggested option for all 29 questions and confirmed the names for the database. Most value screens took about 4 seconds, too short to compare every number in the larger tables, and the manual says so. Claude wrote the final records, made logged changes to 60 rows of two earlier wolf papers so that the same wolves are counted once (no number changed), and loaded both batches into the database: 172 papers, 3,811 results, 1,333 in the main averages from 125 papers. Checks: every P and W row had been on a page, and the database was compared with the records, all the same. Details in the extraction manual, section 10 |
| 2 Jan 2027 | Second look at 22 screens from the fourth to sixth batches. Claude Opus 5.6 (`claude-opus-5-6`) picked the larger tables that had been checked within seconds and put them on one page. The reviewer compared them with their sources again and marked all 22 right, in 12 to 35 seconds each. No number changed. Details in the extraction manual, section 10 |

## 7. Where practice differed from the written plan

- **Records without an abstract.** Rule 31 says AI never decides them. Claude labelled 10 on its own, all as irrelevant: nine from a source it found online, one because it was a correction notice. The reviewer judged all 10 on 26 December, after screening had ended, from what could be found online about each. Nine answers were irrelevant, the same as the label. The reviewer first marked the correction notice (HT 33) relevant, not realising that it only corrects a paper already included (HT 89), and then chose to leave it out. No label changed. The methods must not say that every such record went to a person before it was labelled.
- **Spot checks.** Manual section 11 says a person spot-checks every batch and reviews each borderline exclusion. The reviewer's account, given on 24 December after screening had ended, is that every borderline exclusion Claude listed in its batch summaries was inspected and confirmed, and that roughly another 3% of the other abstracts were checked at random (the reviewer's own conservative estimate). These checks were not logged when they were made, so the records, the exact number and any disagreements are not known. The reviewer could see Claude's decisions, so they were not blind. They are not included in the counts in section 2.
- **Stopping rule.** Screening stopped after 100 irrelevant records in a row in each module, as planned. On 26 December the records left over were screened as well, so the final set does not depend on the stopping rule. This was decided after screening had ended. The labels were kept outside ASReview.
- **Calibration.** Manual section 12 asks for about 50 records screened independently by both reviewers, with kappa, before a second reviewer works alone. No record shows this was done before Claude began. The 25-record pilot was not independent.
- **Rule changes during screening.** Rules were added as cases came up. Labels were rechecked for rule 41, and early exclusions were compared with later rules on 22 December. Changes are dated in manual section 14.

## 8. What a reader needs to repeat it

**Claude version by stage.** All were Claude Opus models, used through Claude Code sessions with web and file access, at medium effort where the setting was recorded. Times are UTC.

| Stage | Dates | Version | Evidence |
| :-- | :-- | :-- | :-- |
| HA, NT and NA search strings | 2 to 15 Dec | Opus 5.5 | Commit records |
| Rules, pilot, starting labels | 15 Dec | Opus 5.5 | Commit and session records |
| Screening, first part (2,531 queue labels, 69 of them the reviewer's) | to 21 Dec, 15:14 | Opus 5.5 | Session set to 5.5; commits to 21 Dec, 18:06 |
| Screening, second part (1,839 queue labels) | 21 Dec, 18:10 to 22 Dec, 20:13 | **Both, split not known** | The session was switched to 5.6 during this period. By 22 Dec, 20:28, Opus 5.6 had written 32% of the text the session had produced, so it made some of these labels. The exact time was not recovered |
| Checks after stopping | 22 Dec | Opus 5.6 from 20:26 at the latest; earlier checks not known | Session usage records and commits |
| Extraction tests | 20 to 22 Dec | Opus 5.5 and 5.6 | Model name saved in each 22 December output file; commits |
| Full-text screening, known-papers test, reference-list step, wider search, outside check set-up, this log | 24 Dec | Opus 5.6 | Session records |
| Records left after the stopping rule | 26 Dec | Opus 5.6 | Session records |
| Blind extraction test, passes A and B | 27 Dec | Opus 5.6 | Model name saved in each output file |
| Repeat test on five papers, passes A and B | 27 Dec | Opus 5.6 | Model name saved in each output file |
| First extraction batch of 20 papers, passes A and B, comparison and checking page | 27 Dec | Opus 5.6 | Model name saved in each output file; session records |
| Second extraction batch of 20 papers, passes A and B, comparison and checking page | 27 Dec | Opus 5.6 | Model name saved in each output file; session records |
| Third extraction batch of 20 papers, passes A and B, comparison and checking page | 1 Jan 2027 | Opus 5.6 | Model name saved in each output file; session records |
| Fourth extraction batch of 33 papers, passes A and B, comparison and checking page | 1 to 2 Jan 2027 | Opus 5.6 | Model name saved in each output file; session records |
| Fifth and sixth extraction batches, 44 and 21 papers, passes A and B, comparison and checking pages | 1 to 2 Jan 2027 | Opus 5.6 | Model name saved in each output file; session records |
| Full-text screening, comparison with the blind forms | 24 to 26 Dec, 1 Jan | Opus 5.6 | Session records |

Model identifiers are `claude-opus-5-5` and `claude-opus-5-6`. For the main extraction run, the exact name is saved with every pass.

**Rules given.** [screening_manual.md](screening_manual.md) and [screening_criteria.md](screening_criteria.md). Every version is in this repository's history: v1.0 and 1.1 on 15 December, 1.2 on 19 December, 1.3 on 20 December, 1.4 on 21 December, 1.5 on 22 December and 1.6 on 24 December. Rulings between versions were kept in project notes and applied before they reached the manual.

**Screening software.** ASReview LAB 3.0.8, one project per module, TF-IDF features, support vector machine, most-likely-relevant first, balanced sampling. Stop after 100 irrelevant in a row.

**Search strings and dates.** [search_strings.md](search/search_strings.md), [search_strings_final](search/final/README.md), [search_runs_2026-12-15.md](search/search_runs_2026-12-15.md) and [citation_search_2026-12-24.md](search/citation_search_2026-12-24.md).

**Records kept outside this repository.** The ASReview databases (label, time and note for each record), the list behind the table in section 2, the sample keys, the known-papers list with its results, the decisions for the wider search and the reference lists, and the full-text decisions. They show screening decisions, so they stay private until the blind checks are finished. They should be archived with the thesis.

**Not known, or not repeatable**
- Which version made each label in the second part of screening.
- Which records the reviewer spot-checked during screening.
- The exact wording of every instruction. Screening was done in conversation with Claude, mainly in one long session whose earlier parts were summarised as it filled up. There was no fixed prompt per record, so later labels could be influenced by earlier ones.
- Model settings such as temperature, which the sessions do not show.
- Whether the same model would give the same labels again. Screening was not repeated from scratch. AI output varies between runs, and model versions are withdrawn over time.
- Whether any AI tool was used on the HT search in October and November. The repository doesn't say.

## 9. Record counts for the flow diagram

**Original database searches** (Web of Science; HT exported 16 November, HA, NT and NA on 15 December)

| Step | HT | HA | NT | NA | Total |
| :-- | --: | --: | --: | --: | --: |
| Exported | 2,076 | 1,487 | 1,412 | 1,208 | 6,183 |
| Duplicates inside a module, removed | 5 | 1 | 2 | 2 | 10 |
| Already in an earlier module, removed | 0 | 4 | 119 | 33 | 156 |
| **Unique records loaded into ASReview** | **2,071** | **1,482** | **1,291** | **1,173** | **6,017** |
| Screened in ASReview, starting labels included | 1,496 | 1,330 | 1,000 | 772 | 4,598 |
| Screened on 26 December, after the stopping rule | 575 | 152 | 291 | 401 | 1,419 |
| **Screened in total** | **2,071** | **1,482** | **1,291** | **1,173** | **6,017** |
| Excluded | 1,717 | 1,322 | 1,024 | 1,040 | 5,103 |
| **Kept for full text** | **354** | **160** | **267** | **133** | **914** |

**The 1,419 records screened on 26 December** are the 1,415 left when the stopping rule was met and the 4 that ASReview hid. Of the 1,366 with an abstract, two were kept. The other 1,364 were excluded: 461 were off topic, 447 had no success, loss or kill data, and 456 failed another rule, mostly laboratory studies, rates measured on the prey side and models. The 53 without an abstract had been ruled out by the reviewer on 22 December.

**The 4 hidden records.** ASReview hides a record whose title and abstract match another record. It flagged 7. Four (HT 1937, 1959, 1960 and 2017) are book reviews with no abstract, with the same title as another review of the same book. ASReview never reached them or their matches. The reviewer ruled out all 4 on 22 December. They were found by the search because of an author's name, Broadhead, and are off topic. The other 3 (HT 1571, HT 1696 and HA 1004) were given the same label as their match, all irrelevant, so they are counted as screened.

**Later additions** (24 December unless stated)

| Source | Found | Screened | New papers kept for full text |
| :-- | :-- | --: | --: |
| Wider human search (database) | 1,042 returned, 804 exported, 28 duplicates | 776 | 39 |
| Reference lists of included papers (other methods) | 294 met the filter and the two-citation cut-off, 57 of them already judged for the known-papers list | 237 | 92 |
| Known-papers list, missed by the searches (other methods) | 119, one already added | 118 | 118 |
| Held-back known studies, missed by the searches, 22 December (other methods) | Added by human decision | – | 9 |
| Found through one paper's reference list on 21 December (other methods) | A journal article and a book | 2 | 1 |
| Earlier list from the research group, missed by the searches, 26 December (other methods) | 14 of 40 not in the records | 14 | 9 |
| Injury search (database), 26 December | 618 returned, 79 already in the project | 539 | 88 |

**Papers going to full text: 1,270** = 914 + 39 + 92 + 118 + 9 + 1 + 9 + 88. **After duplicate reports were merged: 1,267.**

- Three articles were on the list twice, once in a Russian journal and once in its English edition. The English editions were kept: NT 614 went into NT 626, NT 1161 into NT 1167, and NT 1172 into NT 225. All came from the original searches, so 911 of the 1,267 come from there, 268 from later additions and 88 from the injury search. The duplicates were found after screening, so the screening counts above stay as they are. The flow diagram needs a line before full-text retrieval: "3 records removed as duplicate reports".

- The reference-list step kept 76 and passed 19 to the reviewer, who sent them all to full text. That makes 95. One was already in the additions file, and two turned out to be HA 393 and HT 1955, which leaves 92.
- The known-papers list is not a normal screening step. Its papers had already been judged to fit the rules, so all were kept.
- For the wider search, records returned by the first HT and HA strings were removed inside Web of Science, together with papers already added. That took 1,042 down to 804.
