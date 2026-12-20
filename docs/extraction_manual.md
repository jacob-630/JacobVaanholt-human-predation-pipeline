# Data Extraction Manual

Version 0.1 (draft), 20 December 2026. This manual explains how to extract data from the full texts of papers that pass screening. It follows on from the [screening manual](screening_manual.md): the stages, the three kinds of success measure and the scope rules are defined there and are not repeated here. Extraction is done by Claude, in two independent passes. Automatic checks run on every pass. A human reviewer checks every row the checks flag and every row where the two passes disagree.

Contents

1. What is extracted
2. Workflow
3. Files and naming
4. Paper fields
5. Row fields
6. Extraction rules
7. Automatic checks
8. Two passes and human review
9. Instructions for the Claude extractor
10. Pilot test, 20 December 2026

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
2. **Pass A.** A Claude session reads the PDF and writes `data/interim/extraction/<record_id>.passA.json` following section 9. Claude looks at the page image of every table it extracts from.
3. **Pass B.** A separate Claude session that has not seen pass A does the same and writes `<record_id>.passB.json`.
4. **Automatic checks.** Run `src/extraction/check_rows.py` on both passes (section 7).
5. **Compare.** Run `src/extraction/compare_passes.py` on the two passes (section 8).
6. **Human review.** The reviewer resolves the flagged rows and disagreements against the page images, and saves the agreed record as `<record_id>.final.json`.
7. **Load.** Final records are loaded into the review database (not built yet).

The PDFs and extraction files stay in `data/`, which git ignores. The code and this manual stay in the repository.

## 3. Files and naming

| Item | Path |
| :-- | :-- |
| Full text | `data/raw/fulltext/<record_id>.pdf` |
| Extraction passes | `data/interim/extraction/<record_id>.passA.json`, `.passB.json` |
| Agreed record | `data/interim/extraction/<record_id>.final.json` |

`record_id` is the module and the ASReview record id, for example `HT_0123` or `NA_0475`.

## 4. Paper fields

| Field | Content |
| :-- | :-- |
| `record_id` | As above |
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
| `stage_from`, `stage_to` | encounter, approach, attack, kill or loss. P rows need both. R and S rows need `stage_to` only. |
| `n_tries`, `n_success` | Counts as reported, or derived (rule 6). P rows need `n_tries`. |
| `value_reported` | The rate, percentage or ratio as the paper gives it |
| `value_type` | What the value is, in words, e.g. `% success`, `days per kill`, `ducks per hunter-day` |
| `unit` | Unit of the denominator: shot, chase, attack, calling trial, hunter-day, hunter-trip, hunter-season, permit-season, predator-day, active hour, dive |
| `time_basis` | R rows only: `active hour`, `hunter-day`, `predator-day`, `trip` or `season` |
| `aggregation` | `pooled counts` (total successes ÷ total tries), `mean of unit rates` (mean of each hunter's or observer's rate), `ratio of means` (mean kills ÷ mean days) or `single value` |
| `derived`, `derived_formula` | `true` with the formula if any number was calculated rather than printed (e.g. `round(26 x 81%)`) |
| `source` | `text`, `table` or `figure` |
| `location` | Page, plus table or figure number |
| `quote` | The sentence, or the whole table row, that the numbers come from, copied as printed, OCR errors included |
| `flags` | Any of the flags in rule 14 |

## 6. Extraction rules

| # | Rule | Why |
| :-- | :-- | :-- |
| 1 | If a paper has no P, R, S or W number, set `outcome` to `exclude` and give the reason. Don't force a row. | Zero-row papers give the PRISMA full-text exclusion counts. |
| 2 | Extract only the study's own data. Numbers cited from other papers, unpublished data or personal communication from the authors' colleagues go in `rejected`. Cited primary studies are added to the citation-chasing list. | The Discussion often quotes other studies' success rates in the same words as the results. In the pilot, a Discussion line gave "c. 6 days hunted per deer killed" from unpublished data. |
| 3 | Exception to rule 2: data from other agencies printed in the paper's own tables ("pers. commun." footnotes) are extracted as separate groups with the flag `pers. commun.` | They are real observed data. The flag allows a sensitivity check without them. |
| 4 | Experiments: extract every arm. Set `arm_normal_practice` to `true` only for the arm that matches ordinary hunting or fishing (no blaze orange, standard hook). The main analysis uses that arm; the others stay in the data. For gear trials, also follow screening rule 34. | Treatment arms are real hunts, but not typical ones. |
| 5 | Samples of successful hunters only: never extract a success rate from them (it is 100% by design). Encounter, sighting and effort rates from them are extracted with the flag `successful hunters only` and kept out of the main estimate. | Successful hunters probably saw more animals than average, so their rates lean high. |
| 6 | When a paper gives a percentage and a sample size but no count, derive the count (`round(n x %)`), set `derived` and give the formula. If the percentage is a mean of individual rates, set `aggregation` to `mean of unit rates`: the derived count is then approximate. | Meta-analysis of proportions needs counts. The aggregation tells the analysis how much to trust them. |
| 7 | When a paper reports an encounter count and a kill count for the same hunts, calculate kills per encounter as a P row (`derived`), and keep the original R rows too (screening manual section 10, step 5). | Turns rates into a stage proportion. |
| 8 | S rows come from the % of hunters who succeeded, not from animals killed ÷ hunters. With a bag limit above one, those differ. Note the bag limit in `group` if the paper gives it. | In the pilot paper, birds ÷ permits gave 19.1% in a 2-bird-bag year, while 15.7% of hunters succeeded. |
| 9 | Percentages of a total ("% of all deer seen were seen on ridges") are not success rates. Put them in `rejected`. If the paper says the raw counts were collected but doesn't print them, add `author request` to `rejected`. | They describe where effort went, not how often it succeeded. |
| 10 | Table values: quote the whole table row as printed, and give the table number and row label in `location`. Always look at the page image of the table before extracting. If rows and values can't be matched with certainty, put the table in `rejected` with the reason `alignment unclear` for the reviewer. | Scanned tables lose their alignment in text, and some printed tables are misaligned themselves. |
| 11 | Figures: extract from a figure only when the number appears nowhere in the text or tables. Read the value off the image, set `source` to `figure` and add the flag `figure-read`. The reviewer confirms it with WebPlotDigitizer. | Values read off a figure are approximate. |
| 12 | Mixed-method papers: keep only rows for in-scope methods (screening rule 40). Gill-net and other passive-net data are not extracted (rule 39). | Scope. |
| 13 | Observed data only. Model predictions, estimated totals and fitted values go in `rejected` (screening rule 23). | Scope. |
| 14 | Flags: `self-report` (hunter recall surveys), `successful hunters only`, `pers. commun.`, `treatment arm`, `n<10`, `figure-read`, `per year not season`, `aural encounter`, `group n not reported`. Add a short new flag when none fits, and list it in your summary. | Flags drive sensitivity analyses. |
| 15 | When two papers share a dataset, give both the same `study_cluster` and extract both. Duplicates are resolved when the data are loaded. | Avoids counting the same hunts twice. |

