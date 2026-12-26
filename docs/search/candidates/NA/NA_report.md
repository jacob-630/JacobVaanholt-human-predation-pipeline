# NA module (natural predators, aquatic): search string review and v4 proposal

Prepared 2 December 2026. Nothing in the git repository was edited. Working files are in `scratchpad/na/`.

**Built on shared core v4.** Partway through this work the NT agent rewrote the shared natural-predator core as v4 (`scratchpad/nt/wos_layout.md`). NA v4 below is built on that core and leaves it unchanged. Everything aquatic-specific sits in NA-only sets. Section 3 records what I found wrong with core v3, and section 4 shows how core v4 already fixes most of it.

Files:

| File | Contents |
| :-- | :-- |
| `na/NA_v4_wos_layout.md` | Web of Science search-history layout, sets #1 to #14. Paste each set in order. |
| `na/NA_v4_full_query.txt` | The same search as one Advanced Search string. It is about 12,800 characters, so check it against the WoS length limit; if it is too long, use the set layout. |
| `na/NA_v4_scopus.txt` | Scopus translation (TITLE-ABS-KEY, W/n, AND NOT). |
| `na/na_v4_parts.py`, `na/run4.py`, `na/wosq.py`, `na/data*.txt`, `na/neg1.txt` | The approximate checker, the term-position data for each benchmark, and the results (`results_v4.txt`). |

## 1. Known studies resolved

Each item was checked against OpenAlex: title, DOI, year and authors.

| Known-list label | Resolved record | DOI | Module |
| :-- | :-- | :-- | :-- |
| Kingfisher 2013 | Vilches, Arizaga, Salvo, Miranda (2013). An experimental evaluation of the influence of water depth and bottom color on the Common kingfisher's foraging performance. *Behavioural Processes*. | 10.1016/j.beproc.2013.04.012 | NA |
| Sea lions and striped marlin 2023 (no DOI in list) | Hansen, Kurvers, Licht, Häge, Pacher, Dhellemmes, Trillmich, Elorriaga-Verplancken, Krause (2023). California sea lions interfere with striped marlin hunting behaviour in multi-species predator aggregations. *Phil Trans R Soc B*. | 10.1098/rstb.2022.0103 | NA |
| King penguin 2025, also "Uesaka 2025" | Uesaka, Bost, Sato, Sakamoto (2025). Deep-sea ascending predation by king penguin and its prey reaction observed by animal-borne video camera. *Ecology*. | 10.1002/ecy.70117 | NA |
| Australian fur seals 2016 | Volpov, Rosen, Hoskins, Lourie, Dorville, Baylis, Wheatley, Marshall, Abernathy, Semmens, Hindell, Arnould (2016). Dive characteristics can predict foraging success in Australian fur seals (*Arctocephalus pusillus doriferus*) as validated by animal-borne video. *Biology Open*. | 10.1242/bio.016659 | NA |
| Cormorants 2006 | Do cormorants injure fish without eating them? An underwater video study. *Marine Biology* (2006). Authors not verified. | 10.1007/s00227-005-0130-2 | NA |
| Australasian gannets "2025" | **The year is 2020, not 2025.** Cansse, Fauchet, Wells, Arnould (2020). Factors influencing prey capture success and profitability in Australasian gannets (*Morus serrator*). *Biology Open*. | 10.1242/bio.047514 | NA |
| Cape gannet 2016 | How to capture fish in a school? Effect of successive predator attacks on seabird feeding success. *J Anim Ecol* (2016). First author Thiebault: from memory, not fetched. | 10.1111/1365-2656.12455 | NA |
| Killer whale and minke 2006 | Killer whale attacks on minke whales: prey capture and antipredator tactics. *Marine Mammal Science*. First author Ford: from memory. The DOI suffix is 2005; the student lists 2006, so check which year to cite. | 10.1111/j.1748-7692.2005.tb01254.x | NA |
| White sharks 2005 | Predatory behaviour of white sharks (*Carcharodon carcharias*) at Seal Island, South Africa. *J Mar Biol Assoc UK* (2005). First author Martin: from memory. | 10.1017/S002531540501218X | NA |
| Herbert-Read 2016 (also in the HA list) | Proto-cooperation: group hunting sailfish improve hunting success by alternating attacks on grouping prey. *Proc R Soc B* (2016). | 10.1098/rspb.2016.1671 | **NA**; it is mis-tagged as HA |
| McLaughlin 2000 (also in HA) | McLaughlin, Grant, Noakes (2000). Living with failure: the prey capture success of young brook charr in streams. *Ecology of Freshwater Fish*. Note: the prey were probably drifting invertebrates, so check eligibility. | 10.1034/j.1600-0633.2000.90109.x | NA |
| Peterson 2022 (also in HA) | Peterson, McHenry (2022). The persistent-predation strategy of the red lionfish (*Pterois volitans*). *Proc R Soc B*. | 10.1098/rspb.2022.1085 | NA |
| Reimchen 1994 | Reimchen TE (1994). Predators and evolution in threespine stickleback. Pp. 240–273 in Bell & Foster (eds), *The Evolution of the Threespine Stickleback*, Oxford University Press. Source: Reimchen lab publication list. | none | Book chapter, probably not in the WoS Core Collection, so no string can find it. Hand-search it. |
| Heithaus 2001 (HA list, "heithaus2001", "Heithau et al.") | Heithaus MR (2001). Shark attacks on bottlenose dolphins (*Tursiops aduncus*) in Shark Bay, Western Australia: attack rate, bite scar frequencies, and attack seasonality. *Marine Mammal Science*. | 10.1111/j.1748-7692.2001.tb01002.x | **NA** (shark predation) |
| Sprogis 2018 (HA) | Sprogis, King, Bejder, Loneragan (2018). Frequency and temporal trends of shark predation attempts on bottlenose dolphins (*Tursiops aduncus*) in temperate Australian waters. *J Exp Mar Biol Ecol*. | 10.1016/j.jembe.2018.08.008 | **NA** |
| Marshall & Bennett 2010 (HA) | Marshall, Bennett (2010). The frequency and effect of shark-inflicted bite injuries to the reef manta ray *Manta alfredi*. *African J Marine Science*. | 10.2989/1814232X.2010.538152 | **NA** |
| Smith 2017 (HA, "smith2017") | Smith, Allen, Bejder, Brown (2017 online; 2018 issue). Shark bite injuries on three inshore dolphin species in tropical northwestern Australia. *Marine Mammal Science*. | 10.1111/mms.12435 | **NA**; my inference, since the HA row gives only "bottlenose dolphin, proportion wounded" |
| Bansemer & Bennett (HA) | Bansemer, Bennett (2010). Retained fishing gear and associated injuries in the east Australian grey nurse sharks (*Carcharias taurus*): implications for population recovery. *Marine and Freshwater Research* 61: 97–103. Source: CSIRO page. | not captured | **Stays in HA**: the injuries are from fishing gear, not predators |

