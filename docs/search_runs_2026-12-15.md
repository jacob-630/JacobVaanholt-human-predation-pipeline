# Web of Science runs and ASReview prep: HA, NT, NA (15 December 2026)

Final runs of the three remaining modules, exported and merged with HT the same way HT was handled on 24 November 2026.

## Searches

Web of Science Core Collection, Advanced Search, Editions: All, accessed through the UVic Libraries proxy on 15 December 2026. Query strings are the approved files in `docs/search_strings_final/`, pasted unchanged ("angling" is quoted in HA).

| Module | String | Approved count (3 Dec) | Count on 15 Dec | Exported |
| :-- | :-- | --: | --: | --: |
| HA human aquatic | `HA_v5_wos.txt` | 1,485 | 1,487 | 1,487 |
| NT natural terrestrial | `NT_v6_wos.txt` | 1,411 | 1,412 | 1,412 |
| NA natural aquatic | `NA_v6_wos.txt` | 1,206 | 1,208 | 1,208 |

The small increases are records indexed since 3 December.

## Export

Tab delimited file, Full Record with cited references, sorted by relevance, in batches of up to 1,000 (the limit the export dialog states). Every exported row has a unique accession number (UT), so no records were skipped or repeated between batches.

The batches were pulled in the browser and saved as one bundled download to avoid a save dialog per batch. `src/ingestion/split_wos_bundle.py` splits it back into the usual layout:

```
data/raw/WoS/HT/HT_0001-1000.txt, HT_1001-2000.txt, HT_2001-2076.txt   (16 Nov)
data/raw/WoS/HA/HA_0001-1000.txt, HA_1001-1487.txt
data/raw/WoS/NT/NT_0001-1000.txt, NT_1001-1412.txt
data/raw/WoS/NA/NA_0001-1000.txt, NA_1001-1208.txt
```

```
python src/ingestion/split_wos_bundle.py data/raw/WoS/WoS_HA_NT_NA_export_2026-12-15.txt --out data/raw/WoS
python src/ingestion/merge_wos_exports.py --data data/raw/WoS --out data/interim/wos_merged
```

`data/` is not tracked in git, so the exports and CSVs stay on the local machine.

## Merge and deduplication (all four modules)

Duplicates matched by UT, then DOI, then normalised title plus year. Each record goes to one screening project in the order HT, HA, NT, NA.

| Module | Rows exported | Unique within module | Shared with another module | Shared with HT | New records to screen (ASReview CSV) | No abstract (in its CSV) |
| :-- | --: | --: | --: | --: | --: | --: |
| HT | 2,076 | 2,071 | 125 | – | 2,071 (`asreview_HT.csv`) | 112 |
| HA | 1,487 | 1,486 | 24 | 4 | 1,482 (`asreview_HA.csv`) | 56 |
| NT | 1,412 | 1,410 | 129 | 119 | 1,291 (`asreview_NT.csv`) | 8 |
| NA | 1,208 | 1,206 | 33 | 3 | 1,173 (`asreview_NA.csv`) | 2 |

Across all four modules: 6,183 rows, 6,017 unique records, 155 found by more than one module, 178 with no abstract.

Within-module duplicates (HA 1, NT 2, NA 2) have different UTs but the same DOI or title and year, for example a record indexed twice.

### Overlap between modules

| Modules | Records |
| :-- | --: |
| HT and NT | 119 |
| HA and NA | 20 |
| NT and NA | 10 |
| HT and HA | 3 |
| HT and NA | 2 |
| HT, HA and NA | 1 |

The 119 HT and NT records are the largest group of likely human-versus-natural comparisons (the HT|NT, HA|NA and HT|NA records should be tagged comparative during screening). They are screened in the HT project, which is why the NT CSV has 1,291 records rather than 1,410.

### Records with no abstract

| Screening project | No abstract | Main document types |
| :-- | --: | :-- |
| HT | 112 | (unchanged from 24 Nov) |
| HA | 56 | 27 articles, mostly pre-2000; the rest are news items, editorials, proceedings papers, corrections, meeting abstracts, notes and book chapters |
| NT | 8 | 4 articles, 3 book chapters, 1 correction |
| NA | 2 | 2 articles |

ASReview can screen these on the title alone.

## Effect on the HT project

`asreview_HT.csv` contains the same 2,071 records in the same order as the file imported on 24 November. Only the `modules` and `n_modules` columns changed, because 125 HT records were also found by NT, HA or NA. The HT project does not need to be re-imported. The 24 November files are kept in `data/interim/wos_merged_HT_only_2026-11-24/`.
