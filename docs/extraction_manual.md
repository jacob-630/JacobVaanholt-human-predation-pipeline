# Data Extraction Manual

Version 0.5 (draft), 27 December 2026. This manual explains how to extract data from the full texts of papers that pass screening. It follows on from the [screening manual](screening_manual.md): the stages, the three kinds of success measure and the scope rules are defined there and are not repeated here.

The design follows current guidance and evidence on AI-assisted extraction (section 12). Claude takes the place of the first human extractor, and a human reviewer takes the place of the second. Claude extracts each paper in two passes that use different methods, and automatic checks run on every pass. A human reviewer then verifies every number that enters the main analysis against the paper, plus anything flagged and a random sample of the rest. Before the main run, the approach is validated on papers that a human reviewer has extracted independently (section 10).

Contents

1. What is extracted
2. Workflow
3. Files and naming
4. Paper fields
5. Row fields
6. Extraction rules
7. Automatic checks
8. Two passes and human verification
9. Instructions for the Claude extractor
10. Validation before the main run
11. Reporting
12. Basis in current methods
13. Pilot test, 20 December 2026
14. Test of the full pipeline, 22 December 2026

## 1. What is extracted

Each paper produces one JSON record. It contains a few paper-level fields and a list of **rows**. A row is one success number for one group of hunts: for example, "cheetah, all hunts, chase → kill, 114 of 196", or "Kaimanawa hunters, river flats, 10.4 days hunted per kill".

Every row belongs to one family:

| Family | What it is | Example | Use |
| :-- | :-- | :-- | :-- |
| **P** | Stage proportion: successes ÷ tries at one stage or across several | kills per shot, gobblers that came within range per calling trial | Main analysis |
| **R** | Rate per unit of time | kills per hunter-day, gobblers heard per hunter per trip, attacks per hour | Separate analysis, never pooled with P |
| **S** | Hunter season success: % of hunters who killed at least one animal | 6.4% of state-land turkey hunters in 1989 | Context only, human predators only, never converted |
| **W** | Wounding prevalence: % of live animals carrying wounds | % of geese with embedded pellets | Wounding question |

A paper with no row of any family is excluded at full text, with a reason (section 6, rule 1).

## 2. Workflow

1. **Get the full text.** Save it as `data/raw/fulltext/<record_id>.pdf`.
2. **Pass A (whole paper).** A fresh Claude session, given only the [extraction brief](extraction_brief.md) and the PDF, reads the whole paper and writes `data/interim/extraction/<record_id>.passA.json`. Claude looks at the page image of every table it extracts from. **One paper per session**: in the 22 December test, a long session that handled 13 papers found only 21% of the rows that fresh one-paper sessions found (section 14).
3. **Pass B (number sweep).** A separate fresh Claude session that has not seen pass A works through the paper one section and one table at a time, and lists every count, rate or percentage that could become a row. It writes `<record_id>.passB.json`. The method differs from pass A on purpose. Two runs of the same model with the same method tend to miss the same numbers, and missed numbers are the commonest LLM extraction error (section 12).
4. **Automatic checks.** Run `src/extraction/check_rows.py` on both passes (section 7).
5. **Compare.** Run `src/extraction/compare_passes.py` on the two passes (section 8).
6. **Review queue.** Run `src/extraction/review_queue.py`. It lists the rows the human reviewer must verify, and why (section 8).
7. **Human verification.** The reviewer checks each queued row against the page, corrects it if needed, and saves the agreed record as `<record_id>.final.json`.
8. **Load.** Once every screen of a batch is answered and the wrong or unsure ones are settled, the final records are loaded into the review database (section 15).

The PDFs and extraction files stay in `data/`, which git ignores. The code and this manual stay in the repository.

## 3. Files and naming

| Item | Path |
| :-- | :-- |
| Full text | `data/raw/fulltext/<record_id>.pdf` |
| Extraction passes | `data/interim/extraction/<record_id>.passA.json`, `.passB.json` |
| Agreed record | `data/interim/extraction/<record_id>.final.json` |
| Review database and its spreadsheets | `data/database/` (section 15) |

`record_id` is the module and the ASReview record id, for example `HT_0123` or `NA_0475`.

## 4. Paper fields

