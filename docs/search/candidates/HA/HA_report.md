# HA (human aquatic) module: critique of v1 and proposed HA v2

Prepared 2 December 2026. Working files are in `/tmp/claude-0/-home-user/93f8bfa5-f5b9-5add-973f-63d3e0de3cba/scratchpad/ha/`:

- `HA_v2.txt`: the Web of Science string
- `HA_v2_scopus.txt`: the Scopus translation
- `HA_v1.txt`: v1, copied from `search_strings.md`
- `benchmarks.py`: the test records
- `wos_check.py`: the approximate checker
- `v1_check*.txt` and `v2_check*.txt`: checker output

**Limits of the evidence.** OpenAlex, Crossref, Semantic Scholar and Europe PMC were all blocked from this session, and so were most publisher pages (Wiley, ScienceDirect, BioOne, PMC). Records were resolved through web search and the repository or society pages that did load (USGS, CSIRO, ARCTIC/UCalgary, PeerJ, author PDFs, AGRIS, Murdoch/UWA portals, scilit, marineinfo). The page reader returned short verbatim quotes, not full abstracts. **No HA string has been run in Web of Science.** Every recall figure below is a local approximation (see section 7).

---

## 1. Summary

- **HA v1 has four structural problems.**
  - **Ambiguous anchor words.** Several clauses are anchored on words with large meanings outside fisheries: `gear`, `net`, `nets`, `trap`, `traps`, `pot`, `pots` and bare `hook`. These would pull in aircraft landing gear, net escape rates in physics and ion traps, mark-recapture with baited live traps, and orthopaedic hook-plate injuries.
  - **Unsafe truncations.** `angler*` matches *anglerfish* (Lophius) stock-assessment papers. `scar*` matches *scarce* and *scarcity*.
  - **Commercial catchability.** v1 clause 3 (catchability or capture probability near `fishing`, `gear`, `trawl`, `longline` or `trap`) is anchored to commercial and survey gear. That opens the CPUE and stock-assessment literature, which is likely the largest single source of volume.
  - **Missed benchmarks.** On my test set, v1 misses 9 of 27 benchmarks: hook-type papers whose outcome word is not "success" (Garner 2017, Stewart 2025, Althoff 2020, Harris 2021), whaling records without the word "whaling" (Follmann and Manning 1989), all spearfishing papers (Sbragaglia 2018, Terlizzi 2022), seal hunting loss (Reeves et al.), and Bliege Bird 2001.
- **HA v2** has 15 OR-blocks in the HT v3 house style. It:
  - removes the ambiguous anchors;
  - ties catchability, CPUE and capture probability to hook, angling or spearfishing words only;
  - adds hook-design, deep-hooking, spearfishing, subsistence-fisher, prey-anchored hunting-loss and (optional) depredation clauses;
  - widens the marine hunting clause beyond "whaling".
- **Local hit rate:**
  - **HA v2:** 26 of 27 benchmarks (96%), 0 of 6 real negatives, 0 of 12 synthetic noise probes.
  - **HA v1:** 18 of 27 (67%), with keywords joined; 17 of 27 when each keyword is treated as its own field. It also retrieved 9 of 12 synthetic noise probes.
  - **Caveat:** these figures come from titles, author keywords and short quoted fragments, not full abstracts. Keywords Plus is not modelled. Treat them as a logic check, not a recall estimate.
- **Commercial-fishery CPUE.** I recommend **not** searching commercial CPUE as a stand-alone outcome. Keep it in scope only where it reports the capture process, such as hooking, landing, non-retention, drop-out or gear-escape rates. Section 4 gives the reasons.
- **Mis-tagged known studies.** Nine of the stubs in `known_HA.tsv` are natural-predator papers, mostly shark-bite scars, sailfish and penguin hunting. They belong in NA, not HA. Section 2 gives the details.

---

## 2. Resolution of `known_HA.tsv`

"Verified" means the title, authors and DOI were seen on a publisher, repository or index page during this session. "Pattern" means the DOI was built from the publisher's fixed DOI pattern using a verified volume and article number, and was not seen directly.

### 2a. Rows that are genuinely HA