## 7. Automatic checks

`src/extraction/check_rows.py` reads the PDF and the JSON and reports:

- **Wrong file.** The title is not in the PDF. Row checks are then skipped until the file is fixed. A softer warning appears if the title is not on page 1, because a PDF can open with the end of another article.
- **Scanned PDF.** The markdown text layer is nearly empty because the PDF holds only a scan with an invisible OCR layer. Every row of such a paper must be checked on the page image.
- **Quote.** The quote is in the text, or matches it closely enough to suggest an OCR error.
- **Numbers.** Every number in the quote is found in both text layers (PyMuPDF raw text and pymupdf4llm markdown). A number found in one layer only is a conversion error. In the pilot this caught decimal points dropped from a scanned table (167.6 read as 1676).
- **Arithmetic.** For pooled counts, n_success ÷ n_tries matches the reported %, and n_success ≤ n_tries.
- **Required fields.** Family, stages, unit, aggregation and source take allowed values. P rows have n_tries. Derived values have a formula. Excluded papers have a reason.

```
python src/extraction/check_rows.py --pdf-dir data/raw/fulltext --json-dir data/interim/extraction
```

Requires `pymupdf` and `pymupdf4llm`.

## 8. Two passes and human review

Two independent passes replace a second human extractor. `src/extraction/compare_passes.py` matches the rows of the two passes on their numbers (family, n_tries, n_success, value), not their wording. It reports:

- rows found by only one pass
- matched rows that differ in stage, unit, aggregation, arm or flags
- paper fields that differ (outcome, module, predator type, realm, study cluster)

```
python src/extraction/compare_passes.py data/interim/extraction/HT_0123.passA.json data/interim/extraction/HT_0123.passB.json
```

The human reviewer looks at:

1. every disagreement between passes
2. every row a check flagged
3. every row of a scanned PDF
4. every `rejected` entry marked `alignment unclear` or `author request`
5. a random 10% of rows that passed everything, to estimate the error rate of unflagged rows

Agreement between passes (rows matched ÷ all rows) and the error rate in the random 10% are reported in the thesis methods.

## 9. Instructions for the Claude extractor

Give each pass this brief, the screening manual, this manual and the PDF. Pass B must run in a different session from pass A and must not see pass A's output.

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

## 10. Pilot test, 20 December 2026

Eight PDFs were extracted by hand in a Claude session and checked with the scripts. They cover scanned JSTOR files, born-digital files, a conference proceedings paper and a PDF that opens with part of another article. Five papers gave 20 rows (6 P, 9 R, 5 S); three were excluded (successful hunters only, harvest totals only, a synthesis paper).

What the pilot showed:

- pymupdf4llm restores reading order in two-column pages, and its tables from born-digital PDFs were exact.
- pymupdf4llm skips the invisible OCR layer of scanned JSTOR PDFs, leaving only the cover page. The checks then use the raw OCR text (section 7).
- In a scanned table, pymupdf4llm dropped decimal points without warning. The two-layer number check caught all three cases.
- OCR errors ("bunted" for "hunted", "l0.4" for "10.4") mean quotes match only fuzzily. Those rows need a look at the page image.
- One printed table was misaligned in the original (9 years, 8 values). Only a human can settle it.
- Injected errors (wrong arithmetic, n_success > n_tries, a dropped decimal, the wrong PDF) were all caught, and the pass comparison found an altered stage, a missing row and an extra row.
