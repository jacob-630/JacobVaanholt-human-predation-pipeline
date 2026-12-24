# Analysis plan (draft proposal)

Version 0.1, 24 December 2026. **Everything here is a proposal for the reviewer and supervisor to settle. Nothing is decided unless it says so.**

**What was already known when this was written.** Title and abstract screening was finished and full-text screening had started, so many abstracts and some papers, including their results, had been read. Test extractions had been done on a few papers. The main extraction had not started, and no success rates had been pooled or compared.

## 1. The proposal in short

1. Take every count of successes out of tries. The main number is **kills per attack**.
2. Estimate the average success of human predators and of natural predators, and the difference between them.
3. Repeat this for the other stages, to see where the two differ most.
4. Look at wounding and loss separately.
5. Test whether the answer holds when weaker data are left out.

## 2. Decisions to make

| # | Question | Recommendation | Why |
| --: | :-- | :-- | :-- |
| 1 | Which number is the main comparison? | **Kills per attack** (attack → kill). Kills per encounter comes second | An attack is a clear event for a wolf, an angler or a hunter. An encounter is harder: people often see an animal and choose not to shoot, so a low figure can mean choice, not failure |
| 2 | How are kill rates per day or hour used? | **Background only.** Describe them and never compare humans with natural predators on them | A hunter-day and a predator-day are different amounts of time. Fishing papers with only a catch rate were also excluded, so the human side would be lopsided. The current manual allows a comparison per hour of active hunting, so it would need a small edit |
| 3 | Are papers from before 1980 kept? | **Keep them**, and test the result without them | The searches had no date limit and no reason for 1980 is written down. Counts of tries and kills don't expire. 62 of the 1,168 papers (5%) are from before 1980 |
| 4 | Is there a separate contact stage (hit, struck or hooked)? | **Keep it** as optional. The main number stays attack → kill, straight across it | It is where wounding and loss happen, so question 3 needs it. Code can merge it away later, but it can't be added later without rereading papers |
| 5 | Does prey called into range count as an approach? | **Yes**, and test the result without those rows | No shot has been fired yet, so it isn't an attack. It does not affect kills per attack |
| 6 | How are natural predators grouped? | Treat each natural predator **species** as one of many, and show where humans fall among them | Otherwise a few well-studied species, such as wolves or lions, would dominate the natural average (section 4) |
| 7 | Is study quality scored? | **Yes**, five short questions, with no paper dropped for its answers | The main risk is that failed hunts go unseen, which makes success look too high (section 5) |
| 8 | Is there a prediction? | Test for a difference **in either direction**, unless the thesis introduction makes a prediction | A prediction only counts if it is written down before the numbers are seen |
| 9 | Is the plan registered? | **Yes, on OSF**, once decisions 1 to 8 are settled and before the main extraction starts | It fixes the plan in public before the data are in. It must say that screening was already finished |

Decisions 4, 5 and 7 affect what is taken from each paper, so they need an answer **before the main extraction**. The rest should be settled by then too, so that the results can't influence them.

## 3. Which numbers go in

- **Stage proportions only (P rows)**, with both tries and successes. A percentage with no number of tries can't be weighted. It is listed but not pooled.
- **Normal practice only.** Experimental treatments are left out, and the ordinary or control group is used.
- **No hunts counted twice.** Papers often print a total and its parts. Use the parts if they add up to the total, otherwise use the total. If several papers share a data set, use the one with the most complete stage counts, or the largest sample if that is equal.
- **One stage span per model.** Kills per encounter and kills per attack from the same hunts never go in the same model as if they were separate evidence.
- **No minimum sample size.** The model gives small samples little weight. Dropping samples under 10 tries is already set as a test (screening rule 26).
- **Rows calculated from averages.** Some papers give only averages per hunter, which makes the number of tries look bigger than the evidence behind it. Leave these out of the main model and add them back as a test.

## 4. The model