| known_HA.tsv row(s) | Resolved record | DOI | Status | Notes |
| :-- | :-- | :-- | :-- | :-- |
| "A Comparison of Catchability…"; Kazyak 2016 (×2 stubs) | Kazyak DC et al. (2016) A comparison of catchability and mortality with circle and J hooks for stream-dwelling brook trout. *N Am J Fish Manage* 36(2): 259–266 | 10.1080/02755947.2015.1120833 | Verified | Three rows are duplicates of one paper. |
| "Linking Angling Catch Rates…"; Meka, 2005 (one row) | **Askey PJ, Richards SA, Post JR, Parkinson EA (2006)**. *N Am J Fish Manage* 26: 1020–1029 | 10.1577/M06-035.1 | Verified | The author is **Askey, not Meka**, and the year is **2006, not 2007**. |
| "Recreational Freshwater Angler Success Is Not…" | **Seekell DA (2011)**. *N Am J Fish Manage* 31(2): 203–208 | **10.1080/02755947.2011.572788** | Verified | The DOI was missing (`nan`) in the TSV. |
| "The Struck-and-lost Factor…" | Fay FH, Burns JJ, Stoker SW, Grundy JS (1994). *Arctic* 47(4): 368–373 | 10.14430/arctic1310 | Verified | |
| "The missing whales…" | **Vighi M, Borrell A, Jackson JA, Carroll EL, Pennino MG, Aguilar A (2021)**. *ICES J Mar Sci* 78(1): 14–24 | 10.1093/icesjms/fsaa205 | Verified | |
| "The influence of hook type, angler experience…"; Meka 2005 | **Meka JM (2004)**. The influence of hook type, angler experience, and fish size on injury rates and the duration of capture in an Alaskan catch-and-release rainbow trout fishery. *N Am J Fish Manage* | 10.1577/M03-108.1 | Verified (USGS) | The year is 2004. The "Meka, 2005" stub probably points here, not to Askey. |
| Bursell & Arlinghaus 2018; Bursell2018 | Bursell J, Arlinghaus R (2018). Citizen science data suggest that a novel rig improves landing rate and reduces injury and handling time in recreational angling with artificial lures in Baltic pike (*Esox lucius*). *PeerJ* 6: e4744 | 10.7717/peerj.4744 | Title and journal verified; DOI by pattern | Reports landed/hooked (≈45% to ≈85% landing rate). |
| Lepine et al 2023; "Recreational fishing hooking injury and capture success" | Lepine TM, Twardek WM, Etherington B, Dusevic M, LaRochelle L, Danylchuk AJ, Cooke SJ (2023). The effectiveness of bite-shortened hooks for reducing handling time and injury of small-bodied freshwater fish captured by recreational anglers. *Fish Res* 259: 106558 | 10.1016/j.fishres.2022.106558 | Verified (author PDF) | |
| Bass et al 2018; "Visible Gill-Net Injuries…" | Bass AL, Hinch SG, Casselman MT, Bett NN, Burnett NJ, Middleton CT, Patterson DA (2018). Visible gill-net injuries predict migration and spawning failure in adult sockeye salmon. *Trans Am Fish Soc* 147(6): 1085– | 10.1002/tafs.10103 | Verified | A different 2018 Bass et al. paper (CJFAS 75: 2011–2023, beach seine and gillnet capture) also exists. Don't confuse the two. |
| Bansemer & Bennett, 2010 | Bansemer CS, Bennett MB (2010). Retained fishing gear and associated injuries in the east Australian grey nurse sharks (*Carcharias taurus*): implications for population recovery. *Mar Freshw Res* 61(1): 97–103 | 10.1071/MF08362 | Title, journal and pages verified (CSIRO); DOI by CSIRO pattern | **Not mis-tagged.** The injuries come from fishing gear, so this is a human aquatic record. But the hooking is *incidental* to line fishing for other species, so it sits on the bycatch boundary. Decide at eligibility. |
| Althoff et al 2020; Althoff2020 | Althoff AL, Hasler CT, Louison MJ (2020). Impact of retrieval time and hook type on hooking depth in ice-angled northern pike caught on tip-ups. *Fish Res* 225: 105502 | 10.1016/j.fishres.2020.105502 | Citation verified (author CV page); DOI by Elsevier pattern | The TSV says 2018. It is 2020. |
| Harris 2021; Harris et al., 2021 | Harris … (2021). Testing a bite-shortened hook to minimize fish handling in a recreational fishery. *Fisheries* (AFS) | 10.1002/fsh.10608 | Title, journal and DOI seen in a Wiley search result; full author list **not verified** | *Fisheries* is the AFS magazine. Check that WoS indexes this item with an abstract. |

### 2b. Rows I think are mis-tagged (natural predators, belong in NA)

| Stub | Resolved record | DOI | Why it is not HA |
| :-- | :-- | :-- | :-- |
| Heithau et al.; heithaus2001 | Heithaus MR (2001). Shark attacks on bottlenose dolphins (*Tursiops aduncus*) in Shark Bay, Western Australia: attack rate, bite scar frequencies and attack seasonality. *Mar Mamm Sci* 17(3): 526–539 | 10.1111/j.1748-7692.2001.tb01002.x (verified) | Shark predation on dolphins. The predator is natural. |
| Herbert-Read et al 2016 | Herbert-Read JE et al. (2016). Proto-cooperation: group hunting sailfish improve hunting success by alternating attacks on grouping prey. *Proc R Soc B* 283: 20161671 | 10.1098/rspb.2016.1671 (verified) | Sailfish hunting sardines. |
| Sprogis et al., 2018; Sprogis2018 | Sprogis KR, King C, Bejder L, Loneragan NR (2018). Frequency and temporal trends of shark predation attempts on bottlenose dolphins (*Tursiops aduncus*) in temperate Australian waters. *J Exp Mar Biol Ecol* 508: 35–43 | 10.1016/j.jembe.2018.08.008 (verified) | Shark predation attempts. Sprogis's group also published on fishing-line entanglement of dolphin calves; if the student meant that paper, it is still not predation success. |
| smith et al 2017; smith2017 | Smith F, Allen SJ, Bejder L, Brown AM (2017/2018). Shark bite injuries on three inshore dolphin species in tropical northwestern Australia. *Mar Mamm Sci* 34(1): 87–99 | 10.1111/mms.12435 (verified) | Shark bites. |
| marshall & bennett 2010 | Marshall AD, Bennett MB (2010). The frequency and effect of shark-inflicted bite injuries to the reef manta ray *Manta alfredi*. *Afr J Mar Sci* 32(3): 573–580 | 10.2989/1814232X.2010.538152 (verified) | Shark bites. |
| Uesaka et al., 2025 | Uesaka L, Bost C, Sato K, Sakamoto KQ (2025). Deep-sea ascending predation by king penguin and its prey reaction observed by animal-borne video camera. *Ecology* 106(5) | 10.1002/ecy.70117 (verified) | Penguin foraging. |
| Peterson & McHenry 2022 | Most likely Peterson AN, McHenry MJ (2022). The persistent-predation strategy of the red lionfish (*Pterois volitans*). *Proc R Soc B* | **DOI not verified** | Lionfish hunting prey fish. The predator is natural. Not lionfish spearfishing. |
| McLaughlin et al., 2000 | McLaughlin RL, Grant JWA, Noakes DLG (2000). Living with failure: the prey capture success of young brook charr in streams. (*Ecol Freshw Fish*, inferred from the DOI prefix) | 10.1034/j.1600-0633.2000.90109.x (verified DOI) | Trout as predator. Its prey is mostly drifting invertebrates, so it may fail the wild-vertebrate-prey rule altogether. |
| Weitkamp & Garcia 2022; Weitkamp2022 | Weitkamp LA, Garcia S (2022). Predation on Pacific salmon on the high seas. *N Pac Anadr Fish Comm Tech Rep* 18: 42–46 | 10.23849/npafctr18/42.46 (verified) | Natural predation on salmon at sea. It is also a technical-report extended abstract, so **almost certainly not in WoS Core Collection**. |

**Other problems in the TSV.**

- About 10 duplicate pairs (stub plus "Name2018" style rows).
- Wrong years: Althoff (2018 → 2020), Meka (2005 → 2004), McLaughlin (2004 vs 2000).
- The Askey/Meka author confusion is already flagged in the strategy document; it is now resolved.

**Effect on the regression test.** After removing the mis-tagged rows, the usable HA known set is **12 distinct papers**. The DOI regression search should grow accordingly (section 8).