| Field | Content |
| :-- | :-- |
| `record_id` | As above |
| `extractor` | Who made the pass: `{"model": "<exact model name and version>", "date": "YYYY-MM-DD", "pass": "A", "brief_version": "0.2"}`. A human extraction uses `"model": "human"`. Needed for reporting (section 11). |
| `title`, `citation`, `doi` | Title exactly as printed in the paper. The title is used to check that the PDF is the right paper. |
| `module` | HT, HA, NT or NA. Fix it if screening put the paper in the wrong module (e.g. raptors on shorebirds belong in NT). |
| `predator_type` | `human` or `natural` |
| `predator`, `prey` | Species or group as named in the paper |
| `realm` | `terrestrial`, `aquatic` or `wetland` |
| `method` | Weapon, gear or hunting mode (rifle, bow, hook and line, stalk, ambush, plunge dive) |
| `setting` | `wild`, `fenced reserve` or `stocked natural water` |
| `data_source` | How the hunts were observed: direct observation, video, biologger, hunter survey (recall), check station, field experiment |
| `location`, `years` | Study area and years of data |
| `study_cluster` | Name of the shared dataset when several papers report the same data (e.g. a state's annual hunter survey). Leave empty otherwise. |
| `notes` | Screening notes that still apply: `cull`, `bushmeat`, `ethnographic`, `gear trial`, `mixed methods`, `pre-1980` |
| `outcome` | `main` (has P or W rows), `rates` (R only), `context` (S only) or `exclude` |
| `exclusion_reason` | Required when `outcome` is `exclude`. Use the reasons in screening manual section 10. |
| `rows` | List of rows (section 5) |
| `rejected` | Numbers seen in the paper and deliberately not extracted, each with a reason. Keep this list: it shows the second pass and the reviewer that the number was considered. |

## 5. Row fields

| Field | Content |
| :-- | :-- |
| `row_id` | `r1`, `r2`, … within the paper |
| `family` | P, R, S or W |
| `group` | Plain label for the subset: area, year, species, method, habitat |
| `arm`, `arm_normal_practice` | For experiments: the treatment (e.g. `without orange`) and `true` if it is the way people or predators normally hunt. For observational data: `normal practice`, `true`. |
| `stage_from`, `stage_to` | encounter, approach, attack, contact, kill or loss. `contact` (prey hit, struck or hooked but not yet secured) is used only when a paper counts hits or hooked fish separately from kills (brief rule 17e). P rows need both. R and S rows need `stage_to` only. |
| `gear_mode` | How a human predator's gear works: `worked` (moved or aimed at prey: casting, jigging, trolling, spears, harpoons, shooting), `attended` (still, baited gear a person watches and strikes: still-fishing with rod or handline), `set` (left to fish alone and checked later: longlines, setlines, trotlines), `mixed`, `not stated`; `n/a` for natural predators (brief rule 20) |
| `n_tries`, `n_success` | Counts as reported, or derived through `derive`. `n_success` always counts successes. P and W rows need `n_tries`. |
| `n_units` | Number of independent hunters, anglers, predators or observers behind the row. Needed because rows built from means (deer seen per hunter × hunters) have far more "tries" than independent units. |
| `value_reported` | The number exactly as printed, never converted (a printed 30% zero-kill share stays 30). Null if none is printed. Success proportions are computed by code from the counts. |
| `value_type` | What the value is, in words, e.g. `% success`, `days per kill`, `ducks per hunter-day` |
| `unit` | Unit of the denominator: shot, chase, attack, calling trial, hunter-day, hunter-trip, hunter-season, permit-season, predator-day, active hour, dive |
| `time_basis` | R rows only: `active hour`, `hunter-day`, `predator-day`, `trip` or `season` |
| `aggregation` | `pooled counts` (total successes ÷ total tries), `mean of unit rates` (mean of each hunter's or observer's rate or count), `ratio of means` (a P row built from two means) or `not stated` |
| `derived`, `derive` | `derived` is `true` if any number was calculated rather than printed. `derive` gives each calculated field as plain arithmetic on printed numbers, e.g. `{"n_tries": "0.5 * 1413", "n_success": "11% * 1413"}`. The checker recomputes it and rounds counts half up, so two passes can't disagree by rounding (706.5 gave 706 in one pass and 707 in another). |
| `overlaps` | Row ids this row is a part or total of, so the analysis never counts the same hunts twice |
| `quotes_extra` | Further exact quotes when a row draws on more than one place (a table row plus the sentence giving N) |
| `source` | `text`, `table` or `figure` |
| `location` | Page, plus table or figure number |
| `quote` | The sentence, or the whole table row, that the numbers come from, copied as printed, OCR errors included. For a row rebuilt from a misaligned table (flag `alignment reconstructed`), the column values in printed order; the checker then checks the numbers only. |
| `flags` | Any of the flags in rule 14 |

## 6. Extraction rules

The rules the extractor follows are in the [extraction brief](extraction_brief.md), which is the single source for them. The table below gives the reasons for the rules that matter most, with the test paper that showed the need.

| Rule (brief) | Rule | Why |
| :-- | :-- | :-- |
| 0 | Extract every row at the finest grain printed (each year, site, species, subgroup, arm) plus every printed total, linked by `overlaps`. Never sample. | A long session kept 4 of 107 rows in a 9-year turkey table and 2 of 16 in a duck table. Fresh one-paper sessions kept all of them. |
| 1–2 | Only the study's own data. Other agencies' data printed in the paper's own tables are kept, flagged `pers. commun.` | Discussions quote other studies' rates in the same words as results. |
| 3, 14 | Every experimental arm is kept; only changes to the hunt itself are treatment arms. Groups that differ only in how data were collected (mailed a harvest card or not) are `survey group`. | Survey method is not hunting practice. |
| 4 | Successful-hunter-only samples give no success rows. | Success is 100% by design. |
| 5, 5g | Numbers as printed, as numbers. | A pass converted a printed 30% zero-kill share to 70%; another stored 30% next to a success count. Code, not the model, converts. |
| 5b, 5f | Counts not printed are derived through `derive`, always, rounded half up by the checker. | Removes rounding disagreements and makes every derived number auditable. |
| 5c | A chain of per-hunter means (deer seen, shots, % successful) gives a P row for every adjacent stage pair and first to last, flagged `derived from means`, with `n_units`. | Three passes built three different subsets of rows from the same three means. With the rule, three separate runs built the same six P rows. |
| 5e | R rows are never derived. | One pass invented kills per hunter-day from % successful ÷ days hunted. |
| 6 | S rows use the % of hunters who succeeded, not animals ÷ hunters. | With a 2-bird bag, birds ÷ permits gave 19.1% where 15.7% of hunters succeeded. |
| 7 | Percent-of-total figures are not success rates; `author request` if raw counts exist. | They describe where effort went. |
| 8 | Misaligned tables: fix alignment only by arithmetic with other numbers in the paper (totals that recombine, n × % giving whole counts); flag `alignment reconstructed`. If no single alignment fits, reject. | A 220-dpi page image did not settle a turkey table with 8 values for 9 years; recombining private and state land into the statewide table did, and three passes reached the same answer independently. |
| 9 | Figures only when the number is nowhere else; `figure-read`. | Figure readings are approximate. |
| 13, 18b | Party success is kept apart from hunter success (flag `party`). | 30% of parties vs 11% of hunters in the same paper. |
| 15 | Calling or luring: prey answering = encounter, prey brought within range = approach. Adopted 24 Dec 2026, confirmed by the reviewer on 27 Dec 2026. The rows are flagged `called prey` (brief v1.0). | Passes split between approach and attack for turkeys called within 36.5 m with no shot fired. |
| 16 | Model outputs, test statistics and p-values are never rows. | A zero-inflation parameter looks like "% zero-catch trips" but isn't. |
| 17b | Four aggregation values only; no "single value". | "Single value" was used for both pooled percentages and means, and caused most remaining disagreements. |
| 17c | `n_success` always counts successes. | Two passes stored 35 (failures) and 81 (successes) for the same printed 30%. |
| 17d | W rows need the number of animals examined. | Wound counts without a denominator are not prevalence. |
| 17e | Optional `contact` stage (hit, struck, hooked) when hits are counted apart from kills. Adopted 24 Dec 2026, confirmed by the reviewer on 27 Dec 2026. Code can still merge contact rows back (attack → kill stays a row of its own). | In an unseen test set, shots → hits → recovered, strikes → hooked → landed and harpoon throws → struck → landed had no stage to go in, and passes split them differently. |
| 17f | Injuries of captured or landed animals (deep hooking, time to death) are not W rows. | Both passes coded deep-hooking shares of landed fish as wounding prevalence; the screening rules exclude them. |
| 20 | Every row records `gear_mode`: worked, attended, set, mixed, not stated, or n/a for natural predators. | Gear a person works (casting, jigging, shooting) is closer to active hunting than gear set and left (longlines), which is closer to trapping. The field lets the analysis test whether that matters (section 11) without re-reading papers. Still baited lines a person watches are kept apart as `attended` so they can be put on either side. |
| 21–24 | A failed attack is not loss; noticed or inspected prey is an encounter, not an approach; mixed totals are flagged (invertebrate-only rows were out until v0.11); model-predicted kills are out. | Added on 26 December 2026, after the reviewer had extracted the first validation paper and before any Claude pass on the set, so that the reviewer and Claude work from the same written rules. |
| 5c3, 5f2, 5f3, 17g, 17h, 22, 23 | Rules added in brief v0.11: hunts that saw prey, conflicting totals, ranges, struck-and-lost base, prey that breaks free, where a count starts, livestock and invertebrate prey. | Decided by the reviewer on 27 December 2026 from the 18 points where the blind extractions of the validation papers disagreed (section 10). |
| 22 | Rules added in brief v0.12: meetings with groups that had none of the attacked class are left out, meetings without an attack stay in encounter rows, and splits by who was present are sub-groups. | Decided by the reviewer on 27 December 2026 while checking the rows only Claude had found (section 10). |
| 11, 17g, 22, 23 | Rules added in brief v0.13: "shot" animals that were hit start at contact; attempts defined by a strike start at attack; unidentified prey is flagged. | Decided by the reviewer on 27 December 2026 after the repeat test (section 10). |
| — | Rows flagged `mixed prey` stay in the main analysis when the prey that was identified is almost all wild vertebrates (836 of 841 captures in the fur seal paper). Rows flagged `prey not identified` are used only in a sensitivity analysis. | Decided by the reviewer on 27 December 2026. In the alligator paper no prey could be identified. |
| — | Observed counts from the authors' open data may replace model averages or settle conflicting totals. The row is flagged `author data` and the printed figures stay in `notes`. This is done by the reviewer's side after the passes, not by an extraction session. | In one validation paper, neither printed total for hunts with a kill (97 and 80) matched the authors' data (83 of 292 hunts with a record). |
| — | Rows kept outside the main averages: papers that describe only one or two hunts, animals killed per group met (this can be more than 1), and success percentages with no counts behind them (held until the authors send the counts). | Decided by the reviewer on 27 December 2026 in the first batch. Single hunts are often written up because something notable happened. |
| — | When a printed total does not match its own rows, the sum of the rows is used if another table in the paper agrees with it. When the text and a table differ, the table is used if its columns add up. Tries with an unknown outcome are left out of the count. | Decided by the reviewer on 27 December 2026 in the first batch (NT_X59, HA_X246, NT_1092). |
| — | Also kept outside the main averages: results counted per dive when the dive starts before prey is met, counts scaled up from a survey to a whole region when the real sample size is not printed, a number of shots that is inferred and not printed, and results for a species that is protected from hunting. | Decided by the reviewer on 27 December 2026 in the second batch (NA_0641, HT_0004, HT_1071, HT_0294). |
| — | A hunter's "harvest opportunity" is the approach stage. A try may be a hunter's day, or a hunter who fired, when the paper gives nothing finer. The unit is noted. | Decided by the reviewer on 27 December 2026 in the second batch (HT_1069, HT_1612). |
| — | When two papers seem to report the same observations, only the one with more data goes in the main averages. The other is kept for a sensitivity analysis, and the papers share one `study_cluster`. | Decided by the reviewer on 1 January 2027 in the third batch (NA_X164 used, NA_0123 and NA_0905 set outside). |
| — | Barbless hooks count as normal fishing, not as a test treatment. | Decided by the reviewer on 1 January 2027 in the third batch (HA_X20). Many anglers use them and some waters require them. |
| — | Also kept outside the main averages: kills divided by hunts when one hunt can give several kills, attempts inferred only from sounds, and bars that do not give whole counts. | Decided by the reviewer on 1 January 2027 in the third batch (NT_1253, NA_1115, NA_1111). |
| — | Extract everything in scope whatever the module; module keep-rules (rule 41 etc.) are applied by code. | One pass dropped 60 sightings rows because the HT module doesn't use them; another kept them. Extraction should not depend on that judgement. |
| — | **One rule for an attack.** One attack is one go at one animal (or one group), until it is caught or gets away. Repeat shots or bites at the same animal are not new attacks, and all kills count, not only those made with the first shot. A chase is approach, unless the paper defines it by a lunge or a strike. Results counted per hunter’s day or per hunter stay outside the main averages, and so do casts when strikes are counted too. Papers that print only shots stay in, flagged `per shot`, for a sensitivity analysis. Bites at a hook or lure already fit, one per fish. | Decided by the reviewer on 2 January 2027, after five batches had been extracted. Papers had counted attacks per shot, per bite, per animal and per day. The rule was chosen from the stage definitions and from how each paper defines its counts, not from its effect on success rates. It moved 46 results in six papers out of the main averages (HT_X226, HT_X104, NA_0745, NT_X59, HT_1069, HT_1612). No number changed. |
| — | Steel shot counts as normal hunting. Counts copied from other books into a paper’s own table may be used, flagged `compiled from secondary source`. A hunt may count once for each animal that takes part, flagged `per individual`. Kept outside the main averages: events found when the predator is already eating, and visits past a camera when failed hunts are not recorded. | Decided by the reviewer on 2 January 2027 in the fourth batch (HT_X21, HA_X17, NT_X87, NA_0186, NA_1047). |
| — | When a predator runs at a group, picks out one animal and kills it, the steps are approach, attack and kill. Scars count as wounding by a predator only when a predator made them, so hook and line scars stay outside. Where a wound survey also counts only the animals with good photos, only those go in the main averages. Prey killed and not eaten counts as lost after the kill. Also kept outside the main averages: animals stranded by falling water, game bred and released for hunting when the paper separates it from wild game, food stolen from another animal when the thief is the predator being studied, and bites by cookie-cutter sharks. | Decided by the reviewer on 2 January 2027 in the fifth and sixth batches (HT_1671, NA_X339, NA_X341, NA_X322, NA_X326, NT_X281, NA_1035, NT_0030, NA_1016, NA_X291). |

## 7. Automatic checks

`src/extraction/check_rows.py` reads the PDF and the JSON and reports:

- **Wrong file.** The title is not in the PDF. Row checks are then skipped until the file is fixed. A softer warning appears if the title is not on page 1, because a PDF can open with the end of another article.
- **Scanned PDF.** The markdown text layer is nearly empty because the PDF holds only a scan with an invisible OCR layer. Every row of such a paper must be checked on the page image.
- **Quote.** The quote is in the text, or matches it closely enough to suggest an OCR error.
- **Numbers.** Every number in the quote is found in both text layers (PyMuPDF raw text and pymupdf4llm markdown). A number found in one layer only is a conversion error. In the pilot this caught decimal points dropped from a scanned table (167.6 read as 1676).
- **Arithmetic.** For pooled counts, n_success ÷ n_tries matches the reported %, and n_success ≤ n_tries.
- **Required fields.** Family, stages, unit, aggregation and source take allowed values. P and W rows have n_tries. Count and value fields are numbers. Derived values have a `derive` formula. Excluded papers have a reason.
- **Field numbers.** Every `n_tries`, `n_success`, `value_reported` and `n_units` is in a quote, or is computed by `derive`. The checker says whether a missing number is elsewhere in the PDF or nowhere in it.
- **Derivations.** Each `derive` expression is evaluated and compared with the field (counts rounded half up), and every input number in it must be in the PDF.
- **Direction.** If a % matches the failure share of the counts, the checker says so, so that a zero-catch share is not read as success.
- **OCR digits.** Letter-for-digit swaps (l0.4 for 10.4) are recognised and reported rather than failing.
- **Duplicates, cited values and model outputs.** Identical rows in one paper; quotes that look cited (et al., a year in brackets, pers. comm.) or model-based (predicted, model, coefficient, zero-inflated).

```
python src/extraction/check_rows.py --pdf-dir data/raw/fulltext --json-dir data/interim/extraction
```

Requires `pymupdf` and `pymupdf4llm`.

## 8. Two passes and human verification

`src/extraction/compare_passes.py` matches the rows of the two passes on their numbers (family, n_tries, n_success, value), not their wording. Counts that differ by 1 (rounding) still match, and rows that list years in `group` are paired year to year. It reports:

- rows found by only one pass
- matched rows that differ in stage, aggregation or arm, or in flags that change the analysis (derived, approximate, treatment, cited, pers. commun., figure, successful hunters only, n<10, bag limit, party). Wording differences in units, value types and other flags are ignored.
- matched numbers assigned to different years, and `n_success` counting different things
- paper fields that differ (outcome, module, predator type, study cluster)

`--dirs <passA folder> <passB folder>` compares every paper and prints totals.

```
python src/extraction/compare_passes.py data/interim/extraction/HT_0123.passA.json data/interim/extraction/HT_0123.passB.json
```

Agreement between the two passes is **not** treated as verification. Both passes come from the same model, so their errors are not independent. Human checking is set by how much a number matters:

| Tier | Rows | Human check |
| :-- | :-- | :-- |
| 1 | Every P and W row (the numbers that go into the main analysis and the wounding question) | Every row: n_tries, n_success, stage span and arm checked against the page |
| 2 | R and S rows, and paper fields | Rows a check flagged, rows the passes disagree on, every row from a scanned PDF, and a random 10% of the rest |
| 3 | `rejected` entries marked `alignment unclear` or `author request`, and excluded papers | Every one: confirm the decision |

**Reducing tier 1 once accuracy is shown.** Checking every P and W row is the starting rule, not a permanent one. Once the validation (section 10) and the first batch of about 50 papers are done, tier 1 can be cut to the rows most likely to be wrong, if the agreed rows have proved reliable:

- Measure the error rate among P and W rows that both passes found with identical numbers and that no check flagged ("clean agreed rows"). Use the validation papers plus every tier 1 row checked in the first batch.
- If that error rate is 2% or lower (with at least 100 clean agreed rows checked), switch to reduced checking. From then on, the reviewer checks every P and W row that was flagged, disputed, derived (rule 6), read from a figure or taken from a scanned PDF, plus a random 20% of clean agreed rows.
- Keep logging errors in the 20% sample. If the error rate in a batch rises above 2%, check that batch in full and return to full tier 1 checking.

- **Sum-confirmed rows.** When a total and its parts are printed separately (five cheetahs' hunts and kills, plus the total), and the extracted parts add up exactly to the extracted total, a misreading would have to happen twice in a way that still adds up. `check_rows.py` finds these groups (and flags groups that don't add up). In reduced checking (`review_queue.py --reduced`), the reviewer checks 25% of sum-confirmed rows, at least one per paper, instead of all. In the 22 December test, sums confirmed about half of all P/W rows and cut the tier 1 queue by about a third.
- **Check by table, not by row.** The queue is sorted by paper and location, so all rows from one table come together and are checked in one look at the page.

This is acceptance sampling: the share of rows checked depends on the measured error rate, and both are reported (section 11). Recent studies support it. Rows where independent extractions agree are rarely wrong, and disagreement picks out most errors (Wittlinger et al. 2026, medRxiv; Macháček et al. 2026, Research Square). Those studies compared different models, or a model with a human. Both of our passes use the same model, which is why the reduction has to be earned on this review's own data first.

Verifying means confirming a number on the page, using the quote and location. It does not mean extracting the paper again. Any error found in the random 10% of tier 2 is logged. If more than 5% of those sampled rows are wrong, tier 2 is checked in full for that batch.

```
python src/extraction/review_queue.py --json-dir data/interim/extraction --out data/interim/extraction/review_queue.csv
```

The queue is a spreadsheet with one line per row to check. It has columns to mark the row correct or give the corrected value, and these feed the error rates reported in section 11.

## 9. Instructions for the Claude extractor

**Superseded in v0.3:** give each pass only [extraction_brief.md](extraction_brief.md) and the PDF, in a fresh session per paper. The brief below is kept for the record.

Give each pass this brief, the screening manual, this manual and the PDF. Pass B must run in a different session from pass A and must not see pass A's output. The model should read the PDF itself (text and page images), not text pasted from a converter.

> You are extracting data for a systematic review of predation success by human and natural predators on wild vertebrate prey. Read the screening manual (sections 3 and 5) and the extraction manual. Then read the whole PDF, including tables and figure captions, and view the page image of every page that has a table you use.
>
> 1. Confirm the PDF contains the target paper and note the page range if it contains other articles.
> 2. Fill in the paper fields (manual section 4).
> 3. List every observed success number in the paper. For each one, decide its family (P, R, S or W) or reject it with a reason (rules 1–13).
> 4. Write the rows (section 5). Copy quotes exactly as printed, OCR errors included. Derive counts only as rule 6 allows, and show the formula.
> 5. Write the JSON record to `<record_id>.pass<A|B>.json`.
> 6. In a short summary, give: number of rows by family, anything uncertain, any new flag, and any rule that didn't fit.
>
> Do not guess. A number you can't place goes in `rejected` with the reason, for the human reviewer.

For **pass B**, replace steps 3 and 4 with:

> 3. Work through the paper in order: abstract, methods, each results subsection, each table (using its page image), each figure caption, discussion. In each part, list every count, rate or percentage that describes predators detecting, approaching, attacking, killing or losing prey, or the effort spent hunting.
> 4. Turn each into a row or a `rejected` entry under the same rules as pass A. Don't skip a number because it looks minor: the comparison with pass A decides what was missed.

Record the model name and version and the date in `extractor` for both passes. Keep the brief, the model and its settings fixed for the whole main run. If any of them change, run the validation in section 10 again on a few papers.

## 10. Validation before the main run

The joint position statement of Cochrane, Campbell, JBI and the Collaboration for Environmental Evidence asks reviewers to show that an AI tool works for their own review before relying on it (section 12). Published accuracy figures come from medical trials, which are far more uniformly reported than field studies of hunting.

1. Choose about 10 included papers. Mix human and natural predators, scanned and born-digital PDFs, and papers with tables.
2. A human reviewer extracts them using this manual, **before** seeing any Claude output, so the reference isn't anchored on Claude's answers.
3. Claude runs passes A and B on the same papers, and the normal checks and human verification follow.
4. Where the reference and Claude's final rows differ, the reviewer goes back to the paper and decides which is right. Human extraction makes mistakes too.
5. Run `src/extraction/validation_metrics.py` to compare Claude's final rows with the corrected reference. For P and W rows it reports recall (share of reference rows Claude found), precision (share of Claude's rows that are real) and the share of matched rows with exactly the right numbers.

