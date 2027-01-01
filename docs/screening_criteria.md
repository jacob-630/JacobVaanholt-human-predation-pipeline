# Screening criteria

Version 1.7, 1 January 2027 (1.1 adds the gear-trial rule; 1.2 adds scope decisions from in-app screening and the stop-and-ask rule for AI screening; 1.3 brings in legal bushmeat hunting and mixed-method papers; 1.4 adds the success-or-failure rule for HT and HA; 1.5 adds the rules from the last screening rounds and the stopping rule; 1.6 records the rulings of 24 December; 1.7 adds three rules for full-text screening, manual rules 60-62). Applies to all four modules (HT, HA, NT, NA). Agreed item by item after a pilot of 25 NT records and a recheck of the first 63 HT labels.

This is the one-page summary. The full manual, with rationale, worked examples and instructions for a second reviewer or AI screener, is [screening_manual.md](screening_manual.md).

![Screening flowchart](figures/screening_flowchart.png)

## Stage 1: title and abstract (ASReview)

Work through the questions in order. The first "no" means the record is irrelevant. **If you're unsure at any step, label it relevant and tick Needs full text.** An AI screener does not do this: it stops and asks a human reviewer instead (manual rule 29).

0. **Abstract.** A record with no abstract goes to a manual queue for human review of the paper only. AI never decides these records (HT 112, HA 56, NT 8, NA 2 at export).
1. **Prey.** The prey is a wild or feral vertebrate in the field. Natural water bodies count, including stocked ones. Free-ranging semi-domestic reindeer count as wild.
   Out: domestic animals, livestock-like herded or fenced reindeer, invertebrates, lab or captive animals, hatchery ponds, small enclosures, tanks. Large fenced reserves with wild-like conditions are in.
2. **Predator.** The predator is a human hunter, fisher or trapper (recreational, subsistence, commercial including legal bushmeat, ground-based cull or ethnographic), or a vertebrate natural predator. The searches target natural predators of species that humans hunt, but a natural predator's hunts on other prey (e.g. voles, shorebirds) are also in, as a baseline for that predator. Pest shooting counts as hunting, and hunting with dogs counts. Papers that pool in-scope and out-of-scope methods are in, with a note to filter by method at extraction.
   Out: poaching (illegal hunting), falconry, bycatch, gill nets and other passive nets, aircraft shooting (of any kind), poison, traps set for removal, capture by researchers, scavenging.
3. **Outcome.** The paper observes prey being detected, approached, attacked, killed or captured, wounded or lost. Wounding prevalence (the % of live prey carrying pellets, bite scars or other injuries, even when causes are mixed) also counts. A rate of attempts with no outcome (e.g. capture attempts per hour) also counts.
   Out: attitudes, economics, disease, survival, cause of death, harvest rate as % of the population, harvest totals with no effort.
4. **Observed data.** The paper uses real observations (a model fitted to observed hunts is fine) or is a review.
   Out: pure simulations and theory, and papers whose kills are only predicted by a model (e.g. kill sites predicted from GPS clusters and never checked).

**Relevant.** Three flags only: *Review*, *Needs full text*, *Wounding*. Anything else goes in the note box as a single word: `cull`, `ethnographic`, `n<10`, `gear trial`.

**Gear trials** (hook, lure or bait comparisons) are relevant only if they report strike, hook, landing or loss counts, or catch per angler effort. Trials that report only injury, hooking location or release mortality are out. At extraction, use the control gear or pool the arms.

Judge the numbers, not the paper's purpose: a paper that uses CPUE or hunter sightings as a population index still reports hunting outcomes. Check what "harvest rate" means in each paper, since per hunter counts and % of the population does not. The word "encounter" can mean a researcher detecting animals in a capture-recapture study, which is not predation.

## Stage 2: full text

Stages, defined the same way for human and natural predators:

| Stage | Definition | Fishing equivalent |
| :-- | :-- | :-- |
| Encounter | Prey detected (seen), legal or not | Fish encounters gear |
| Approach | Stalk or chase begun | Fish follows or inspects lure |
| Attack | Shot fired, strike, final rush | Bite or strike |
| Kill | Killed or captured | Hooked and landed (catch-and-release counts) |
| Loss | Wounded and lost, struck and lost, kill stolen | Bite-off, escape |

Record whichever stages a paper reports. A jump across stages (e.g. encounter → kill) is allowed if you note which stages it spans. Choosing not to attack after an encounter is not coded by reason.

Extract only **observed counts or rates calculated directly from them**. Model outputs and predictions are never extracted. A paper whose only numbers are model outputs is excluded at full text.

| Data | Use |
| :-- | :-- |
| Stage proportions (successes ÷ tries, including wounding prevalence) | **Main analysis.** Human vs natural, stage differences, wounding |
| Rates per time (kills or sightings per hunter-day, predator kill rates) | **Bonus.** Analysed separately, never pooled with proportions. Compare across predator types only per hour of active hunting |
| Hunter season success (% of hunters who killed) | **Context only**, human only, never converted to a daily rate |
| None of the above | **Exclude**, with the reason recorded for PRISMA |

Small samples (n < 10 attempts) are kept with the `n<10` note and dropped in a sensitivity analysis. Reviews are mined for primary sources, and their data is not extracted twice. When the same dataset appears in several papers, all are screened in and merged at extraction.

## Other rules

- Date window 1980–2026, on hold at title and abstract: earlier papers are kept with the note `pre-1980`. Any language is fine with an English abstract.
- Stop a module after 100 irrelevant records in a row, then run the checks in manual section 8.
- Labels in the HT and NT projects made before this version get rechecked against it before screening continues. The first recheck of the HT labels is in `/mnt/project-files/screening/HT_labels_recheck.csv` (project files).

## Amendment, 21 December 2026 (rule 41, HT and HA only)

Keep a human-predation paper only if it reports a success-or-failure proportion: per attempt or stage, losses or wounding, % of hunters or anglers successful, % of trips with zero catch, or sightings and kills per effort together. Rate-only papers (fish per hour, birds per hunter-day, CPUE as a stock index) are irrelevant, noted `PER-EFFORT ONLY`. Unclear abstracts stay in with Needs full text. Details and the recheck of existing labels: [screening_manual.md](screening_manual.md), section 14.

## Additions, 22 December 2026 (rules 42-59)

- **Predators out:** domestic cats, feral dogs, sighthounds, falconry hawks. Captive-raised predators released to the wild are in.
- **Settings:** stocked community ponds are in. Experimental ponds, freshly stocked hatchery fish, pen-reared birds, probable lab studies and prey offered in containers are out.
- **Gear:** purse seines, trawls and seines are out, like gill nets. Hand-worked dip nets and cast nets are in. Setline cameras with stage counts are in.
- **Attempts:** sensor-detected capture attempts are in. Gunshot counts from recorders are out.
- **Wounding:** embedded shot, hooking injuries in living fish and crippled non-target birds are in. Rehabilitation-centre patients are out. For whales and seals, the paper must report shots, misses or animals struck and lost.
- **Unclear numbers:** hunter success or wounding loss mentioned without a number is in with Needs full text. Satisfaction surveys, site-choice models, recalled hunts with no counts, and books are out.

The full wording is in [screening_manual.md](screening_manual.md), section 5.

## Rulings, 24 December 2026

- **Model-predicted kills:** kill rates based on them are out, even if the model was trained on field-checked sites. Field-confirmed kills count.
- **Trained hunting dogs:** still out, as a stated limitation (6 records).
- **Fishing gear:** marked at extraction as worked by a person or set and left. Screening is unchanged.

Details: [screening_manual.md](screening_manual.md), section 14.
