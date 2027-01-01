# Screening manual

Version 1.7, 1 January 2027 (1.1 adds rule 34 on gear trials; 1.2 revises rules 1, 3, 25 and 29 and adds rules 35-39 after in-app screening; 1.3 revises rule 14 on bushmeat and adds rule 40 on mixed methods; 1.4 adds rule 41, the success-or-failure rule for human modules, see section 14; 1.5 adds rules 42-59 from the last screening rounds, the stopping rule and its checks, and updates section 11 to match how AI screening was done; 1.6 records the rulings of 24 December, see section 14; 1.7 adds rules 60-62 for full-text screening). This manual explains how to screen records for the systematic review of predation success by human and natural predators. A second reviewer, or an AI model, should be able to follow it without further instructions. The short version is in [screening_criteria.md](screening_criteria.md), and the flowchart is in [figures/screening_flowchart.png](figures/screening_flowchart.png). If the two documents ever disagree, this manual applies.

## Contents

1. Purpose and research questions
2. What a useful record looks like
3. Definitions
4. Stage 1: title and abstract screening
5. Eligibility rules with rationale
6. Worked examples
7. Common traps
8. ASReview workflow
9. Records with no abstract
10. Stage 2: full-text screening
11. Instructions for an AI screener
12. Checking agreement between reviewers
13. Changing the rules
14. Amendments

---

## 1. Purpose and research questions

The review compares how often predators succeed when they hunt wild vertebrates. It covers human hunters, fishers and trappers, and natural predators of the species that humans hunt. It asks three questions:

1. **Overall success.** How do human and natural predators compare in how often a hunt ends in a kill?
2. **Stage differences.** At which stages of the predation sequence (encounter, approach, attack, kill, loss) do humans and natural predators differ most?
3. **Wounding and loss.** How often is prey hit or caught but then lost, and how does this compare between predators?

Records come from four Web of Science searches, each screened in its own ASReview project:

| Module | Predator | Realm |
| :-- | :-- | :-- |
| HT | Human | Terrestrial (hunting, trapping) |
| HA | Human | Aquatic (fishing, marine mammal hunting) |
| NT | Natural | Terrestrial |
| NA | Natural | Aquatic |

A record found by more than one module is screened once, in the first project of the order HT, HA, NT, NA. Its `modules` column lists every module that found it.

## 2. What a useful record looks like

A record is useful if **at least one success number for the analysis can be taken from it**. The analysis needs observed counts of prey at one or more stages of a hunt. The most valuable form is a stage proportion: successes divided by tries at the same stage. Examples are kills per shot, attacks per stalk, fish landed per strike, and animals wounded and lost per animal hit.

At title and abstract the reviewer only has to judge whether such numbers are **likely** to be in the paper. Abstracts rarely show denominators, so this stage is deliberately inclusive. The hard cut is made at full text.

The question to ask is: **"Could this paper give us an observed count of what happened when a predator hunted wild vertebrate prey?"** Ask it about the data, not about why the paper was written. A paper that uses hunter sightings to estimate moose numbers still reports moose seen per hunter-day.

## 3. Definitions

**Wild prey.** A free-living vertebrate (mammal, bird, fish, reptile, amphibian) that is not owned or managed as stock. Feral animals (goats, pigs, pigeons) count as wild. Animals stocked into natural lakes and rivers count as wild once released.

**Human predator.** A person who hunts, fishes or traps for recreation, food or sale. This includes Indigenous and ethnographic hunters, and culling done by ground hunters on foot or with dogs.

**Natural predator.** A non-human vertebrate predator whose prey includes a species that humans hunt anywhere in the world (for example wolves on elk, leopards on chital, ravens on pigeons, seals on salmon). This is the prey-overlap rule used to build the NT and NA searches. Once a paper is found, that predator's hunts on any wild vertebrate prey count (rule 1).

**Stages of a hunt.** These are defined in the same way for both kinds of predator:

| Stage | Meaning | Hunting example | Fishing example | Natural predator example |
| :-- | :-- | :-- | :-- | :-- |
| Encounter | Prey detected | Deer seen | Fish encounters gear | Wolf detects elk |
| Approach | Pursuit begun | Stalk started | Fish follows or inspects lure | Cheetah begins stalk |
| Attack | Final attempt made | Shot fired | Bite or strike | Final rush, strike, lunge |
| Kill | Prey killed or captured | Deer killed | Fish hooked and landed | Prey captured |
| Loss | Hit or caught, but not obtained | Wounded and not recovered | Bite-off, escape, struck and lost | Kill stolen, prey escapes injured |

An encounter counts even if the prey could not be taken legally or was out of range. Not attacking after an encounter is a choice, whatever the reason (legality, waiting for a bigger animal, a healthy adult the predator passes up). The reason is not recorded.

**Success measures.** The three kinds of data, in order of value:

- **Stage proportions:** successes divided by tries at one stage or across several (kills per encounter, kills per shot, attack success). This is the main data.
- **Rates per time:** kills or sightings per hunter-day, per hour, or per predator per day. This is a bonus.
- **Hunter season success:** the % of hunters who killed at least one animal in a season. This is context only.

**Prey-side rates.** Measures with the prey population as the denominator: harvest rate (% of the population killed), survival, cause of death. These do not describe how well the predator hunts. The only exception is wounding prevalence (see rule 25).

## 4. Stage 1: title and abstract screening

Work through the questions in order. **The first "no" makes the record irrelevant.** If you can't tell at any step, label it **relevant** and tick **Needs full text**.

| Step | Question | If no |
| :-- | :-- | :-- |
| 0 | Does the record have an abstract? | Send it to the manual queue (section 9). Do not decide it. |
| 1 | Is the prey a wild or feral vertebrate in a field setting? | Irrelevant |
| 2 | Is the predator a human hunter, fisher or trapper, or a vertebrate natural predator (rule 1)? | Irrelevant |
| 3 | Does the paper observe prey being detected, approached, attacked, killed or captured, wounded or lost, or report the % of live prey carrying wounds? | Irrelevant |
| 4 | Is it based on real observations, or is it a review? | Irrelevant |

If the record passes all five steps, label it **relevant**. Then tick any of the three flags that apply and add notes (section 8).

## 5. Eligibility rules with rationale

These rules settle the cases the questions alone don't. They are numbered so that reviewers can cite them in notes and when resolving disagreements.

### Prey and predator

| # | Rule | Rationale |
| :-- | :-- | :-- |
| 1 | Prey must be wild vertebrates. The searches target natural predators of species that humans hunt, but a natural predator hunting other prey (e.g. coyotes on voles, raptors on shorebirds) is also included. | The prey-overlap rule keeps the searches focused. Hunts on other prey still give a baseline success rate for that predator (decided 19 Dec 2026). |
| 2 | Feral animals count as wild. | They live and escape like wild animals. |
| 3 | Free-ranging semi-domestic reindeer count as wild prey. Reindeer kept like livestock (fenced, corralled or closely herded) are excluded. | Free-ranging reindeer detect and escape predators like wild ones (decided 19 Dec 2026). |
| 4 | "A species humans hunt" means hunted anywhere, not necessarily in the study area. Pest shooting counts as hunting. | Avoids judging local legality. |
| 5 | Natural predators must be vertebrates. | Matches the scope of the searches. |
| 6 | Scavenging is not predation and is excluded. | There is no hunt to succeed or fail at. |
| 7 | A kill stolen by another predator counts as **loss**, with a note. | It is the closest natural equivalent of a wounded animal that is never recovered. |

### Human hunting