---

## 3. Vocabulary harvested from the literature

Terms actually used in the titles, abstracts and keywords I could read (the source is in brackets):

- **Overall and effort:**
  - angler success (Seekell)
  - angling catch rates (Askey; Kuparinen)
  - catch rate, average catch rate of 7.6 trout/h (Kazyak)
  - angler catch (Stewart)
  - catch per unit effort … kg/spearfisher/h (Terlizzi)
  - catchability, catchability coefficient, vulnerability, probability of capture, vulnerable to capture by hooks (Lennox)
  - vulnerability to angling, encounter rates, encountered the angling baits, bait intake (Monk and Arlinghaus)
  - catchability, more likely to be hooked (Lucas)
  - on-encounter returns, bout failure rate, return rates, inefficient hunting (Bliege Bird)
- **Encounter and approach:**
  - encounter with the gear (Lennox)
  - flight initiation distance, bearing a speargun, the underwater human predator (Sbragaglia)
- **Capture, hooking and landing:**
  - capture efficiency (Kazyak; Cooke and Suski)
  - most effective at landing (Kazyak)
  - more efficient at landing fish (Meka)
  - landing rate, gear effectiveness (Bursell)
  - landing success, landed more fish (Lepine)
  - hook performance, hook type did not affect catches (Garner)
  - gear efficiency (Cooke and Suski keywords)
  - hooking characteristics (Trahan)
  - hooking depth (Althoff)
  - deep hooking, gut hooking, anatomical hooking location (Garner; Cooke and Suski; Bartholomew)
- **Loss and retrieval:**
  - struck-and-lost, struck by bullets … lost (i.e., not retrieved) (Fay)
  - "struck and lost" rates, loss rate factors, struck, wounded, eventually killed, but lost (Vighi)
  - struck-but-lost rate (Mitchell and Reeves)
  - whales struck were retrieved, retrieval rate (Follmann and Manning)
  - hunting loss, loss rates, retrieval rate, seals more prone to sink (Reeves et al.)
  - non-retention, engaged by fishing gear but not landed, disentangle or escape, net marks (Baker and Schindler)
  - depredation, which the spearfishing competition literature uses for sharks taking speared fish
- **Gear injury:**
  - hooking injuries, injury rates, hooking scar locations (Meka)
  - gill-net injuries, gill-net wounds (Bass)
  - incidental hooking, retained fishing gear, jaw injury (Bansemer)
  - hook wound, bleeding (Bursell)
  - injury (Trahan; Lepine)
  - fishery-induced injury (Baker and Schindler)

---

## 4. Critique of HA v1

### 4a. Clauses likely to explode in volume

| v1 clause | Problem | Example of false positive |
| :-- | :-- | :-- |
| 1, 2 | `angler*` matches **anglerfish** (Lophius, Lophiidae), a heavily assessed commercial species. "anglerfish catch rates", "anglerfish CPUE" and "anglerfish … efficiency" would all be retrieved. | Stock assessment of anglerfish in the Bay of Biscay |
| 3 | `catchability`, `capture probabilit*`, `capture success` and `gear efficiency` near `fishing`, `gear`, `trawl*`, `longline*`, `trap`, `traps` or `bait*`. Catchability (*q*) is a core parameter of every CPUE standardisation and stock assessment. Capture probability near trap or bait describes mark-recapture of small mammals and birds. Keywords Plus adds CATCHABILITY to many stock-assessment records. | Tuna longline CPUE standardisation; "capture probability of small mammals in baited live traps" |
| 4, 6 | Anchors `net`, `nets`, `gear`, `trap`, `traps`, `pot`, `pots`. `escape rate*` near net or trap appears in atmospheric physics (net escape rate of hydrogen) and ion and optical traps. `landing rate*` near gear appears in aviation (landing gear). `retention probabilit*` near trap or gear appears in tag-retention and sediment-trap studies. | Physics and engineering records |
| 8 | `(injur* OR wound* OR scar*) NEAR/5 (hook OR hooks …)` matches clinical literature: clavicle **hook plate** fixation, "hook of hamate" fractures, fishhook injuries to human patients. `scar*` matches **scarce** and **scarcity**. `fishing line*` and `fishing gear*` near injury also bring in marine-debris entanglement of turtles, seabirds and whales. Entanglement is a bycatch or debris problem, not predation. | Orthopaedics; marine debris |
| 10 | Whaling near `recovered` matches population-recovery-after-whaling papers. | "right whales recovered after whaling ended" |

### 4b. Clauses likely to miss benchmark papers

- **Hook-design papers rarely say "success".** They say *hook type/style affects catch*, *hook performance*, *capture efficiency*, *more efficient at landing* or *hooking depth*. v1 has no hook-design clause, so it misses Garner 2017, Stewart 2025 and Althoff 2020. On the full abstract, Kazyak 2016 is only caught by `angler* NEAR catch rate`.
- **Marine-mammal outcomes are anchored only on `whaling` and `… hunt*`.** Follmann and Manning ("bowhead whales struck during the annual Eskimo subsistence hunt") and Reeves et al. ("hunting loss" of seals) both fail.
- **No spearfishing or speargun terms.** v1 misses the whole spearfishing literature (Sbragaglia 2018, Terlizzi 2022), and also misses turtle and dugong hunting.
- **No subsistence or artisanal fisher return-rate language,** unlike HT clause 13. Bliege Bird 2001 is likely caught by HT, but only if its abstract uses `hunter*` near return rate (not confirmed).
- **Missing synonyms:** hook-up, hookup, hook-set, landing rate (outside the angler clause), self-release, non-retention, drop-out, drop-off, depredation, deep hooking, gut hooking, hooking location, hooking depth, catch efficiency, gear effectiveness, hook avoidance, hook-shy, vulnerable (adjective) to capture, struck-but-lost (present), killed and lost, hunting loss, retrieval rate, sinking.

### 4c. Web of Science syntax points