### Validation set, chosen 24 December 2026

The 10 papers and 8 spares are listed in [validation_set.csv](validation_set.csv). They were chosen by these rules:

- Only papers already filed whose PDF prints an open licence (Creative Commons or public domain), so no library-licensed PDF is needed for the test.
- None of the 13 papers used in the 22 December test, none of the 4 open examples or the 90 papers drawn for the blind full-text eligibility check, none of the abstracts drawn for the blind abstract check, and none whose screening note shows the reviewer discussed or decided it.
- Coverage: human hunting on land (2: deer seen and killed per hunt; shots with wounded animals lost), human fishing and sealing (3: lure fishing worked by hand, spearfishing with catch taken by sharks, seals shot from boats with struck-and-lost counts; a longline paper was replaced by a spare on 24 December, so set gear is not tested), natural predators on land (3, one with kill rates only) and in water (2: sharks, killer whales). The spares add two more human hunting papers, whaling and four natural predators.
- If full-text screening excludes a main paper before the reviewer starts it, it is replaced by the next spare of the same kind. A paper that is excluded after the reviewer has extracted it stays in: whether Claude also excludes it is part of the test.

The reviewer extracts each paper on a private form page that saves answers as they are typed (rows: kind, group, stages, tries, successes, printed value, what it measures, unit, gear mode, page, place in the paper). The reviewer does not ask Claude about these papers or see any Claude extraction of them until all ten are done. The answers are exported from the page and converted with `python src/extraction/form_to_reference.py answers.json --out data/interim/validation_reference`, which flags rows with missing tries or text where a number should be. Claude passes A and B are run on the same papers with brief v0.10 in fresh sessions, one per paper and pass, and kept apart from the reviewer until the form is finished. Expected effort: about 20 to 45 minutes per paper.

