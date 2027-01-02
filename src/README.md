# Scripts, in the order they run

Run everything from the top folder of the repository, after the setup in the [main README](../README.md). Each script explains itself at the top of the file, and all except `identify.py` (a helper) and `compare_passes.py` also answer to `--help`. The data they read and write are in `data/`, which is not on GitHub.

## 1. `ingestion/`: from Web of Science to ASReview

| Order | Script | What it does |
| --: | :-- | :-- |
| 1 | `split_wos_bundle.py` | Splits one large download into a file per batch. Only needed when the exports were saved as one bundle |
| 2 | `merge_wos_exports.py` | Joins the exports, removes duplicates across the four modules and writes one ASReview file per module |

Screening then happens in ASReview, following the [screening manual](../docs/screening_manual.md).

## 2. `fulltext/`: from kept papers to PDFs

Steps are explained in the [full-text guide](../docs/fulltext_download_guide.md).

| Order | Script | What it does |
| --: | :-- | :-- |
| 1 | `build_fulltext_list.py` | Lists every kept paper and makes the Zotero import file. **Don't run it again after the first Zotero import**, because it would change the batches |
| 2 | `find_missing_dois.py` | Looks up DOIs for papers that have none |
| 3 | `collect_pdfs.py` | Matches downloaded PDFs to papers, names and checks them, and lists what is missing |
| 4 | `find_free_copies.py` | Finds legal free copies of the missing papers. Run step 3 again afterwards to get them as links |
| Later | `add_papers.py` | Adds papers found after the list was made |
| Helper | `identify.py` | Works out which paper a PDF is. Used by `collect_pdfs.py` |

## 3. `extraction/`: from PDFs to checked numbers

Claude reads each paper twice, following the [extraction brief](../docs/extraction_brief.md). These scripts check the result. The reasons are in the [extraction manual](../docs/extraction_manual.md).

| Order | Script | What it does |
| --: | :-- | :-- |
| 1 | `check_rows.py` | Checks every extracted number and quote against the PDF |
| 2 | `compare_passes.py` | Lists where the two passes disagree |
| 3 | `review_queue.py` | Makes the list of rows a person must check |
| Validation | `form_to_reference.py` | Turns the answers of the human reviewer, who works blind, into reference files |
| Validation | `validation_metrics.py` | Compares Claude's rows with those reference files |

## 4. `database/`: from checked records to one database

The rules are in section 15 of the [extraction manual](../docs/extraction_manual.md).

| Order | Script | What it does |
| --: | :-- | :-- |
| 1 | `build_database.py` | Checks the final records, builds the database and its spreadsheets, and compares every value with the records |
| 2 | `export_page.py` | Writes the data files for the page that searches the database and the page where a person confirms standard names |
| 3 | `apply_names.py` | Puts those answers into `labels.csv`. Run step 1 again afterwards |
| Later | `fix_value.py` | Corrects one value in a final record and logs the change. Run step 1 again afterwards |