1. **NEAR/n with quoted phrases works.** HT v3 clause 2 (`("harvest success" …) NEAR/10 (…)`) ran and returned 54 records, so the pattern is accepted. **Wildcards inside quoted phrases also work** (`"kill rate*"` ran in HT). Both are kept in v2.
2. **NEAR cannot take AND inside it.** Proximity works within one field: a title word cannot be NEAR an abstract word. Author keywords are one field, but separate keywords may be treated as separate units, so do not count on NEAR across keyword boundaries. The checker shows both readings; v1 loses Lennox 2017 under the strict reading.
3. **Stop words in phrases.** "vulnerability to capture", "probability of capture" and "struck and lost" contain stop words. "wounded and lost" ran in HT, but run each such phrase alone once and check that the hits contain the exact phrase.
4. **Lemmatization.** WoS lemmatizes unquoted words (plural and spelling variants), but this is not documented for verb forms or for phrases. v2 therefore lists `hook OR hooks OR hooked OR hooking` explicitly instead of relying on `hook*`, which would also match hookworm(s).
5. **`TS=` includes Keywords Plus.** Keywords Plus is generated from cited-reference titles, so a stock-assessment paper citing catchability work gets KP = CATCHABILITY. If the catchability clause (v2 clause 3) is large, compare `TS=` with a title, abstract and author-keywords search (`TI=`/`AB=`/`AK=`, where the interface offers those tags) for that clause.
6. **Operator precedence** is NEAR > SAME > NOT > AND > OR. Every block in v2 is fully parenthesised.
7. **Title exclusion `bycatch`.** Many pelagic-longline circle-hook trials have titles like "Effects of circle hooks on catch rates of target species and bycatch". These report hooking and catch performance on the target species, which HA wants. Keep the exclusion (it follows the decision log), but run v2 with and without it and skim the difference.
8. **Never use bare `fisher` or `fishers`.** "Fisher's exact test … success rate" occurs in thousands of clinical abstracts, and *fisher* is also a mustelid. v2 uses `fishermen`, `fisherman` and fishing-activity phrases instead.

### 4d. Is commercial-fishery CPUE in scope? Recommendation

Conceptually, a fisher's catch per unit effort is the aquatic analogue of hunter harvest per hunter-day, which HT includes. In practice, I recommend that **commercial CPUE is not searched as a stand-alone outcome**, for four reasons:

1. **It is built and reported as an index of fish abundance (CPUE ≈ *q*·N), not of predator performance.** The denominators are per haul, per 1,000 hooks, per tow-hour or per vessel-day, so they measure gear deployment, not encounters or attempts. The result cannot be turned into a stage-specific proportion. The strategy document already treats harvest and exploitation rates as out of scope (section 10), and this is the same reasoning.
2. **It is very large.** CPUE, catchability and standardisation run to many thousands of WoS records, mostly invertebrate or multi-species fisheries. It would swamp a module of a few thousand records and lower ASReview's efficiency.
3. **Hook-and-line angling CPUE (fish per angler-hour) is different and stays in.** The predator is a person with one rod, the effort is that person's time, and studies like Kazyak, Askey and Seekell use it to describe success.
4. **The commercial capture process does belong in HA.** Hooking performance of hook types on longlines, gear retention, non-retention, drop-out, bite-offs and escape from gillnets are the stage-specific success and loss of human predators. v2 captures these through clauses 5, 6 and 8. It does not use bare CPUE, and it drops trawl and seine selectivity and escape, which is selectivity rather than predation success.

Subsistence and artisanal fisher returns are in scope (v2 clauses 2 and 12). That vocabulary sits between human behavioural ecology and fisheries, so it is the weakest-tested part of v2.

If the student or supervisor decides commercial CPUE *is* in scope, it should become a separate, counted sub-search, for example `TS=(("catch per unit effort" OR CPUE) NEAR/10 (fishermen OR "fishing vessel*" OR fleet*))`, and be screened on its own. It should not be folded into HA.

---

## 5. HA v2 (Web of Science, Advanced Search)

