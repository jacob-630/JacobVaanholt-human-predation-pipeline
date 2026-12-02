# NT module (natural predators, terrestrial and aerial): search string review and v4 proposal

Prepared 2 December 2026. Nothing in the git repository was changed. Working files are in
`/tmp/claude-0/-home-user/93f8bfa5-f5b9-5add-973f-63d3e0de3cba/scratchpad/nt/`. They include the approximate WoS checker (`wosq.py`), the extracted test data (`data.py`, `negs.py`), the generator for the v4 strings (`v4_parts.py`), the paste-ready strings (`wos_layout.md`, `nt_v4_full.txt`, `core_v4.txt`, `scopus.md`) and the raw test output (`results.txt`).

**How I worked, and the limits.** Crossref, OpenAlex and Europe PMC could not be reached with curl from this container (the proxy refused them). I read OpenAlex through the web-fetch tool instead, and that tool's hourly budget (shared with the other module agents) ran out several times. Abstracts were therefore read as OpenAlex inverted-index positions of the relevant word stems, not as full text. OpenAlex does not carry abstracts for most Elsevier (Animal Behaviour) and Nature papers. Those papers, and every pre-1991 paper, were tested **on title only**. Web of Science has almost no abstracts or Keywords Plus before 1991 anyway, so title-only is the realistic test for that group. For post-1991 papers it is a pessimistic lower bound. No author keywords or Keywords Plus were available for any record. Every number below comes from a local approximation and is not a Web of Science count.

---

## 1. Summary

* **v4 keeps one natural core shared with NA**. It is laid out as a search history: a context set, a set of clauses that run alone, a set of clauses that run with the context set, a title-only clause and a metaheuristic exclusion. NT then applies a revised title-only NOT.
* **Approximate recall on 31 positive test records: v3 14/31, v4 28/31.** On the 14 records with an abstract, v3 found 11 and v4 found 14. On the 17 title-only records, v3 found 3 and v4 found 14. The three v4 misses are Wilson et al. 2013 and 2018 (title-only test, since no abstract could be retrieved) and Temple 1987 (pre-1991, with no stage or success word in the title).
* **v3 misses one of its own regression DOIs.** Mech et al. 2001 (10.2307/3803048) says "hunting success rate", but the nearest prey or predator word is more than 15 words away. Its predators are called "wolves", and that word is not in v3's anchor list. This is the main structural problem with v3: every outcome phrase needs `prey`, `predator*`, `carnivor*` or `raptor*` close by. Many hunting-success papers name the animal instead ("hunting success of lions", "success of wolves hunting elk", "leopards", "wild dog pack").
* **The largest new noise source is nature-inspired optimisation algorithms.** Grey wolf optimizer, Harris hawks optimization, whale optimization and marine predators algorithm papers describe "the hunting behaviour of grey wolves ... attacking prey ... successfully". v3 clause 11 retrieves a typical sentence from such a paper. v4 removes these papers with a narrow `TS=` exclusion of metaheuristic terms.
* **Negative tests (5 real records, 1 constructed sentence):** none are retrieved by v4. The real records are a vigilance study, a wolf functional-response study, a nest-predation camera study, an adversarial machine-learning paper and the grey wolf and Harris hawks optimisation algorithm papers.

---

## 2. The known studies list (known_NT.tsv): resolution and mis-tags

"Verified" means I saw the title and DOI in OpenAlex or in a catalogue record during this session. "Title verified" means I saw the title but not the DOI.

| Row(s) in known_NT.tsv | Resolved record | Status | Module call |
| :-- | :-- | :-- | :-- |
| Aerial attack strategies of hawks hunting bats... | Brighton CH, Zusi L, McGowan KA, et al. (2021) Behavioral Ecology 32(3): 464-476 (pages from the RePEc record). doi:10.1093/beheco/araa145 | Verified | NT: correct (bats are vertebrate prey) |
| Determinants of predation success... rattlesnake | Whitford MD, Freymiller GA, Higham TE, Clark RW (2019) Functional Ecology 33: 1099-1109. doi:10.1111/1365-2435.13318 | Verified | NT |
| Discriminating predation attempt outcomes... Myotis macrodactylus | Mizuguchi Y, et al. (2022) Journal of Experimental Biology 225(7): jeb243402. doi:10.1242/jeb.243402 | Verified | **Borderline: the prey are insects.** Out of scope under the wild-vertebrate-prey rule. Keep it as a search test if useful, but screen it out or record a deliberate exception. |
| Energy cost and return for hunting in African wild dogs and cheetahs | Hubel TY, et al. (2016) Nature Communications. doi:10.1038/ncomms11034 | Verified | NT |
| Field video recordings reveal ... predatory strike success ... rattlesnakes | Clark RW, et al. (2012) Animal Behaviour. doi:10.1016/j.anbehav.2012.04.029 | Verified | NT |
| Hunting behavior and feeding ecology of Mojave rattlesnakes... | Maag DW, Francioli YZ, Shaw N, et al. (2023) Ecology and Evolution. doi:10.1002/ece3.10683 | Verified | NT |
| Leopard Ecology as Studied by Radio Tracking (1982) | Not found in OpenAlex or web search. Probably a symposium chapter (possibly Bertram 1982, Symposia of the Zoological Society of London; **unverified**). | Unresolved | NT, but probably not indexed in Web of Science. It cannot be a search test. |
| Stalk and chase... Serengeti cheetah | Hilborn A, Pettorelli N, Orme CDL, Durant SM (2012) Animal Behaviour. doi:10.1016/j.anbehav.2012.06.027 | Verified | NT |
| Using triaxial accelerometry to detect hunts and kills by African wild dogs | Redcliffe J, Creel SR, Goodheart B, et al. (2024) Frontiers in Ecology and Evolution. doi:10.3389/fevo.2024.1465094 | Verified | NT |
| Winter severity and wolf predation on a formerly wolf-free elk herd | Mech LD, et al. (2001) Journal of Wildlife Management. doi:10.2307/3803048 | Verified | NT |
| Van Orsdol 1984; VanOrsdol2008 | Van Orsdol KG (1984) Foraging behaviour and hunting success of lions in Queen Elizabeth National Park, Uganda. African Journal of Ecology 22(2). doi:10.1111/j.1365-2028.1984.tb00682.x | Verified | NT. The "2008" row is a duplicate with the wrong year. |
| Holekamp et al. 1997 | Holekamp KE, Smale L, Berg R, Cooper SM (1997) Hunting rates and hunting success in the spotted hyena (Crocuta crocuta). Journal of Zoology 242: 1-15. doi:10.1111/j.1469-7998.1997.tb02925.x | Verified | NT |
| Fuller & Kat 1993; Fuller1993 | Fuller TK, Kat PW (1993) Hunting success of African wild dogs in southwestern Kenya. Journal of Mammalogy 74: 464-467. doi:10.2307/1382403 | Verified | NT (duplicate rows) |
| Fanshawe & Fitzgibbon 1993; Fanshawe1998 | Fanshawe JH, FitzGibbon CD (1993) Factors influencing the hunting success of an African wild dog pack. Animal Behaviour. doi:10.1006/anbe.1993.1059 | Verified | NT. The "1998" row looks like a duplicate with the wrong year. |
| Creel & Creel 1995; Creel1995 | Creel S, Creel NM (1995) Communal hunting and pack size in African wild dogs, Lycaon pictus. Animal Behaviour 50. doi:10.1016/0003-3472(95)80048-4 | Verified | NT (duplicate rows) |
| Strauss & Packer 2012; Strauss2012 | Strauss MKL, Packer C (2013, online 2012) Using claw marks to study lion predation on giraffes of the Serengeti. Journal of Zoology. doi:10.1111/j.1469-7998.2012.00972.x | Verified | **NT: correct, but the label is wrong.** These are lion claw marks, which are evidence of attacks the giraffe survived, not snare wounds. Stage = loss (a failed attack). The "giraffe snare" decision in section 7 of the strategy document mixes this paper up with Muneza. |
| Muneza 2021; Muneza2021 | Not resolved. Searches found snare-wound giraffe papers (for example Kasozi H, et al. 2022, J Zool, doi:10.1111/jzo.13033, "giraffes injured by non-target poaching"), but no Muneza 2021. | Unresolved | **Mis-tagged.** Snare wounds come from human poaching, so the paper is out of scope (poaching) or at most HT. It is not NT. |
| Pedersen et al. 1999; Pedersen1999 | Pedersen VA, Linnell JDC, Andersen R, et al. (1999) Winter lynx Lynx lynx predation on semi-domestic reindeer Rangifer tarandus in northern Sweden. Wildlife Biology 5. doi:10.2981/wlb.1999.025 | Verified | NT search test. **Eligibility flag:** the prey are semi-domestic. Decide whether this passes the wild-prey rule. |
| Klinka & Reimchen 2002 | Klinka DR, Reimchen TE (2002) Nocturnal and diurnal foraging behaviour of brown bears (Ursus arctos) on a salmon stream in coastal British Columbia. Canadian Journal of Zoology 80. doi:10.1139/z02-123 | Verified | NT (terrestrial predator, fish prey). NA also retrieves it, so assign by predator realm. |
| Darimont 2003; Darimont et al 2003 | Darimont CT, Reimchen TE, Paquet PC (2003) Foraging behaviour by gray wolves on salmon streams in coastal British Columbia. Canadian Journal of Zoology 81. DOI not confirmed. | Title verified | NT (as for Klinka) |
| Mitani & Watts 1999; Mitani1999 | Mitani JC, Watts DP (1999) Demographic influences on the hunting behavior of chimpanzees. American Journal of Physical Anthropology. DOI not confirmed. | Title verified | NT |
| Eaton 1970 | Eaton RL (1970) Hunting behavior of the cheetah. Journal of Wildlife Management 34. DOI not confirmed. | Title verified | NT. Pre-1991, so title-only in Web of Science. |
| Collopy 1983 | Collopy MW (1983) Foraging behavior and success of golden eagles. The Auk 100. DOI not confirmed. | Title verified | NT. Pre-1991, title-only. |
| Hilborn et al. 2012 (stub) | Same record as the Hilborn row above | Duplicate | |
| Aebischer et al 2014 | Deer wounding by stalkers | | **Mis-tagged: HT.** The strategy document already lists it under HT. |
| Clausen2017 | Clausen et al. 2017, crippling ratio, doi:10.1016/j.ecolind.2017.05.044 | Verified (in the strategy document) | **Mis-tagged: HT** |
| Ditchkoff1998 | Bowhunting wounding of deer | | **Mis-tagged: HT** |
| Holm2012 | Barnacle geese, embedded shot or crippling | | **Mis-tagged: HT** |
| Kilpatrick2010 | Grey nurse shark (hook injuries?) | | **Mis-tagged: HA or NA** |
| Marshall2010 | Manta ray, probably shark-bite injury frequency | | **Mis-tagged: NA** |
| Reimchen 1988 | Stickleback, predator injuries | | **Mis-tagged: NA** |