| # | Rule | Rationale |
| :-- | :-- | :-- |
| 8 | Culling done by ground hunters (on foot, from stands, with dogs) is included, with the note `cull`. Aerial shooting, poison and traps set for removal are excluded. | Ground culling involves the same stages as hunting and the prey can detect and escape. The other methods don't. The note allows a sensitivity check. |
| 9 | Shooting from aircraft is excluded, recreational aerial hunting included. | Same reason as rule 8. |
| 10 | Ethnographic hunters are included, with the note `ethnographic`. | Allows traditional and modern hunting to be compared. |
| 11 | The `ethnographic` note covers traditional or forager hunting. Modern Indigenous subsistence hunting with rifles is treated as ordinary hunting. | The note marks a hunting style, not an identity. |
| 12 | Recreational, subsistence and commercial hunting and fishing are all included. | All are human predation. |
| 13 | Hunting with dogs is included, because the dog is a tool. Falconry is excluded, per the protocol. Hunts where the dog itself makes the kill (e.g. sighthound coursing) are excluded from every module. This is a stated limitation (section 14, 24 December). | A trained hawk or sighthound is neither a human hunter nor a wild predator (dogs decided 20-21 Dec 2026). |
| 14 | Poaching (illegal hunting) is excluded. Legal or customary bushmeat (wild-meat) hunting, for food or for sale, is included like any other commercial or subsistence hunting. Add the note `bushmeat`. Where legality is unclear from the abstract (e.g. hunting in or near a park), include and check at full text. Subsistence or commercial wild-meat hunting that is technically prohibited stays in with a legality note. Killing protected species, or hunting inside a national park, counts as poaching. | Bushmeat hunters mostly use the same methods as other hunters (shotguns, plus snares), and many studies are researcher hunter follows with good encounter and catch data. Poaching data are poor and hidden (revised 20 Dec 2026; until then all bushmeat was excluded). |
| 15 | Human trapping is included. Captures per trap-night are a rate per time. Captures per animal that visits a trap are a stage proportion. | Uses the same denominators as the rest of the review. |
| 16 | Commercial fishing is included (mostly catch per effort). Bycatch is excluded. | Bycatch is not the target of the hunt. |
| 17 | In catch-and-release angling, catching the fish counts as success even though it is released. | The capture succeeded. Release happens afterwards. |
| 18 | Researchers capturing animals (darting, netting, live-trapping for collars) is excluded. | It is not predation. |
| 19 | Lab and captive studies are excluded. Natural water bodies are included, stocked or not. Fully controlled systems (hatchery ponds, experimental ponds, enclosures, tanks) are excluded. Stocked community ponds and put-and-take waters are included if the fish behave naturally, with the note `stocked pond`. Freshly stocked hatchery fish and pen-reared game birds are excluded, even in natural habitat. A foraging study that gives no setting and is probably a lab study is excluded. | Behaviour in controlled systems doesn't reflect real hunts. |
| 34 | Gear trials (hook, lure or bait comparisons) are included only if they report stage counts for the fishing (bites or strikes, hooked, landed, lost) or a catch rate per angler effort. Add the note `gear trial`. At extraction, use the standard or control gear (or pool the arms) and treat gear type as a moderator. Trials that report only injury, hooking location or release mortality are excluded. | Gear trials are often the only angling papers that count each stage, but they are manipulations, not ordinary fishing. Injury after capture says nothing about hunting success. |
| 39 | Gill nets and other passive nets are excluded, and so are active commercial nets (purse seine, trawl, seine). Dip nets and cast nets worked by hand by one fisher are included. In papers comparing nets with hook gear, use only the hook data. | Nets don't match the question: there is no active strike or attack to succeed or fail (decided 19 Dec 2026). |
| 40 | Papers that pool several methods (e.g. eradication or subsistence studies mixing ground shooting, dogs and traps or snares) are included with the note `mixed methods, filter by method at extraction`. At extraction, keep only data from methods that are in scope, or drop the paper if they can't be separated. | Abstracts rarely split results by method, and the in-scope part is often reported separately in the full text (decided 20 Dec 2026). |
| 41 | **Human modules (HT, HA) only.** A paper is relevant only if it reports a success-or-failure proportion: per-attempt or per-stage data, losses or wounding, the % of hunters or anglers who succeeded (or filled a tag or permit), the % of trips or days with zero catch, or sightings and kills per unit effort reported together (which give kills per encounter). A paper that reports only a rate with no failures in it (fish per angler-hour, kg per hunter-hour, birds per hunter-day, catch per set, CPUE used as a stock index) is irrelevant, with the note `PER-EFFORT ONLY` so it can be pulled back. If the abstract doesn't say which kind of number it reports, keep it and tick Needs full text. Exception (HT, decided 21 Dec 2026): human kill rates per unit effort (kills per hunter-day, offtake per hunter-hour) are relevant with the note `R family`, the same treatment as natural-predator kill rates (rule 22), so both sides of the rate comparison are kept. Sightings-only rates, effort-only tracking and trapping data stay out. HA is not covered by this exception: catch per angler-hour and similar rates stay out there. | A rate with no failures can't be turned into a success proportion, so it can't be compared with natural predators. Per-effort-only papers dominated HA and stopped it from ever reaching its stopping rule (decided 21 Dec 2026, section 14). |

### Data

| # | Rule | Rationale |
| :-- | :-- | :-- |
| 20 | The stages are encounter → approach → attack → kill → loss. Record whichever a paper reports. A jump across stages (e.g. encounter → kill) is allowed if you note which stages it spans. | Few papers report every stage. |
| 21 | Stage proportions are the main data. Rates per time are a bonus. Hunter season success is context only and is never converted to a daily rate. | Stage proportions are comparable across predators. Rates depend on how time is counted, and season success depends on bag limits and on when hunters give up. |
| 22 | Natural predator kill rates (kills per predator per day, days per kill) are included at title and abstract as rate-per-time data. | They are the natural equivalent of kills per hunter-day. |
| 23 | Include at title and abstract if the paper works with observed hunts, kills, sightings or attempts, even if it then fits a model. At full text, extract only observed counts or rates calculated directly from them. Model outputs and predictions are never extracted. Pure simulations are excluded. | The review needs actual data, not model estimates. |
| 24 | Prey-side rates are excluded: harvest rate as % of the population, survival, cause of death. | They measure the effect on the prey population, not hunting success. |
| 25 | Exception to rule 24: wounding prevalence (the % of live animals carrying pellets, bite scars or other injuries) is included, with the Wounding flag. This includes reviews where injury causes are mixed; extract the % of the population showing injury. | It is evidence for research question 3. |
| 26 | Small samples are included, with the note `n<10` when fewer than 10 attempts are reported. | Small samples carry little weight in a meta-analysis. A sensitivity analysis drops them. |
| 27 | Reviews are included and flagged Review. Their data is taken from the original papers, so nothing is counted twice. | Reviews lead to primary studies. |
| 28 | When the same dataset appears in several papers, all of them are screened in. Duplicates are merged at extraction. | Overlap is easier to judge from full texts. |
| 35 | A rate of attempts with no outcome (e.g. porpoise capture attempts, or buzzes, per hour) is included as rate-per-time data. | It still measures hunting effort and can pair with kill rates from other papers. |
| 36 | Natural predators hunting birds on land or shore (e.g. raptors on shorebirds) belong in NT, even if they were found in NA. Label them relevant in whichever module they appear in, and note the module. | Records can't be moved between ASReview projects. |
| 37 | Papers whose kills are only predicted by a model (e.g. GPS-cluster kill sites never checked in the field) are excluded, even if the model was trained on field-checked sites. Papers with field-verified kills are included. | Applies rule 23 to kill-rate studies. |
| 38 | Fenced areas are included when conditions stay wild: prey free-ranging inside the fence, natural hunting and escape possible (e.g. large private game reserves). Small enclosures and pens stay excluded (rule 19). | What matters is whether hunts and outcomes match what would happen in the wild (decided 19 Dec 2026). |