```
TS=(
((angler OR anglers OR angling OR "hook-and-line" OR "hook and line" OR "rod-and-reel" OR "rod and reel" OR "fly fishing" OR "fly-fishing" OR "recreational fishing" OR "recreational fisher" OR "recreational fishers" OR "recreational fishermen" OR "sport fishing" OR "sport fisher" OR "sport fishers" OR "sport fishermen" OR "catch-and-release" OR "catch and release") NEAR/5 (success OR successful OR unsuccessful OR failure OR efficiency OR efficient OR effectiveness OR "catch rate*" OR "catch per" OR "catches per" OR "harvest rate*" OR "capture rate*" OR "capture success" OR "capture efficiency" OR "landing rate*" OR "landing success" OR "hooking rate*" OR "hooking success" OR "hooking efficiency" OR "hook-up*" OR hookup* OR "strike rate*" OR "bite rate*" OR catchability OR skill))
OR
(("angler-hour*" OR "angler hour*" OR "angler-day*" OR "angler day*" OR "angler-trip*" OR "rod-hour*" OR "rod hour*" OR "rod-day*" OR "hours fished" OR "fish per hour" OR "fish per angler" OR "catch per angler" OR "catch per trip" OR "harvest per angler" OR "catch per unit effort" OR "catch-per-unit-effort" OR CPUE) NEAR/10 (angler OR anglers OR angling OR "hook-and-line" OR "hook and line" OR "rod and reel" OR "recreational fishing" OR "sport fishing" OR spearfish* OR "spear fishing" OR "subsistence fishing" OR "subsistence fisher*" OR "artisanal fishing" OR "artisanal fisher*" OR "small-scale fisher*" OR "small scale fisher*"))
OR
((catchability OR "vulnerability to capture" OR "vulnerable to capture" OR "vulnerability to angling" OR "vulnerable to angling" OR "angling vulnerability" OR "capture vulnerability" OR "hook avoidance" OR "hook-avoidance" OR "hook shy*" OR "hook-shy*" OR "lure avoidance") NEAR/10 (angler OR anglers OR angling OR hook OR hooks OR hooked OR hooking OR lure OR lures OR bait OR baits OR baited OR "hook-and-line" OR "hook and line" OR "rod and reel" OR "recreational fishing" OR "sport fishing" OR spearfish* OR "spear fishing" OR handline* OR "hand line*"))
OR
(("capture probabilit*" OR "probability of capture" OR "probability of being caught" OR "probability of being captured") NEAR/10 (angler OR anglers OR angling OR hook OR hooks OR hooked OR hooking OR lure OR lures OR "hook-and-line" OR "hook and line" OR "rod and reel" OR "recreational fishing" OR spearfish*))
OR
(("hook type*" OR "hook style*" OR "hook design*" OR "hook size*" OR "hook shape*" OR "circle hook*" OR "J hook*" OR "J-hook*" OR "J-style hook*" OR "barbless hook*" OR "barbed hook*" OR "treble hook*" OR "single hook*" OR "bite-shortened hook*" OR "self-releasing hook*") NEAR/10 (catch OR catches OR catchability OR "catch rate*" OR "catch per" OR CPUE OR landed OR landing OR "hooking rate*" OR "hook-up*" OR hookup* OR hooking OR efficiency OR effectiveness OR performance OR success OR lost OR missed OR retention OR "capture rate*" OR "capture efficiency" OR injur* OR wound OR wounds OR wounding OR "handling time"))
OR
(("hooking success" OR "hooking probabilit*" OR "hooking rate*" OR "hooking efficiency" OR "hook-up rate*" OR "hookup rate*" OR "hook-set*" OR "hook set*" OR "landing rate*" OR "landing success" OR "landing efficiency" OR "landing probabilit*" OR "strike rate*" OR "strike probabilit*" OR "bite rate*" OR "bite probabilit*" OR "missed strike*" OR "missed bite*" OR "self-releas*" OR "capture efficiency" OR "catch efficiency" OR "gear efficiency" OR "gear effectiveness") NEAR/10 (angler OR anglers OR angling OR hook OR hooks OR hooked OR hooking OR lure OR lures OR bait OR baits OR baited OR "hook-and-line" OR "hook and line" OR "rod and reel" OR longline* OR "long-line*" OR spearfish*))
OR
("struck and lost" OR "struck-and-lost" OR "struck but lost" OR "struck-but-lost" OR "hooked and lost" OR "hooked-and-lost" OR "hooked but lost" OR "killed and lost" OR "killed but lost" OR "shot and lost" OR "hunting loss*")
OR
(("non-retention" OR nonretention OR "drop-out*" OR dropout* OR "drop-off*" OR dropoff* OR "fall-out" OR "escape mortality" OR "unaccounted mortality" OR "unaccounted fishing mortality" OR "bite-off*" OR "bite off*" OR "lost fish" OR "fish lost" OR "hook loss" OR "line break*" OR "broken line*" OR "escape rate*" OR "escape probabilit*") NEAR/10 (angler OR anglers OR angling OR hook OR hooks OR hooked OR hooking OR longline* OR "long-line*" OR gillnet* OR "gill net*" OR "gill-net*" OR "drift net*" OR driftnet* OR "fishing gear*" OR "fishing net*"))
OR
((injur* OR wound OR wounds OR wounded OR wounding OR scar OR scars OR scarring OR scarred OR bleeding OR lesion*) NEAR/5 (hooking OR "hook wound*" OR "hook type*" OR "circle hook*" OR "J hook*" OR "J-hook*" OR "barbless hook*" OR "barbed hook*" OR "treble hook*" OR "fishing hook*" OR gillnet* OR "gill net*" OR "gill-net*" OR "net mark*" OR "net-mark*" OR "fishing gear*" OR "retained gear" OR "retained hook*" OR angling OR angled OR "catch-and-release" OR "catch and release"))
OR
("deep hooking" OR "deep-hooking" OR "deeply hooked" OR "deep hooked" OR "deep-hooked" OR "gut hooking" OR "gut-hooking" OR "gut hooked" OR "gut-hooked" OR "hooking location*" OR "hooking depth" OR "hook location*" OR "anatomical hooking" OR "hooking injur*" OR "hook injur*" OR "hook wound*" OR "bite-shortened hook*" OR "self-releasing hook*")
OR
((spearfish* OR "spear fishing" OR "spear-fishing" OR "spear fisher*" OR speargun* OR "spear gun*" OR "spear-gun*") NEAR/10 (success OR successful OR unsuccessful OR failure OR efficiency OR "catch rate*" OR "catch per" OR CPUE OR "per unit effort" OR "return rate*" OR returns OR shot OR shots OR "flight initiation distance*" OR "flight distance*" OR "escape distance*" OR approach* OR encounter* OR depredation OR lost OR missed OR skill))
OR
(("subsistence fishing" OR "artisanal fishing" OR "traditional fishing" OR "indigenous fishing" OR fishermen OR fisherman OR "fishing trip*" OR "fishing bout*") NEAR/5 ("return rate*" OR "foraging return*" OR "on-encounter return*" OR "post-encounter" OR "fishing success" OR "fishing efficiency" OR "fishing skill*" OR "success rate*" OR "failure rate*" OR "per hour fished"))
OR
((whaling OR whaler OR whalers OR "whale hunt*" OR "seal hunt*" OR "walrus hunt*" OR "beluga hunt*" OR "narwhal hunt*" OR "dugong hunt*" OR "turtle hunt*" OR "marine mammal hunt*" OR "marine mammal harvest*" OR "subsistence hunt*" OR "subsistence harvest*" OR "aboriginal subsistence" OR harpoon*) NEAR/15 (struck OR landed OR lost OR efficiency OR success OR successful OR unsuccessful OR failure OR wounded OR wounding OR retrieved OR retrieval OR unretrieved OR sank OR sinking OR "kill rate*" OR "return rate*" OR "time to death" OR "instantaneous death" OR "per trip" OR "per hunter"))
OR
(("hunting loss*" OR "sinking rate*" OR "sinking loss*" OR "loss rate factor*" OR "retrieval rate*" OR "not retrieved" OR unretrieved OR "killed and lost" OR "shot and lost") NEAR/10 (whale OR whales OR bowhead* OR beluga* OR narwhal* OR walrus* OR seal OR seals OR pinniped* OR dugong* OR "sea turtle*" OR "marine turtle*" OR "green turtle*" OR "marine mammal*"))
OR
(depredation NEAR/5 (hooked OR "hooked fish" OR angler OR anglers OR angling OR "recreational fishing" OR "recreational fisheries" OR spearfish* OR "catch rate*" OR "lost fish" OR "fish lost"))
)
NOT TI=(aquaculture OR mariculture OR "fish farm*" OR "salmon farm*" OR "farmed fish" OR poach* OR cull* OR falconry OR bycatch OR discard* OR "ghost fishing" OR "ghost net*" OR "marine debris")
```

