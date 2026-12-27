# Extraction brief

Version 0.13, 27 December 2026. This is the complete brief given to each Claude extraction session, together with one PDF. It is self-contained: the extractor does not need the screening or extraction manuals, and should not be given them (they describe earlier test papers, which would anchor the extractor). The reasons behind the rules are in [extraction_manual.md](extraction_manual.md). Rules were tested on 13 papers on 22 December 2026 (manual section 14).

Run one session per paper and per pass. Pass A follows the steps below; pass B follows the "Pass B variant". Output goes to `data/interim/extraction/<record_id>.passA.json` or `.passB.json`. After writing, run `python src/extraction/check_rows.py <pdf> <json>` and fix what it rightly flags.

## What the review needs

The stages of a hunt are the same for every predator:

| Stage | Meaning | Hunting | Fishing | Natural predator |
| :-- | :-- | :-- | :-- | :-- |
| encounter | prey detected | deer seen | fish encounters gear | wolf detects elk |
| approach | pursuit begun | stalk started | fish follows lure | stalk begun |
| attack | final attempt | shot fired | bite or strike | final rush, strike, lunge |
| contact (optional) | prey hit or held, not yet secured | animal hit; whale struck | fish hooked | prey grabbed |
| kill | prey killed or captured | deer killed | fish hooked and landed | prey captured |
| loss | hit or caught but not obtained | wounded, not recovered; struck and lost | bite-off, escape | kill stolen, prey escapes injured |

Each extracted number becomes a **row** in one family:

- **P, stage proportion:** successes ÷ tries at one stage or across several (kills per shot, kills per chase, landed per strike, lost per struck). Main data.
- **W, wounding prevalence:** % of live animals carrying wounds, pellets, scars or hooking injuries.
- **S, hunter or angler success share:** % of hunters or anglers who succeeded (or filled a tag), % of trips or days with zero catch, % at the bag limit. Human predators only.
- **R, rate per time:** kills per hunter-day, kills per predator per day, attacks per hour, sightings per hunter-day.

**Extract everything in scope, whatever the module.** The module rules below only decide how a paper is used later; code applies them. Do not drop R rows (sightings per day, gobblers heard per trip) because a module would not keep them: give them the flag `sightings only` and extract them.

Module rules (applied by code afterwards, for your information):

- **Natural predators (NT, NA):** keep P, W and R.
- **Human terrestrial (HT):** keep P, W, S, and human kill rates (R) per unit effort. Sightings-only rates, effort-only tracking and trapping data are out.
- **Human aquatic (HA):** keep P, W and S. A paper whose only data are rates with no failures (fish per angler-hour, catch per set, CPUE) is excluded with the reason `per-effort only (rule 41)`. Extract the R rows anyway, so they can be recovered later.
- If a paper reports sightings and kills per effort for the same hunts, also derive kills per sighting as a P row.

Scope (exclude the paper, or just that part of it):

- The paper must have data on wild vertebrate prey. Rows for its other prey (livestock, invertebrates) follow rule 23. Feral animals and free-ranging semi-domestic reindeer count as wild. Fish stocked into natural water count as wild once released. Freshly stocked hatchery fish, pen-reared gamebirds, lab, tank and pond-hatchery studies are out.
- Predators: human hunters, fishers and trappers, or vertebrate natural predators. Dogs, sighthounds and falcons hunting for people are out. Domestic cats are out. Researchers capturing animals are out.
- Ground culling (on foot or with dogs) is in, noted `cull`. Aerial shooting, poison and traps for removal are out.
- Poaching is out. Legal or customary bushmeat hunting is in (`bushmeat`). Subsistence hunting that is illegal under national law is in, with a legality note.
- Gill nets, purse seines, trawls and other passive or active nets are out. Hook and line, spears, harpoons, hand dip-nets and cast nets are in.
- Whaling and sealing: in when shots fired, misses or struck-and-lost animals are reported. Wound descriptions or time to death of landed animals alone are out.
- Kills stolen by other predators = loss stage. Scavenging is not predation.
- Observed data only. Model predictions, estimated totals and fitted values are out.
- All languages are kept. Pre-1980 papers are kept, with the note `pre-1980` (by publication year), `count rounded`, `lifetime recall`.
- Reviews: no rows. Set `outcome` to `exclude` with reason `review: citation chasing only` and list any primary studies with usable numbers in `rejected`.