### Added in version 1.5

Decided by human review between 20 and 22 December 2026, as the cases came up.

| # | Rule | Rationale |
| :-- | :-- | :-- |
| 42 | Domestic cats (feral or free-ranging) and feral or free-roaming domestic dogs are excluded as predators. | They are not wild predators. Rule 2 on feral animals applies to prey. |
| 43 | Captive-raised predators released into the wild are included, with a note. | They hunt wild prey in natural conditions. |
| 44 | Prey presented in a container or by an experimenter (e.g. prey in a jar, artificial prey) is excluded. | The prey can't escape. |
| 45 | Capture attempts detected by a sensor on the predator (accelerometer, mouth-opening sensor, echolocation buzzes) are included under rule 35. Success inferred only from body condition or dive shape is excluded. | A detected attempt is an observed event. Body condition is not. |
| 46 | Counts of shots or volleys heard by recorders are excluded. | The shots can't be tied to an animal or a hunter. |
| 47 | A single observed attack (n = 1) is included with the note `n<10`. | Extends rule 26. |
| 48 | A record that belongs in another module is labelled relevant where it was found, with the note `belongs in HT` (or HA, NT, NA). | Extends rule 36 to all modules. |
| 49 | Embedded shot in live birds counts as wounding. Hooking injuries in living fish count too, with a note that some come from intended catch and release. | Both show attacks the prey survived. |
| 50 | Protected or non-target birds crippled by legal hunters are included, with the Wounding flag and a caution note. | It is loss during legal hunting. |
| 51 | Papers that mention wounding loss as something observed in the hunt, but give no number, are included with Needs full text. Passing mentions are excluded (e.g. lost carcasses as a lead source for scavengers). | The full text often holds the count. |
| 52 | Papers that mention hunter success without saying how it was measured are included with Needs full text. Satisfaction surveys, attitude surveys and economic site-choice models are excluded unless they clearly report success data. | Same reason as rule 51. |
| 53 | Harvest mortality of tracked animals is excluded unless shot animals are split into retrieved and lost. The share of the fish present that get caught is also excluded. | Both are prey-side rates (rule 24). |
| 54 | Whaling and seal hunts are included if the paper reports shots fired, misses, or animals struck and lost. Papers that only describe wounds or time to death in landed animals are excluded. | Landed animals are all successes. |
| 55 | Setline and longline camera studies are included if they count stages (approach, bite, hooked, lost). Longline papers that give only a hooking rate per hook, and hook trials that give only the share deep-hooked, are excluded. | Only stage counts give a success proportion. |
| 56 | Bycatch and depredation: bycatch papers are excluded (rule 16). Catch taken off the line by whales or sharks counts as loss. | Follows rule 7. |
| 57 | Animals admitted to wildlife rehabilitation centres are excluded, even with gunshot injuries. | Patients are not a sample of the population. |
| 58 | Hunts recalled in interviews with no count of hunts are excluded. | There is no denominator. |
| 59 | Books, book chapters and handbook entries are excluded. | Their data come from other sources and access is poor. |

### Added in version 1.7 (full-text screening)

| # | Rule | Rationale |
| :-- | :-- | :-- |
| 60 | **Human modules (HT, HA) only.** Animals killed per hunter per year or season, with no days, trips or failures, is excluded at full text. | It is not a rate per unit of effort, and it can't be compared with kills per day. |
| 61 | Observed values that appear only in a graph or a public data file are included. Values read off a graph are marked approximate at extraction. Values that exist only inside a fitted model are still excluded (rule 23). | The data are real. Only the way they are printed differs. |
| 62 | An attempt rate taken only from clips of hunts already under way is excluded, unless the clips also show outcomes. | The time between hunts is missing, so the rate comes out too high. |

### Process