Go ahead with the main run only if, after human verification, no tier 1 errors remain and recall of P and W rows is at least 95%. If recall is lower, revise the brief and repeat on new papers. Recall is the measure to watch: published studies find that missed numbers are far more common than invented ones.

### First results, 27 December 2026

The reviewer extracted all ten papers (101 rows, 55 of them P). The answers were frozen before Claude ran. Passes A and B then ran with brief v0.10 (`claude-opus-5-6`), 20 fresh sessions in all.

| Measure, P rows | Pass A | Pass B |
| :-- | --: | --: |
| Recall, strict (same stage labels and tries) | 63.6% | 61.8% |
| Recall by content (same result, any stage label or base) | 48 of 55 (87%) | 48 of 55 (87%) |
| Recall by content after the reviewer ruled on the disagreements | 48 of 51 (94%) | 48 of 51 (94%) |

- The reviewer ruled on 18 disagreements from the papers' own words, without being told which reading came from whom. Four reference rows were removed: two model averages, one failed attack recorded as loss, and one total that included objects that are not prey.
- The three rows left were two on jellyfish, which brief v0.10 told Claude to leave out, and one on fish, where the reviewer then chose the count that Claude had (1 of 106).
- These rulings changed the brief, so a rerun on the same ten papers would not be an independent test.
- **Rows only Claude found.** The reviewer checked 111 extra P rows against the papers' words and page images, in 60 judgements (two covered whole tables). None of the numbers shown was marked wrong. Two of them had been corrected before the check, because Claude's own versions did not follow the paper or the new rules, so 109 of 111 stood as Claude gave them. Five rows, all from one paper, were first marked unsure for usefulness. The reviewer then left out one (meetings with groups that had no calf, the only class attacked) and kept four, three of them as sub-groups of a total.
- This check does not cover extra rows already removed by the 18 rulings, the paper recounted from open data, or R and S rows, so it is not a full precision figure. The reviewer could see Claude's rows, so it was not blind.
- **Against the go-ahead rule.** Recall at first reading was below 95%, and the later figures rest on rules settled on the same papers. The rule above therefore still asks for a repeat on new papers with the revised brief.
- **Incident.** One pass B session saw part of the pass A output for its paper in a process list. It reported that its own file was already saved. Later runs must keep the passes apart.

