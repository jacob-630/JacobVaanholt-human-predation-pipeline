# Human and natural predation success: a systematic review

How often do predators succeed when they hunt wild vertebrates, and how do humans compare with natural predators? This repository holds the protocol, search strings, screening rules, extraction method and scripts for a systematic review and planned meta-analysis.

Honours project, University of Victoria. Supervisor: Prof. Chris Darimont.

## Questions

1. How do human and natural predators compare in how often a hunt ends in a kill?
2. At which stages of a hunt (encounter, approach, attack, kill, loss) do they differ most?
3. How often is prey hit or caught but then lost, and how does this compare between predators?

## Status, 1 January 2027

| Step | Status |
| :-- | :-- |
| Searches (Web of Science, four modules, plus later additions) | Done. An extra search for injury studies was added on 26 December and is screened |
| Title and abstract screening | Every record found has been screened. An outside check is outstanding |
| Full texts | Under way. 1,267 papers on the list |
| Data extraction | Tested. Three batches of 20 papers done, and two more are under way |
| Database | Built. Holds 75 papers: the three batches and the 15 test papers |
| Analysis | [Draft proposal](docs/analysis_plan.md), not agreed yet |

Claude, an AI model, labelled most records in screening, using written rules set by a human reviewer. What it did, how it was checked and what went wrong is in the [AI use log](docs/ai_use_log.md).

## Where to find things

| Document | What it covers |
| :-- | :-- |
| [Protocol](docs/protocol.md) | The whole review in one place, and what changed from the first version. **Start here** |
| [Analysis plan](docs/analysis_plan.md) | Proposed analysis, study quality checklist and open decisions |
| [Search strategy](docs/search/search_strategy.md) | How the four searches were designed |
| [Search strings](docs/search/final/README.md) | Final strings. The HT string is in [search_strings.md](docs/search/search_strings.md) |
| [Search runs](docs/search/search_runs_2026-12-15.md) and [citation search](docs/search/citation_search_2026-12-24.md) | Dates, counts, duplicates and reference lists |
| [Screening criteria](docs/screening_criteria.md) and [manual](docs/screening_manual.md) | One-page summary, and the full rules with reasons |
| [Full-text guide](docs/fulltext_download_guide.md) | How the PDFs are collected |
| [Extraction manual](docs/extraction_manual.md) and [brief](docs/extraction_brief.md) | How data are taken from papers, and the instructions Claude gets |
| [AI use log](docs/ai_use_log.md) | Dated record of AI use, checks and flow diagram counts |

`docs/search/candidates/` holds earlier search strings that were replaced. [`docs/archive/`](docs/archive/README.md) holds superseded files and lists what was moved or removed on 26 December 2026.

## Code

The [guide to the scripts](src/README.md) lists them in the order they run.

| Folder | Purpose |
| :-- | :-- |
| `src/ingestion/` | `split_wos_bundle.py` and `merge_wos_exports.py` split, merge and deduplicate the Web of Science exports |
| `src/fulltext/` | Build the paper list, find DOIs and free copies, and match PDFs to papers |
| `src/extraction/` | Check extracted rows against the PDF, compare the two passes, build the human review queue and measure accuracy |
| `src/database/` | Build the review database from the checked records, and log corrections |

**Data are not in this repository.** Web of Science exports, PDFs, ASReview projects and extracted records are kept locally in `data/`, which git ignores.

## Setup

```bash
conda create -n predation-ai python=3.10
conda activate predation-ai
pip install -r requirements.txt
```

Screening was done in ASReview LAB 3.0.8, installed in its own environment.

## Citation

If you use this data or code, please cite the thesis or paper that comes from it, once it is available.