**Updated NA DOI regression search.** All of these are verified, except that the cormorant DOI was checked but its authors were not.

```
DO=(10.1016/j.beproc.2013.04.012 OR 10.1098/rstb.2022.0103 OR 10.1002/ecy.70117 OR 10.1242/bio.016659 OR 10.1007/s00227-005-0130-2 OR 10.1242/bio.047514 OR 10.1111/1365-2656.12455 OR 10.1111/j.1748-7692.2005.tb01254.x OR 10.1017/S002531540501218X OR 10.1098/rspb.2016.1671 OR 10.1034/j.1600-0633.2000.90109.x OR 10.1098/rspb.2022.1085 OR 10.1111/j.1748-7692.2001.tb01002.x OR 10.1016/j.jembe.2018.08.008 OR 10.2989/1814232X.2010.538152 OR 10.1111/mms.12435)
```

## 2. Vocabulary harvested (aquatic)

These terms come from the abstracts I indexed (sections 5 and 6) and the titles of the verified papers.

- **Prey-capture proxies in biologging.** "prey capture attempts" (Viviant 2010; Volpov 2016: "attempted prey capture events"), "prey captures" (Watanabe & Takahashi 2013), "head movement" or head acceleration as a proxy of "prey encounter rate" (Kokubun 2011), "animal-borne video", "animal-borne imaging", "camera", "accelerometers", "head-mounted". From domain knowledge, not re-checked here: PrCA, "head jerk", "jaw movement", "mandible acceleration", "feeding event".
- **Per-dive and per-encounter success.** "foraging success" with "dive", "successful/unsuccessful dives", "prey capture success" with "profitability" (Cansse 2020), "feeding success" with "plunge" and "underwater pursuit" (Cape gannet 2016), "foraging performance" (kingfisher), "catch rate" and "fish per" (otters: Llinares et al. 2019).
- **Attack outcomes.** "predatory success rate", "successful/unsuccessful" predatory "strikes" (white shark), "strike success", "pursuit" (lionfish), "attack and capture rates" (marlin), "attacks" injuring prey, and "hunting efficiency (prey caught per unit time)" (sailfish).
- **School predation.** "schooling prey", "fish schools", "successive attacks", "slash" with the bill (Domenici 2014).
- **Marine mammal predators.** "killer whale attacks", "pursuits", "killed", "wave-washing" with "successful" attacks (Pitman & Durban), and "group-hunting" with "fish capture rates" (Gazda 2005).
- **Injury and loss.** "shark-inflicted bite injuries", "bite scar frequencies", "shark bites" with "prevalence", "predation attempts", "unsuccessful" attacks, and "injure fish without eating them".