### Repeat on new papers, set up 27 December 2026

The reviewer agreed to repeat the test on five new papers, marked `repeat test` in [validation_set.csv](validation_set.csv). This plan was written before the reviewer or Claude had extracted any of them.

- **Papers.** Four spares from the list of 24 December: turtle-dove hunting (HT_0003), alligators (NA_0930), whaling (HA_0956) and fur seals (NA_0946). The only spare on natural predators on land gives kill rates without tries, so it can't test P rows. Chimpanzee hunts (NT_0935) were chosen instead, because the full-text screening note says the paper counts attempted and successful hunts.
- **Method.** As in section 10, with brief v0.12. The reviewer's form carries the same rules. The reviewer finishes all five papers before any Claude pass on them is run. Passes A and B run in separate containers.
- **Measure.** Recall of the reviewer's P and W rows, by content, after the reviewer has ruled on disagreements. A row counts as found if either pass has it, because the main run also combines the two passes. Strict matches, each pass alone and recall before the rulings are reported as well.
- **Go-ahead.** At least 95%, with no tier 1 errors left after human verification. With only about 20 to 40 rows expected, one or two missed rows decide the result, so the number of rows is reported next to the percentage.
- Set gear (longlines) is still not tested.

### Results of the repeat, 27 December 2026

The reviewer's answers (43 rows, all P) were frozen before any Claude pass. Passes A and B used `claude-opus-5-6` and brief v0.12.

| Measure, P rows | Pass A | Pass B |
| :-- | --: | --: |
| Recall by content, before any ruling | 42 of 43 (98%) | 42 of 43 (98%) |
| Recall by content, after the rulings | 43 of 43 | 43 of 43 |
| Strict (same stage labels and counts), before any ruling | 17 of 43 (40%) | 17 of 43 (40%) |

- **The one different count** was the reviewer's: 7 of 7 colobus hunts, where the paper's Table 1 prints 13 attempted. The reviewer corrected it to 13. The figure to report is the one before rulings.
- **Stage labels** explain the other 25 strict mismatches. In 16 dove rows "shot" means birds that were hit, so the start is contact. In 9 fur seal rows the paper defines an attempt by "a striking behavior", so the start is attack. The reviewer chose Claude's label in both cases. Both rulings, and one on unidentified prey, are in brief v0.13. They spell out how Claude already read the rules, so the test was not run again.
- **Rows only Claude found.** Three chimpanzee rows (8 of 19 hunts in a focal study, 9 of 11 solo and 60 of 78 group colobus hunts) were accepted by the reviewer. A mean daily loss rate for doves and 16 fur seal rows by prey size, partly measured from a graph, are kept in the data but not in the main totals, because they cover the same animals as rows already there. The reviewer checked the three chimpanzee rows against the paper on 27 December and all three are right, so no known tier 1 errors remain and both go-ahead conditions are met. The dove and seal rows outside the main totals have not been checked by a person.
- **Change from the plan.** The passes did not run in separate containers. All pass A sessions finished, and their files were moved away, before pass B began.
- **Blinding problem, repeat test.** The first pass A sessions had been handed the reviewer's recent chat messages as background, including the answers for whaling and fur seals. Those two papers were run again, both passes, from a separate thread, after a probe session reported that it could see no answers. The other three papers' sessions reported no answers for their own paper. Only these clean runs are scored.
- **Blinding problem, first test.** The same thing probably happened for the last five papers of the first test (HT_0476, NA_0957, HT_1240, HA_0349, NT_0168), whose answers were in chat just before the passes began. It can't be checked now. The answers for the first five papers had been sent hours earlier; there, Claude found 35 of 42 rows (83%) before the rulings. The repeat is therefore the main validation result.
- **For the main run,** start passes from a thread that holds no extracted answers, and probe one session's starting context before each batch.
- **Limits.** Five papers and 43 rows, 16 of them from one table. Set gear, scanned papers and wounding (W) rows are not in the repeat.

### First batch of the main run, set up 27 December 2026

The reviewer approved a first batch of 20 papers, not the full run. They are listed in [extraction_batch_01.csv](extraction_batch_01.csv), with brief v1.0. The batch shows how much checking the main run makes and covers two things the tests did not: set gear and a scanned paper.

- **Pool.** Papers whose full-text decision is settled as an include with stage or wounding data, that Claude may read, and that were in neither test nor the pipeline trials.
- **Choice.** Five each for human and natural predators, on land and in water, sorted by what the paper studies and not by the search that found it. A vertical longline paper (HA_X246) and a scanned leopard paper (NT_X59) were chosen on purpose. The other 18 were drawn at random (Python random, seed 20261227).

### Results of the first batch, 27 December 2026

Passes A and B used `claude-opus-5-6` and brief v1.0. They ran from a thread that held no extracted answers. The two passes gave 576 and 631 rows, of which 562 matched (557 exactly, 5 after rounding). Most rows found by one pass only were one extra stage span in the longline table.

The reviewer then checked the numbers on a page that showed one value (or one table row or block) at a time beside a picture of its source, with the number marked.

| Measure | Result |
| :-- | --: |
| Screens answered | 235 (220 with values, 15 questions) |
| Values marked wrong | 0 of 220 (95% interval 0 to 1.7%) |
| P and W rows covered | 457 of 457 |
| R and S rows covered | 47 of 181 |
| Rows ready for the main analysis | 406, from 12 of the 20 papers |
| Active checking time | about 1 hour, or 3 minutes a paper |

- **Second look.** The save times showed that 44 of the value screens had been answered in under 2 seconds, or under 10 seconds for a block of the longline table. The reviewer went through those 44 again, at a median of 11 seconds each, and marked all of them right. The checking time includes this.
- **Not sure.** Nine values were marked not sure, all kills per monkey group in HT_1165. The question was where to use them, not the numbers. They stay outside the main averages.
- **Added later the same day.** The table includes 26 screens answered after the first 209. NA_0073 (kingfishers) prints its observed success rates only in an online supplement, so both passes were run again with it. They agreed on all 12 rows (343 successes in 628 observations, split once by species and once by habitat). The rows stay outside the main averages, because the paper does not say whether one observation is one attempt, and four of the five species also ate invertebrates that are not separated from fish. The other 13 screens were the last unchecked rates from the scanned leopard paper (NT_X59).
- **The 15 questions.** The reviewer chose the option Claude suggested every time. The decisions that apply to other papers are in the table in section 6.
- **Limits.** The reviewer saw Claude's number and the marked source together, so an error could be missed because the answer was already in view. This error rate can't show how many errors such a check would catch. The rows are not independent: 272 of the 406 come from one longline table.
- **Changed since.** Two leopard percentages without counts (NT_X59) left the main averages on 1 January 2027, and the rule for attacks moved 37 more rows on 2 January (section 6). The table shows the numbers from 27 December; 367 rows are now in the main averages.
- **Results left out.** The 41 tier 3 entries, mostly results Claude left out because no usable count is printed, were put on the second batch's checking page. The reviewer agreed that all of them stay out, one after discussion (a figure of model estimates in NT_1260).