### Scopus translation

`TS=(` becomes `TITLE-ABS-KEY(`, `NEAR/n` becomes `W/n`, and `NOT TI=(…)` becomes `AND NOT TITLE(…)`. Quoted phrases in Scopus are "loose" phrases, so punctuation and hyphens are ignored and wildcards are allowed. Scopus plurals are automatic. Scopus `KEY` includes index terms (EMTREE, GEOBASE and similar), which act much like Keywords Plus. The full text is in `HA_v2_scopus.txt`. The opening and closing look like this:

```
TITLE-ABS-KEY(
((angler OR anglers OR angling OR "hook-and-line" OR ... OR "catch and release") W/5 (success OR successful OR ... OR catchability OR skill))
OR
... (each NEAR/n replaced by W/n; every other character identical to the WoS string) ...
OR
(depredation W/5 (hooked OR "hooked fish" OR angler OR anglers OR angling OR "recreational fishing" OR "recreational fisheries" OR spearfish* OR "catch rate*" OR "lost fish" OR "fish lost"))
)
AND NOT TITLE(aquaculture OR mariculture OR "fish farm*" OR "salmon farm*" OR "farmed fish" OR poach* OR cull* OR falconry OR bycatch OR discard* OR "ghost fishing" OR "ghost net*" OR "marine debris")
```

Scopus notes:

- `W/n` is order-free and counts intervening words, which matches WoS NEAR closely.
- Scopus rejects a query that mixes `W/n` and `PRE/n` with the same OR group; v2 uses only `W/n`.
- Do not use braces `{}` (exact phrase): wildcards do not work inside them.

---

## 6. Clause table (HA v2)

Volume risk is my qualitative judgement from the vocabulary; no WoS counts exist yet. "Hits (local)" lists the benchmarks that matched the clause in the checker.

| # | What it captures | Hits (local) | Volume risk | What to cut first if too big |
| --: | :-- | :-- | :-- | :-- |
| 1 | Angler and recreational-fishing roles near success, catch rate, landing, hooking, strike or bite rate, catchability, skill | Kazyak, Askey, Seekell, Bursell, Lennox, Cooke and Suski, Kuparinen | **High** (biggest clause, like HT clause 1) | Drop `effectiveness`, `efficient` and `skill`. Drop `"catch-and-release"` and `"recreational fisher*"` from the actor list. Reduce to NEAR/3. |
| 2 | Angler-hour, rod-day and catch-per-trip denominators; CPUE only near angling, spearfishing, subsistence or artisanal words | Terlizzi (Kazyak and Askey by title) | **Medium–high.** Creel-survey literature is in scope but large. The artisanal and small-scale CPUE part is the noisiest. | Remove `"artisanal fisher*"` and `"small-scale fisher*"`, then `CPUE` and `"catch per unit effort"`. |
| 3 | Catchability, vulnerability to capture or angling, hook avoidance, hook-shyness, near angling, hook, lure or bait words | Lennox, Monk, Lucas, Kazyak | Medium. Baited-pot catchability of crustaceans comes in through `bait`. | Remove `bait`, `baits` and `baited` (Lucas would then depend on its abstract). |
| 4 | Capture probability or probability of capture near angling or hook words only | none in the test set (domain knowledge: telemetry and angling vulnerability studies) | Low | Drop the clause. |
| 5 | Hook design (type, style, size, circle, J, barbless, treble, bite-shortened) near catch, landing, hooking, efficiency, performance or injury | Kazyak, Meka, Lepine, Althoff, Cooke and Suski, Trahan, Garner, Stewart | Medium (circle-hook literature, including pelagic longline) | Remove `performance`, `retention` and `"handling time"`. Use NEAR/5. |
| 6 | Hooking, landing, strike and bite rates; self-release; capture, catch and gear efficiency near hook, angling, bait or longline words | Kazyak, Bursell, Cooke and Suski | Medium. `"bite rate*"` and `"strike rate*"` near bait bring in natural-predator baited-video (BRUV) studies. | Remove `"bite rate*"`, `"bite probabilit*"` and `longline*`. |
| 7 | Struck-and-lost, hooked-and-lost, killed-and-lost phrases; hunting loss | Fay, Vighi, Mitchell and Reeves, Reeves (seals) | Low. "hunting loss" overlaps HT (deduplicated). | Nothing. |
| 8 | Non-retention, drop-out, drop-off, escape mortality, unaccounted mortality, bite-off, lost fish, line break, escape rate, near hook, angling, longline or gillnet words (no trawl or seine) | Baker and Schindler | Low–medium | Remove `"escape rate*"` and `"escape probabilit*"`. |
| 9 | Injury, wound, scar, bleeding or lesion near hooking, specific hook types, gillnet, net marks, fishing gear, retained gear, angling or catch-and-release | Meka, Bass, Bansemer, Trahan, Bursell | Medium. `"fishing gear*"` brings in debris and entanglement injury of turtles, birds and whales. | Remove `lesion*`, then `"fishing gear*"` (Bansemer would then depend on "incidental hooking"). Add `entangl*` to the title exclusion after testing. |
| 10 | Deep or gut hooking, hooking location or depth, hook injury or wound, bite-shortened and self-releasing hooks (stand-alone) | Althoff, Lepine, Harris, Trahan, Bursell; Bartholomew (borderline) | Medium. Pulls in the hooking-mortality literature; survival-only papers are excluded at screening. | Remove `"hook location*"` and `"hooking injur*"`. Keep deep or gut hooking. |
| 11 | Spearfishing and speargun near success, catch rate, CPUE, shots, flight initiation distance, approach, encounter, depredation, lost | Sbragaglia, Terlizzi | Low | Nothing. |
| 12 | Subsistence, artisanal or traditional fishing, fishermen, fishing trips near return rate, post-encounter, fishing success or efficiency, success or failure rate | none in the test set (Bliege Bird-type papers, by design) | Medium | Remove `"success rate*"`, `"failure rate*"` and `fishermen` / `fisherman`. |
| 13 | Whaling, whalers, marine-mammal, turtle and dugong hunting, subsistence hunt or harvest, harpoon near struck, landed, lost, retrieved, sank, efficiency, success, time to death | Vighi, Follmann and Manning | Medium. Whaling-history and economics literature. `"subsistence hunt*"` overlaps HT. | Remove `success`, `successful` and `efficiency`. Remove `"subsistence hunt*"` and `"subsistence harvest*"` (HT covers them for terrestrial prey). |
| 14 | Hunting loss, sinking rate, retrieval rate, not retrieved, killed and lost near whale, seal, walrus, beluga, narwhal, dugong or turtle | Reeves (seals) | Low. `"retrieval rate*"` near seals may bring in biologging tag retrieval. | Remove `"retrieval rate*"`. |
| 15 | **Optional.** Depredation of hooked or speared fish (sharks, dolphins and seals taking catch, a loss stage) | none in the test set | Medium | Drop the clause, or move it to a separate counted search, if the review decides depredation is not "loss". |
| X | Title exclusion | Removes Lewison 2004 (bycatch) | — | Test `bycatch` (section 4c, point 7). Consider adding `entangl*` and `"post-release"` only after testing. |