**In plain words.** Each row is a number of successes out of a number of tries, like coin flips. The model estimates the chance of success for each group. It gives larger samples more weight and allows for the fact that studies, species and rows differ for reasons beyond luck.

**In statistical terms.** A binomial mixed model with a logit link (a generalized linear mixed model), fitted to the counts.

| Part | Proposal |
| :-- | :-- |
| Main model | Attack → kill, human vs natural predator |
| Stage model | The same comparison for encounter → approach, approach → attack and attack → kill, with an interaction between predator type and stage |
| Rows from the same study | Random effect for the data set (`study_cluster`, or the paper if it shares no data) |
| Extra spread between rows | Random effect for each row |
| Species | Random effect for predator species, among natural predators only |
| Software | R, package `glmmTMB` (Brooks et al. 2017) |

```r
glmmTMB(cbind(n_success, n_tries - n_success) ~ natural +
          (1 | study) + (1 | row) + (0 + natural | predator_species),
        family = binomial)   # natural = 0 for humans, 1 for natural predators
```

**Why this and not the usual method.** The usual approach transforms each percentage and then averages. It struggles with 0% and 100% and with small samples, which hunting studies are full of. Models fitted to the counts had less bias in simulations (Lin and Chu 2020; see also Stijnen et al. 2010 and Warton and Hui 2011). One common alternative, the Freeman-Tukey transformation, can give seriously misleading results when converted back to percentages (Schwarzer et al. 2019).

**Why species is handled this way (decision 6).** Humans are one species, compared with many. The choice sets what the result means:

- **Recommended:** compare human hunters as studied with the average natural predator species. The claim is about the people in these studies.
- **Alternative:** treat humans as one random species among all predators. This asks whether humans are unusual for a predator, and it is far less certain because there is only one human species.

The model was tried on 200 made-up data sets with a known difference between the groups. Both versions got the difference right on average, but the uncertainty was about three times larger with the alternative (standard error 0.65 vs 0.21). Leaving species out made the model overconfident: its 95% intervals held the true value 89% of the time, against 93% for the recommended version. Real data will be messier.

**What is reported**

- Average success for each group, as a percentage with a 95% interval, and the difference as an odds ratio.
- The range a new study would be expected to fall in (a prediction interval), because studies will differ a lot.
- How much of the spread comes from studies, species and rows.
- A plot of every natural predator species with humans marked among them.
- The number of studies, rows and tries behind every figure.

**Minimum evidence.** Average a group or stage only if it has at least 5 independent studies. Below that, list the studies without an average. Five is a judgement, not a published rule.

**What might explain differences (exploratory).** Land or water, prey group, hunting method and gear, and region. Add them one at a time, and only where both predator types have enough studies. Treat the results as leads, not tests. A comparison limited to prey hunted by both humans and natural predators would be the fairest one, if enough papers allow it.

**Wounding and loss.** These are two different numbers and are never pooled:

- **Loss** (P rows): of the prey hit or hooked, the share that was not obtained. Prey that escaped wounded and kills stolen by another animal are both coded as loss, but they mean different things, so analyse them separately. Stolen kills are counted out of kills, not out of prey hit. The extraction brief has no field that separates them, so one should be added.
- **Wounding prevalence** (W rows): the share of living animals with old wounds. How the wounds were found (X-ray or by eye) changes the number, so describe it separately for each method.

**Publication bias.** Papers that report success rates usually don't depend on a significant result, and funnel plots are unreliable for proportions (Hunter et al. 2014). Instead, test whether smaller studies or older studies report different success, by adding sample size and year to the main model. This follows the idea of Nakagawa et al. (2022). A trend with sample size could also have other causes, so it is a warning sign and not proof.

## 5. Study quality

No ready-made tool fits. The Collaboration for Environmental Evidence tool judges studies of cause and effect (Konno et al. 2026), and ours report how often something happens. The checklist below is closer to the one used for prevalence studies (Munn et al. 2015), rewritten for hunts.