In total, 6 to 8 of the 31 stub rows belong to another module or are out of scope, and about 8 rows are duplicates. Clean the list before it is used as ASReview prior knowledge.

---

## 3. Vocabulary actually used by authors

From the titles and abstract-term positions of the records above:

* **Overall success:** "hunting success" (Van Orsdol, Holekamp, Fuller & Kat, Fanshawe, Hilborn, Mech "hunting success rate", Bothma "Motherhood increases hunting success"), "predation success" (Whitford), "predator-hunting success" (Cresswell), "success of wolves hunting elk" (MacNulty: the success and hunting words sit in different noun phrases), "hunting attempts ... successful" (Pedersen), "kill rate" (Hubel, Mech), "hunting effort and success" (Redcliffe).
* **Stage words:** hunts, chases, "high-speed chases", "unsuccessful chases to capture prey" (Hubel), stalks and chases (Hilborn), "pursuit and capture" (Redcliffe), strike, "struck accurately", "subjugation" (Whitford), "ambush", "prey encounter rates", "predatory attack success" (Maag), "attack maneuvers", "stoop", "catch success" (Brighton), "predation attempt", "prey-capture attempts", "failed attempt" (Mizuguchi), "capture efficiencies" (Klinka, bears), "observed hunts and kills" (Redcliffe), "claw marks" and "attacks" survived (Strauss & Packer), "killers" (McGregor).
* **Who is named:** most abstracts name the animal (lions, wolves, hyenas, wild dogs, leopards, goshawk, golden eagles, bears). Several also call the animals "hunters" (Holekamp: "hunters"; MacNulty: "hunters"). So HT's `hunter*` anchor will also catch some natural-predator papers. That is harmless because of the module tags.
* **Denominator phrasing** ("X% of hunts", "kills per chase") nearly always sits within 5 words of hunt, chase, attack or strike plus success, kill or capture. Proximity units such as `chase* NEAR/3 kill*` therefore capture it. Numbers and "%" are not indexed.
* **Pre-1991 classics** (Eaton 1970, Kenward 1978, Collopy 1983, Van Orsdol 1984, Temple 1987, Packer & Ruttan 1988) can only be found by their titles in Web of Science. Their titles use "hunting behavior", "foraging behavior and success", "attacks" and "success", always next to an animal name.

---

## 4. Critique of natural core v3 and the NT wrapper

### 4.1 Clauses likely to miss benchmarks
| v3 clause | Problem |
| :-- | :-- |
| 1 (success phrases NEAR/15 prey/predator) | The anchor has no animal names, so "hunting success" papers that never say prey or predator nearby are lost. **Mech 2001 is missed** (it is a v3 regression DOI). Fanshawe 1993, Bothma & Coertze 2004 and Van Orsdol-style titles depend on such a word appearing in the abstract. "Hunting success" has essentially one meaning (predation, human or natural), so v4 lets it stand alone. |
| missing | "catch success" (Brighton), "hunting efficiency", "kill success", "hunting performance", "prey subjugation", "strike accuracy", "claw marks" (Strauss & Packer is missed by v3), "cooperative/group/communal hunting" (Creel & Creel, Stander), "pounce" (fox mousing), "stoop" (raptors), "lunge", kleptoparasitism (the loss stage, e.g. kills stolen by hyenas). |
| missing | No title-only route for pre-1991 papers. Eaton, Collopy, Kenward, Darimont, Klinka, Stander and Creel are all missed by v3 on title. |
| 10 (chase/pursuit NEAR kill/hunt) | Hubel 2016 is found only by this clause in v3. It works, but "pursuit NEAR hunting" also matches human hunting and "in pursuit of". v4 replaces it with `chase/hunt/stalk/strike NEAR/3 kill/capture` plus the context set. |

### 4.2 Clauses likely to explode, or noise-only terms
| v3 clause | Noise expected |
| :-- | :-- |
| 13 `(attack OR attacks) NEAR/10 (predation OR predatory OR predator*)` | **High.** It matches "attack rate" in every functional-response and predator-prey model paper, "predator attack" in prey vigilance, alarm-call, escape and group-defence studies, carnivore attacks on livestock and people, and "marine predators algorithm" papers. In v3 it is the only clause that finds Brighton 2021. v4 drops it and finds Brighton through "catch success", "hunting efficiency" and attack NEAR/5 success with the context set. |
| 12 `("prey encounter*" OR "encounter rate*") NEAR/10 (strike* OR attack* OR ... capture*)` | **High** for "encounter rate". That term is used in functional-response modelling ("encounter rate ... attack rate ... capture rate"), camera-trap and occupancy work ("encounter rates" of species), and capture-recapture. v4 keeps only phrases that mean prey encounter. |
| 4 `("capture success" OR "foraging success" OR "feeding success" OR "foraging performance" OR "capture probabilit*" OR "capture rate*") NEAR/10 (attack* OR ... hunt*)` | **Medium-high.** "capture probability" and "capture rate" are core mark-recapture terms and appear near "hunting" (harvested populations). "Feeding success" with attack matches fish-larva and plankton feeding. "attack*" also matches "attack rate". v4 drops "capture rate*" and "foraging performance", removes hunt/hunting from the stage list, and moves "capture success" to a clause anchored on prey or predator words. |
| 8 `("hunting strateg*" OR "hunting tactic*" OR "hunting mode*") NEAR/15 prey...` | **Medium-high.** Predator hunting mode is a central term in landscape-of-fear and non-consumptive-effects work (prey responses, no attack outcomes) and in metaheuristics ("hunting strategy ... prey"). v4 requires an outcome word near it. |
| 11 `("hunting behavio*" OR "predatory behavio*") NEAR/15 (attack* OR success OR ... capture*)` | **High.** This is the main route for metaheuristic papers ("mimics the hunting behaviour of grey wolves ... attacking prey"). Lab work on invertebrate predatory behaviour is only partly removed by the NT NOT. v4 narrows the outcome words to NEAR/10, adds the context set and adds the metaheuristic exclusion. |
| 16 `(injur* OR wound* OR scar*) NEAR/5 predator*` | Medium. It also matches human injuries from animal attacks, fish and lizard injury-frequency studies, and (via "predator") the "sexual predator" literature. It is kept, because it is the only route to loss-stage evidence such as claw marks and bite scars. |
| 2 "predation attempt*", "attempted predation" (standalone) | Medium. These phrases are common in palaeontology (failed drilling attempts on molluscs, repair scars) and in nest predation. Handled by the new palaeontology and mollusc title exclusions. |
| 3 "observed kill*" | Low. Fine. |