**Tightening order if the union is too large** (by expected volume):

1. Clause 1 actor list and NEAR distance.
2. Clause 2 artisanal and small-scale CPUE.
3. Clause 9 `"fishing gear*"` and `lesion*`.
4. Clause 13 `success` and `efficiency`.
5. Clause 15.
6. Clause 6 bite and strike rates.

---

## 7. Benchmark and negative test set, with the local check

### 7a. Benchmarks the string must retrieve

K = in `known_HA.tsv`. DOI status: V = verified, P = built from the publisher's pattern, U = unverified.

| # | Citation | DOI | K | DOI | v1 | v2 (clauses) |
| --: | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | Kazyak et al. 2016, NAJFM 36: 259 | 10.1080/02755947.2015.1120833 | K | V | hit | hit (1, 3, 5, 6) |
| 2 | Askey et al. 2006, NAJFM 26: 1020 | 10.1577/M06-035.1 | K | V | hit | hit (1) |
| 3 | Seekell 2011, NAJFM 31: 203 | 10.1080/02755947.2011.572788 | K | V | hit | hit (1) |
| 4 | Fay et al. 1994, Arctic 47: 368 | 10.14430/arctic1310 | K | V | hit | hit (7) |
| 5 | Vighi et al. 2021, ICES JMS 78: 14 | 10.1093/icesjms/fsaa205 | K | V | hit | hit (7, 13) |
| 6 | Meka 2004, NAJFM | 10.1577/M03-108.1 | K | V | hit | hit (5, 9) |
| 7 | Bursell and Arlinghaus 2018, PeerJ 6: e4744 | 10.7717/peerj.4744 | K | P | hit | hit (1, 6, 9, 10) |
| 8 | Lepine et al. 2023, Fish Res 259: 106558 | 10.1016/j.fishres.2022.106558 | K | V | hit | hit (5, 10) |
| 9 | Bass et al. 2018, TAFS 147: 1085 | 10.1002/tafs.10103 | K | V | hit | hit (9) |
| 10 | Bansemer and Bennett 2010, MFR 61: 97 | 10.1071/MF08362 | K | P | hit | hit (9) |
| 11 | Althoff et al. 2020, Fish Res 225: 105502 | 10.1016/j.fishres.2020.105502 | K | P | **miss** | hit (5, 10) |
| 12 | Harris et al. 2021, Fisheries | 10.1002/fsh.10608 | K | V (authors U) | **miss** | hit (10; title only) |
| 13 | Lennox et al. 2017, Fish Fish | 10.1111/faf.12219 | – | V | hit (keywords joined) / miss (strict) | hit (1, 3) |
| 14 | Monk and Arlinghaus 2017, PLoS ONE 12: e0173989 | 10.1371/journal.pone.0173989 | – | V | hit | hit (3) |
| 15 | Cooke and Suski 2004, Aquat Conserv 14: 299 | 10.1002/aqc.614 | – | V | hit | hit (1, 5, 6) |
| 16 | Trahan et al. 2021, Fish Res 243: 106056 | 10.1016/j.fishres.2021.106056 | – | V | hit | hit (5, 9, 10) |
| 17 | Garner, Patterson and Porch 2017, ICES JMS 74: 1437 | 10.1093/icesjms/fsx001 | – | V | **miss** | hit (5) |
| 18 | Stewart, Cossette and Somers 2025, Fish Res 107227 | 10.1016/j.fishres.2024.107227 | – | V | **miss** | hit (5) |
| 19 | Lucas et al. 2023, CJFAS 80: 1890 | 10.1139/cjfas-2023-0004 | – | V | hit | hit (3) |
| 20 | Baker and Schindler 2009, J Appl Ecol 46: 752 | 10.1111/j.1365-2664.2009.01673.x | – | V (the source text was garbled; prefix restored) | hit | hit (8) |
| 21 | Follmann and Manning 1989, Arctic 42: 189 | 10.14430/arctic1657 | – | V | **miss** | hit (13) |
| 22 | Mitchell and Reeves 1980, Arctic 33: 686 | not found | – | U | hit | hit (7) |
| 23 | Bliege Bird, Smith and Bird 2001, Behav Ecol Sociobiol | 10.1007/s002650100338 | – | V | **miss** | **miss** |
| 24 | Sbragaglia et al. 2018, ICES JMS | 10.1093/icesjms/fsy059 | – | V | **miss** | hit (11) |
| 25 | Terlizzi, Tarantino and Sbragaglia 2022, Front Mar Sci 9 | 10.3389/fmars.2022.891246 | – | V | **miss** | hit (2, 11) |
| 26 | Kuparinen, Klefoth and Arlinghaus 2010, Fish Res 105: 111 (title verified: "…correlates of angling catch rates in pike") | not found | – | U | hit | hit (1) |
| 27 | Reeves, Wenzel and Kingsley (c. 1998), Catch history of ringed seals in Canada, NAMMCO Sci Publ 1: 100–126 | none seen | – | U | **miss** | hit (7, 14). **Probably not indexed in WoS Core.** |

### 7b. Negative tests (should not be retrieved)

