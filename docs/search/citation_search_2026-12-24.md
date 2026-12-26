# Backward citation search, 24 December 2026

Why it was run and what it found: [ai_use_log.md](../ai_use_log.md), section 5. The method was written before any of the new records were screened.

## Method (backward citation searching)
1. Take the 921 papers going to full text. 834 have a DOI; 829 were matched in OpenAlex and 789 of those have a reference list there.
2. Pool their references: 20,308 different works, 19,867 retrieved.
3. Remove works already in the four Web of Science exports (matched on DOI, or on the full title).
4. Keep a work if its title or abstract matches the wording filter below and at least 2 of the included papers cite it.
5. Screen under manual v1.5. Unsure records and records with no abstract go to the human reviewer.

## How the cut-off was chosen
| Cited by at least | New records to screen | Missed known papers caught (of 119) |
|--:|--:|--:|
| 1 paper | 732 | 68 |
| 2 papers | 294 | 47 |
| 3 papers | 172 | 39 |

Counts of records include the known papers themselves. Two was chosen because it gives the better return for the reading and stays under the 500-record limit agreed for going ahead without asking. Lowering it to one later only adds records.

## Limits
- The wording was written after seeing the titles of the missed papers, and the cut-off was chosen on the same list, so those catch counts are optimistic. As a check on papers not used to write it, the wording matches this many of the papers already included: HT 187 of 353, NT 206 of 267, NA 92 of 132, HA 77 of 160. It is weaker for human papers.
- References of the papers with no DOI or no OpenAlex list are not covered.
- Books and papers never cited by an included paper cannot be found this way.

## Wording filter
Same syntax as the Web of Science strings, applied by a local script to title and abstract. A work passes if it matches either group.

Natural predators:
```
TS=("hunting success" OR "hunt success" OR "hunting efficien*" OR "predation success" OR "predatory success" OR "kill success" OR "attack success" OR "strike success" OR "capture success" OR "capture efficien*" OR "pursuit success" OR "chase success" OR "foraging success" OR "prey capture*" OR "kill rate*" OR "killing rate*" OR "kills per" OR "successful hunt*" OR "unsuccessful hunt*" OR "cooperative hunt*" OR "cooperatively hunt*" OR "co-operative hunt*" OR "group hunt*" OR "hunting behav*" OR "predatory behav*" OR "hunting attempt*" OR "attempted predation" OR kleptoparasit* OR ((hunt OR hunts OR hunting OR attack OR attacks OR chase OR chases OR strike OR strikes OR pursuit* OR stalk*) NEAR/5 (success* OR unsuccessful* OR failed OR failure* OR escap*)))
AND TS=(predator* OR predation OR predatory OR carnivor* OR raptor* OR prey OR lion OR lions OR leopard* OR cheetah* OR tiger* OR jaguar* OR puma OR pumas OR cougar* OR lynx* OR wolf OR wolves OR "wild dog*" OR hyena* OR hyaena* OR dhole* OR dingo* OR coyote* OR bear OR bears OR chimpanzee* OR hawk* OR falcon* OR eagle* OR kestrel* OR sparrowhawk* OR harrier* OR merlin* OR raven* OR tern OR terns OR gull* OR heron* OR egret* OR pelican* OR osprey* OR penguin* OR whale* OR dolphin* OR porpoise* OR seal OR seals OR "sea lion*" OR shark* OR sailfish OR marlin* OR snake* OR rattlesnake* OR crocodil*)
NOT TI=(insect* OR arthropod* OR spider* OR beetle* OR wasp* OR mantis OR mantid* OR ladybird* OR parasitoid* OR mite OR mites OR copepod* OR zooplankton OR dragonfl* OR ant OR ants OR mosquito* OR aphid* OR bat OR bats OR lizard* OR larva* OR larvae OR nest OR nests OR nestling* OR egg OR eggs OR dinosaur* OR fossil* OR model OR models OR theory OR livestock)
```

Human hunting and fishing:
```
TS=(((hunter OR hunters OR bowhunt* OR archery OR hunting OR shooting OR sharpshoot* OR culling OR culled) NEAR/15 ("wounding rate*" OR "wounding loss*" OR wounded OR crippled OR crippling OR unretrieved OR unrecovered OR "not retrieved" OR "shots fired" OR "shots per" OR bagged OR "hunter success" OR "hunting success" OR "harvest success" OR "success rate*" OR "hunting ability" OR "hunting efficien*" OR "hunting return*" OR "return rate*" OR "pursuit success" OR "encounter rate*" OR "kills per" OR "kill rate*")) OR "embedded shot*" OR "embedded pellet*" OR "shotgun pellet*" OR "embedded and ingested shot" OR "ingested and embedded shot" OR "crippling loss*" OR "crippling rate*" OR "hunter success" OR "hunter efficien*" OR "persistence hunt*" OR "blowpipe hunt*" OR "struck and lost" OR "struck-but-lost" OR "hunting loss*" OR "hooking success" OR "hooking efficien*" OR "hooking rate*" OR "hook performance" OR "hooking performance" OR "landing success" OR "landing rate*" OR "angler success" OR "angling success" OR "hook loss" OR ((bait OR baited) NEAR/3 hook*))
NOT TI=(poach* OR "bycatch" OR "by-catch" OR discard* OR gillnet* OR aquaculture)
```