| # | Question | Low concern | High concern |
| --: | :-- | :-- | :-- |
| 1 | How were tries counted? | Watched, filmed or recorded by a sensor | Recalled later by hunters |
| 2 | Could failed tries have been missed? | Every attempt in a set period was recorded | Hunts were noticed mainly because prey was killed |
| 3 | Is the outcome known for nearly all tries? | Yes, or unknown outcomes are reported | Unknown outcomes were dropped or not mentioned |
| 4 | How many different hunters or predators are behind the number? | Many | One animal, one pack or a few people |
| 5 | Were they typical? | Ordinary hunters or a normal population | Chosen because they were successful or expert |

- Answer each question **low, some, high or unclear**, with a quote or page. Don't add up a total score.
- Claude can suggest answers. The reviewer confirms them for every paper in the main analysis.
- Quality never removes a paper from the main result. The test is whether the result changes without papers that are of high concern on question 2 or 3.
- Questions 2, 3 and 5 are not covered by the current extraction brief, so they would need to be added.

## 6. Does the answer hold up?

Rerun the main model with one change at a time and show all the results together in one table.

| Test | Status |
| :-- | :-- |
| Without samples under 10 tries | Already set (screening manual) |
| Fishing by gear: only gear worked by a person, then with watched lines added (the main result has all hook-and-line gear) | Already set (extraction manual) |
| Without culls | Already set (screening manual) |
| Without papers from before 1980 | Proposed |
| Without high-concern papers on quality question 2 or 3 | Proposed |
| Without numbers recalled or reported by hunters themselves | Proposed |
| With rows calculated from averages added back | Proposed |
| Only papers whose inclusion a person checked | Agreed with the reviewer on 24 December, as part of the checks on AI use |
| Leaving out one data set at a time | Proposed |
| Stage model only: without prey called into range | Proposed |

If the main result changes direction, or its interval starts or stops including "no difference", say so next to the main result.

## 7. What this can't show

- It compares published studies, not all hunting. Success that nobody recorded isn't here.
- An "attack" is not identical across predators. A shot, a bite on a hook and a lion's charge are treated as the same stage.
- A difference between humans and natural predators can come from what they hunt, where, and how they were watched, as well as from skill.
- If library licences keep many papers out, the result leans on open-access studies.

## 8. After the plan is agreed

1. Change the version to 1.0 and record who agreed and when.
2. Update the extraction brief for decisions 4, 5 and 7 and the split of loss, and retest it on a few papers.
3. Register the plan if decision 9 is yes.
4. Record any later change here with its date and reason, and say whether results had been seen.

## References

DOIs were looked up in Crossref or OpenAlex on 24 December 2026. Points taken from these papers rest on their abstracts, and for Hunter et al. on the title. Read the papers before citing them in the thesis.

- Brooks et al. 2017, *The R Journal* 9:378-400. doi:10.32614/RJ-2017-066
- Hunter et al. 2014, *Journal of Clinical Epidemiology* 67:897-903. doi:10.1016/j.jclinepi.2014.03.003
- Konno et al. 2026, *Environmental Evidence*. doi:10.1186/s13750-026-00394-9
- Lin and Chu 2020, *Epidemiology* 31:713-717. doi:10.1097/EDE.0000000000001232
- Munn et al. 2015, *International Journal of Evidence-Based Healthcare* 13:147-153. doi:10.1097/XEB.0000000000000054
- Nakagawa et al. 2022, *Methods in Ecology and Evolution* 13:4-21. doi:10.1111/2041-210X.13724
- Schwarzer et al. 2019, *Research Synthesis Methods* 10:476-483. doi:10.1002/jrsm.1348
- Stijnen et al. 2010, *Statistics in Medicine* 29:3046-3067. doi:10.1002/sim.4040
- Warton and Hui 2011, *Ecology* 92:3-10. doi:10.1890/10-0340.1

For a general guide to this kind of analysis, see Nakagawa et al. 2023, *Environmental Evidence* 12:8, doi:10.1186/s13750-023-00301-6.