Other noise that the v3 design did not address:
* **Nest predation** (camera studies of nest predators). Real negative tested: Thompson & Burhans 2003 is not retrieved by v3 or v4. Nest studies that report "predation attempts" or "attacks on nests" can still be retrieved through v4 clause 1 or clause 4. Decide whether egg and nestling predation is in scope. If not, screen it out. Do not add "nest" to the NOT, because raptors attacking adult birds at nests would be lost.
* **Prey vigilance** (Liley & Creel 2008): not retrieved by either version.
* **Adversarial machine learning, "attack success rate"**: never retrieved, because every attack-success unit needs a predation word near it (v3) or in the record (v4).

### 4.3 The NT title NOT in v3
* Every aquatic word in the NT NOT is also in the NA AND block. Records removed from NT for aquatic words therefore move to NA (if NA is run on the same core); they are not lost. They are only assigned to the wrong module. That applies to **"sea"** (sea eagles, Wadden Sea raptor-shorebird work, North Sea), **"dive/dives/diving"** (raptor dives and stoops) and **"seabird*"** (gulls, skuas or raptors killing seabirds at colonies, which have terrestrial or aerial predators). v4 removes sea, dive(s), diving and plunge* from the NT NOT and adds fish/fishes (fish is in the NA block).
* The **invertebrate words are in both the NT and NA NOT blocks**, so whatever they remove is lost to the whole review:
  * "larva*": removes vertebrate larvae as prey, such as salamander larvae and tadpoles described as "anuran larvae", and fish larvae. **Dropped in v4.**
  * "spider*": removes "spider monkey(s)", which are prey of harpy eagles and jaguars. The risk is small. Kept, because spiders are a very large source of "prey capture success" noise. Note it as a known loss.
  * "insect*": removes "insectivorous bats" and "bats hunting insects". These are out of scope (invertebrate prey) unless the student wants bats as a deliberate exception (Mizuguchi 2022).
  * "ant/ants": these are exact words, so "antelope" and "anteater" are not affected. Fine.
* Missing invertebrate and other noise groups, added in v4: molluscs, gastropods, bivalves, snails, crabs, shrimp, crayfish, cephalopods (see the NA note below), scorpions, centipedes, mosquitoes, aphids, Drosophila, damselflies, predatory bacteria and protists ("Bdellovibrio attack", "predatory bacteria"), and fossils, palaeontology, taphonomy, zooarchaeology and dinosaurs (bite marks and failed predation attempts in the fossil record). Also "job search" and "job hunting", and "predatory journals".

### 4.4 Web of Science syntax pitfalls
* Operator precedence in WoS is NEAR > SAME > NOT > AND > OR. Every `X AND K` and every NOT must be in parentheses, as in the layout below.
* `AND` cannot appear inside a `NEAR` operand. That is why the context set is attached with record-level AND after the NEAR unit, and not placed inside it.
* NEAR with no number means NEAR/15. Always write the number.
* Quoted phrases are not lemmatised, so put plural wildcards inside the quotes ("successful hunt*", "claw mark*"). Unquoted single words are lemmatised (hunt and hunts, wolf and wolves), but plurals are listed anyway for Scopus parity.
* Hyphens: give both forms ("animal-borne" OR "animal borne"). Quote hyphenated terms, as HT does.
* `kill*` also matches "killer whale" and "killifish". That is harmless for NT because fish and whale are excluded by title, and those records belong to NA.
* `bat`/`bats` was deliberately left out of the context set (baseball bats, and "strike ... success"). `python`, `harrier` and `hawk*` (which would match "Hawkes process") were also left out. Use `hawk OR hawks`.
* The full single-string version is about 10,000 characters. If WoS rejects the length, use the numbered-set layout in section 5, where the context set is written once.

---

## 5. Natural core v4 and NT wrapper v4 (Web of Science, HT house layout)