| # | Rule | Rationale |
| :-- | :-- | :-- |
| 29 | Title and abstract screening is inclusive. A human reviewer who is unsure labels the record relevant and ticks Needs full text. An AI screener that is unsure stops and asks a human reviewer before labelling. | Missing a relevant paper costs more than reading one extra full text, and every uncertain call is checked by a human (decided 19 Dec 2026). |
| 30 | Use the label, three flags (Review, Needs full text, Wounding) and short notes. | Keeps screening fast. Everything else is extracted later. |
| 31 | Records with no abstract go to the manual queue. A human reviewer checks the paper itself, and AI never decides them. AI may search the web for the missing abstract or full text. If it finds one, the record is screened from that text with the note `abstract found online`. | A title alone is too little to judge reliably. |
| 32 | The 1980–2026 date window comes from the protocol. It is on hold at title and abstract: earlier papers that pass every other rule are kept with the note `pre-1980`, and the cut-off is decided later. All languages are kept if there is an English abstract. | Dropping them later is easy, finding them again is not. |
| 33 | Labels made before version 1.0 are rechecked against this manual before screening continues. | Keeps the labels consistent. |

## 6. Worked examples

These are real records from the HT and NT projects.

**Relevant**

| Record | Why |
| :-- | :-- |
| Contribution of dogs to white-tailed deer hunting success (2013, HT) | Reports deer encounter rates and harvest per hunter-day for camps with and without dogs, so kills per encounter can be calculated. A likely stage proportion. |
| Population dynamics of Newfoundland moose using cohort analysis (1988, HT) | The purpose is population estimation, but the paper reports kills per day and moose seen per day from hunters. Dividing one by the other gives kills per encounter. |
| Hunter observations as an index of moose population parameters (1999, HT) | Moose seen per hunter-day is an encounter rate per time. Relevant, even though the paper is about monitoring the moose population. |
| Harvesting a red-listed species: willow ptarmigan in Norway (2018, HT) | CPUE of 0.77 ptarmigan per hunter-day is a kill rate per time. |
| Feral goat control in Egmont National Park (2003, HT) | Kills per hunter-day by ground hunters with dogs. Relevant with the note `cull` (rule 8). |
| Coping with wild boar in a conservation area, Argentina (2017, HT) | Recreational hunters shooting from stands and with dogs, with harvest and effort recorded. Relevant with `cull`. |
| Cases of sable hunting on musk deer in Yakutia (2022, NT) | 31 recorded hunts with success by snow conditions. Could give a per-attack proportion. Needs full text. |
| Aerial attacks by common ravens on feral pigeons (1998, NT) | 5 attacks, 1 successful: a per-attack proportion. Relevant with `n<10` (rule 26). |
| Kill rates and food consumption of leopards in Bardia, Nepal (2009, NT) | Days per kill is a natural predator kill rate (rule 22). |
| The influence of food and temperature on wild boar density, Switzerland (2005, NT) | Hunting bags plus the number of hunters over 25 years, so kills per hunter may be derivable. Human hunting data in a natural module is fine. |

**Irrelevant**

| Record | Step | Why |
| :-- | :-- | :-- |
| Effect of hunting on annual survival of Canada geese in Utah (1992, HT) | 3 | Band recoveries give the % of the population killed (prey-side, rule 24). No hunter effort, no wounding data. |
| Weather conditions affecting white-tailed deer harvest in Iowa (2023, HT) | 3 | Harvest totals only, with no effort. |
| Landscape heterogeneity reduces coyote predation on fawns (2017, NT) | 3 | Fawn mortality risk is prey-side. No coyote attempts. |
| Estimating size and trend of the North Interlake caribou population (2012, NT) | 3 | "Encounter rate" is researcher detection in a capture-recapture study, not predation. |
| Efficacy of GPS cluster analysis for predicting black bear carnivory sites (2016, NT) | 3 | Measures how well researchers find kill sites, not how well bears hunt. |
| Native prey distribution and wolf predation on livestock (2016, NT) | 1 | The prey is cattle. Elk appear only as distribution data. |
| Effects of recreational disturbance on foraging waders (1998, NT) | 1 | The waders' prey are invertebrates. |
| Genetic rescue modulated by migration and hunting rate (2023, NT) | 4 | A simulation of horn evolution. |
| Motivations and support for regulations among turkey hunters (2018, HT) | 3 | Attitudes only. |
| Factors affecting gobbling activity of wild turkeys (1997, HT) | — | Borderline. Gobbling is the outcome, but hunter effort and success are used as data. Relevant with Needs full text (rule 29). |

## 7. Common traps

- **The paper's purpose.** Many hunting papers aim to estimate population size. Judge the data they contain, not their aim.
- **"Harvest rate."** This can mean kills per hunter (relevant) or the % of the population killed (prey-side). Check which one the paper means.
- **"Encounter."** This can mean a researcher detecting an animal (capture-recapture, camera traps). That is not predation.
- **"Hunting success" used loosely.** Activity or diet papers sometimes mention hunting success as an interpretation without any data on hunts.
- **Livestock mixed with wild prey.** Keep the record if the wild prey part has outcome data (e.g. snow leopards killing both livestock and bharal).
- **Hook and lure trials.** The circle-hook literature is large. Most of it is about injury and release mortality, which is out (rule 34). Keep only trials with strike, hook or landing counts, or catch per effort.
- **Records in the "wrong" module.** Human hunting data found by a natural module, or the reverse, is screened on its own merits.