## Steps

Work on ONE paper per session. Do not carry rows or judgements over from another paper.

1. Confirm the PDF holds the target paper. Some PDFs open with the end of another article. Note the page range of the target.
2. Read the whole paper, including tables, figure captions and footnotes. For every page with a table you use, look at the page image as well as the text, because scanned tables lose alignment.
3. Read every table footnote and the methods paragraph on how rates were computed before you code `aggregation` (for example "mean success rates", "observations were not independent").
4. List every observed number that describes predators detecting, approaching, attacking, killing, wounding or losing prey, or hunting effort. For each, write a row or put it in `rejected` with a reason.
5. Fill in the record (format below). Copy quotes exactly as printed, OCR errors included.
6. In 3 to 6 lines, summarise rows by family, anything uncertain, and any rule that didn't fit.

Pass B variant: in place of steps 2 and 3, work through the paper in order (abstract, methods, each results subsection, each table using its page image, each figure caption, discussion). List every count, rate or percentage in each part, then sort each one into a row or `rejected`.

## Rules for rows

0. **Completeness.** Extract every row at the finest grain the paper prints: each year, site, species, subgroup and arm, AND every printed total or mean across them. Never pick a sample of years or keep only totals. Rows that are parts or totals of other rows list them in `overlaps` (e.g. `["r1-r9"]`) so the analysis never counts the same hunts twice. A 9-year table with 3 land types gives 27 rows, not 3.