Run each numbered set in Advanced Search, in order, and record every count. The context set (#1) is written once and combined by number.

#1 context K
```
TS=(prey OR predator* OR predation OR predatory OR carnivor* OR raptor* OR lion OR lions OR cheetah* OR leopard* OR tiger* OR jaguar* OR puma* OR cougar* OR lynx OR bobcat* OR caracal* OR serval* OR ocelot* OR felid* OR Panthera OR Acinonyx OR Lycaon OR Canis OR Crocuta OR wildcat* OR "feral cat*" OR "domestic cat*" OR wolf OR wolves OR coyote* OR dingo* OR jackal* OR dhole* OR "wild dog*" OR "painted dog*" OR fox OR foxes OR canid* OR hyena* OR hyaena* OR bear OR bears OR wolverine* OR mustelid* OR weasel* OR stoat* OR mongoose* OR chimpanzee* OR hawk OR hawks OR goshawk* OR sparrowhawk* OR falcon* OR peregrine* OR kestrel* OR merlin* OR eagle* OR owl OR owls OR buzzard* OR shrike* OR snake* OR rattlesnake* OR viper* OR pitviper* OR lizard* OR varanid* OR crocodil* OR alligator*)
```

#2 direct clauses (C1 C2 C3 C6 C9 C11-C15)
```
TS=(
("hunting success" OR "hunt success" OR "predation success" OR "predatory success" OR "kill success" OR "killing success" OR "chase success" OR "stalk success" OR "successful hunt*" OR "unsuccessful hunt*" OR "failed hunt*" OR "hunting attempt*" OR "hunting bout*" OR "hunting efficiency" OR "hunting performance" OR "hunting outcome*" OR "hunt outcome*" OR "prey capture success" OR "prey capture rate*" OR "prey capture efficiency" OR "prey capture probabilit*" OR "prey subjugation" OR "predatory strike*" OR "predation attempt*" OR "attempted predation" OR "predatory sequence*" OR "predation sequence*" OR "hunting sequence*" OR "prey pursuit*")
OR
(("attack success" OR "strike success" OR "pursuit success" OR "capture success" OR "catch success" OR "strike accuracy" OR "attack efficiency" OR "predation efficiency" OR "kill probabilit*" OR "probability of kill*") NEAR/10 (prey OR predator* OR predation OR predatory OR carnivor* OR raptor*))
OR
(("foraging success" OR "feeding success" OR "capture efficiency" OR "capture probabilit*" OR "probability of capture") NEAR/10 (attack OR attacks OR attacked OR attacking OR strike OR strikes OR pursuit* OR chase OR chases OR chased OR chasing OR stalk OR stalks OR stalking OR ambush* OR pounce* OR stoop OR stoops OR stooping OR dive OR dives OR diving OR plunge* OR "prey capture"))
OR
((stalk OR stalks OR stalked OR stalking) NEAR/3 (chase OR chases OR chased OR chasing OR rush OR rushes OR pursuit*))
OR
(("prey encounter*" OR "encounters with prey" OR "encountered prey" OR "prey encountered") NEAR/10 (success OR successful OR unsuccessful OR attack* OR strike* OR pursu* OR chase* OR hunt OR hunts OR hunting OR capture* OR kill*))
OR
(("prey capture" OR "prey capture attempt*") NEAR/5 (success OR successful OR unsuccessful OR attempt* OR fail* OR outcome* OR efficien*))
OR
(("predator attacks" OR "successive attacks" OR "predator attack*") NEAR/15 (school* OR shoal* OR "bait ball*"))
OR
((injur* OR wound* OR scar* OR "claw mark*" OR "claw scar*" OR "bite mark*" OR "bite scar*" OR "rake mark*" OR "tooth rake*") NEAR/5 (predator* OR predation OR "predatory attack*" OR "failed attack*" OR "unsuccessful attack*" OR "shark bite*"))
OR
((injur* OR wound*) NEAR/10 ("without eating" OR "without consuming" OR "without ingesting" OR uneaten))
OR
((kleptoparasit* OR "kill* stolen" OR "kill* lost" OR "lost kill*" OR "carcass* stolen" OR "kill* usurp*" OR "usurp* kill*") NEAR/10 (kill OR kills OR carcass* OR hunt OR hunts OR hunting OR prey OR predator* OR carnivor*))
)
```

#3 units needing context (C4 C5 C7 C8 C10)
```
TS=(
((attack OR attacks OR attacked OR attacking OR strike OR strikes OR struck OR hunt OR hunts OR hunted OR hunting OR chase OR chases OR chased OR chasing OR pursuit OR pursuits OR pursued OR stalk OR stalks OR stalked OR stalking OR ambush* OR pounce* OR stoop OR stoops OR lunge OR lunges OR "capture attempt*" OR "foraging attempt*" OR "kill attempt*" OR "attack attempt*") NEAR/5 (success OR successes OR successful OR successfully OR unsuccessful OR fail OR fails OR failed OR failure* OR outcome*))
OR
((hunt OR hunts OR chase OR chases OR chased OR chasing OR pursuit OR pursuits OR stalk OR stalks OR stalked OR stalking OR strike OR strikes OR ambush* OR pounce*) NEAR/3 (kill OR kills OR killed OR capture OR captures OR captured OR caught))
OR
(("observed hunt*" OR "observed kill*" OR "observed chase*" OR "observed attack*" OR "observed predation event*" OR "hunts observed" OR "chases observed" OR "attacks observed"))
OR
(("hunting behavio*" OR "predatory behavio*" OR "hunting tactic*" OR "hunting strateg*" OR "hunting mode*" OR "hunting technique*" OR "attack strateg*" OR "attack tactic*" OR "cooperative hunting" OR "group hunting" OR "communal hunting" OR "social hunting") NEAR/10 (success OR successes OR successful OR successfully OR unsuccessful OR fail OR fails OR failed OR failure* OR outcome* OR efficien* OR kill OR kills OR killed OR capture OR captures OR captured))
OR
(("animal-borne" OR "animal borne" OR accelerometer* OR accelerometry OR biologg* OR "bio-logg*" OR "inertial measurement*" OR "inertial sensor*" OR "camera collar*" OR "video collar*" OR "collar-mounted camera*" OR "collar camera*") NEAR/15 (predation OR "prey capture" OR hunt OR hunts OR hunting OR attack* OR chase* OR pursuit* OR kill* OR "foraging attempt*" OR "capture attempt*" OR strike*))
)
```

#4
```
#3 AND #1
```

#5 title clause
```
TI=(("hunting behavio*" OR "hunting ecology" OR "hunting tactic*" OR "hunting strateg*" OR "hunting technique*" OR "hunting method*" OR "foraging behavio*" OR "predatory behavio*" OR "killing behavio*" OR "hunting rate*" OR "predatory sequence*" OR "cooperative hunting" OR "group hunting" OR "communal hunting" OR "social hunting" OR "pack hunting") NEAR/10 (lion OR lions OR cheetah* OR leopard* OR tiger* OR jaguar* OR puma* OR cougar* OR lynx OR bobcat* OR caracal* OR serval* OR ocelot* OR felid* OR Panthera OR Acinonyx OR Lycaon OR Canis OR Crocuta OR wildcat* OR "feral cat*" OR "domestic cat*" OR wolf OR wolves OR coyote* OR dingo* OR jackal* OR dhole* OR "wild dog*" OR "painted dog*" OR fox OR foxes OR canid* OR hyena* OR hyaena* OR bear OR bears OR wolverine* OR mustelid* OR weasel* OR stoat* OR mongoose* OR chimpanzee* OR hawk OR hawks OR goshawk* OR sparrowhawk* OR falcon* OR peregrine* OR kestrel* OR merlin* OR eagle* OR owl OR owls OR buzzard* OR shrike* OR snake* OR rattlesnake* OR viper* OR pitviper* OR lizard* OR varanid* OR crocodil* OR alligator*))
```

#6 metaheuristic exclusion
```
TS=(metaheuristic* OR "meta-heuristic*" OR optimizer* OR optimiser* OR "optimization algorithm*" OR "optimisation algorithm*" OR "swarm intelligence" OR "swarm optimi*" OR "nature-inspired algorithm*" OR "bio-inspired algorithm*" OR "grey wolf optimi*" OR "gray wolf optimi*" OR "whale optimi*" OR "Harris hawks optimi*" OR "marine predators algorithm" OR "evolutionary algorithm*")
```

#7 NATURAL CORE v4
```
(#2 OR #4 OR #5) NOT #6
```

#8 NT v4
```
#7 NOT TI=(marine OR ocean* OR underwater OR pelagic OR reef* OR seabird* OR shark* OR whale* OR cetacean* OR pinniped* OR piscivor* OR fish OR fishes OR insect* OR arthropod* OR spider* OR arachnid* OR beetle* OR wasp* OR mantis OR mantid* OR ladybird* OR parasitoid* OR nematode* OR mite OR mites OR copepod* OR zooplankton OR dragonfl* OR damselfl* OR hoverfl* OR lacewing* OR ant OR ants OR scorpion* OR centipede* OR mosquito* OR aphid* OR drosophila OR mollus* OR gastropod* OR bivalve* OR snail* OR crab OR crabs OR crayfish OR shrimp* OR cephalopod* OR octopus* OR squid* OR bacteri* OR bdellovibrio OR protist* OR ciliate* OR amoeba* OR fossil* OR palaeo* OR paleo* OR taphonom* OR zooarchaeolog* OR dinosaur* OR "job search*" OR "job hunt*" OR "predatory journal*" OR "predatory publish*")
```

A single-string equivalent is in `nt/nt_v4_full.txt`. It writes the context set into each clause, which is the form the local checker tested. Its logic is identical to the layout above (C7 uses AND context in both).

### Clause table

Benchmark hits are from the local check (section 7).

| Clause | Purpose (stage) | Benchmarks hit (local check) | Volume risk | Action if too large |
| :-- | :-- | :-- | :-- | :-- |
| C1 standalone predation-only phrases | Overall success, attempts, subjugation | 15: Brighton, Whitford, Redcliffe, Mizuguchi, Mech, Van Orsdol, Holekamp, Fuller & Kat, Hilborn, Clark, Fanshawe, MacNulty, Cresswell, Bothma, Pedersen | Medium (expect a few thousand, including human hunting success, which duplicates HT) | Last to cut. If needed, drop "predation attempt*" (palaeontology and nest noise) and "prey capture rate*". |
| C2 generic success phrases NEAR/10 predation words | Attack, strike, pursuit, capture success | 2: Brighton, Clark | Medium ("capture success" with prey in trapping studies) | Reduce to NEAR/5 |
| C3 foraging, feeding and capture metrics NEAR/10 stage word | Capture stage (mainly for NA: dive, plunge) | 0 NT benchmarks | Medium-high | **Cut first in NT** (keep it in the core for NA), or drop capture probabilit* |
| C4 (stage word NEAR/5 outcome word) AND context | All stages; the main sensitivity clause | 18, including the only route for Kenward 1978 | **High**, the largest clause | 1) Reduce to NEAR/3 and drop hunt, hunts, hunted and hunting from the stage list (C1 and C8 cover them). Locally this loses only Kenward 1978 (26 of 29 non-negative records still found; see the tightened run in section 7). 2) Then remove "outcome*". |
| C5 (hunt/chase/stalk/strike NEAR/3 kill/capture) AND context | Pursuit to kill ("kills per chase") | 2: Hubel 2016 (with C4), Redcliffe | Medium-high | Drop capture, captures, captured and caught (keep kill) |
| C6 stalk NEAR/3 chase/rush/pursuit | Approach to pursuit sequence | 1: Hilborn | Low | Keep |
| C7 observed-hunt phrases AND context | Sampling unit, i.e. the denominator | 1: Redcliffe | Low | Keep |
| C8 (hunting behaviour, tactics, mode, cooperative or group hunting NEAR/10 outcome) AND context | Hunting tactics with outcomes | 3: Redcliffe, Maag, Hubel (additive capture, unverified) | Medium (metaheuristic noise if #6 is not applied) | Reduce to NEAR/5 |
| C9 prey-encounter phrases NEAR/10 stage words | Encounter stage | 1: Maag | Low | Keep |
| C10 (animal-borne sensors or camera collars NEAR/15 hunt/attack/kill*) AND context | Biologging measures of hunts and kills | 2: Redcliffe, McGregor (only route for McGregor) | Medium | Reduce to NEAR/10 |
| C11 "prey capture" NEAR/5 outcome or attempt | Capture stage | 3: Mizuguchi, Holekamp, MacNulty (all also found by others) | Medium-high (spider, fish and lizard feeding kinematics; partly removed by the NT NOT) | Second cut in NT |
| C12 predator attacks NEAR/15 schools | NA only | 0 | Low | Leave in core; irrelevant to NT |
| C13 injury, scars, claw and bite marks NEAR/5 predation | Loss stage (failed attacks) | 1: Strauss & Packer (only route) | Medium | Restrict the left side to scar*, "claw mark*", "bite mark*", "bite scar*" |
| C14 wounded without eating | Loss stage (NA, e.g. cormorants) | 0 | Low | Keep for NA |
| C15 kleptoparasitism and kills lost | Loss stage after the kill | 0 (domain knowledge; no tested benchmark) | Low-medium | Cut if it adds mostly bird or insect kleptoparasitism |
| TI title clause (hunting, foraging or predatory behaviour, cooperative hunting NEAR/10 predator taxon) | Pre-1991 and abstract-poor classics | 11, and the only route for 6: Eaton, Collopy, Stander, Creel & Creel, Darimont, Klinka (also Murray 1995) | Medium ("foraging behaviour of bears and owls" includes diet-only studies) | Drop "foraging behavio*" (this loses Collopy, Darimont and Klinka) |
| #6 metaheuristic exclusion | Removes nature-inspired optimisation algorithms | Excludes none of the benchmarks | Removes thousands of records | Test: skim 50 records removed by #6 alone |
| NT title NOT | Moves aquatic records to NA; drops invertebrate, microbial, fossil and job titles | Excludes none of the benchmarks | Removes a lot | Audit: skim 100 records removed only by the NOT |

**Order for tightening (NT):** C3, then C11, then C4 (NEAR/3, no hunt family), then C5 (kill only), then TI ("foraging behavio*"), then reduce NEAR distances in C2, C8 and C10.

### Scopus translation

TITLE-ABS-KEY for TS, TITLE for TI, W/n for NEAR/n. Scopus evaluates OR before W/n and AND, so the parentheses must stay as written. Combine the sets in Search History and put the AND NOT exclusions last.

S1 (direct clauses)
```
TITLE-ABS-KEY(
("hunting success" OR "hunt success" OR "predation success" OR "predatory success" OR "kill success" OR "killing success" OR "chase success" OR "stalk success" OR "successful hunt*" OR "unsuccessful hunt*" OR "failed hunt*" OR "hunting attempt*" OR "hunting bout*" OR "hunting efficiency" OR "hunting performance" OR "hunting outcome*" OR "hunt outcome*" OR "prey capture success" OR "prey capture rate*" OR "prey capture efficiency" OR "prey capture probabilit*" OR "prey subjugation" OR "predatory strike*" OR "predation attempt*" OR "attempted predation" OR "predatory sequence*" OR "predation sequence*" OR "hunting sequence*" OR "prey pursuit*")
OR
(("attack success" OR "strike success" OR "pursuit success" OR "capture success" OR "catch success" OR "strike accuracy" OR "attack efficiency" OR "predation efficiency" OR "kill probabilit*" OR "probability of kill*") W/10 (prey OR predator* OR predation OR predatory OR carnivor* OR raptor*))
OR
(("foraging success" OR "feeding success" OR "capture efficiency" OR "capture probabilit*" OR "probability of capture") W/10 (attack OR attacks OR attacked OR attacking OR strike OR strikes OR pursuit* OR chase OR chases OR chased OR chasing OR stalk OR stalks OR stalking OR ambush* OR pounce* OR stoop OR stoops OR stooping OR dive OR dives OR diving OR plunge* OR "prey capture"))
OR
((stalk OR stalks OR stalked OR stalking) W/3 (chase OR chases OR chased OR chasing OR rush OR rushes OR pursuit*))
OR
(("prey encounter*" OR "encounters with prey" OR "encountered prey" OR "prey encountered") W/10 (success OR successful OR unsuccessful OR attack* OR strike* OR pursu* OR chase* OR hunt OR hunts OR hunting OR capture* OR kill*))
OR
(("prey capture" OR "prey capture attempt*") W/5 (success OR successful OR unsuccessful OR attempt* OR fail* OR outcome* OR efficien*))
OR
(("predator attacks" OR "successive attacks" OR "predator attack*") W/15 (school* OR shoal* OR "bait ball*"))
OR
((injur* OR wound* OR scar* OR "claw mark*" OR "claw scar*" OR "bite mark*" OR "bite scar*" OR "rake mark*" OR "tooth rake*") W/5 (predator* OR predation OR "predatory attack*" OR "failed attack*" OR "unsuccessful attack*" OR "shark bite*"))
OR
((injur* OR wound*) W/10 ("without eating" OR "without consuming" OR "without ingesting" OR uneaten))
OR
((kleptoparasit* OR "kill* stolen" OR "kill* lost" OR "lost kill*" OR "carcass* stolen" OR "kill* usurp*" OR "usurp* kill*") W/10 (kill OR kills OR carcass* OR hunt OR hunts OR hunting OR prey OR predator* OR carnivor*))
)
```

S2 (units AND context)
```
(TITLE-ABS-KEY(
((attack OR attacks OR attacked OR attacking OR strike OR strikes OR struck OR hunt OR hunts OR hunted OR hunting OR chase OR chases OR chased OR chasing OR pursuit OR pursuits OR pursued OR stalk OR stalks OR stalked OR stalking OR ambush* OR pounce* OR stoop OR stoops OR lunge OR lunges OR "capture attempt*" OR "foraging attempt*" OR "kill attempt*" OR "attack attempt*") W/5 (success OR successes OR successful OR successfully OR unsuccessful OR fail OR fails OR failed OR failure* OR outcome*))
OR
((hunt OR hunts OR chase OR chases OR chased OR chasing OR pursuit OR pursuits OR stalk OR stalks OR stalked OR stalking OR strike OR strikes OR ambush* OR pounce*) W/3 (kill OR kills OR killed OR capture OR captures OR captured OR caught))
OR
(("observed hunt*" OR "observed kill*" OR "observed chase*" OR "observed attack*" OR "observed predation event*" OR "hunts observed" OR "chases observed" OR "attacks observed"))
OR
(("hunting behavio*" OR "predatory behavio*" OR "hunting tactic*" OR "hunting strateg*" OR "hunting mode*" OR "hunting technique*" OR "attack strateg*" OR "attack tactic*" OR "cooperative hunting" OR "group hunting" OR "communal hunting" OR "social hunting") W/10 (success OR successes OR successful OR successfully OR unsuccessful OR fail OR fails OR failed OR failure* OR outcome* OR efficien* OR kill OR kills OR killed OR capture OR captures OR captured))
OR
(("animal-borne" OR "animal borne" OR accelerometer* OR accelerometry OR biologg* OR "bio-logg*" OR "inertial measurement*" OR "inertial sensor*" OR "camera collar*" OR "video collar*" OR "collar-mounted camera*" OR "collar camera*") W/15 (predation OR "prey capture" OR hunt OR hunts OR hunting OR attack* OR chase* OR pursuit* OR kill* OR "foraging attempt*" OR "capture attempt*" OR strike*))
)) AND (TITLE-ABS-KEY(prey OR predator* OR predation OR predatory OR carnivor* OR raptor* OR lion OR lions OR cheetah* OR leopard* OR tiger* OR jaguar* OR puma* OR cougar* OR lynx OR bobcat* OR caracal* OR serval* OR ocelot* OR felid* OR Panthera OR Acinonyx OR Lycaon OR Canis OR Crocuta OR wildcat* OR "feral cat*" OR "domestic cat*" OR wolf OR wolves OR coyote* OR dingo* OR jackal* OR dhole* OR "wild dog*" OR "painted dog*" OR fox OR foxes OR canid* OR hyena* OR hyaena* OR bear OR bears OR wolverine* OR mustelid* OR weasel* OR stoat* OR mongoose* OR chimpanzee* OR hawk OR hawks OR goshawk* OR sparrowhawk* OR falcon* OR peregrine* OR kestrel* OR merlin* OR eagle* OR owl OR owls OR buzzard* OR shrike* OR snake* OR rattlesnake* OR viper* OR pitviper* OR lizard* OR varanid* OR crocodil* OR alligator*))
```

S3 (title clause)
```
TITLE(("hunting behavio*" OR "hunting ecology" OR "hunting tactic*" OR "hunting strateg*" OR "hunting technique*" OR "hunting method*" OR "foraging behavio*" OR "predatory behavio*" OR "killing behavio*" OR "hunting rate*" OR "predatory sequence*" OR "cooperative hunting" OR "group hunting" OR "communal hunting" OR "social hunting" OR "pack hunting") W/10 (lion OR lions OR cheetah* OR leopard* OR tiger* OR jaguar* OR puma* OR cougar* OR lynx OR bobcat* OR caracal* OR serval* OR ocelot* OR felid* OR Panthera OR Acinonyx OR Lycaon OR Canis OR Crocuta OR wildcat* OR "feral cat*" OR "domestic cat*" OR wolf OR wolves OR coyote* OR dingo* OR jackal* OR dhole* OR "wild dog*" OR "painted dog*" OR fox OR foxes OR canid* OR hyena* OR hyaena* OR bear OR bears OR wolverine* OR mustelid* OR weasel* OR stoat* OR mongoose* OR chimpanzee* OR hawk OR hawks OR goshawk* OR sparrowhawk* OR falcon* OR peregrine* OR kestrel* OR merlin* OR eagle* OR owl OR owls OR buzzard* OR shrike* OR snake* OR rattlesnake* OR viper* OR pitviper* OR lizard* OR varanid* OR crocodil* OR alligator*))
```

NT v4 (combine)
```
(S1 OR S2 OR S3) AND NOT TITLE-ABS-KEY(metaheuristic* OR "meta-heuristic*" OR optimizer* OR optimiser* OR "optimization algorithm*" OR "optimisation algorithm*" OR "swarm intelligence" OR "swarm optimi*" OR "nature-inspired algorithm*" OR "bio-inspired algorithm*" OR "grey wolf optimi*" OR "gray wolf optimi*" OR "whale optimi*" OR "Harris hawks optimi*" OR "marine predators algorithm" OR "evolutionary algorithm*") AND NOT TITLE(marine OR ocean* OR underwater OR pelagic OR reef* OR seabird* OR shark* OR whale* OR cetacean* OR pinniped* OR piscivor* OR fish OR fishes OR insect* OR arthropod* OR spider* OR arachnid* OR beetle* OR wasp* OR mantis OR mantid* OR ladybird* OR parasitoid* OR nematode* OR mite OR mites OR copepod* OR zooplankton OR dragonfl* OR damselfl* OR hoverfl* OR lacewing* OR ant OR ants OR scorpion* OR centipede* OR mosquito* OR aphid* OR drosophila OR mollus* OR gastropod* OR bivalve* OR snail* OR crab OR crabs OR crayfish OR shrimp* OR cephalopod* OR octopus* OR squid* OR bacteri* OR bdellovibrio OR protist* OR ciliate* OR amoeba* OR fossil* OR palaeo* OR paleo* OR taphonom* OR zooarchaeolog* OR dinosaur* OR "job search*" OR "job hunt*" OR "predatory journal*" OR "predatory publish*")
```

Scopus differences: TITLE-ABS-KEY also searches indexed terms (EMTREE and others), so expect more records. Quoted phrases in Scopus are loose (punctuation is ignored, plurals are partly handled), and wildcards inside quotes are allowed.

---

## 6. What changed from v3 to v4

1. "Hunting success" and other predation-only phrases now stand alone. v3 required a prey or predator word within 15 words, and that is how Mech 2001 was missed.
2. There is a **context set** (generic predation words plus about 80 predator taxa and genera: carnivores, raptors, snakes, lizards, crocodilians, chimpanzees). Generic stage units (attack NEAR success, chase NEAR kill, hunting tactic NEAR outcome, biologging NEAR hunt) must have it somewhere in the record. This removes ML, sports and medical "attack success" without requiring the predator to be named within n words.
3. A **title-only clause** recovers pre-1991 and abstract-poor classics.
4. These v3 clauses were dropped: attack NEAR predator (C13), "encounter rate*" in C12, "capture rate*" and "foraging performance" in C4, and hunting mode NEAR prey without an outcome (C8). The prey-attack-phrase clause (C6) was merged into C4.
5. Added: "catch success", "hunting efficiency", "kill success", "strike accuracy", "prey subjugation", pounce, stoop, lunge, ambush, claw marks and bite scars, kleptoparasitism and lost kills, camera and video collars, and cooperative, group and communal hunting.
6. A metaheuristic exclusion was added (and is needed by NA too: "whale optimization algorithm", "marine predators algorithm").
7. The NT NOT was rebuilt. Removed: sea, dive, dives, diving, plunge*, larva*. Added: fish and fishes, molluscs and crustaceans, other invertebrates, bacteria and protists, fossil and palaeontology words, job hunting, predatory journals.

---

## 7. Benchmarks, negative tests and approximate hit rate

### Benchmark set (31 positive records tested; K = in known_NT.tsv)

Abbreviations: TA = title + abstract tested; T = title only (no abstract retrievable here, or pre-1991). ✓ = retrieved, ✗ = missed.

| # | Record | DOI | K | Test | v3 | v4 (clauses) |
| --: | :-- | :-- | :-: | :-: | :-: | :-- |
| 1 | Brighton et al. 2021, Behav Ecol, hawks hunting bats | 10.1093/beheco/araa145 | K | TA | ✓ (C13 only) | ✓ C1 C2 C4 |
| 2 | Whitford et al. 2019, Funct Ecol, rattlesnake predation success | 10.1111/1365-2435.13318 | K | TA | ✓ | ✓ C1 C4 |
| 3 | Hubel et al. 2016, Nat Commun, energy cost of hunting, wild dogs and cheetahs | 10.1038/ncomms11034 | K | TA | ✓ (C10 only) | ✓ C4 C5 |
| 4 | Redcliffe et al. 2024, Front Ecol Evol, accelerometry of wild dog hunts | 10.3389/fevo.2024.1465094 | K | TA | ✓ | ✓ C1 C4 C5 C7 C8 C10 |
| 5 | Mizuguchi et al. 2022, J Exp Biol, Myotis post-buzz pause (insect prey: borderline) | 10.1242/jeb.243402 | K | TA | ✓ | ✓ C1 C4 C11 |
| 6 | Mech et al. 2001, J Wildl Manage, wolf predation on elk | 10.2307/3803048 | K | TA | **✗** | ✓ C1 C4 |
| 7 | Van Orsdol 1984, Afr J Ecol, lion hunting success | 10.1111/j.1365-2028.1984.tb00682.x | K | TA* | ✓ | ✓ C1 C4 TI |
| 8 | Maag et al. 2023, Ecol Evol, Mojave rattlesnake hunting | 10.1002/ece3.10683 | K | TA | ✓ | ✓ C4 C8 C9 TI |
| 9 | Strauss & Packer 2013, J Zool, lion claw marks on giraffes | 10.1111/j.1469-7998.2012.00972.x | K | TA | **✗** | ✓ C13 |
| 10 | Holekamp et al. 1997, J Zool, spotted hyena hunting success | 10.1111/j.1469-7998.1997.tb02925.x | K | TA | ✓ | ✓ C1 C4 C11 TI |
| 11 | Fuller & Kat 1993, J Mammal, wild dog hunting success | 10.2307/1382403 | K | TA | ✓ | ✓ C1 C4 |
| 12 | MacNulty et al. 2012, Behav Ecol, group size and wolf hunting success | 10.1093/beheco/arr159 | | TA | ✓ | ✓ C1 C4 C11 |
| 13 | Pedersen et al. 1999, Wildl Biol, lynx predation on reindeer | 10.2981/wlb.1999.025 | K | TA | ✓ | ✓ C1 C4 |
| 14 | Klinka & Reimchen 2002, Can J Zool, brown bear foraging on salmon | 10.1139/z02-123 | K | TA | **✗** | ✓ TI |
| 15 | Hilborn et al. 2012, Anim Behav, stalk and chase in cheetahs | 10.1016/j.anbehav.2012.06.027 | K | T | ✓ | ✓ C1 C4 C6 |
| 16 | Clark et al. 2012, Anim Behav, rattlesnake strike success | 10.1016/j.anbehav.2012.04.029 | K | T | ✓ | ✓ C1 C2 C4 |
| 17 | Fanshawe & FitzGibbon 1993, Anim Behav, wild dog hunting success | 10.1006/anbe.1993.1059 | K | T | ✗ (title only; the abstract would probably match) | ✓ C1 C4 |
| 18 | Creel & Creel 1995, Anim Behav, communal hunting in wild dogs | 10.1016/0003-3472(95)80048-4 | K | T | ✗ (title) | ✓ TI |
| 19 | Cresswell, Lind & Quinn 2010, J Anim Ecol, predator-hunting success | 10.1111/j.1365-2656.2010.01671.x (DOI from a secondary reference list; title verified) | | T | ✓ | ✓ C1 C4 |
| 20 | Stander 1992, Behav Ecol Sociobiol, cooperative hunting in lions | 10.1007/BF00170175 (from a Springer link in search results) | | T | ✗ (title) | ✓ TI |
| 21 | McGregor et al. 2015, PLoS ONE, feral cats and animal-borne video | 10.1371/journal.pone.0133915 | | T | ✗ (title) | ✓ C10 |
| 22 | Bothma & Coertze 2004, J Mammal, motherhood and leopard hunting success | 10.1644/BNS-010 (secondary source) | | T | ✗ (title) | ✓ C1 C4 |
| 23 | Murray et al. 1995, Anim Behav, felid and canid hunting behaviour (lynx and coyote) | 10.1016/0003-3472(95)80037-9 (secondary source) | | T | ✗ | ✓ TI |
| 24 | Wilson et al. 2018, Nature, lion, zebra, cheetah and impala biomechanics | 10.1038/nature25479 | | T | ✗ | **✗** (needs its abstract; unverified) |
| 25 | Wilson et al. 2013, Nature, cheetah hunting locomotion | 10.1038/nature12295 | | T | ✗ | **✗** (needs its abstract; unverified) |
| 26 | Eaton 1970, J Wildl Manage, hunting behavior of the cheetah | DOI not confirmed | K | T (pre-1991) | ✗ | ✓ TI |
| 27 | Kenward 1978, J Anim Ecol, goshawk attacks on woodpigeons | DOI not confirmed | | T (pre-1991) | ✗ | ✓ C4 |
| 28 | Collopy 1983, Auk, golden eagle foraging success | DOI not confirmed | K | T (pre-1991) | ✗ | ✓ TI |
| 29 | Darimont et al. 2003, Can J Zool, gray wolves on salmon streams | DOI not confirmed | K | T | ✗ | ✓ TI |
| 30 | Temple 1987, Ecology, do predators capture substandard prey? | DOI not confirmed | | T (pre-1991) | ✗ | **✗** (no stage or success word in the title; needs citation chasing) |
| (31) | Hubel et al. 2016, "Additive opportunistic capture explains group hunting benefits in African wild dogs", Nat Commun | 10.1038/ncomms11033 **unverified: title and DOI from memory, check them** | | T | ✗ | ✓ C8 TI |

\*OpenAlex has an abstract for Van Orsdol 1984, but Web of Science probably does not (pre-1991). It is found on title alone in both versions (C1 "hunting success").

Not tested, but should be added to the test list once DOIs are confirmed: Mitani & Watts 1999 (chimpanzees; the title "hunting behavior of chimpanzees" is matched by the TI clause); Quinn & Cresswell 2004, "Predator hunting behaviour and prey vulnerability", J Anim Ecol (title seen in search results); Packer & Ruttan 1988 (title only, a review, likely missed).

**Approximate hit rate:** v4 retrieves **28 of 31** (90%) and v3 retrieves **14 of 31** (45%). On the 14 records with an abstract, v4 found 14/14 and v3 found 11/14. These figures are approximate because:
* NEAR/n is modelled as at most n intervening words, and lemmatisation as plurals only.
* Abstracts were reduced to positions of target stems. Phrases containing other words (for example "of hunts", "rake marks") could not be tested in abstracts.
* Keywords Plus and author keywords were not available. They would add hits.
* For the 17 title-only records, the title-only test is pessimistic for post-1991 papers whose abstracts exist in WoS. It probably understates v3 more than v4 (for example, Fanshawe's abstract surely says prey).
* Most benchmarks were also used to design v4, so this is a development-set figure, not an unbiased recall estimate. The held-back known studies and a pearl-grown set (citing and cited papers of Hilborn 2012, MacNulty 2012 and Hubel 2016) are the real test.

### Negative tests (must NOT be retrieved)

| Record | Type | v3 | v4 |
| :-- | :-- | :-- | :-- |
| Liley S, Creel S (2008; online 2007) What best explains vigilance in elk: characteristics of prey, predators, or the environment? Behav Ecol. doi:10.1093/beheco/arm116 | Prey vigilance | not retrieved | not retrieved |
| Dale BW, Adams LG, Bowyer RT (1994) Functional response of wolves preying on barren-ground caribou in a multiple-prey ecosystem. J Anim Ecol. doi:10.2307/5230 | Functional response and kill rates (a hard negative) | not retrieved | not retrieved |
| Thompson FR, Burhans DE (2003) Predation of songbird nests differs by predator and between field and forest habitats. J Wildl Manage. doi:10.2307/3802781 | Nest-predation camera study | not retrieved | not retrieved |
| Mirjalili S, Mirjalili SM, Lewis A (2014) Grey Wolf Optimizer. Adv Eng Softw. doi:10.1016/j.advengsoft.2013.12.007 (abstract wording from memory) | Metaheuristic | not retrieved | not retrieved (also excluded by #6) |
| Heidari AA, et al. (2019) Harris hawks optimization: Algorithm and applications. Future Gener Comput Syst. doi:10.1016/j.future.2019.02.028 (abstract opening from memory) | Metaheuristic | not retrieved | not retrieved (also excluded by #6) |
| Constructed sentence typical of grey wolf optimizer applications ("mimics the hunting behavior of grey wolves, which encircle and attack prey ... successfully applied") | Metaheuristic (synthetic) | **retrieved by v3 clause 11** | matched by C4 but **excluded by #6** |
| Carlini N, Wagner D (2017) Towards evaluating the robustness of neural networks (IEEE S&P; DOI from memory, 10.1109/SP.2017.49) | Adversarial ML "attack success" | not retrieved | not retrieved |

Also tried, with the title only: Abrams PA, Ginzburg LR (2000), "The nature of predation: prey dependent, ratio dependent or neither?" Trends Ecol Evol (theoretical model). It is not retrieved by either version, but the test is weak without its abstract.

**What the negatives do not cover:** large-carnivore attacks on livestock or people, and landscape-of-fear studies that mention "predator hunting mode" with "success". Expect these in the C4 and C8 sample. Sample 100 to 200 records per clause, as in the validation protocol.

---

## 8. What the NA module must check

1. **The core changed.** NA reruns its benchmark check on core v4 (sets #2, #4, #5 and #6) with its own AND block. In particular:
   * v3 clause 13 (attack NEAR predator) is gone. Martin et al. 2005 (white sharks) and Ford et al. 2006 (killer whales) must now hit through C1, C4 or C8.
   * The context set (#1) and the TI clause use **terrestrial taxa only**. NA should add an aquatic taxon set: shark*, seal OR seals, "sea lion*", "fur seal*", dolphin*, porpoise*, "killer whale*", orca*, penguin*, gannet*, cormorant*, kingfisher*, heron*, osprey*, tern*, pike, trout, salmon*, tuna*, marlin*, sailfish, barracuda*, grouper*, lionfish. Use it as `#4a = #3 AND (#1 OR #1a)` and in a TI clause.
2. **Keep C3 (dive, plunge), C12 (schools, bait balls) and C14 (injured without eating) for NA.** They have no NT benchmarks but belong to the NA benchmarks (Cape gannets, cormorants).
3. **The metaheuristic exclusion matters even more for NA** ("whale optimization algorithm", "marine predators algorithm", "sailfish optimizer", "orca predation algorithm"). Consider adding "sailfish optimi*" and "orca predation algorithm" (unverified names; check them in WoS).
4. **NT/NA complementarity.** Every aquatic word in the NT title NOT (marine, ocean*, underwater, pelagic, reef*, seabird*, shark*, whale*, cetacean*, pinniped*, piscivor*, fish, fishes) must stay in the NA AND block. It is all there in NA v3. If NA adds dolphin, seal, penguin and similar words to its AND block, NT can add them to its NOT. v4 dropped sea, dive and plunge from the NT NOT, so some aquatic records will appear in both modules. Deduplication handles that.
5. **The extended invertebrate NOT in v4** includes cephalopod*, octopus*, squid*, crab* and shrimp*. NA should not copy those words that would remove invertebrate *predators* of fish (octopus and squid hunting fish are vertebrate prey). Copy the rest (molluscs as prey, bacteria, fossils).
6. Terrestrial predators with fish prey (bears and wolves on salmon streams: Klinka & Reimchen 2002, Darimont et al. 2003) are retrieved by both modules. Assign them by predator realm.

---

## 9. Top risks

1. **C4 volume.** It is the broadest clause and the one most benchmarks rely on. Run it alone first. If it returns more than about 10,000 records, apply the C4 tightening (NEAR/3 with no hunt family). Locally that loses only Kenward 1978.
2. **The predator-taxon list is a sensitivity ceiling.** A predator group that is missing (for example, monitor lizards described only by genus, or ferrets) is still found through prey, predator or carnivore words in the abstract, but not on title alone.
3. **Pre-1991 classics** (Temple 1987, Packer & Ruttan 1988, Kenward 1978 if C4 is tightened) depend on title wording. Plan forward and backward citation chasing from Hilborn 2012, MacNulty 2012, Hubel 2016 and Cresswell 2010.
4. **Abstract tests were incomplete.** Wilson 2013 and 2018, and every Animal Behaviour paper, were tested on title only. Run the DOI regression in WoS:
   `DO=(10.1111/1365-2435.13318 OR 10.1038/ncomms11034 OR 10.1016/j.anbehav.2012.04.029 OR 10.1016/j.anbehav.2012.06.027 OR 10.3389/fevo.2024.1465094 OR 10.2307/3803048 OR 10.1093/beheco/araa145 OR 10.1002/ece3.10683 OR 10.1111/j.1365-2028.1984.tb00682.x OR 10.1111/j.1469-7998.1997.tb02925.x OR 10.2307/1382403 OR 10.1006/anbe.1993.1059 OR 10.1016/0003-3472(95)80048-4 OR 10.1111/j.1469-7998.2012.00972.x OR 10.2981/wlb.1999.025 OR 10.1139/z02-123 OR 10.1093/beheco/arr159 OR 10.1111/j.1365-2656.2010.01671.x OR 10.1007/BF00170175 OR 10.1371/journal.pone.0133915 OR 10.1644/BNS-010 OR 10.1016/0003-3472(95)80037-9 OR 10.1038/nature25479 OR 10.1038/nature12295 OR 10.1242/jeb.243402)`
   Combine it with #8 using AND and compare the counts. Negatives: `DO=(10.1093/beheco/arm116 OR 10.2307/5230 OR 10.2307/3802781 OR 10.1016/j.advengsoft.2013.12.007 OR 10.1016/j.future.2019.02.028)` AND #8 should return 0.
5. **Scope decisions** that affect screening more than the search: nest, egg and nestling predation; semi-domestic prey (Pedersen 1999); bats with insect prey (Mizuguchi 2022); livestock depredation.

---

## Appendix: raw local check output

```
Hubel2016_energy       POS TI+AB | v3 HIT  [10]  | v4 HIT  ['C4', 'C5'] []
Brighton2021           POS TI+AB | v3 HIT  [13]  | v4 HIT  ['C1', 'C2', 'C4'] []
Whitford2019           POS TI+AB | v3 HIT  [1, 13]  | v4 HIT  ['C1', 'C4'] []
Redcliffe2024          POS TI+AB | v3 HIT  [2, 11]  | v4 HIT  ['C1', 'C4', 'C5', 'C7', 'C8', 'C10'] []
Mizuguchi2022          POS TI+AB | v3 HIT  [1, 2, 5]  | v4 HIT  ['C1', 'C4', 'C11'] []
Mech2001               POS TI+AB | v3 miss []  | v4 HIT  ['C1', 'C4'] []
VanOrsdol1984          POS TI+AB | v3 HIT  [1]  | v4 HIT  ['C1', 'C4', 'TI'] []
Maag2023               POS TI+AB | v3 HIT  [6, 11, 12, 13]  | v4 HIT  ['C4', 'C8', 'C9', 'TI'] []
StraussPacker2013      POS TI+AB | v3 miss []  | v4 HIT  ['C13'] []
Holekamp1997           POS TI+AB | v3 HIT  [1, 5]  | v4 HIT  ['C1', 'C4', 'C11', 'TI'] []
FullerKat1993          POS TI+AB | v3 HIT  [1]  | v4 HIT  ['C1', 'C4'] []
Hilborn2012            POS TIonly | v3 HIT  [9, 10]  | v4 HIT  ['C1', 'C4', 'C6'] []
Clark2012              POS TIonly | v3 HIT  [1, 2, 6]  | v4 HIT  ['C1', 'C2', 'C4'] []
FanshaweFitzGibbon1993 POS TIonly | v3 miss []  | v4 HIT  ['C1', 'C4'] []
CreelCreel1995         POS TIonly | v3 miss []  | v4 HIT  ['TI'] []
Wilson2018             POS TIonly | v3 miss []  | v4 miss [] []
Wilson2013             POS TIonly | v3 miss []  | v4 miss [] []
Eaton1970              POS TIonly | v3 miss []  | v4 HIT  ['TI'] []
Kenward1978            POS TIonly | v3 miss []  | v4 HIT  ['C4'] []
Collopy1983            POS TIonly | v3 miss []  | v4 HIT  ['TI'] []
NEG_LileyCreel_vigilance NEG TI+AB | v3 miss []  | v4 miss [] []
MacNulty2012           POS TI+AB | v3 HIT  [1, 5]  | v4 HIT  ['C1', 'C4', 'C11'] []
Cresswell2010          POS TIonly | v3 HIT  [1]  | v4 HIT  ['C1', 'C4'] []
Stander1992            POS TIonly | v3 miss []  | v4 HIT  ['TI'] []
McGregor2015           POS TIonly | v3 miss []  | v4 HIT  ['C10'] []
BothmaCoertze2004      POS TIonly | v3 miss []  | v4 HIT  ['C1', 'C4'] []
Hubel2016_additive     POS TIonly | v3 miss []  | v4 HIT  ['C8', 'TI'] []
Darimont2003           POS TIonly | v3 miss []  | v4 HIT  ['TI'] []
Pedersen1999           POS TI+AB | v3 HIT  [1]  | v4 HIT  ['C1', 'C4'] []
KlinkaReimchen2002     POS TI+AB | v3 miss []  | v4 HIT  ['TI'] []
NEG_DaleAdamsBowyer1994_functional_response NEG TI+AB | v3 miss []  | v4 miss [] []
NEG_ThompsonBurhans2003_nest_camera NEG TI+AB | v3 miss []  | v4 miss [] []
Murray1995             POS TIonly | v3 miss []  | v4 HIT  ['TI'] []
Temple1987             POS TIonly | v3 miss []  | v4 miss [] []
```