## 3. Critique of core v3 plus the NA v3 wrapper

**Clauses likely to produce very large counts (v3).**

1. **C13, `(attack OR attacks) NEAR/10 (predation OR predator*)`.** This matches the whole anti-predator and escape-response literature: fish fast-starts, tadpoles, reef fish, and tritrophic plant–herbivore "attack" papers. It is the single biggest risk. Core v4 drops it. In NA, only the marlin paper relied on it, and that paper is now covered by add-on clauses A3, A5 and A7.
2. **C4, "capture rate*" and "capture probabilit*" near hunt or dive words.** These match camera-trap capture rates in hunted areas and mark–recapture studies. Core v4 removes "capture rate*". NA's A3 puts "capture rate*" back only within 5 words of predator*, predatory or piscivor*.
3. **C12, bare "encounter rate*" near capture*.** This matches larval-fish and plankton encounter–capture models and fisheries gear models. Core v4 drops the bare form.
4. **C5, "prey capture" near success or attempt.** This matches fish suction-feeding biomechanics, much of it on invertebrate prey. Core v4 narrows the distance to NEAR/5. It is still a volume source in NA; tighten it second if needed.
5. **The bare word `fish` in the aquatic AND.** This is **not** an explosion risk. It is a filter applied after the core, so it only keeps records the core has already found. Its cost is admitting terrestrial core records that mention fish, for example bears and salmon, which are arguably NA anyway and are deduplicated across modules. Keep it.
6. **Larval-fish lab experiments.** Most are removed by "copepod*" or "zooplankton" in the title (negative N1). Core v4 has dropped "larva*" from the title exclusion, because it removed tadpoles and fish larvae that are legitimate vertebrate prey. Larval-fish feeding papers without copepod or zooplankton in the title will reach screening; ASReview should learn to drop them quickly.
7. **Krill and squid biologging.** Penguin and seal accelerometer papers on krill (Watanabe 2013, Kokubun 2011) **will** be retrieved by NA v4, by design: the vocabulary is identical and invertebrate prey is screened out by the eligibility rule. An optional, guarded title exclusion (#13) is provided. Following the NT note, it does **not** exclude squid or cephalopods.

**Clauses that missed benchmarks (v3).**

- **The aquatic AND in v3 dropped Nifong et al. 2014 (alligator, animal-borne imaging).** The core matched it on "prey-capture success", but the record has no word from the v3 aquatic list: it says alligator, estuarine and coastal, never fish. This confirms the concern about crocodilian and otter papers. v4 adds crocodilians, otters, seals, penguins and the other taxa, plus habitat words (coastal, estuar*, freshwater, lake, river, stream, pond, reservoir, wetland, aquatic).
- **v3 missed Domenici 2014 (sailfish).** Its wording is "capture schooling prey" and "attack", and it never says predator. Add-on A5 now covers it.
- **v3 missed Llinares 2019 (otters).** Its wording is "foraging success", "catch rate" and "fish per". Add-on A2 (success near otter*) and title set #7 now cover it.
- **v3 missed Gazda 2005 (dolphins).** Its wording is "group hunting" and "fish capture rates", which are far apart in the abstract. Add-on A8 ("group hunt*" standalone, under the aquatic filter) now covers it.
- **v3 missed Kokubun 2011 (krill).** Its wording is "head movement" and "prey encounter rate". Add-on A1 now covers it.
- **v3 relied on "foraging performance" for the kingfisher paper.** Core v4 dropped "foraging performance", so it is restored inside A2, anchored to kingfisher and other diving or wading birds.
- **Hammerschlag et al. 2006 has no abstract available to me.** Its title ("predator–prey interactions between white sharks ... and Cape fur seals") only matches through the new aquatic title clause #7.

**WoS syntax pitfalls.**

- **Whether WoS counts the same word for both sides of a NEAR is uncertain.** In v3 C5, `"prey capture attempt*" NEAR/10 attempt*` may only match if "attempt" appears twice. Put unambiguous phrases on their own, as core v4 and A1 now do.
- **WoS lemmatizes plurals, but not reliably verb forms.** List attack, attacks, attacked and attacking explicitly, as core v4 does, or use attack*.
- **Do not put a wildcard on the "kill" stem next to "killer whale".** In A7 the kill forms are listed explicitly, because kill* would match the word "killer" inside the anchor itself.
- **Watch for terms that clash with ordinary words.** `tern OR terns` is safe; `shag` is low risk. `seal OR seals` can mean an engineering seal, but the core must match first, so the risk is low. `bass` and `pike` are kept out of the context sets because they bring in angling papers.
- **Check how WoS treats hyphenated quoted terms.** I believe "head-jerk*" and "animal-borne" also match the spaced form, but quoting both forms (as here) is the safe way.
- **WoS precedence is NEAR > NOT > AND > OR.** In `X AND #10 NOT #11`, the NOT binds first. The result is the same, but write the parentheses as given.
- **The shared core title clause matches "lions" inside "sea lions"** (marlin paper, K2). This is harmless for NA, but NT should know that its "lion OR lions" will pick up sea lion titles. NT's title exclusion has no "sea", so check that NT is not reporting K2 as a hit.

## 4. NA v4

### Structure, and what changed in the core versus what is NA-only

- **Shared core v4 (NT agent's version, unchanged by me):** sets #1, #3, #4, #6 and #8 below. These correspond to core v4 sets #1, #2, #3, #5 and #6 in `nt/wos_layout.md`.
  - The core changes I would have proposed to v3 are mostly already in core v4: drop C13, drop "capture rate*", narrow "encounter rate*", and make "prey capture attempt*" standalone.
  - I also wanted an ambush clause. Core v4 covers ambush* inside its stage-word unit.
  - **I propose no further changes to the shared core.**
- **NA-only additions:**
  - #2: aquatic taxon context. Core v4's context-dependent units (#4) count only with a predation word or terrestrial taxon (#1); NA also accepts an aquatic taxon.
  - #7: aquatic title clause, the counterpart of the terrestrial title clause.
  - #9: NA add-on block, clauses A1 to A8.
  - #10: aquatic context filter, much expanded from v3.
  - #11: title exclusion. It is the v3 invertebrate list plus core v4's additions, **minus `larva*`**. It does not exclude cephalopods or squid, as the NT note asks.
  - #13 (optional): a guarded krill and zooplankton title exclusion.

### WoS search-history layout

Run the sets in this order. The full text of #1, #3, #4, #6 and #8 is in `na/NA_v4_wos_layout.md`; they are identical to the corresponding core v4 sets.

```
#1   TS=(prey OR predator* OR predation OR ... OR crocodil* OR alligator*)        [core v4 #1, context K]
#2   TS=(shark* OR whale* OR orca OR orcas OR cetacean* OR dolphin* OR porpoise* OR pinniped* OR seal OR seals OR "sea lion*" OR walrus* OR otter* OR penguin* OR seabird* OR waterbird* OR gannet* OR booby OR boobies OR cormorant* OR shag OR shags OR kingfisher* OR tern OR terns OR pelican* OR heron* OR egret* OR osprey* OR loon OR loons OR grebe* OR merganser* OR auk OR auks OR puffin* OR murre* OR guillemot* OR piscivor* OR "predatory fish*" OR sailfish* OR marlin* OR billfish* OR tuna OR barracuda* OR lionfish OR crocodil* OR alligator* OR caiman* OR gharial*)
#3   [core v4 #2: direct clauses C1 C2 C3 C6 C9 C11-C15]
#4   [core v4 #3: stage units C4 C5 C7 C8 C10]
#5   #4 AND (#1 OR #2)
#6   [core v4 #5: terrestrial title clause]
#7   TI=(("hunting behavio*" OR "hunting ecology" OR "hunting tactic*" OR "hunting strateg*" OR "hunting technique*" OR "hunting method*" OR "foraging behavio*" OR "foraging tactic*" OR "foraging strateg*" OR "foraging success" OR "foraging efficiency" OR "feeding success" OR "predatory behavio*" OR "predator-prey interaction*" OR "cooperative hunting" OR "group hunting" OR "social hunting") NEAR/10 (<same taxon list as #2>))
#8   [core v4 #6: metaheuristic exclusion]
#9   NA add-on block A1-A8 (below)
#10  aquatic context filter (below)
#11  TI=(insect* OR arthropod* OR spider* OR arachnid* OR beetle* OR wasp* OR mantis OR mantid* OR ladybird* OR parasitoid* OR nematode* OR mite OR mites OR copepod* OR zooplankton OR dragonfl* OR damselfl* OR hoverfl* OR lacewing* OR ant OR ants OR scorpion* OR mosquito* OR aphid* OR drosophila OR bacteri* OR protist* OR ciliate* OR fossil* OR palaeo* OR paleo* OR dinosaur*)
#12  ((#3 OR #5 OR #6 OR #7 OR #9) NOT #8) AND #10 NOT #11                          <- NA v4
#13  TI=(krill OR euphausiid* OR jellyfish* OR gelatinous OR zooplankton OR mysid*) NOT TI=(fish OR fishes OR vertebrate* OR seal OR seals OR seabird* OR penguin*)   [optional]
#14  #12 NOT #13                                                                  [optional]
```

**#9, the NA add-on block, in HT v3 layout:**

```
TS=(
(("prey captur*" OR "capture attempt*" OR "capture event*" OR "feeding attempt*" OR "feeding event*" OR "foraging attempt*" OR "foraging event*" OR "prey encounter*" OR "catch attempt*" OR "head jerk*" OR "head-jerk*" OR "head strike*" OR "jaw movement*" OR "jaw opening*" OR "mouth opening*" OR "mandible accelerat*" OR "mandible movement*" OR PrCA OR PrCAs OR "foraging success" OR "feeding success") NEAR/15 ("animal-borne" OR "animal borne" OR accelerometer* OR accelerometry OR acceleration OR biologg* OR "bio-logg*" OR "data logger*" OR "video logger*" OR "camera logger*" OR "video camera*" OR "underwater video*" OR "underwater camera*" OR "head-mounted"))
OR
(("foraging success" OR "feeding success" OR "foraging performance" OR "capture success" OR "catch success" OR "fishing success" OR "fishing efficiency" OR "diving success" OR "dive success" OR "successful dive*" OR "unsuccessful dive*" OR "prey per dive" OR "fish per dive" OR "captures per dive" OR "catch per dive" OR "catch rate*" OR "capture rate*") NEAR/10 (dive OR dives OR diving OR plunge* OR penguin* OR cormorant* OR shag OR shags OR gannet* OR booby OR boobies OR tern OR terns OR kingfisher* OR pelican* OR heron* OR egret* OR osprey* OR loon OR loons OR grebe* OR otter* OR piscivor* OR seal OR seals OR "sea lion*"))
OR
(("attack rate*" OR "attack frequenc*" OR "capture rate*" OR "strike rate*") NEAR/5 (predator* OR predatory OR piscivor*))
OR
(("strike success" OR "strike efficiency" OR "successful strike*" OR "unsuccessful strike*" OR "successful attack*" OR "unsuccessful attack*" OR "failed attack*" OR "failed strike*" OR "capture success") NEAR/10 (<taxon list of #2>))
OR
((attack* OR strike* OR slash* OR "tail slap*" OR "tail-slap*" OR captur*) NEAR/5 ("schooling prey" OR "schooling fish" OR "fish school*" OR "prey school*" OR "bait ball*" OR "fish shoal*" OR "prey shoal*" OR "shoaling prey" OR "shoaling fish"))
OR
(("shark-inflicted" OR "shark inflicted" OR "shark bite*" OR "shark-bite*" OR "bite scar*" OR "bite mark*" OR "tooth rake*" OR "rake mark*" OR "predator-inflicted" OR "predator inflicted") NEAR/10 (dolphin* OR porpoise* OR whale* OR cetacean* OR seal OR seals OR "sea lion*" OR pinniped* OR dugong* OR manatee* OR turtle* OR ray OR rays OR manta* OR seabird* OR penguin* OR "predation attempt*" OR frequenc* OR prevalence))
OR
(("killer whale*" OR orca OR orcas OR "leopard seal*" OR "sea lion*" OR "fur seal*") NEAR/10 (attack* OR hunt OR hunts OR hunting OR kill OR kills OR killed OR killing OR "predation event*" OR "wave-wash*" OR "wave wash*"))
OR
("cooperative hunt*" OR "group hunt*" OR "coordinated hunt*" OR "collective hunt*" OR "social hunt*" OR "cooperative forag*" OR "strand feeding" OR "strand-feeding" OR "mud-ring*" OR "mud ring*" OR "carousel feeding")
)
```

In A4, `<taxon list of #2>` stands for the taxon list in set #2. The full file has it written out in place.

**#10, the aquatic context filter:**

```
TS=(dive OR dives OR diving OR underwater OR plunge* OR pelagic OR marine OR ocean* OR sea OR seas OR reef* OR coastal OR estuar* OR intertidal OR lagoon* OR aquatic OR freshwater OR lake OR lakes OR river OR rivers OR stream OR streams OR pond OR ponds OR reservoir* OR wetland* OR <taxon list of #2> OR fish OR fishes OR "fish-eating" OR "bait ball*" OR tadpole*)
```

The single-string version is in `na/NA_v4_full_query.txt`. The Scopus version is in `na/NA_v4_scopus.txt`: TS becomes TITLE-ABS-KEY, TI becomes TITLE, NEAR/n becomes W/n, and NOT becomes AND NOT. Scopus also matches hyphenated and spaced forms with quoted phrases; keep the wildcards inside the quotes. In Scopus, AND NOT has the lowest precedence, so keep the outer parentheses exactly as written.

### Clause table (NA-only parts)

"Benchmarks hit" means hits in the approximate check (section 6). "Sole" means no other part of the string retrieved that benchmark.

| Part | Purpose | Benchmarks hit | Volume risk | Cut first? |
| :-- | :-- | :-- | :-- | :-- |
| #2 in #5 | Lets the core stage units (attack, chase or strike near success or kill) count with an aquatic predator name | none sole (the benchmarks also carry #1 words) | Medium. Taxon names plus an attack-near-success unit bring some fisheries and anti-predator papers. | Fourth: drop the bird names, which A2 also covers. |
| #7 aquatic title clause | Titles about the hunting, foraging or predator–prey behaviour of an aquatic predator | Hammerschlag 2006 (**sole**), plus marlin, fur seal, gannet, white shark, sailfish, otters, dolphins, killer whale | Medium-high. "foraging behavio*" near seabird or penguin is a large seabird-ecology literature. | **First:** remove "foraging behavio*", "foraging strateg*" and "foraging tactic*". Keep "predator-prey interaction*" and the hunting and success phrases. |
| A1 biologging proxies | Prey capture attempts, head jerks, jaw movements and feeding events from loggers or cameras | Kokubun 2011 (**sole**), fur seals 2016, Watanabe 2013, Viviant 2010 | Medium. Krill and squid biologging is noise; it is screened out or removed by #13. | Third: drop "feeding event*", "mouth opening*" and acceleration (keep accelerometer*). |
| A2 per-dive and fishing success | Success per dive and fishing success of diving or wading birds, otters, pinnipeds and piscivores | kingfisher (**sole**, title), otters (with #7), fur seals, gannets ×2, Watanabe | **High.** "foraging success" near seabird or penguin often means colony or breeding-level success. "catch rate*" near seal or otter can pick up fisheries interactions. | **Second:** drop "catch rate*", "capture rate*" and the seal or sea-lion anchors. |
| A3 attack or capture rate near predator | Marlin- and shark-type attack-rate studies | marlin | Low-medium, mainly terrestrial camera-trap papers that the aquatic filter removes | Keep |
| A4 strike or attack outcome near taxon | Strike success of named aquatic predators | gannets, lionfish, killer whale | Low-medium. The trout, pike and bass anchors were removed because they bring in angling papers. | Keep |
| A5 attacks on schools | Sailfish, marlin, tuna and seabird attacks on schools and bait balls | Domenici 2014 (**sole**), marlin | Medium: the fish-schooling literature written from the prey's side | Keep |
| A6 predator-inflicted injuries | Shark-bite and tooth-rake scars on marine vertebrates (the loss stage) | Heithaus, Marshall & Bennett, Smith (each also hit by core C13) | Low-medium. Human shark-bite medicine is mostly removed by the taxon anchors. | Keep |
| A7 marine-mammal predators | Killer whale, leopard seal and sea lion attacks | killer whale and minke, pack-ice killer whales, marlin | Medium. "fur seal* NEAR hunting" picks up human sealing (HA overlap, deduplicated). | Drop "fur seal*" if noisy |
| A8 group or cooperative hunting | Dolphin, sailfish and killer whale group hunts | Gazda 2005 (**sole**), sailfish, pack-ice killer whales | Medium. Under the aquatic filter: group-hunting fish, dolphins, cetaceans and some lab studies. | Fifth: anchor it to the #2 taxa with NEAR/15 |
| #10 aquatic filter | Restricts the result to aquatic papers | Rescued the alligator paper, which v3 lost | It only filters, so it cannot add volume. Each extra word lets more terrestrial core hits through: lake, river and stream let in, for example, wolves at rivers. | If NT overlap is large, drop lake*, river* and stream* |
| #11 title exclusion | Invertebrate and fossil titles | removed N1 (larval herring) | none | Keep; do not re-add larva* |

**Tightening order if NA v4 is too large:**

1. Narrow #7 to hunting and success phrases.
2. Drop "catch rate*" and "capture rate*" from A2.
3. Narrow A1.
4. Apply #13 after checking it.
5. Anchor A8.
6. Reduce NEAR/15 to NEAR/10 in A1.

Run each set alone first and record its count. A2 and #7 are the ones to watch.

## 5. Benchmarks (verified) and negative tests

Under "Status": K means the paper is in the student's known lists; B means it is a new benchmark I added. "TI+AB" means the check used the title and abstract; "TI only" means no abstract was available.

| # | Citation (verified via OpenAlex; first-author names marked "memory" were not fetched) | DOI | Status | Data | NA v3 | NA v4 | Parts of v4 that hit |
| --: | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 | Vilches et al. 2013, kingfisher foraging performance | 10.1016/j.beproc.2013.04.012 | K | TI only | miss* | HIT | A2 |
| 2 | Hansen et al. 2023, sea lions and striped marlin | 10.1098/rstb.2022.0103 | K | TI+AB | hit | HIT | core TI clause ("lions"), #7, A3, A5, A7 |
| 3 | Uesaka et al. 2025, king penguin video | 10.1002/ecy.70117 | K | TI only | hit | HIT | core C10 (animal-borne near predation) |
| 4 | Volpov et al. 2016, fur seals | 10.1242/bio.016659 | K | TI+AB | hit | HIT | C3, C11, C10, #7, A1, A2 |
| 5 | Cormorants injure fish without eating them (2006) | 10.1007/s00227-005-0130-2 | K | TI only | hit | HIT | C14 |
| 6 | Cansse et al. 2020, Australasian gannets | 10.1242/bio.047514 | K | TI+AB | hit | HIT | C1, C2, C11, C4, C5, C10, A2, A4 |
| 7 | (Thiebault, memory) 2016, Cape gannets and schools | 10.1111/1365-2656.12455 | K | TI+AB | hit | HIT | C1, C3, C12, C4, #7, A2 |
| 8 | (Ford, memory) 2005, killer whales and minke whales | 10.1111/j.1748-7692.2005.tb01254.x | K | TI+AB | hit | HIT | C1, C4, A7 |
| 9 | (Martin, memory) 2005, white sharks at Seal Island | 10.1017/S002531540501218X | K | TI+AB | hit | HIT | C1, C13, C4, C8, #7 |
| 10 | Herbert-Read et al. 2016, sailfish proto-cooperation | 10.1098/rspb.2016.1671 | K (also in the HA list) | TI+AB | hit | HIT | C1, C4, C8, #7, A8 |
| 11 | McLaughlin, Grant, Noakes 2000, brook charr | 10.1034/j.1600-0633.2000.90109.x | K | TI+AB | hit | HIT | C1, C2, C11 |
| 12 | Peterson & McHenry 2022, lionfish | 10.1098/rspb.2022.1085 | K | TI+AB | hit | HIT | C2, C4, A4 |
| 13 | Heithaus 2001, shark attacks on dolphins | 10.1111/j.1748-7692.2001.tb01002.x | K (HA list) | TI+AB | hit | HIT | C13, C4, A6 |
| 14 | Sprogis et al. 2018, shark predation attempts on dolphins | 10.1016/j.jembe.2018.08.008 | K (HA list) | TI only | hit | HIT | C1 ("predation attempt*") |
| 15 | Marshall & Bennett 2010, manta ray bite injuries | 10.2989/1814232X.2010.538152 | K (HA list) | TI+AB | hit | HIT | C13, A6 |
| 16 | Smith et al. 2017, shark bites on inshore dolphins | 10.1111/mms.12435 | K (HA list) | TI+AB | hit | HIT | C13, A6 |
| 17 | Domenici et al. 2014, how sailfish use their bills to capture schooling prey, *Proc R Soc B* | 10.1098/rspb.2014.0444 | B | TI+AB | **miss** | HIT | A5 |
| 18 | Watanabe & Takahashi 2013, animal-borne video and accelerometers, *PNAS* (prey mainly krill: edge case) | 10.1073/pnas.1216244110 | B | TI+AB | hit | HIT | C3, C10, A1, A2 |
| 19 | Viviant, Trites, Rosen, Monestiez, Guinet 2010, prey capture attempts in Steller sea lions, *Polar Biology* | 10.1007/s00300-009-0750-y | B | TI only | hit | HIT | C11, C10, A1 |
| 20 | Nifong et al. 2014, animal-borne imaging of American alligator, *PLoS ONE* | 10.1371/journal.pone.0083953 | B | TI+AB | **miss (dropped by the aquatic filter)** | HIT | C1, C2, C11, C4 |
| 21 | Llinares, Martínez-Abraín, Veiga 2019, foraging efficiency of Eurasian otters in a reservoir, *Wildlife Biology* | 10.2981/wlb.00589 | B | TI+AB | **miss** | HIT | #7, A2 |
| 22 | Hammerschlag, Martin, Fallows 2006, white shark and Cape fur seal interactions, *Environ Biol Fishes* | 10.1007/s10641-006-9038-z | B | TI only | **miss** | HIT | #7 only (fragile) |
| 23 | Gazda et al. 2005, group-hunting bottlenose dolphins at Cedar Key, *Proc R Soc B* | 10.1098/rspb.2004.2937 | B | TI+AB | **miss** | HIT | A8 only (fragile) |
| 24 | Pitman & Durban, pack-ice killer whales, *Marine Mammal Science* (online 2011) | 10.1111/j.1748-7692.2010.00453.x | B | TI+AB | hit | HIT | C4, #7, A4, A7, A8 |
| 25 | Kokubun et al. 2011, penguin head movement as a proxy of prey encounter rate, *J Exp Biol* (krill prey: vocabulary and edge case) | 10.1242/jeb.058263 | B | TI+AB | **miss** | HIT | A1 only |

\* The v3 kingfisher result is from the title only. With its abstract in WoS, v3 would probably have hit through "foraging performance" near dive or attack.

In the "Parts" column, C numbers are core v4 clause numbers; #7 is the aquatic title clause; A1 to A8 are the add-on clauses.

Not tested because I could not get the abstract or the budget ran out (these are candidates, not verified benchmarks): Orians 1969 (brown pelican age and hunting success), Dunn 1973 (terns and wind speed), Reimchen 1991 (*Copeia*, trout foraging failures; this one is listed on the Reimchen lab page), a largemouth bass or pike strike-success paper, and Volpov et al. 2015 (*PLoS ONE*, fur seal prey captures; title confirmed via the PMC listing).

**Negative tests.** None of these is retrieved by NA v3 or NA v4.

| # | Record | DOI | Why it must not be retrieved | Result |
| --: | :-- | :-- | :-- | :-- |
| N1 | Munk & Kiørboe 1985. Feeding behaviour and swimming activity of larval herring (*Clupea harengus*) in relation to density of copepod nauplii. *MEPS*. | 10.3354/meps024015 | Larval fish lab feeding on copepods | not retrieved (no clause matched; the title exclusion also removes it) |
| N2 | Casaux, Favero, Coria, Silva 1997. Diet of the Imperial Cormorant *Phalacrocorax atriceps*: comparison of pellets and stomach contents. *Marine Ornithology* 25. | 10.5038/2074-1235.25.1.373 | Seabird diet from stomach contents | not retrieved |
| N3 | Goldbogen et al. 2006. Kinematics of foraging dives and lunge-feeding in fin whales. *J Exp Biol*. | 10.1242/jeb.02135 | Krill lunge-feeding biologging with no success measure | not retrieved |
| N4 | Zhou et al. 2022. Comparison of nominal and standardized catch per unit effort data in quantifying habitat suitability of skipjack tuna in the equatorial Pacific Ocean. *Acta Oceanol Sin*. | 10.1007/s13131-021-1922-z | Fisheries CPUE modelling (title only) | not retrieved |

**Expected noise that will be retrieved and screened out:** krill-prey penguin biologging papers (benchmarks 18 and 25 behave like these). This is the intended trade-off.

## 6. Approximate hit rate

- **NA v3: 18 of 25** benchmarks.
  - It lost the alligator paper (aquatic filter) and the sailfish-bills, otter, white-shark 2006, dolphin, Kokubun and, probably, kingfisher papers (no clause matched).
- **Shared core v4 plus aquatic filter, without the NA-only parts: about 19 of 25.**
  - This means core v4 with only #1 as context and no #2, #7 or #9, but with the new #10 filter.
  - It still misses kingfisher, sailfish bills, otters, white shark 2006, the dolphins and Kokubun.
- **NA v4: 25 of 25.** Negatives: 0 of 4 retrieved.
  - **Tuned after seeing the paper (2 of 25):** I added "predator-prey interaction*" to #7 after Hammerschlag 2006 failed, and made A8 standalone after Gazda 2005 failed.
  - **Clauses written before I looked:** the other rescues (alligator, otters, sailfish bills, Kokubun) came from clauses written before those abstracts were fetched.
  - **Honest figure:** treat 25 of 25 as development-set recall. The independent estimate is about 23 of 23 on the untuned items, with a small sample.

How the check was done, and why it is approximate:

- **Source of the abstract text.** Abstract word positions came from OpenAlex inverted indexes, filtered by a language model to the relevant word stems. Some words were probably missed, and some hyphenated words were merged.
- **Missing abstracts.** Six benchmarks had no abstract available (Elsevier, Springer and *Ecology* records), so their result rests on the title alone.
- **Keywords.** Author keywords and Keywords Plus were not available, so the real WoS hit rate should be the same or higher.
- **Simplified WoS behaviour.** NEAR/n is treated as at most n intervening words, only plurals are lemmatized, and a NEAR does not count when both sides are the same word.
- **No record counts.** I could not run WoS, so no volume figures exist. Run the DOI regression and the per-set counts.
- **Lookup budget.** I verified 25 papers, not more, because the shared web-lookup budget ran out.

## 7. Top risks

1. **Volume from A2 and #7**, from seabird "foraging success" and "foraging behaviour" papers that are not stage-specific. Count these first and use the cut order above.
2. **Krill and squid biologging, and fish biomechanics on invertebrate prey**, will be a large share of the screening load. Decide on #13 after looking at about 100 records that only #13 removes.
3. **Two benchmarks hang on one new clause each**: Gazda 2005 on A8 and Hammerschlag 2006 on #7. Hammerschlag's real WoS abstract may well hit the core, but check both with the DOI regression.
4. **Not in WoS:** Reimchen 1994 is a book chapter. Some older journals, such as Marine Ornithology, may lack abstracts in WoS.
5. **The string is long** (about 12,800 characters as one string). Use the set layout. In Scopus, split it into three searches and combine them in the search history.
6. **Known-list hygiene:**
   - Move Herbert-Read, McLaughlin, Peterson, Uesaka, Heithaus, Sprogis, Marshall & Bennett and Smith from HA to NA.
   - Keep Bansemer & Bennett in HA.
   - Correct the Cansse year to 2020.
   - Check whether the student meant Ford et al. 2005 or 2006.