### Second batch, set up 27 December 2026

The reviewer approved another 20 papers, listed in [extraction_batch_02.csv](extraction_batch_02.csv). The brief (v1.0), the two passes and the checking page stay the same.

- **Pool.** The 36 papers left under the same rules as the first batch.
- **Choice.** Only five papers on human predators in water and three on natural predators on land were left, so all eight are in. Six more on human predators on land and six on natural predators in water were drawn at random (Python random, seed 20261228).
- **No planted errors.** The checking page shows only values Claude extracted. The reviewer decided against adding wrong numbers on purpose, because they could end up in the data.

### Results of the second batch, 27 December 2026

Passes A and B used `claude-opus-5-6` and brief v1.0, again from a thread that held no extracted answers. They gave 570 and 564 rows, of which 524 had identical numbers. In another 17, read from a graph in HT_0004, the two passes differed by at most 0.1 percentage points. The rest were mostly extra splits or worked-out averages that only one pass recorded.

| Measure | Result |
| :-- | --: |
| Screens answered | 256 (217 with values, 10 questions, 29 lists of results left out) |
| Values marked right at first | 211 of 217 |
| Values marked wrong at first | 4 of 217 |
| Values marked not sure at first | 2 of 217 |
| Values changed after going back to the paper | 0 of 217 (95% interval 0 to 1.7%) |
| P and W rows covered | 463 of 463 |
| R and S rows covered | 16 of 108 |
| Rows ready for the main analysis | 114, from 14 of the 20 papers |
| Active checking time | about 95 minutes, or 5 minutes a paper |

- **The four marked wrong.** Claude went back to each paper and explained its reading, and the reviewer then agreed to keep all four numbers. In HA_0343 the question was which attacks count as tries (32 of 68 with a hook in the bite, or 32 of all 78). In NA_0641 it was how one sentence gives different counts (62 of 87 dives that met a fish, or 62 of all 275). In HA_0620 it was whether the lost whales are part of the printed catch. The results section can be read either way, but the methods say losses were "calculated as a percentage of those that were landed", so the lost whales are added (4 of 130 and 15 of 669).
- **The two not sure.** In HA_0343, 0 of 10 fish that bit a part of the bait without a hook were caught. This is kept as a side detail. In HT_0294, 1,163 is read as all wildlife encounters. The wording is slightly ambiguous, so the six counts built on it are approximate, while the printed percentages do not depend on it.
- **Questions and left-out results.** The reviewer chose the option Claude suggested for all 10 questions, and agreed that everything on the 29 lists stays out, two lists after discussion.
- **A wrong reason on one screen.** The second NA_0811 screen gave another paper's reason for keeping the row outside the main averages. The number was right, and the row stays outside because the paper follows one shark and three sightings.
- **Set aside.** Five printed figures that conflict with a table or with the paper's own counts were replaced by the table or the counts (HA_0343 twice, HT_0089, NA_0460, NA_0934).
- **Limits.** As in the first batch, the reviewer saw Claude's number beside the source. The outcome for the four values rests on a discussion in which Claude defended its own reading, so the first count is reported as well. The 114 rows are not independent: 41 come from one paper on embedded pellets, and totals and their splits are both included.

### Results of the third batch, 1 January 2027

The reviewer approved 20 more papers, listed in [extraction_batch_03.csv](extraction_batch_03.csv). Sixteen were left from the first ready pool. Four more, released by full-text screening, were drawn at random (seed 20270101). Passes A and B used `claude-opus-5-6` and brief v1.0, again from a thread that held no extracted answers. Each pass gave 332 rows, and 318 had identical numbers. Another four, read from a graph in NA_0606, differed by at most 0.2 percentage points.

| Measure | Result |
| :-- | --: |
| Screens answered | 107 (78 with values, 10 questions, 19 lists of results left out) |
| Values marked right at first | 76 of 78 |
| Values marked wrong at first | 0 of 78 |
| Values marked not sure at first | 2 of 78 |
| Values changed after going back to the paper | 0 of 78 (95% interval 0 to 4.6%) |
| P and W rows covered | 292 of 292 |
| R and S rows covered | 33 of 33 |
| Rows ready for the main analysis | 113, from 12 of the 20 papers |
| Active checking time | about 56 minutes, or 3 minutes a paper |

One screen can hold a whole table, so there are fewer values than rows.

- **The two not sure.** Both are in HT_0716: male and female deer killed out of deer seen (5 of 303 and 24 of 696). The question was whether the sightings cover both years. They do: 2.74 deer per hunt over the 487 hunts of 2008 and 2009 gives about 1,334, against a printed total of 1,336. The authors dropped 29 of 516 hunts before counting sightings and do not say whether any kills came from those hunts, so the record carries a note.
- **Questions and left-out results.** The reviewer chose the option Claude suggested for all 10 questions. All 19 lists stay out, two of them after discussion (HT_0716 and HT_0084). One paper, NA_X49, was left out because it describes only chases that succeeded.
- **Shared videos.** NA_0123 and NA_X164 both report 84.5 hours of video of Australian fur seals from Kanowna Island, in overlapping years. Only NA_X164 is in the main averages. NA_0905 and NA_0934 come from the same colony and may share some of the videos, so all four get one `study_cluster`. NA_0934 was already outside the main averages. The reviewer decided to keep the one remaining usable row of NA_0905 (364 of 389 attempts) outside as well. Neither paper says that the videos are shared, so the overlap is likely but not proven.
- **Set aside.** Thirteen rows are kept out of the data, each with its reason in the final record. Most are printed figures that conflict with a table or another count in the same paper (for example NA_0745, NA_0193 and NA_X152).
- **Procedure.** One pass A session (NA_X49) wrote its record through a shell command instead of the file tool. Two pass B sessions (NA_0745 and NA_1111) each opened one saved output file of their own outside their folder. No session failed or was run again.
- **Speed.** Five value screens were answered in under 5 seconds. They were not checked a second time.
- **Limits.** As before, the reviewer saw Claude's number beside the source. The 113 rows are not independent: 31 come from one study of wolves and bison and 28 from the fur seal paper, and totals and their splits are both included.

### Results of the fourth batch, 2 January 2027

The 33 settled main-data papers that were left at that point were extracted as one batch, listed in [extraction_batch_04.csv](extraction_batch_04.csv). HA_0066 was included but kept outside the main averages, by an earlier decision. Passes A and B used `claude-opus-5-6` and brief v1.0, from a separate thread. Pass A gave 522 P and W rows, and pass B had the same numbers for 483 of them. Most of the rest were counts that one pass worked out and the other left as a percentage, or extra splits.