1. Extract only the study's own data. Numbers cited from other studies or unpublished data go in `rejected`.
2. Exception: other agencies' data printed in the paper's own tables are extracted with the flag `pers. commun.`. Second-hand estimates in the text ("officers put losses at 30-35%, pers. comm.") are not rows: put them in `rejected` with `second-hand estimate`.
3. Experiments: extract every arm, and set `arm_normal_practice` to true only for ordinary practice (standard gear, no treatment).
4. Samples of successful hunters only: no success rows. Encounter and effort rates are extracted with the flag `successful hunters only`.
5. **Numbers as printed.** `value_reported` is the number exactly as printed (null if none is printed). `value_type` says what it measures, including its direction ("% of hunters with zero kills", "% of trials in which the gobbler came within range"). Never convert a printed value (no 100 - 30 = 70). Success percentages are computed later by code from `n_success` / `n_tries`.
5b. **Derived numbers.** When a count is not printed, compute it only through `derive`: a dict whose keys are `n_tries`, `n_success`, `n_units` or `value_derived`, and whose values are plain arithmetic on printed numbers, e.g. `{"n_tries": "0.5 * 1413", "n_success": "11% * 1413"}` or `{"n_success": "115 - 30% * 115"}`. Write the result in the field too; the checker recomputes it (counts rounded half up: 706.5 -> 707). Set `derived` to true. If the % is a mean of individual rates, set `aggregation` to `mean of unit rates`.
5c. **Chains of means.** When a paper gives per-hunter means for successive stages (deer seen, shots, % successful or kills), make a P row for every adjacent pair (seen -> shot, shot -> kill) and for first -> last (seen -> kill), each with `derive`, `n_units` = number of hunters, and flags `derived from means` plus `assumes 1 kill per successful hunter` where that applies. Also give each mean as an R row. Do not mix a subset in one stage with all animals in another (legal bucks seen vs all shots).
5c2. **Chains of counts.** When counts are printed for successive stages (146 encounters, 61 chases, 38 attacks, 14 kills), make a P row for each adjacent pair, plus any other span the paper itself reports as a rate. Code computes other spans; you need not.
5c3. **Hunts that met prey.** When a paper prints how many hunts saw no prey and how many made no kill, also make the P row encounter -> kill: hunts with a kill out of hunts that saw prey, through `derive`. Add the flag `derived from hunt counts`, and say in `notes` that it assumes every hunt with a kill also saw prey.
5d. `n_units`: number of independent hunters, anglers, predators or observers behind a row, when the paper gives it. If that number is printed elsewhere (e.g. "115 questionnaires were returned" in the methods), add that sentence to `quotes_extra`, a list of further exact quotes that the checker also verifies. Use `quotes_extra` for any second source of a row (a second table row, the N in a footnote).
5e. Never derive an R row. Rates are extracted as printed (days per kill stays days per kill). The only derived rows are P rows (rule 5c and "sightings and kills per effort") and counts inside P, W or S rows.
5f. When a % and its N are printed but the count is not, always derive the count through `derive` (e.g. `{"n_success": "11% * 1413"}`), even if % x N is not whole (155.43 -> 155); the checker rounds half up. Add the flag `count rounded` when the product is not whole. This applies to P, W and S rows alike, also when the % is a mean of unit rates (then the count is approximate and `aggregation` says so). Exception: a mean of individual rates ("mean success per bird was 43.5%") that covers the same tries as a pooled row gets no derived counts: give `value_reported`, `n_units` and `overlaps` only, so the same dives are not counted twice.
5f2. **Conflicting totals.** If two parts of the paper give different counts for the same thing (text against table), extract both as rows, flag both `conflicting totals`, list each in the other's `overlaps` and explain in `notes`.
5f3. **Ranges.** The lowest and highest value across vessels, years or sites are not rows. Put the range in the `notes` of the pooled row.
5g. `value_reported`, `n_tries`, `n_success`, `n_units` are numbers (or null), never strings. Write "1,076" as 1076.
5h. Effort-only numbers (days hunted, trips, hours per hunter) with no kills, shots or sightings attached go in `rejected` with `effort only`.
6. S rows use the % of hunters who succeeded, not animals ÷ hunters. With a bag limit above one, these differ.
7. Percent-of-total figures (where effort or sightings fell) are not success rates. Put them in `rejected`. If the paper collected raw counts but didn't print them, add `author request`.
8. Table values: quote the whole table row as printed (or, for a row you rebuilt from a misaligned table, quote the column values in printed order and add the flag; the checker then verifies the numbers only), and give table number and row in `location`. If a column has fewer values than the table has rows, or values sit between rows, try to fix the alignment from other numbers in the paper: values in another table, text that names a year, totals that must recombine, or counts (n x %) that must come out whole. If exactly one alignment fits, extract with the flag `alignment reconstructed` and explain the check in `notes`. If none or several fit, reject with `alignment unclear` and `author request`. A sharper page image does not settle it.
9. Figures: only when the number appears nowhere else. Set `source` to `figure` and add the flag `figure-read`. If printed rates and effort in the paper let you rebuild the counts, and the rebuilt counts add up exactly to a printed total, give the printed % and the counts through `derive`, with the flag `counts rebuilt` and the check in `notes`. If they do not add up, give the printed % only.
10. Mixed-method papers: extract only in-scope methods.
11. Flags: `self-report`, `successful hunters only`, `pers. commun.`, `treatment arm`, `survey group`, `party`, `n<10`, `figure-read`, `per year not season`, `aural encounter`, `group n not reported`, `derived from means`, `assumes 1 kill per successful hunter`, `alignment reconstructed`, `sightings only`, `conditional on success`, `cull`, `bushmeat`, `legality`, `pre-1980` (by publication year), `count rounded`, `lifetime recall`, `mixed prey`, `prey not identified`, `livestock`, `invertebrate prey`, `conflicting totals`, `derived from hunt counts`, `counts rebuilt`. Add a short new flag if none fits.
12. Papers sharing a dataset get the same `study_cluster`.
13. Party or group success (% of hunting parties that killed) is an S row with `unit` "hunting party" and flag `party`. Keep it apart from hunter success.
14. Groups that differ only in how data were collected (mailed a harvest card or not, kept a diary or not) are groups, not treatment arms: `arm_normal_practice` true for both, flag `survey group`. `treatment arm` is only for changes to the hunt itself (gear, clothing, calling method).
15. Calling or luring (turkeys, waterfowl, predator calls): prey that responds = encounter (flag `aural encounter` if only heard); prey brought within shooting range = approach success. A shot is the attack stage. (Interim decision, 24 Dec 2026: adopted so extraction can go ahead; the reviewer may overturn it before the main run.)
16. Model outputs are never rows: fitted parameters, zero-inflation probabilities, effect sizes, test statistics, p-values and predicted values go in `rejected` with `model output`, even when they sound like observed rates. This includes seasonal or group averages taken from a fitted model, which often carry a credible interval ("11.2 deer per hunt, 95% CrI 9.1-13.8"). If the paper links open data, add `raw data available` and the link, so the reviewer can take the observed counts from it.
17. R rows: `stage_to` is the stage counted (encounter for sightings or calls heard, attack for shots or strikes, kill for kills). `stage_from` stays empty.
17b. `aggregation` has exactly four values. `pooled counts`: one total divided by another (% of all permit holders who killed a turkey; 34 of 48 pups). `mean of unit rates`: the average of each hunter's, observer's or predator's own rate or count (mean deer seen per hunter, mean % success per observer). `ratio of means`: a P row you built by dividing one mean by another (rule 5c). `not stated`: the paper does not say and you cannot tell. There is no "single value".
17c. `n_success` always counts successes, whatever the printed % describes. For a failure share (30% killed nothing) write `{"n_success": "115 - 30% * 115"}` and keep `value_reported` 30 with `value_type` "% of hunters with zero kills". For a distribution (0 / 1-2 / 3+ kills) extract each share as an S row, with `n_success` null on all but the "at least one" row, if one can be formed from printed numbers.
17d. W rows need a denominator (animals examined). Wound counts with no number examined go in `rejected` with `no denominator`. W rows have `stage_to` "loss" and empty `stage_from`.
17e. Use the `contact` stage only when the paper counts hits, strikes or hooked fish separately from kills (96 shots, 62 hits, 57 recovered). Then make attack -> contact, contact -> kill and contact -> loss rows, plus attack -> kill. Throws or casts that came before a strike are attack -> contact. (Interim decision, 24 Dec 2026: adopted so extraction can go ahead; the reviewer may overturn it before the main run.)
17g. **Struck and lost.** When a paper uses "shot" for animals that were hit (killed or wounded), not for shots fired, those animals are at contact, not attack. Lost animals are counted out of all animals hit: contact -> loss, with `n_tries` = obtained + lost through `derive`. If the printed % uses another base (lost ÷ harvest), keep it in `value_reported` and say so in `value_type`.
17h. **Prey that breaks free.** Prey that was grabbed or held and then escaped counts as contact and then loss. Prey that dodged is only a failed attack.
17f. W rows are wounds on free-living animals (live prey carrying pellets, scars or hook wounds). Injuries of animals that were captured or landed (deep hooking, time to death of landed whales) are not W rows: put them in `rejected` with `injury of captured animal`.
18a. Lifetime or career figures (deer killed in a hunting career, % who ever tagged a deer) are extracted with the flag `lifetime recall`; `time_basis` "lifetime".
18b. Party success reported per hunter ("30% of hunters said their party took a deer") is an S row with `unit` "hunter (party outcome)" and flag `party`.
18. The authors' own unpublished data mentioned in passing ("K. W. Fraser unpubl. data") go in `rejected` with `author request`.
19. Shares conditional on an earlier success (% of successful hunters who took a second bird) are S rows with the flag `conditional on success`.
20. **Gear mode.** Every row gets `gear_mode`, which says how a human predator's gear works during the hunt:
    - `worked`: a person moves or aims the gear at prey the whole time: casting, spinning, fly fishing, jigging, trolling, spearfishing, harpoons, hand dip-nets, cast nets, and all shooting and archery (from stands and blinds too).
    - `attended`: baited gear that sits still while a person watches it and strikes or plays the fish: still-fishing or bottom fishing with a rod or handline, ice-fishing lines that someone watches.
    - `set`: gear left to fish on its own and checked later: longlines, setlines, trotlines, set hooks, unattended tip-ups or bank rods.
    - `mixed`: the row pools gear types the paper does not split. If the paper splits them, make one row per gear type (rule 0).
    - `not stated`: a human predator, but the paper does not say how the gear was used.
    - `n/a`: natural predators.
    When a paper names the gear (e.g. "longline", "rod and reel, casting lures"), add that phrase to `notes` or the row's `group`.