## 8. ASReview workflow

Each module has its own ASReview LAB project. For each record:

1. Read the title and abstract. If there is no abstract, skip it and add it to the manual queue (section 9).
2. Work through steps 1–4 in section 4.
3. Click **Relevant** or **Irrelevant**.
4. For relevant records, tick any flags that apply:
   - **Review**: a review or synthesis, to be used for citation chasing.
   - **Needs full text**: you couldn't tell from the abstract.
   - **Wounding**: wounding, crippling, loss or wounding prevalence data.
5. Add a short note where it helps:
   - irrelevant records: the step that failed and a few words, e.g. `Q3: prey-side survival only`
   - relevant records: `cull`, `ethnographic` or `n<10` where they apply.

The other tag groups in the projects (Region, Realm, Predator, Stage reported, Measure type) are optional at this stage. Those details are taken from the full text at extraction.

Labels train the active learning model. A label that is wrong in a systematic way changes what the model shows you next, so recheck labels when the rules change (rule 33). Stop screening according to the rule below.

### Stopping rule

Each module stops after **100 irrelevant records in a row**, set in ASReview on 19 December 2026. This follows the SAFE procedure (Boetje and van de Schoot 2024, doi:10.1186/s13643-024-02502-7), whose experts considered 50 in a row a reasonable minimum. After a module stops, four more checks are run: the share of records screened, whether the held-back known studies were reached, the shape of the recall plot, and a second model of a different type. Section 14 has the results.

On 26 December the records left after stopping were screened as well (section 14), so the final set does not depend on this rule.

## 9. Records with no abstract

Records with no abstract are never labelled from the title alone and never decided by AI. They go to a manual queue, where a human reviewer finds and skims the paper itself and then applies section 4 as usual. At export there were 112 in HT, 56 in HA, 8 in NT and 2 in NA. The `no_abstract` column in each module's CSV identifies them. Ten were labelled by AI against this rule (section 14, 24 December).

## 10. Stage 2: full-text screening

For each record labelled relevant:

1. Obtain the full text.
2. Apply steps 1–4 again with the full information.
3. Find which observed numbers are reported, using the stages in section 3:

| Found | Outcome |
| :-- | :-- |
| Stage proportions (successes ÷ tries, including wounding prevalence) | **Include: main dataset** |
| Only rates per time | **Include: rates per time** (analysed separately, never pooled with proportions) |
| Only hunter season success | **Include: context** (human only, never converted) |
| None of these, or only model outputs | **Exclude**, and record the reason for PRISMA |

4. Rates per time are compared between predator types only when they are expressed per hour of active hunting. Per-day rates are descriptive only, because a hunter-day and a predator-day do not measure the same time.
5. When a paper reports both an encounter rate and a kill rate for the same hunts (e.g. moose seen per day and moose killed per day), calculate kills per encounter and use it as a stage proportion.

Reasons for exclusion at full text: wrong prey, wrong predator, no outcome data, only model outputs, only prey-side rates, duplicate dataset, full text not available.

## 11. Instructions for an AI screener

When an AI model pre-screens records, give it this manual and the following instructions.

- Screen one record at a time, using only its title and abstract.
- If the abstract is empty, search the web for it (rule 31). If none is found, return `manual` and do not judge the record.
- Otherwise apply steps 1–4 in section 4 and the rules in section 5. When unsure, return `ask` and say what the question is (rule 29). Do not guess.
- Return one line of JSON per record:

```json
{"id": "<record id>", "decision": "relevant | irrelevant | manual | ask", "failed_step": "1 | 2 | 3 | 4 | null", "flags": ["review", "needs_full_text", "wounding"], "note": "<at most 20 words, naming the rule number where one applies>"}
```

- AI decisions may be entered in ASReview when a human reviewer has approved AI screening for that project, as was done here from 18 December 2026. Every AI label carries a note that starts with `Claude` and the date, so it can be filtered and checked. Enter labels through the app, not the database, so they count towards the stopping rule.
- Work in batches of 50 to 100 per module and check in with the human reviewer between batches.
- Each batch is spot-checked by a human. Every irrelevant decision with a borderline note is reviewed, plus a random sample of the rest.

## 12. Checking agreement between reviewers

Before a second reviewer (human or AI) screens on their own:

1. Both reviewers screen the same calibration set of about 50 records from one module, independently.
2. Compare the decisions. Calculate the agreement and Cohen's kappa.
3. Discuss every disagreement, find the rule that settles it, and add an example or rule to this manual if none exists.
4. Repeat with a new set if agreement is low.

Record the calibration results in the repository for the methods section.

## 13. Changing the rules

When a new edge case comes up:

1. Decide it, and write it down as a new numbered rule with its rationale.
2. Increase the version number at the top of this manual and of `screening_criteria.md`.
3. Recheck any labels the change affects.

## 14. Amendments

Dated changes to the rules after screening began, with their effect on labels already made.

