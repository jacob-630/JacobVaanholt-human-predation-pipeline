#1 predation context K (shared, = core v4 #1)
```
TS=(prey OR predator* OR predation OR predatory OR carnivor* OR raptor* OR lion OR lions OR cheetah* OR leopard* OR tiger* OR jaguar* OR puma* OR cougar* OR lynx OR bobcat* OR caracal* OR serval* OR ocelot* OR felid* OR Panthera OR Acinonyx OR Lycaon OR Canis OR Crocuta OR wildcat* OR "feral cat*" OR "domestic cat*" OR wolf OR wolves OR coyote* OR dingo* OR jackal* OR dhole* OR "wild dog*" OR "painted dog*" OR fox OR foxes OR canid* OR hyena* OR hyaena* OR bear OR bears OR wolverine* OR mustelid* OR weasel* OR stoat* OR mongoose* OR chimpanzee* OR hawk OR hawks OR goshawk* OR sparrowhawk* OR falcon* OR peregrine* OR kestrel* OR merlin* OR eagle* OR owl OR owls OR buzzard* OR shrike* OR snake* OR rattlesnake* OR viper* OR pitviper* OR lizard* OR varanid* OR crocodil* OR alligator*)
```

#2 aquatic taxon context (NA only)
```
TS=(shark* OR whale* OR orca OR orcas OR cetacean* OR dolphin* OR porpoise* OR pinniped* OR seal OR seals OR "sea lion*" OR walrus* OR otter* OR penguin* OR seabird* OR waterbird* OR gannet* OR booby OR boobies OR cormorant* OR shag OR shags OR kingfisher* OR tern OR terns OR pelican* OR heron* OR egret* OR osprey* OR loon OR loons OR grebe* OR merganser* OR auk OR auks OR puffin* OR murre* OR guillemot* OR piscivor* OR "predatory fish*" OR sailfish* OR marlin* OR billfish* OR tuna OR barracuda* OR lionfish OR crocodil* OR alligator* OR caiman* OR gharial*)
```

#3 direct clauses (shared, = core v4 #2)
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

#4 stage units needing context (shared, = core v4 #3)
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

#5
```
#4 AND (#1 OR #2)
```

#6 terrestrial title clause (shared, = core v4 #5)
```
TI=(("hunting behavio*" OR "hunting ecology" OR "hunting tactic*" OR "hunting strateg*" OR "hunting technique*" OR "hunting method*" OR "foraging behavio*" OR "predatory behavio*" OR "killing behavio*" OR "hunting rate*" OR "predatory sequence*" OR "cooperative hunting" OR "group hunting" OR "communal hunting" OR "social hunting" OR "pack hunting") NEAR/10 (lion OR lions OR cheetah* OR leopard* OR tiger* OR jaguar* OR puma* OR cougar* OR lynx OR bobcat* OR caracal* OR serval* OR ocelot* OR felid* OR Panthera OR Acinonyx OR Lycaon OR Canis OR Crocuta OR wildcat* OR "feral cat*" OR "domestic cat*" OR wolf OR wolves OR coyote* OR dingo* OR jackal* OR dhole* OR "wild dog*" OR "painted dog*" OR fox OR foxes OR canid* OR hyena* OR hyaena* OR bear OR bears OR wolverine* OR mustelid* OR weasel* OR stoat* OR mongoose* OR chimpanzee* OR hawk OR hawks OR goshawk* OR sparrowhawk* OR falcon* OR peregrine* OR kestrel* OR merlin* OR eagle* OR owl OR owls OR buzzard* OR shrike* OR snake* OR rattlesnake* OR viper* OR pitviper* OR lizard* OR varanid* OR crocodil* OR alligator*))
```

#7 aquatic title clause (NA only)
```
TI=(("hunting behavio*" OR "hunting ecology" OR "hunting tactic*" OR "hunting strateg*" OR "hunting technique*" OR "hunting method*" OR "foraging behavio*" OR "foraging tactic*" OR "foraging strateg*" OR "foraging success" OR "foraging efficiency" OR "feeding success" OR "predatory behavio*" OR "predator-prey interaction*" OR "cooperative hunting" OR "group hunting" OR "social hunting") NEAR/10 (shark* OR whale* OR orca OR orcas OR cetacean* OR dolphin* OR porpoise* OR pinniped* OR seal OR seals OR "sea lion*" OR walrus* OR otter* OR penguin* OR seabird* OR waterbird* OR gannet* OR booby OR boobies OR cormorant* OR shag OR shags OR kingfisher* OR tern OR terns OR pelican* OR heron* OR egret* OR osprey* OR loon OR loons OR grebe* OR merganser* OR auk OR auks OR puffin* OR murre* OR guillemot* OR piscivor* OR "predatory fish*" OR sailfish* OR marlin* OR billfish* OR tuna OR barracuda* OR lionfish OR crocodil* OR alligator* OR caiman* OR gharial*))
```

#8 metaheuristic exclusion (shared, = core v4 #6)
```
TS=(metaheuristic* OR "meta-heuristic*" OR optimizer* OR optimiser* OR "optimization algorithm*" OR "optimisation algorithm*" OR "swarm intelligence" OR "swarm optimi*" OR "nature-inspired algorithm*" OR "bio-inspired algorithm*" OR "grey wolf optimi*" OR "gray wolf optimi*" OR "whale optimi*" OR "Harris hawks optimi*" OR "marine predators algorithm" OR "evolutionary algorithm*")
```