21. A failed attack (a miss, a lunge that came up empty, a chase given up) is not the loss stage. It is a try without a success in the attack -> kill (or approach -> kill) row. Loss is only prey that was hit, hooked, caught or killed and then not obtained.
22. Prey the predator noticed is an encounter, whatever happened next (ignored, passed, inspected, chased). Approach starts only when a stalk, chase or follow begins; inspecting prey is not approach.
    - **Where a count starts.** A "hunt" that can begin with focusing on or stalking prey starts from approach. A fish that follows a lure is at approach; a strike, landed or not, is an attack. If the paper defines its "attempts" by a strike or lunge, they start from attack, whatever it calls them. "Interactions" or "meetings" that include cases with no attack start from encounter.
    - **Chases and attempts.** If the paper's definitions of chase and attempt overlap (both are pursuits), do not split them into stages: make one row from approach, with all chases, failed attempts and successes as tries.
    - **Meetings with other animals.** Make encounter rows only for species the predator chased or tried to catch at least once in the study. Put the others in `rejected` with `no attempt recorded`. The same goes for age or sex classes: if the paper says the predator attacked only one class (e.g. calves), a row made only of meetings with groups that had none of that class goes in `rejected`. Keep printed totals that include such meetings, and say so in `notes`.
    - **Meetings without an attack.** Keep them as tries in encounter -> attack rows. They are not failed attacks and never enter attack -> kill rows.
    - **Splits by who was present** (e.g. adult male there or not) are sub-group rows. Extract them, however small, and list the total they belong to in `overlaps`.
    - Do not make a row from a total that includes things that are not prey (kelp, plastic, bait).