### 21 December 2026: success-or-failure rule for human modules (rule 41)

**Change.** In HT and HA, papers that report only a catch or kill rate per unit effort, with no failures, are no longer relevant at title and abstract. Papers reporting any success-or-failure proportion stay in (see rule 41).

**Why.** Rate-only papers can't give a success proportion, so they can't enter the main comparison with natural predators. They made up most HA includes, and HA could not reach its stopping rule of 100 irrelevant records in a row.

**Recheck of existing labels.** Every included record was rechecked against rule 41 before any change. Records already tagged per attempt, per encounter, per shot, Loss or Wounding were kept without change. The rest were read one at a time. Flipped records keep their tags and get the note `PER-EFFORT ONLY (rule amendment 21 Dec 2026 ...)` followed by their old note. Kept records where the abstract was unclear get Needs full text and a note. Records with no abstract keep their earlier human decision. A copy of each results database was saved first (`results.copy_before_rule_amendment_2026-12-21.db`).

| Module | Includes before | Flipped to irrelevant | Kept, Needs full text added | Includes after |
| :-- | --: | --: | --: | --: |
| HT | 346 | 147 (42%), then 110 returned as R family | 32 | 309 |
| HA | 499 | 398 (80%) | 17 | 101 |

**Safeguard.** Before applying, the share of a module's includes that would flip was checked. If it was over half, a random sample was shown for human review before any change. HT was under half and was applied. HA was over half (about 330 of 499 projected from a random sample of 45), so the sample went to human review first. Human review approved applying the rule, and approved again when the full read found 398 flips rather than 330. The extra flips were mostly hook-type longline trials and creel catch-per-hour surveys. Flipped records include 3 HT and 15 HA baseline (prior) labels.

**Effect on stopping.** The stopping rule counts irrelevant records in a row from the most recent screening decisions, so flipping earlier labels does not change the current run. It now builds faster because new rate-only records are labelled irrelevant.

**Files.** Full lists of changed records: `screening/rule_amendment_2026-12-21/HT_changes.csv` and `HA_changes.csv` in the project files (record id, title, change, old note).

**Human kill rates returned (HT).** After the recheck, human review decided that human kill rates per effort should be treated like natural kill rates. 110 of the 147 HT flips were relabelled relevant with a note starting `R family (human kill rate per effort ...`. The other 37 stay out: hunter sightings per effort with no kills (moose observation indices), effort-only GPS tracking, trapping, and papers with no effort denominator.

**Pulling records back.** Filter ASReview notes for `PER-EFFORT ONLY` to list every record this amendment removed, for example to build a secondary per-effort dataset later.

### 22 December 2026: screening finished, new rules and stopping checks

**Change.** Rules 42-59 were added, and rules 13, 14, 19, 31, 32 and 39 were extended. They record decisions made during screening.

**Final counts.** All four modules reached the stopping rule.

| Module | Screened in the queue | Relevant when it stopped | Share of all records labelled | Relevant after the checks, starting labels included |
| :-- | --: | --: | --: | --: |
| HT | 1,443 | 319 | 72% | 353 |
| HA | 1,279 | 151 | 90% | 160 |
| NT | 924 | 231 | 77% | 267 |
| NA | 720 | 105 | 66% | 132 |

"Screened in the queue" and the next column leave out the starting labels. The last two columns include them. The last column totals 912. No minimum share was fixed in advance, so this check is descriptive only.

**Checks after stopping.**

- **Held-back known studies.** 13 were held back. The searches had retrieved 6 of them, and screening reached all 6 (5 relevant, 1 excluded as rate-only under rule 41). The other 7 were never in the search results (6 on natural predators, 1 on human hunting), which is a gap in the searches and not in the screening.
- **Second model.** Extra trees plus naive Bayes, instead of the support vector machine ASReview used, ranked the unscreened records. Three were added after human review (HT 695, NT 21, NA 1070). They are stored in ASReview outside the queue and count only in the last column.
- **Replay with the second model.** The whole screening was simulated again with the second model, the same starting labels and the same stopping rule. By its own stopping point it had found 98.4% of the relevant records in HT, 88.7% in HA, 99.6% in NT and 99.0% in NA. The support vector machine did about the same in this replay (99.1%, 90.7%, 100% and 100%). HA was screened well past the point where either model would have stopped. Unscreened records count as irrelevant here, so the replay shows how the two models compare and not the true recall.
- **Random 10% of unscreened records.** 145 were read and none was a clear miss. The upper 95% limit on the miss rate is about 2%, or roughly 30 of the 1,419 unscreened records.
- **Random 10% of excluded records.** 371 were rechecked: every title, and the relevant abstract text. Three were changed to relevant (0.8%, 95% interval 0.2% to 2.3%): HT 1060, HT 1201 and NT 320.
- **Exclusions older than a rule change.** Records excluded early on were compared with later rules, as rule 33 requires. Human review changed 18 to relevant, including the three from the random sample.

