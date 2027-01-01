# The balance encounter analyst, round ideas-1: variety

## Four type changes to Dragon: Aggron, Lapras and Tropius, with Gyarados left out
team: balance
priority: high
size: hard
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan.md); agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, tests/unit/monotype.c, docs/DESIGN.md, app/src/data/trainers.party, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_gym_advice.py
tests: python3 app/dev_scripts/monotype_exchange.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
The owner allowed a type to be dropped where another hack did it. In this build Mega Aggron is Steel/Rock and Mega Gyarados Water/Flying, so each Mega follows its base. Lapras as Ice/Dragon departs from the precedent (Water/Dragon) and needs the owner's yes. Gyarados is recommended to stay: Wallace's Mega Gyarados would lose its 4x Electric weakness and its Rock weakness against every type, and the precedent is not verified.

### Expected outcome
Dragon gains 3 families. Rock goes 47 to 46, Flying 53 to 52, Water 69 to 68. Ice is not lowered.

### Proposed change
Aron, Lairon, Aggron, Mega Aggron: Steel/Dragon; Dragon Tail 15 and Dragon Claw 34 by level.
Lapras: Ice/Dragon; Dragon Breath 15 and Dragon Pulse 35. It leaves Water's list (stretch 5); Juan's pair Lapras (Dragon players) is swapped for a Water Pokémon; Water's gym advice is changed through its script.
Tropius: Grass/Dragon; Dragon Breath 15 (Outrage 46 stays). Winona fields another Flying Pokémon in its place, first fight and rematch.
Gyarados: no change. If the owner wants it: Water/Dragon for the line and the Mega, Dragon Breath 15 and Dragon Tail 18 on Magikarp, Dragon Breath 15 on Gyarados, and Tynamo is dropped from the Dragon ticket.

### Accepted when
The three lines have the new types on every stage and Mega and two damaging Dragon moves by level. The two unit tests that use Lapras as a Water pick use another species. No Water leader fields a non-Water Pokémon. The owner has picked Winona's replacement. Glacia, Winona (both), Juan (both, Dragon), Steven and Steel's second guardian are measured by the simulator on the owner's dated yes. `make check -j4 TESTS=Monotype` passes.

## Thirteen decided additions for Fighting, Steel, Ice, Dark and Fairy
team: balance
priority: high
size: hard
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan.md); agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, tests/unit/monotype.c, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
The four additions without a retype and the nine retypes of species nobody catches were allowed on Dec 31. Six of the nine have no damaging move of the new type by level.

### Expected outcome
Fighting 47 to 52, Dark 49 to 52, Fairy 45 to 48; Steel and Ice each gain 1.

### Proposed change
List slots (today's stretch): Flamigo 8, Hisuian Sneasel 8, Aqua Tauros 4 (Fighting); Hisuian Sliggoo 6 (Steel); Panpour 6 and Pansage 7 (Fighting, Low Sweep 13, Brick Break 28); Finneon 8 (Ice, Icy Wind 13, Ice Beam 33); Patrat 4, Yungoos 5, Basculin 7 (Dark, moves already there; Watchog and Gumshoos raised to 450); Cherubi 4 (Draining Kiss 13, Dazzling Gleam 30; Sunshine form too), Gossifleur 6 (Disarming Voice 10, Dazzling Gleam 30), Alomomola 7 (Draining Kiss 13, Play Rough 33) (Fairy).

### Accepted when
Every line named has its new type on every stage and form; each stage has two damaging moves of that type by level; a test fails without the change; the exchange list is rewritten by its script; no family is given twice; `make check -j4 TESTS=Monotype` passes. Each of the thirteen can be caught in its stretch.

## Dragon variety: Dondozo, Ekans, Clauncher and Tynamo
team: balance
priority: high
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan.md); agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, tests/unit/monotype.c, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
Dragon stands at 38, the fewest. The owner picked the first three on Jan 1. Tynamo is new: it takes the place of Gyarados.

### Expected outcome
With the four type changes' three lines and these four, Dragon stands at 45.

### Proposed change
Dondozo Water/Dragon (Dragon Tail 20; Order Up stays), slot 6. Ekans and Arbok Poison/Dragon (Dragon Tail 14, Dragon Claw 33), no slot. Clauncher and Clawitzer Water/Dragon (Dragon Breath 15, Dragon Pulse 34), slot 4. Tynamo to Eelektross and Mega Eelektross Electric/Dragon (Dragon Breath 20, Dragon Claw 44), no slot.

### Accepted when
Every line named has its new type on every stage and form; each stage has two damaging moves of that type by level; a test fails without the change; the exchange list is rewritten by its script; no family is given twice; `make check -j4 TESTS=Monotype` passes. Electric's second guardian (Eelektross) is measured by the simulator on the owner's dated yes.

## Ice variety: six Water lines take Ice as a second type
team: balance
priority: high
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan.md); agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, tests/unit/monotype.c, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
Ice stands at 39. The owner picked Remoraid, Buizel and Krabby on Jan 1. Oshawott, Finizen and Arrokuda bring it past 45. All are Water/Ice afterwards, a narrow mix; Wailmer is the reserve but Wallace and Matt use it.