#9 NA add-on block A1-A8 (NA only)
```
TS=(
(("prey captur*" OR "capture attempt*" OR "capture event*" OR "feeding attempt*" OR "feeding event*" OR "foraging attempt*" OR "foraging event*" OR "prey encounter*" OR "catch attempt*" OR "head jerk*" OR "head-jerk*" OR "head strike*" OR "jaw movement*" OR "jaw opening*" OR "mouth opening*" OR "mandible accelerat*" OR "mandible movement*" OR PrCA OR PrCAs OR "foraging success" OR "feeding success") NEAR/15 ("animal-borne" OR "animal borne" OR accelerometer* OR accelerometry OR acceleration OR biologg* OR "bio-logg*" OR "data logger*" OR "video logger*" OR "camera logger*" OR "video camera*" OR "underwater video*" OR "underwater camera*" OR "head-mounted"))
OR
(("foraging success" OR "feeding success" OR "foraging performance" OR "capture success" OR "catch success" OR "fishing success" OR "fishing efficiency" OR "diving success" OR "dive success" OR "successful dive*" OR "unsuccessful dive*" OR "prey per dive" OR "fish per dive" OR "captures per dive" OR "catch per dive" OR "catch rate*" OR "capture rate*") NEAR/10 (dive OR dives OR diving OR plunge* OR penguin* OR cormorant* OR shag OR shags OR gannet* OR booby OR boobies OR tern OR terns OR kingfisher* OR pelican* OR heron* OR egret* OR osprey* OR loon OR loons OR grebe* OR otter* OR piscivor* OR seal OR seals OR "sea lion*"))
OR
(("attack rate*" OR "attack frequenc*" OR "capture rate*" OR "strike rate*") NEAR/5 (predator* OR predatory OR piscivor*))
OR
(("strike success" OR "strike efficiency" OR "successful strike*" OR "unsuccessful strike*" OR "successful attack*" OR "unsuccessful attack*" OR "failed attack*" OR "failed strike*" OR "capture success") NEAR/10 (shark* OR whale* OR orca OR orcas OR cetacean* OR dolphin* OR porpoise* OR pinniped* OR seal OR seals OR "sea lion*" OR walrus* OR otter* OR penguin* OR seabird* OR waterbird* OR gannet* OR booby OR boobies OR cormorant* OR shag OR shags OR kingfisher* OR tern OR terns OR pelican* OR heron* OR egret* OR osprey* OR loon OR loons OR grebe* OR merganser* OR auk OR auks OR puffin* OR murre* OR guillemot* OR piscivor* OR "predatory fish*" OR sailfish* OR marlin* OR billfish* OR tuna OR barracuda* OR lionfish OR crocodil* OR alligator* OR caiman* OR gharial*))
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

#10 aquatic context filter (NA only)
```
TS=(dive OR dives OR diving OR underwater OR plunge* OR pelagic OR marine OR ocean* OR sea OR seas OR reef* OR coastal OR estuar* OR intertidal OR lagoon* OR aquatic OR freshwater OR lake OR lakes OR river OR rivers OR stream OR streams OR pond OR ponds OR reservoir* OR wetland* OR shark* OR whale* OR orca OR orcas OR cetacean* OR dolphin* OR porpoise* OR pinniped* OR seal OR seals OR "sea lion*" OR walrus* OR otter* OR penguin* OR seabird* OR waterbird* OR gannet* OR booby OR boobies OR cormorant* OR shag OR shags OR kingfisher* OR tern OR terns OR pelican* OR heron* OR egret* OR osprey* OR loon OR loons OR grebe* OR merganser* OR auk OR auks OR puffin* OR murre* OR guillemot* OR piscivor* OR "predatory fish*" OR sailfish* OR marlin* OR billfish* OR tuna OR barracuda* OR lionfish OR crocodil* OR alligator* OR caiman* OR gharial* OR fish OR fishes OR "fish-eating" OR "bait ball*" OR tadpole*)
```

#11 title exclusion (NA)
```
TI=(insect* OR arthropod* OR spider* OR arachnid* OR beetle* OR wasp* OR mantis OR mantid* OR ladybird* OR parasitoid* OR nematode* OR mite OR mites OR copepod* OR zooplankton OR dragonfl* OR damselfl* OR hoverfl* OR lacewing* OR ant OR ants OR scorpion* OR mosquito* OR aphid* OR drosophila OR bacteri* OR protist* OR ciliate* OR fossil* OR palaeo* OR paleo* OR dinosaur*)
```

#12 NA v4 (final)
```
((#3 OR #5 OR #6 OR #7 OR #9) NOT #8) AND #10 NOT #11
```

#13 optional krill/zooplankton title exclusion (test first)
```
TI=(krill OR euphausiid* OR jellyfish* OR gelatinous OR zooplankton OR mysid*) NOT TI=(fish OR fishes OR vertebrate* OR seal OR seals OR seabird* OR penguin*)
```

#14 NA v4 with optional exclusion
```
#12 NOT #13
```
