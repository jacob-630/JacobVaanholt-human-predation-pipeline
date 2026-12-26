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
(S1 OR S2 OR S3) AND NOT TITLE-ABS-KEY(metaheuristic* OR "meta-heuristic*" OR optimizer* OR optimiser* OR "optimization algorithm*" OR "optimisation algorithm*" OR "swarm intelligence" OR "swarm optimi*" OR "nature-inspired algorithm*" OR "bio-inspired algorithm*" OR "grey wolf optimi*" OR "gray wolf optimi*" OR "whale optimi*" OR "Harris hawks optimi*" OR "marine predators algorithm" OR "evolutionary algorithm*") AND NOT TITLE(marine OR ocean* OR underwater OR pelagic OR reef* OR seabird* OR shark* OR whale* OR cetacean* OR pinniped* OR "sea lion*" OR "fur seal*" OR piscivor* OR fish OR fishes OR insect* OR arthropod* OR spider* OR arachnid* OR beetle* OR wasp* OR mantis OR mantid* OR ladybird* OR parasitoid* OR nematode* OR mite OR mites OR copepod* OR zooplankton OR dragonfl* OR damselfl* OR hoverfl* OR lacewing* OR ant OR ants OR scorpion* OR centipede* OR mosquito* OR aphid* OR drosophila OR mollus* OR gastropod* OR bivalve* OR snail* OR crab OR crabs OR crayfish OR shrimp* OR cephalopod* OR octopus* OR squid* OR bacteri* OR bdellovibrio OR protist* OR ciliate* OR amoeba* OR fossil* OR palaeo* OR paleo* OR taphonom* OR zooarchaeolog* OR dinosaur* OR "job search*" OR "job hunt*" OR "predatory journal*" OR "predatory publish*")
```