### Expected outcome
With Finneon (thirteen decided), Ice stands at 46.

### Proposed change
Remoraid line (moves already there), slot 2. Buizel line (Ice Fang 15, Ice Spinner 33), no slot. Krabby line (Ice Fang 13, Ice Hammer 36), no slot. Oshawott line (Aurora Beam 14, Ice Beam 36), Ice's rare list. Finizen and both Palafin forms (Ice Fang 14, Ice Punch 34), slot 3. Arrokuda line (Ice Fang 15, Icicle Crash 35), slot 2.

### Accepted when
Every line named has its new type on every stage and form; each stage has two damaging moves of that type by level; a test fails without the change; the exchange list is rewritten by its script; no family is given twice; `make check -j4 TESTS=Monotype` passes. Palafin's Hero form is Water/Ice and an Ice player's Palafin can change into it.

## Poison variety: Shelmet and Tangela as second Poison types
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan.md); agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, tests/unit/monotype.c, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
Poison stands at 44.

### Expected outcome
Poison 46.

### Proposed change
Shelmet and Accelgor Bug/Poison (Shelmet adds Acid Spray 20), no slot. Tangela and Tangrowth Grass/Poison (Acid Spray 14, Sludge Bomb 36), slot 7: Hoenn's tables hold Tangela only on Mirage Island. Reserve: Carnivine.

### Accepted when
Every line named has its new type on every stage and form; each stage has two damaging moves of that type by level; a test fails without the change; the exchange list is rewritten by its script; no family is given twice; `make check -j4 TESTS=Monotype` passes.

## Bug variety: Fomantis and Zangoose as second Bug types
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan.md); agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, tests/unit/monotype.c, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
Bug stands at 44. Both lines already learn two Bug moves by level. Norman's rematch uses Zangoose.

### Expected outcome
Bug 46.

### Proposed change
Fomantis and Lurantis Grass/Bug; Zangoose Normal/Bug. No slots, no new moves. Reserve: Klawf.

### Accepted when
Every line named has its new type on every stage and form; each stage keeps its two Bug moves by level; a test fails without the change; the exchange list is rewritten by its script; no family is given twice; `make check -j4 TESTS=Monotype` passes. Norman's rematch is measured by the simulator on the owner's dated yes.

## Steel variety: Sandshrew, Mudbray, Falinks and Phanpy as second Steel types
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan.md); agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, tests/unit/monotype.c, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
Steel stands at 41. Mudsdale is Ground's first guardian, so that trial changes. A Steel player would meet a second Sandshrew beside the Alolan one.

### Expected outcome
With Hisuian Sliggoo (thirteen decided), Steel stands at 46.

### Proposed change
Sandshrew line Ground/Steel (adds Metal Claw 12; Gyro Ball stays). Mudbray line Ground/Steel (adds Iron Head 24; Heavy Slam stays). Falinks and Mega Falinks Fighting/Steel (Smart Strike 15, Iron Head 33), slot 2. Phanpy line Ground/Steel (Metal Claw 12, Iron Head 33). Only Falinks needs a slot.

### Accepted when
Every line named has its new type on every stage and form; each stage has two damaging moves of that type by level; a test fails without the change; the exchange list is rewritten by its script; no family is given twice; `make check -j4 TESTS=Monotype` passes. Ground's first guardian is measured by the simulator on the owner's dated yes.

## Fire variety: Cubone and Snubbull as second Fire types
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan.md); agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, tests/unit/monotype.c, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
Fire stands at 44. A Fire player would meet a second Cubone line beside Alolan Marowak.

### Expected outcome
Fire 46.

### Proposed change
Cubone and Marowak Ground/Fire (Flame Wheel 14, Fire Punch 34). Snubbull and Granbull Fairy/Fire (adds Fire Punch 30; Fire Fang stays). No slots. Alolan Marowak is not touched. Reserve: Duskull (Phoebe uses it).

### Accepted when
Every line named has its new type on every stage and form; each stage has two damaging moves of that type by level; a test fails without the change; the exchange list is rewritten by its script; no family is given twice; `make check -j4 TESTS=Monotype` passes.

## Electric variety: Porygon, Klink and Elgyem as second Electric types
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan.md); agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, tests/unit/monotype.c, docs/DESIGN.md, app/src/monotype/data/starters.h
tests: python3 app/dev_scripts/monotype_exchange.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
Electric stands at 43. Porygon and Klink already learn two Electric moves by level.

### Expected outcome
Electric 46.

### Proposed change
Porygon line Normal/Electric, slot 7: Hoenn's tables hold it only on Mirage Island. Klink line Steel/Electric, Electric's early list. Elgyem and Beheeyem Psychic/Electric (Charge Beam 15, Thunderbolt 34), no slot. Reserve: Wooloo.

### Accepted when
Every line named has its new type on every stage and form; each stage has two damaging moves of that type by level; a test fails without the change; the exchange list is rewritten by its script; no family is given twice; `make check -j4 TESTS=Monotype` passes. Klink's moves pass the early-line test.