| Measure | Result |
| :-- | --: |
| Screens answered | 147 (97 with values, 17 questions, 33 lists of results left out) |
| Values marked right | 97 of 97 (95% interval for errors 0 to 3.7%) |
| P and W rows covered | 518 of 518 |
| R and S rows covered | 127 of 127 |
| Rows ready for the main analysis | 219, from 22 of the 33 papers |
| Active checking time | about 30 minutes, or 1 minute a paper |

- **Questions.** The reviewer chose the suggested option for 16 of 17 questions. The other was marked not sure: in HT_1628, kangaroos "elude the hunter on 70% of all encounters". The reviewer noted that the 70% could be read as escaped, and that the other 30% covers several stages and should not be used. The 70% is kept outside the main averages, because the paper gives no count and does not say whether the animals got away before or after a shot.
- **New decisions for all papers.** Steel shot counts as normal hunting. Counts copied from other books into a paper's own table may be used, flagged as compiled. A hunt may be counted once for each animal that takes part (NT_X87), flagged, with one `study_cluster`. Events found when the predator is already eating stay outside the main averages. So do visits past a camera when failed hunts are not recorded.
- **Shared videos.** NA_0982 and NA_0185 seem to report the same seven sailfish schools, so only NA_0982 is in the main averages. NA_0185 was moved outside and the change is logged. Three striped marlin papers may share videos (NA_0460, NA_0982, NA_1163), and only NA_0460 is used.
- **The rule for attacks.** It was agreed after the checking page was made, and was applied to the final records. Casts in HA_0475 and first-shot kills in HT_0181 became side results where a later stage or all kills are available. HT_0181 and HT_X21 are flagged `per shot`.
- **Not fully blind.** The extraction brief uses one result of NT_1265 (34 of 48) as an example.
- **Speed.** Checking was faster than in earlier batches, and ten value screens were answered in under 5 seconds. Seven screens that feed the main averages (under 5 seconds, or under 10 seconds for a block of ten or more rows) were put up for a second look. Two of them (NT_X87) later left the main averages. The other five were looked at again on 2 January and marked right.
- **Later change.** The 45 wolf rows of NT_X87 left the main averages after the fifth batch (see below), which leaves 174 rows from 21 papers.
- **Limits.** As before, the reviewer saw Claude's number beside the source. The 219 rows are not independent: 45 come from one dove study and 45 from one wolf study, and totals and their splits are both included.

### Results of the fifth and sixth batches, 2 January 2027

The fifth batch held 44 main-data papers settled in full-text batch 05, and the sixth 21 from full-text batch 06, listed in [extraction_batch_05.csv](extraction_batch_05.csv) and [extraction_batch_06.csv](extraction_batch_06.csv). Passes A and B used `claude-opus-5-6` and brief v1.0, from separate threads. Each batch had its own checking page.

| Measure | Fifth batch | Sixth batch |
| :-- | --: | --: |
| Screens answered | 190 (124 with values or tables, 20 questions, 42 lists of results left out, 4 with names) | 90 (58, 9, 21 and 2) |
| P and W rows in pass A | 638 | 306 |
| of which pass B had the same numbers | 578 | 295 |
| Value screens marked right | 123 of 124 | 58 of 58 |
| P and W rows in the final records, all shown on the page | 658 | 322 |
| Rows ready for the main analysis | 292, from 36 of the 44 papers | 86, from 20 of the 21 papers |
| Active checking time | about 18 minutes | about 7 minutes |

- **The one marked wrong.** HT_0451, Figure 2B, two bars for the parts of the hunting season. The reviewer asked whether the graph shows only when hunting happens. Claude reread it: the axis is "% Wild boar hunting efficacy", the share of boar seen that were shot, so the values were kept. They have no counts and are outside the main averages either way.
- **Questions.** The reviewer chose the suggested option for all 29.
- **Changes of place.** HA_0365 has only rates and moved to the rates list. HT_1169 has no stage data and moved to the context list. NT_X275 describes a single kill and was taken out.
- **Yellowstone wolves.** Four papers use the same wolves. HT_1671 is used for elk and NT_1180 (third batch) for bison. NT_X87 (fourth batch, 45 rows) and NT_0438 became side results. The 15 first-step rows of NT_1180 now run from encounter to approach, to match. These changes are logged in `corrections.csv`, and no number changed.
- **Test hooks.** In HA_0008 the total for all hooks includes the hook being tested, so the standard and barbless hooks are used and the total is a side result.
- **Not fully blind.** HT_2011 was used while the method was being developed in December.
- **Speed.** The first check was faster than any before: the median was about 4 seconds for a value screen, and 113 of 180 took under 5 seconds, including tables of 10 to 39 rows. That is too short to compare every number in a larger table. The reviewer therefore looked again at the 17 largest or fastest tables that feed the main averages, and at five screens left from the fourth batch.
- **Second look.** All 22 screens, with 275 rows, were marked right (95% interval for a screen with an error 0 to 15%). They took 12 to 35 seconds each, about 7 minutes in all. This is a visual comparison and not a second extraction, and the two longest tables (39 and 19 rows) had 21 and 35 seconds. The other screens had only the first check.
- **Limits.** As before, the reviewer saw Claude's number beside the source, and totals and their splits are both included.

## 11. Reporting

The proposed analysis, and open decisions that affect it (such as study quality), are in the draft [analysis plan](analysis_plan.md).

The thesis methods should state:

- that extraction was AI-assisted, the model name and version, the dates it was used, and that the brief (section 9) and model settings were kept fixed
- the workflow: two Claude passes, automatic checks, tiered human verification (section 8)
- results of the validation (section 10): recall, precision and number accuracy for P and W rows
- the share of rows a human checked, the error rates found in tier 1 and in the tier 2 random sample, and, if reduced checking was used, when it started and the error rate in its 20% sample
- the limits: one human reviewer, same model for both passes, scanned PDFs
- a sensitivity analysis by gear mode for human fishing rows: main result with all hook-and-line rows, then `worked` only, then `worked` plus `attended`, so readers can see whether set gear (longlines, setlines), which works more like a trap, changes the human result

Keep the brief, every pass file, the review queue with its corrections, and the validation output. They are the record that lets someone else audit the extraction.

## 12. Basis in current methods

Duplicate extraction by two people working independently has long been the standard, and the Cochrane Handbook expects it at least for outcome data. Current guidance and evidence on AI assistance:

- **Joint position statement, 2025** (Cochrane, Campbell Collaboration, JBI, Collaboration for Environmental Evidence; Flemyng et al. 2025, JBI Evidence Synthesis 23:2162–2166). AI is acceptable with human oversight. The review team stays responsible, must justify the AI use, should check that the tool works in their own review, and must report the tool, version, date, purpose and limitations. It supports the RAISE recommendations (Responsible use of AI in evidence SynthEsis), which were still in development in 2025.
- **Gartlehner et al. 2025, AI-assisted data extraction with a large language model: a study within reviews** (medRxiv preprint). Across six reviews and 9,341 data items, Claude extraction followed by human checking had fewer incorrect items than human extraction with human checking (9.0% vs 11.0%). Major errors were about equal (2.5% vs 2.7%), and it saved about 41 minutes per study. Missed data was the commonest error in both arms.
- **ASPIRE study, 2026** (Research Synthesis Methods). An LLM replaced one of two human extractors across 147 trials. It cut time by about 82%, and true error rates were similar to humans. But for the numbers a meta-analysis needs, the LLM was wrong in about 77% of the cells where the two extractors disagreed. The authors recommend that the LLM replace one extractor only, with an independent human check focused on numeric inputs.
- **Benchmarks of statistical extraction, 2025–2026** (e.g. arXiv 2507.15152; Oami et al. 2026, Frontiers in Digital Health; Kataoka et al. 2026, Research Synthesis Methods). Numeric results are the hardest fields, and omissions far outnumber invented values. Prompts written for the specific review help more than self-checking does, and results vary between repeated runs. All recommend a human check of every effect-size input.
- **Ecology pipelines** (Krishna Moorthy et al., EcoEvoRxiv; Parkinson et al. 2026, Ecological Informatics). They recommend structured output, source text for every answer, working section by section to reduce omissions, and validating a sample against expert extraction. Numbers from figures were too unreliable to use without a human check.

