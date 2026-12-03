# NT and NA v6: natural predators on prey that humans hunt (3 December 2026)

Single-line Web of Science Core Collection strings, tested in Web of Science on 3 December 2026. HA stays at v5 (`HA_v5_wos.txt`, 1,485 records).

| Module | File | Records | v5 records | Indexed v5 test papers still retrieved |
| :-- | :-- | --: | --: | :-- |
| NT | `NT_v6_wos.txt` | 1,411 | 1,679 | 10 of 23 |
| NA | `NA_v6_wos.txt` | 1,206 | 1,291 | 7 of 16 |

The lost test papers are expected: they have prey humans do not hunt, for example rattlesnakes on kangaroo rats, bats on insects, gannets on sardines in small schools, and sharks biting manta rays.

## Design
- **No predator list.** A record qualifies on (success or kill-rate wording) AND (a prey that humans hunt). Any predator that kills elk or salmon is found, whether the abstract says wolf, cougar, brown bear or "predator".
- **Success wording:** the v5 natural-core success phrases (hunting, predation, kill, chase and prey-capture success; successful and failed hunts; attack, strike and pursuit success; foraging success near attack, dive or plunge; biologging near hunts or kills), plus stage words near success or failure. Kill rate, kill interval, kills per, predation rate, attack rate, encounter rate and hunting rate are added because a wolf kill rate is the natural counterpart of a harvest-per-hunter-day rate.
- **NT prey (from HT):** big game (ungulates, deer, elk, moose, caribou, antelope, wild boar, wild sheep and goats, bison), game birds and waterfowl, and small game (hares, rabbits, squirrels). Aquatic, invertebrate, nest and egg titles are excluded.
- **NA prey (from HA):** named fished or hunted taxa (salmon, trout, char, pike, walleye, perch, bass, tuna, cod, herring, sardine, anchovy, mackerel, game or sport fish) and marine mammals and turtles (seals, whales, walrus, dugong, sea turtles), plus an aquatic context word.

## Prey groups to decide
- **Generic "fish" in NA.** Humans fish almost every fish group. Adding `fish OR fishes` to the NA prey list takes NA from 1,206 to about 2,400 records.
- **Small game.** Hares, rabbits and squirrels add about 100 records to NT. HT's own data is big game, so these could be dropped.
- **Nest and egg predation** on ducks and grouse is excluded by title. Humans hunt adults, not eggs.
- **Larval and juvenile fish.** Predation on salmon smolts or larval herring is still retrieved. Humans catch adults.
- **Bears, large carnivores, primates and bushmeat species** are hunted by humans but are not in the prey list.
- **Human hunting records** on the same prey are also retrieved (for example hunter kill rates on deer). They overlap with HT and drop out at deduplication.
