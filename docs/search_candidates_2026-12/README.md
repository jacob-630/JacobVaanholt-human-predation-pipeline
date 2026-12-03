# Candidate search strings for HA, NT and NA (December 2026)

> Superseded by `docs/search_strings_final/` (3 Dec 2026). Kept for the literature reviews and benchmark lists.

Revisions of the three modules that have not been run yet: HA v1 to **HA v2**, natural predator core v3 to **core v4** (shared by NT and NA), and NT and NA v3 to **NT v4** and **NA v4**. HT v3 is unchanged. Nothing here has been run in Web of Science, so there are no record counts yet. These replace the HA, NT and NA candidates in `docs/search_strings.md` once they have been tested.

Each module was revised from the known studies list plus 15 to 25 further papers from its literature. Each one was then checked against a benchmark set with a small local script that treats NEAR as word distance. Several papers could be tested on title only. The benchmarks were also used to choose the terms, so the hit rates below are development-set recall, not independent estimates. The Web of Science DOI regression searches are the real test.

## Where the strings are

| Module | Paste into Web of Science | Scopus | Full write-up |
| :-- | :-- | :-- | :-- |
| HA v2 | `HA/HA_v2.txt` (one string, 15 clauses) | `HA/HA_v2_scopus.txt` | `HA/HA_report.md` |
| NT v4 | `NT/NT_v4_wos_layout.md` (numbered sets #1 to #8) | `NT/NT_v4_scopus.md` | `NT/NT_report.md` |
| NA v4 | `NA/NA_v4_wos_layout.md` (numbered sets #1 to #14) | `NA/NA_v4_scopus.txt` | `NA/NA_report.md` |

Single-string versions: `NT/NT_v4_full_query.txt` and `NA/NA_v4_full_query.txt`. The NA one-liner is about 12,800 characters, so use the numbered-set layout in Web of Science and split it into three searches in Scopus.

## Approximate local check

| Module | Benchmarks found, new version | Benchmarks found, old version | Negative tests retrieved |
| :-- | :-- | :-- | :-- |
| HA | 26 of 27 (v2) | 18 of 27 (v1) | 0 of 6 |
| NT | 28 of 31 (v4) | 14 of 31 (v3) | 0 of 5 |
| NA | 25 of 25 (v4) | 18 of 25 (v3) | 0 of 4 |

NT v3 also missed one of its own regression DOIs (Mech et al. 2001, 10.2307/3803048): the abstract says "hunting success rate" but only names "wolves", which v3 did not count as predator context.

## Main changes

**HA v2**
- Removed anchor words that pulled in unrelated fields: bare gear, net, trap, pot and hook (aircraft landing gear, mammal traps, orthopaedic hooks), and `scar*` (matches scarce).
- Catchability, capture probability and CPUE now count only near angling, hook, spearfishing or subsistence fishing words, not trawl or longline. Commercial stock-assessment CPUE is treated as out of scope: it is an abundance index, not a success proportion. If you and Chris want it in, run it as a separate, counted sub-search.
- New clauses: hook design (circle, J, barbless, size) near catch, landing or injury; deep hooking and hooking location; spearfishing; subsistence and artisanal fisher return rates; a wider marine mammal and turtle hunting clause (harpoon, struck, retrieved, sank, time to death); hunting loss near seal, whale or walrus.
- Never use bare `fisher`: "Fisher's exact test ... success rate" appears in thousands of clinical abstracts.

**Natural core v4 (shared) and NT v4**
- Phrases that only mean predation ("hunting success", "predation success", "prey capture success" and similar) now stand alone. v3 required prey, predator, carnivore or raptor within 15 words, and many papers only name the animal.
- Generic stage clauses (attack near success, chase near kill, tactic near outcome, biologging near hunt) must now co-occur with a context set of prey or predator words and about 80 predator taxa. This is done as a separate set joined with AND, because AND cannot sit inside a NEAR operand.
- Dropped: attack NEAR/10 predator, bare "encounter rate*", "capture rate*" and "foraging performance". These pulled in functional-response, vigilance, livestock attack and camera-trap papers.
- New exclusion for nature-inspired optimisation algorithms (grey wolf optimiser, Harris hawks, whale optimisation, marine predators algorithm). Their abstracts describe wolves "attacking prey successfully" and v3 retrieves them.
- NT title exclusion rebuilt: removed "sea", "dive", "diving" (they removed sea eagles and raptor stoops) and "larva*" (it removed tadpoles and salamander larvae as prey). Added fish, molluscs, crustaceans, more invertebrates, fossil words, "job hunt*", "predatory journal*", and "sea lion*" and "fur seal*" (the taxon list contains "lion").

**NA v4**
- Uses core v4 unchanged, plus an aquatic predator taxon set, an aquatic title clause and an NA-only add-on block: biologging proxies (prey capture attempts, PrCA, head jerk, jaw movement), per-dive success, attacks on fish schools and bait balls, shark bite scars, killer whale and leopard seal attacks, cooperative hunting and strand feeding.
- The aquatic filter now includes crocodilians, otters, seals, penguins and habitat words (estuarine, freshwater, river, lake). v3 dropped the alligator paper (Nifong et al. 2014) because it never says fish or marine.
- Optional krill and zooplankton title exclusion (#13, #14) that spares titles naming fish, seals, seabirds or penguins. Test it before applying.

## Fixes for the known studies list

- **Tagged HA, actually NA (natural predators):** Heithaus 2001, Herbert-Read et al. 2016 (sailfish), Sprogis et al. 2018, Smith et al. 2017, Marshall & Bennett 2010, Uesaka et al. 2025, Peterson & McHenry 2022, McLaughlin et al. 2000. Bansemer & Bennett 2010 stays in HA (fishing gear injuries), at the bycatch boundary for screening.
- **Tagged NT, actually HT:** Aebischer 2014, Clausen 2017, Ditchkoff 1998, Holm 2012. **Tagged NT, actually HA or NA:** Kilpatrick 2010, Marshall 2010, Reimchen 1988.
- **Muneza 2021** (giraffe snare wounds) is poaching, so out of scope. Strauss & Packer (lion claw marks as a record of failed attacks) is correctly NT.
- **Bibliographic fixes:** 10.1577/M06-035.1 is Askey et al. 2006, not Meka 2007; Meka is 2004 (10.1577/M03-108.1). Althoff is 2020 (Fish Res 225:105502). The Australasian gannet paper is Cansse et al. 2020 (10.1242/bio.047514), not 2025. The marlin paper is Hansen et al. 2023 (10.1098/rstb.2022.0103). Check whether the killer whale and minke whale paper is 2005 or 2006.
- About 18 duplicate rows across the HA and NT lists.
- Not indexed in Web of Science: the 1982 leopard radio-tracking paper and Reimchen 1994 (book chapters), Weitkamp & Garcia 2022 (technical report). These need hand-searching.

## Run order in Web of Science

1. For each module, run every clause or numbered set alone and record its count. Tighten the largest first, following the cut order in each report.
2. Run the DOI regression and negative DOI searches given in each report (HA section 8, NT section 9, NA section 1), combined with the module string using AND.
3. Watch these clauses, which are likely to be the largest: HA clauses 1 and 2 (angler outcomes, creel CPUE); NT C4 (stage word near success; if too large, use NEAR/3 and drop the hunt words); NA A2 and #7 (seabird foraging success and behaviour).
4. Fragile benchmarks to confirm with the regression search: Gazda 2005 (NA, only A8), Hammerschlag 2006 (NA, only #7), Wilson et al. 2013 and 2018 and Temple 1987 (NT, missed on title).
5. Struck-and-lost data for beluga, narwhal, bowhead and seals is mostly in grey literature (IWC, NAMMCO, DFO CSAS, Marine Fisheries Review). Plan a short supplementary search. Pre-1991 natural predator classics depend on title wording, so plan citation chasing from Hilborn 2012, MacNulty 2012, Hubel 2016 and Cresswell 2010.

## Open decisions

- Commercial-fishery CPUE in or out (recommended out).
- Nest and egg predation, and attacks on livestock or semi-domestic reindeer (Pedersen 1999): decide at screening, do not add exclusion words.
- Bats eating insects (Mizuguchi 2022): invertebrate prey, so out of scope under the wild vertebrate rule.