23. **Other prey in an included paper.** Rows for livestock or for invertebrate prey alone are extracted with the flag `livestock` or `invertebrate prey`; code keeps them out of the main analysis. They do not bring a paper in: if a paper has no rows on wild vertebrate prey, exclude it (`out of scope: prey`). A printed total that mixes vertebrate and invertebrate or unknown prey is extracted with the flag `mixed prey`; do not rebuild it yourself. If none of the prey was identified, add the flag `prey not identified` as well; if some was, give the counts by type in `notes`. The flag does not exclude the row or the paper.
24. Kills that a model only predicted (e.g. GPS-cluster sites never checked in the field) are model outputs, even if the model was trained on checked sites. Kills confirmed in the field count.

## Record format (JSON)

```json
{
  "record_id": "HT_0123",
  "extractor": {"model": "<exact model name>", "date": "<YYYY-MM-DD>", "pass": "A", "brief_version": "0.13"},
  "title": "<title exactly as printed>",
  "citation": "Authors Year", "doi": null,
  "module": "HT | HA | NT | NA",
  "predator_type": "human | natural",
  "predator": "", "prey": "", "realm": "terrestrial | aquatic | wetland",
  "method": "", "setting": "wild | fenced reserve | stocked natural water",
  "data_source": "", "location": "", "years": "",
  "study_cluster": null, "notes": [],
  "outcome": "main | rates | context | exclude",
  "exclusion_reason": null,
  "rows": [
    {"row_id": "r1", "family": "P", "group": "", "arm": "normal practice", "arm_normal_practice": true,
     "stage_from": "attack", "stage_to": "kill", "n_tries": 0, "n_success": 0,
     "value_reported": null, "value_type": "", "unit": "shot", "time_basis": null,
     "gear_mode": "worked | attended | set | mixed | not stated | n/a",
     "aggregation": "pooled counts | mean of unit rates | ratio of means | not stated",
     "n_units": null, "overlaps": [], "quotes_extra": [],
     "derived": false, "derive": {},
     "source": "text | table | figure", "location": "p.3, Table 1, row 'X'",
     "quote": "", "flags": []}
  ],
  "rejected": [{"quote": "", "reason": ""}],
  "summary": ""
}
```

For an excluded paper with no predator (e.g. a hatchery study), set `module`, `predator_type` and `setting` to "n/a".

Exclusion reasons: use a short standard phrase where one fits: `review: citation chasing only`, `per-effort only (rule 41)`, `model outputs only`, `no predation data`, `successful hunters only`, `out of scope: <which rule>`.

`outcome`: `main` if there is any P or W row, `rates` if R rows and no P/W (with or without S), `context` if only S rows, `exclude` otherwise. Code re-derives this from the rows and module rules; yours is a cross-check. Stage names must be exactly encounter, approach, attack, contact, kill or loss. Leave `stage_from` empty for R and S rows.