| Records changed to relevant | Why |
| :-- | :-- |
| NT 136 | Lynx kill rates on free-ranging semi-domestic reindeer (rule 3) |
| NA 45, 194, 302, 589, 592, 926, 961, 965 | Capture attempts or captures detected by sensors (rule 45) |
| NA 1016 | Gulls stealing fish from puffins, with attacks and success (rule 7) |
| NA 960 | A single observed hunt (rule 47) |
| NT 113, 205, 320 | Observed wolf and cougar kills or kill rates, no rate in the abstract (rules 22 and 28) |
| HT 364, 1060, 1195, 1201 | Hunter success used but not given as a number (rule 52) |

The stopping rule still holds in every module after these changes. Studies the searches missed are kept in a separate list outside ASReview, so they can be reported as coming from other sources.

### 24 December 2026: rulings during full-text screening and the blind practice sets

No title and abstract label changed. How the AI screening was checked is in [ai_use_log.md](ai_use_log.md).

**Kill rates from model-predicted kills are out (rule 37).** This holds at full text too, and even if the model was trained on field-checked sites. Kills confirmed in the field still count. First case: NT 237, excluded as "only model outputs".

**Trained hunting dogs stay out (rule 13).** A sighthound that makes the kill is bred, trained and released by people, so its success is neither a human hunter's nor a wild predator's. The line is debatable. It was kept because it had been applied throughout screening, and the paper will name it as a limitation. It removed 6 records (5 papers, because NT 81 and NT 157 are the same one): NT 81, 157, 218, 263 and 321, and HT 1005. Feral and free-roaming dogs are a separate rule (42).

**Fishing gear: worked by a person, or set and left.** The reviewer's distinction is that casting, jigging and similar fishing is like active hunting, while gear that is set and left, such as longlines, is like trapping. Gear type is to be marked for each paper at extraction, so the results can be tested with and without set gear. It does not change screening. Current rules do not follow it in two places:

- **Rule 41.** Rod-and-line papers that give only a catch rate are out, although the gear is worked by a person, while hunting papers that give only a kill rate are in. The papers can be found again by the note `PER-EFFORT ONLY`.
- **Rule 55.** Setline and longline papers that count stages are in, although the gear is set and left.

**Correction: records with no abstract (rule 31, section 9).** Ten were labelled irrelevant by AI without being put to a human reviewer: HT 33, 1227, 1564 and 1835, and HA 266, 286, 368, 1346, 1349 and 1355. They were given to the reviewer on 24 December and judged on 26 December. No label changed. Nine answers matched the label. The reviewer first marked HT 33 relevant, then left it out, because it is only a correction notice for a paper already included (HT 89). Extraction from HT 89 must use the corrected Tables 8 and 9.

### 26 December 2026: the remaining records screened

**Change.** The 1,419 records from the original searches without a label were screened on title and abstract with version 1.6 of this manual. They are the 1,415 left when the stopping rule was met and 4 that ASReview hid as duplicates. No rule changed.

**Result.** Two records were kept after human review: HT 1111, embedded shotgun pellets in live-caught eiders (wounding, small sample), and NA 1082, feeding trials with largemouth bass in two wetlands. The NA 1082 abstract does not say whether the fish were enclosed, so the full text must settle that (enclosed prey is out). The others were excluded, including 53 without an abstract that human review had ruled out on 22 December.

**Meaning.** By this reading, the stopping rule had missed two papers out of 1,419. Claude read them, so this is not an independent check. The labels are kept outside ASReview, so its record still shows where the rule was met. Counts are in the [AI use log](ai_use_log.md), section 9.

### 1 January 2027: rulings after the blind full-text check

No title and abstract label changed. Scores are in the [AI use log](ai_use_log.md), section 5.

**New rules 60 to 62.** They settle papers that were left open until all seven blind forms were finished, so that a ruling could not steer the answers. First cases:

- **Rule 60, out:** HT 65, 240, 1291, 1309 and 1723.
- **Rule 61, in:** NT 373, NT X87, HT 303 (context) and HT 1485. Out, because the values exist only in models: NT 585 and NA 589.
- **Rule 62, out:** HA 587.

**Kill rates with no failures stay in as rates (rules 22 and 41).** The reviewer had left out several of these when reading blind, and agreed afterwards to keep to the rule: NT 0, NT 132, NT 639 and HT 584. A share of encounters, hooked fish or hunts is a stage proportion, not a rate, so HT 1628, HA 514, HA 1419 and HA X20 moved to the main data.

**Wounding needs animals as the denominator (rule 25).** HA 1033 gives the share of scars that came from gunshots, not the share of whales, so it is out.

**Pooled data from other studies (rule 27).** At full text such a paper is excluded as a review, and only its reference list is used: HT 658 and NA 1057.

**Exception to rule 47.** NT 1227 reports one wild boar attack told by an eyewitness, on rabbits fed by tourists. A single attack would normally be included. This one was left out because the authors did not see it and the prey was not behaving as wild prey.