| Citation | DOI | v1 | v2 |
| :-- | :-- | :-- | :-- |
| Maunder MN, Punt AE (2004) Standardizing catch and effort data: a review of recent approaches. Fish Res 70: 141–159 | 10.1016/j.fishres.2004.08.002 (V) | not retrieved on title and keywords; likely retrieved in WoS by v1 clause 3 if the abstract or Keywords Plus pairs catchability with fishing or gear | not retrieved |
| Harley SJ, Myers RA, Dunn A (2001) Is catch-per-unit-effort proportional to abundance? CJFAS 58: 1760–1772 | 10.1139/cjfas-58-9-1760 (V) | not retrieved | not retrieved |
| Lewison RL, Crowder LB, Read AJ, Freeman SA (2004) Understanding impacts of fisheries bycatch on marine megafauna. TREE 19: 598–604 | 10.1016/j.tree.2004.09.004 (V) | removed by the title exclusion | removed by the title exclusion |
| Herbert-Read et al. 2016 (sailfish) | 10.1098/rspb.2016.1671 (V) | not retrieved | not retrieved |
| Sprogis et al. 2018 (shark predation on dolphins) | 10.1016/j.jembe.2018.08.008 (V) | not retrieved | not retrieved |
| Heithaus 2001 (shark attacks on dolphins) | 10.1111/j.1748-7692.2001.tb01002.x (V) | not retrieved | not retrieved |
| *Borderline:* Bartholomew A, Bohnsack JA (2005) A review of catch-and-release angling mortality with implications for no-take reserves. Rev Fish Biol Fish 15: 129–154 | 10.1007/s11160-005-2175-1 (V) | not retrieved | **retrieved** (clause 10, "anatomical hooking location"). It reports deep-hooking proportions, a gear-injury measure, so it is a defensible hit. If not, it is removed at screening. |

### 7c. Synthetic noise probes

These are invented sentences that mimic known false-positive patterns, not real records.

- **v1 retrieved 9 of 12:**
  - anglerfish catch rates
  - aircraft landing gear
  - clavicle hook plate injury
  - net escape rate in physics and ion traps
  - capture probability in baited mammal traps
  - whale populations recovered after whaling
  - trawl codend escape and capture probability
  - longline catchability in a stock assessment
  - "scarcity of hooks"
- **v2 retrieved 0 of 12.**
- **Probes neither version retrieved:** a "Fisher's exact test … success rate" clinical sentence, tag retention, and whales struck by ships. v2 still handles these safely, but they must stay in mind for any later edits.

### 7d. Hit rate, and how far to trust it

- **v2:** 26 of 27 benchmarks (96%) under both keyword readings. The only miss is Bliege Bird 2001. Its verified fragments never put spearfishing or turtle hunting within 10 words of an outcome word. It is probably retrieved by HT through `hunter*` near return rate, but that is not confirmed. Adding `inefficien*` to clause 13 would not fix it on the fragments available.
- **v1:** 18 of 27 (67%) with keywords joined, 17 of 27 with strict keywords.

Why these numbers are approximate:

1. **No full abstracts.** Most records were tested on the title, the author keywords and one to three verbatim fragments the page reader returned. The fragments were extracted around the target words, which inflates matches. Missing abstract text deflates them.
2. **Six records were tested on the title alone:** Askey, Althoff, Harris, Stewart, Sbragaglia and Kuparinen. Lepine, Bursell and Trahan were tested on title plus keywords.
3. **The checker approximates WoS.**
   - It splits words on hyphens and slashes.
   - It applies only light plural lemmatization.
   - It counts NEAR/n as at most n intervening words.
   - It ignores stop-word handling and Keywords Plus.
4. **The test set is development data.** Several v2 terms were chosen after reading these same papers, for example `"bite-shortened hook*"` for Harris, `"hooking depth"` for Althoff and `"hook style*"` for Stewart. The 96% is therefore optimistic; it is not an independent recall estimate. The held-back set and the protocol in strategy document section 12 still apply.

---

## 8. Next steps in Web of Science

1. Run each of the 15 clauses alone and record the counts, as for HT. Any clause over about 3,000 should be sampled (20 to 30 records) and tightened in the order given in section 6.
2. Run the DOI regression search below with `AND` against the full v2 string. Every record that WoS holds should come back. Records that WoS does not index (the NAMMCO paper, possibly Harris in *Fisheries*, Mitchell and Reeves if pre-1980s *Arctic* is not covered) count as "not indexed", not as search failures.

```
DO=(10.1080/02755947.2015.1120833 OR 10.1577/M06-035.1 OR 10.1080/02755947.2011.572788 OR 10.14430/arctic1310 OR 10.1093/icesjms/fsaa205 OR 10.1577/M03-108.1 OR 10.7717/peerj.4744 OR 10.1016/j.fishres.2022.106558 OR 10.1002/tafs.10103 OR 10.1071/MF08362 OR 10.1016/j.fishres.2020.105502 OR 10.1002/fsh.10608 OR 10.1111/faf.12219 OR 10.1371/journal.pone.0173989 OR 10.1002/aqc.614 OR 10.1016/j.fishres.2021.106056 OR 10.1093/icesjms/fsx001 OR 10.1016/j.fishres.2024.107227 OR 10.1139/cjfas-2023-0004 OR 10.1111/j.1365-2664.2009.01673.x OR 10.14430/arctic1657 OR 10.1007/s002650100338 OR 10.1093/icesjms/fsy059 OR 10.3389/fmars.2022.891246)
```

Negative test (must return 0 when combined with v2 using `AND`):

```
DO=(10.1016/j.fishres.2004.08.002 OR 10.1139/cjfas-58-9-1760 OR 10.1016/j.tree.2004.09.004 OR 10.1098/rspb.2016.1671 OR 10.1016/j.jembe.2018.08.008 OR 10.1111/j.1748-7692.2001.tb01002.x)
```

3. Run v2 with and without `bycatch` in the title exclusion, and skim the records that the exclusion alone removes.
4. For clause 3, compare `TS=` with title, abstract and author-keyword fields to see how much Keywords Plus adds.
5. **Grey literature.** Much struck-and-lost data for beluga, narwhal, bowhead and seals sits in IWC Scientific Committee papers, NAMMCO Scientific Publications, DFO CSAS research documents and NOAA *Marine Fisheries Review*. WoS will not hold most of it. Plan a short supplementary search there (and record it for PRISMA-S) instead of loosening the string.
6. Move the nine mis-tagged rows to the NA known list, and remove the duplicate rows in `known_HA.tsv`.
