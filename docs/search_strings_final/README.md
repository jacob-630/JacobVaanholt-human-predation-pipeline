# Final search strings (3 December 2026)

Approved set for the three remaining Web of Science searches. Each `.txt` file is one line to paste into Web of Science Core Collection Advanced Search. Counts were run in Web of Science on 3 December 2026.

| Module | File | Records | Notes |
| :-- | :-- | --: | :-- |
| HA human aquatic | `HA_v5_wos.txt` | 1,485 | Overall success metrics only. See `README_HA_v5.md`. |
| NT natural terrestrial | `NT_v6_wos.txt` | 1,411 | Natural predators on prey that humans hunt (HT prey). See `README_NT_NA_v6.md`. |
| NA natural aquatic | `NA_v6_wos.txt` | 1,206 | Natural predators on fished or hunted aquatic prey (HA prey). See `README_NT_NA_v6.md`. |

Run and exported on 15 December 2026 (HA 1,487, NT 1,412, NA 1,208). See `docs/search_runs_2026-12-15.md` for counts, deduplication and the ASReview files.

**Added 24 December 2026:** `human_wider_2026-12-24_wos.txt`, a wider string for human hunting and fishing. It returned 1,042 records, 804 after removing earlier results, and 776 were screened. Why it was added and what it found: [ai_use_log.md](../ai_use_log.md), section 5.

**Added 26 December 2026:** `injury_natural_2026-12-26_wos.txt` and `injury_fishing_2026-12-26_wos.txt`, for studies that count scars or injuries on live prey. The strings above have no words for these. They returned 561 and 61 records, 618 unique. After removing records already in the project, 539 were new. After screening, 83 were kept, 446 excluded and 10 await a human decision. The natural-predator string was written with seven known injury studies in view, so finding them is not an independent test.

HT stays at v3 (`docs/search_strings.md`, 2,076 records). Its title exclusion uses unquoted `angling`, which Web of Science reads as "angle", so quote it if HT is re-run.

`docs/search_candidates_2026-12/` holds the earlier literature reviews and the broader v2/v4 candidates (HA 31,560, NT 5,654, NA 4,048 records). They are superseded by this folder.
