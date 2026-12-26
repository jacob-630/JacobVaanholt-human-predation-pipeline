# Tightened search strings, version 5 (3 December 2026)

One-line Web of Science Core Collection Advanced Search strings, each tested in Web of Science on 3 December 2026 (UVic access). Paste the whole file contents into the query box.

| Module | File | Records | Indexed test papers retrieved |
| :-- | :-- | --: | :-- |
| HA human aquatic | `HA_v5_wos.txt` | 1,485 | 18 of 22 |
| NT natural terrestrial | `NT_v5_wos.txt` | 1,679 | 22 of 23 |
| NA natural aquatic | `NA_v5_wos.txt` | 1,291 | 16 of 16 |

Previous run (v2/v4): HA 31,560, NT 5,654, NA 4,048.

## Why HA was 31,560
Web of Science lemmatises unquoted `angling` to "angle": `TS=(angling)` returns 1,286,249 records, `TS=("angling")` returns 3,116. Every `angling` is now in quotes. The HT v3 title exclusion also has unquoted `angling`, so it removes any HT title containing "angle"; change it to `"angling"` if HT is re-run.

## What changed
- **Focus on success metrics.** Clauses now need a success, catch-rate, capture-rate or loss-rate word, not just a stage or behaviour word.
- **HA:** dropped gear injury, deep hooking and depredation clauses. Kept angler success and catch rate, angler-hour CPUE, catchability, hook type near catch or hooking rates, hooking and landing success, struck-and-lost, non-retention, spearfishing success, subsistence fisher return rates, marine mammal hunt success and loss. The 4 missed test papers are the gear-injury papers (gill-net injuries in sockeye, grey nurse shark retained gear, pike hooking depth) and one pike catchability paper.
- **Natural core (shared by NT and NA):** predation-success phrases stand alone (hunting, predation, kill, chase success; successful and failed hunts; prey capture success; attack, strike, pursuit and capture success near prey or predator; foraging success near attack, dive or plunge; bite-scar frequency). Generic stage words near success or failure, and biologging near hunts or kills, count only when a prey, predator or predator-taxon word is in the record. A behaviour title clause needs a success word. Optimisation-algorithm and cyber papers are excluded.
- **NT:** core, minus aquatic and invertebrate titles, minus records that use aquatic words without naming a terrestrial predator, minus records about invertebrates that name no vertebrate prey. One missed test paper: the Mojave rattlesnake hunting behaviour paper.
- **NA:** core, restricted to records with an aquatic habitat or aquatic predator word, minus invertebrate titles.

## Before you export
Run each string with `AND` the DOI regression sets in `../candidates/NT/NT_report.md` (section 9), `../candidates/NA/NA_report.md` (section 1) and `../candidates/HA/HA_report.md` (section 8) if you want to reproduce the counts above. I could not view result titles to spot-check precision, because the browser pane was hidden, so skim the first 100 records of each before exporting.