How this manual applies it: Claude replaces the first extractor (passes A and B). Every number that enters the main analysis is checked by a human (tier 1). Pass B uses a different method to catch omissions. The approach is validated on independently extracted papers before the main run, and the reporting covers everything the position statement lists.

## 13. Pilot test, 20 December 2026
14. Test of the full pipeline, 22 December 2026

Eight PDFs were extracted by hand in a Claude session and checked with the scripts. They cover scanned JSTOR files, born-digital files, a conference proceedings paper and a PDF that opens with part of another article. Five papers gave 20 rows (6 P, 9 R, 5 S); three were excluded (successful hunters only, harvest totals only, a synthesis paper).

What the pilot showed:

- pymupdf4llm restores reading order in two-column pages, and its tables from born-digital PDFs were exact.
- pymupdf4llm skips the invisible OCR layer of scanned JSTOR PDFs, leaving only the cover page. The checks then use the raw OCR text (section 7).
- In a scanned table, pymupdf4llm dropped decimal points without warning. The two-layer number check caught all three cases.
- OCR errors ("bunted" for "hunted", "l0.4" for "10.4") mean quotes match only fuzzily. Those rows need a look at the page image.
- One printed table was misaligned in the original (9 years, 8 values). Only a human can settle it. (Corrected on 22 December: arithmetic with the paper's other tables settles it; section 14.)
- Injected errors (wrong arithmetic, n_success > n_tries, a dropped decimal, the wrong PDF) were all caught, and the pass comparison found an altered stage, a missing row and an extra row.

## 14. Test of the full pipeline, 22 December 2026

All 13 unique PDFs uploaded to the project (14 files: one duplicate; one upload was a screenshot) were extracted several times. Six include data (one natural predator, five human); seven are excludes (review, synthesis, hatchery study, model-only fishing paper, genetics paper, successful-hunter-only sample). Rows found by three passes were pooled and checked against the papers to make a reference of 161 rows (13 P or W). Every pass file, comparison and note is in the project files under `extraction-tests/2026-12-22/`.

| Run | Brief | Rows found (of 161) | P/W rows (of 13) | Wrong rows |
| :-- | :-- | :-- | :-- | :-- |
| One long session, all 13 papers | v0.3 | 34 (21%) | 12 | 2 |
| Fresh session, pass A, one paper each | v0.3 | 159 (99%) | 12 | 0 |
| Fresh session, pass B, one paper each | v0.3 | 152 (94%) | 10 | 0 |
| Passes A and B together | v0.3 | 161 (100%) | 13 | 0 |
| Fresh sessions, pass A, final brief | v0.6 | all 161 except rows now barred by design* | 13 | 0 |
| Fresh sessions, pass B, final brief | v0.6 | same | 13 (+2 W rows without a denominator, now barred) | 0 |

\* Derived R rows (rule 5e) and a converted percentage (rule 5).

Final-brief passes A and B agreed exactly on 166 of 168 rows, on every P and W row and on include or exclude for all 13 papers. The leftover disagreements were wording of `aggregation` and which count goes in `n_success`, both fixed in brief v0.7. Each pass took 1 to 4 minutes and about 60,000 to 100,000 tokens per paper.

**Known-answer test.** Two synthetic papers were written with known correct rows and traps: a wolf–elk paper (text PDF; 17 rows including per-winter stage counts, a W row and an R row; traps: a percent-of-total, a model prediction, two cited values, a footnote that looks like loss) and an osprey paper saved as an image-only PDF with no text layer (5 rows; traps: a cited value and a regression slope). Passes A and B found all 22 of 22 rows and rejected every trap. Extra rows were valid longer stage spans, except a count derived from a per-bird mean that double-counted the pooled dives (now barred, brief rule 5f). The checker now reports image-only PDFs and numbers printed as words.

**Unseen papers.** After the brief was fixed, five more synthetic papers were written that no brief revision had seen: cheetah hunts in two columns with a figure-only value and kleptoparasitism, penguin accelerometer attempts with a video-validated subset, a barbed versus barbless hook trial, a struck-and-lost whale hunt, and a Spanish-language bushmeat paper with decimal commas. Passes A and B found 69 of 72 rows and rejected every trap. The 3 misses and 2 wrong rows (deep hooking of landed bass coded as wounding, by both passes) came from two gaps in the brief: no stage for a hit, strike or hooked fish, and no rule on injuries of captured animals. Rules 17e and 17f (brief v0.8) close them, and a re-run found every row with no wrong rows. Both passes making the same wrong row is a reminder that agreement between passes is not verification.

Limits: the reference is built from Claude passes, so rows every pass missed are invisible to it. This is why the human-extracted validation set (section 10) is still needed. Most test papers are human-predator papers. Some early passes had seen notes about the 20 December pilot, but the final-brief runs saw only the brief and the PDF.

## 15. The review database

The checked final records are the source. `src/database/build_database.py` builds the database from them again each time, so the database is never edited by hand. It is one SQLite file, which keeps every result with its quote, page, check, flags and place in the analysis.

| File in `data/database/` | What it holds |
| :-- | :-- |
| `predation.db` | Everything. The table `columns` explains each column |
| `analysis.csv` | Only the results for the main averages, for R |
| `all_results.csv`, `papers.csv` | Every result and every paper, as spreadsheets |
| `labels.csv` | Standard names, and whether a person confirmed them |
| `links.csv` | Which result is a total and which are its parts, where the records alone don't settle it |
| `corrections.csv` | Every value changed after the final record was written |
| `to_settle.csv` | Overlapping results that still need a decision. Empty when all is well |

**What gets in.** A paper needs a settled full-text decision to include it. A result for the main averages needs counts, known stages and a check by a person. If anything fails, the build stops, says why and leaves the old database as it was. After each build, the script reads every value back and compares it with the records. Results outside the main averages are loaded too, marked with the reason, but they are not in `analysis.csv`.

**Totals and parts.** A paper often gives a total and its split by sex, season or prey. Both are kept. `count_totals` marks the rows that count each hunt once with totals preferred, and `count_parts` does the same with the finest split. Use one or the other, never all rows. The analysis plan decides which.

**Standard names.** Papers name the same predator or method in different words, so each row also gets a standard predator species, hunter kind and prey group. The paper's own wording stays beside them. For natural predators, the hunter kind is the species. For humans it is gun, bow, hook and line, spear or harpoon, trap, mixed or not stated. This split can be changed in `labels.csv` without touching a record.

**Why prey was lost.** Each loss gets one reason:

- *escaped*: got away alive, wounded or off the hook
- *not retrieved*: struck but never secured, and may be dead
- *stolen*: taken by another animal

**Who decides the names.** Claude suggests them and the reviewer confirms or changes each one. `src/database/apply_names.py` records the answers and counts the changes. After at least 100 confirmed names with 2% or fewer changed, the reviewer may choose to see only new or unclear names plus a random 20%. If a later batch goes above 2%, every name is checked again.

**Changing a value later.** Use `src/database/fix_value.py`. It changes the record and logs the old value, the new value, the date and the reason. Then build again. The build stops if a logged correction is missing from the record.

**Study quality.** The table `study_quality` is empty until the checklist is agreed.
