# The balance encounter analyst, round ideas-1: variety

## Four type changes to Dragon: Aggron, Lapras and Tropius, with Gyarados left out
team: balance
priority: high
size: hard
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md, app/src/data/trainers.party
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4

### What
The owner allowed a type to be dropped where another hack did it. In this build Mega Aggron is Steel/Rock and Mega Gyarados Water/Flying, so each Mega follows its base. Lapras is open, the owner has not answered: my pick is Ice/Dragon, which departs from the cited hack. Gyarados is recommended to stay: Wallace's Mega Gyarados would lose its 4x Electric weakness and its Rock weakness against every type, and the precedent is not verified.
Steven fights beside the player at the Space Center with Aggron and Dragon Claw. Three base tests break as read, not run: tests/unit/battle/effectiveness.c (line 11), move_effect_secondary/salt_cure.c (lines 59 and 83), move_effect/revelation_dance.c (line 114); more may. Water's and Ice's gym advice name Lapras.

### Expected outcome
Dragon gains 3 families. Rock goes 47 to 46, Flying 53 to 52, Water 69 to 68 (with my pick). Ice is not lowered.

### Proposed change
Aron, Lairon, Aggron, Mega Aggron: Steel/Dragon; Dragon Tail 15 and Dragon Claw 34 by level.
Lapras and its Gigantamax, the owner picks one of three. A (my pick): Ice/Dragon; Dragon Breath 15 and Dragon Pulse 35; it leaves Water's list (stretch 5); Juan's pair Lapras (Dragon players) is swapped for a Water Pokémon; Water 68, Ice 46. B (as in Radical Red): Water/Dragon; Glacia's Lapras is swapped for an Ice Pokémon; Water 69, Ice 45. C: Lapras stays Water/Ice and Silicobra takes its place as Ground/Dragon (4x Ice weakness; Dragon Tail 15 and Dragon Rush 36 added; Ground players' runs change); Water 69, Ice 46. Dragon is 45 in all three.
Tropius: Grass/Dragon; Dragon Breath 15 (Outrage 46 stays). Winona fields another Flying Pokémon in its place, first fight and rematch.
Gyarados: no change. If the owner wants it: Water/Dragon for the line and the Mega, Dragon Breath 15 and Dragon Tail 18 on Magikarp, Dragon Breath 15 on Gyarados, and Tynamo is dropped from the Dragon ticket.

### Accepted when
The changed lines have the new types on every stage, Mega and Gigantamax form and two damaging Dragon moves by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change, and checks that the dropped type is gone. The two tests that use Lapras as a Water pick and the three base tests are changed with it. No Leader or Elite Four member fields a Pokémon outside their type. The owner has picked the Lapras way and Winona's replacement. Glacia, Winona (both), Juan (both, Dragon), Steven, the Space Center tag fight (Maxie and Tabitha, Steven beside the player), Steel's second guardian and the runs of Grass are measured by the simulator on the owner's dated yes. The whole `make check -j4` passes. The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken.

## Thirteen decided additions for Fighting, Steel, Ice, Dark and Fairy
team: balance
priority: high
size: hard
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4

### What
The four additions without a retype and the nine retypes of species nobody catches were allowed on Dec 31. Six of the nine have no damaging move of the new type by level.

### Expected outcome
Fighting 47 to 52, Dark 49 to 52, Fairy 45 to 48; Steel and Ice each gain 1.

### Proposed change
List slots (today's stretch): Flamigo 8, Hisuian Sneasel 8, Aqua Tauros 4 (Fighting); Hisuian Sliggoo 6 (Steel); Panpour 6 and Pansage 7 (Fighting, Low Sweep 13, Brick Break 28); Finneon 8 (Ice, Icy Wind 13, Ice Beam 33); Patrat 4, Yungoos 6, Basculin 7 (Dark, moves already there; Watchog and Gumshoos raised to 450; totem Gumshoos takes Dark too; Basculin means Red and Blue Striped only, White-Striped Basculin and Basculegion stay Water and Water/Ghost). Fairy: Cherubi 4 (Draining Kiss 13, Dazzling Gleam 30; Sunshine form too), Gossifleur 6 (Disarming Voice 10, Dazzling Gleam 30), Alomomola 7 (Draining Kiss 13, Play Rough 33).
Normal and Grass players get some of these from the exchange aides, so their runs change too.

### Accepted when
Each of the nine retyped lines has its new type on every stage and form, the exceptions above apart; each stage has two damaging moves of that type by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. The same test, or one beside it, checks that the four additions without a retype are in their stretch lists and show there. The runs of Normal and Grass are measured by the simulator on the owner's dated yes.

## Dragon variety: Dondozo, Ekans, Clauncher and Tynamo
team: balance
priority: high
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4

### What
Dragon stands at 38, the fewest. The owner picked the first three on Jan 1. Tynamo is new: it takes the place of Gyarados. None of the four lines has a form that keeps the old pair.

### Expected outcome
With the four type changes' three lines and these four, Dragon stands at 45.

### Proposed change
Dondozo Water/Dragon (Dragon Tail 20; Order Up stays), slot 6. Ekans and Arbok Poison/Dragon (Dragon Tail 14, Dragon Claw 33), no slot. Clauncher and Clawitzer Water/Dragon (Dragon Breath 15, Dragon Pulse 34), slot 4. Tynamo to Eelektross and Mega Eelektross Electric/Dragon (Dragon Breath 20, Dragon Claw 44), no slot.

### Accepted when
Every line named has its new type on every stage and form, the exceptions above apart; each stage has two damaging moves of that type by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. Electric's second guardian (Eelektross) is measured by the simulator on the owner's dated yes.

## Ice variety: six Water lines take Ice as a second type
team: balance
priority: high
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4

### What
Ice stands at 39. Hisuian Samurott keeps Water/Dark (Hoenn cannot reach it). Gigantamax Kingler takes Ice too. The owner picked Remoraid, Buizel and Krabby on Jan 1. Oshawott, Finizen and Arrokuda bring it past 45. All are Water/Ice afterwards, a narrow mix; Wailmer is the reserve but Wallace and Matt use it.

### Expected outcome
With Finneon (thirteen decided), Ice stands at 46.

### Proposed change
Remoraid line (moves already there), slot 2. Buizel line (Ice Fang 15, Ice Spinner 33), no slot. Krabby line (Ice Fang 13, Ice Hammer 36), no slot. Oshawott line (Aurora Beam 14, Ice Beam 36), Ice's rare list. Finizen and both Palafin forms (Ice Fang 14, Ice Punch 34), slot 3. Arrokuda line (Ice Fang 15, Icicle Crash 35), slot 2.

### Accepted when
Every line named has its new type on every stage and form, the exceptions above apart; each stage has two damaging moves of that type by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. Palafin's Hero form is Water/Ice and an Ice player's Palafin can change into it.

## Poison variety: Shelmet and Tangela as second Poison types
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4

### What
Poison stands at 44. Grass players' Tangela gains a Psychic weakness, so their runs change.

### Expected outcome
Poison 46.

### Proposed change
Shelmet and Accelgor Bug/Poison (Shelmet adds Acid Spray 20), no slot. Tangela and Tangrowth Grass/Poison (Acid Spray 14, Sludge Bomb 36), slot 7: Hoenn's tables hold Tangela only on Mirage Island. Reserve: Carnivine.

### Accepted when
Every line named has its new type on every stage and form, the exceptions above apart; each stage has two damaging moves of that type by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. Accelgor's two Poison moves are at level 1 only, by the move reminder. The runs of Grass are measured on the owner's dated yes.

## Bug variety: Fomantis and Zangoose as second Bug types
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4

### What
Bug stands at 44. Both lines already learn two Bug moves by level. Norman's rematch uses Zangoose. Fomantis is 4x weak to Fire and Flying after it, and Normal and Grass players' runs change.

### Expected outcome
Bug 46.

### Proposed change
Fomantis and Lurantis Grass/Bug, totem Lurantis too; Zangoose Normal/Bug. No slots, no new moves. Reserve: Klawf.

### Accepted when
Every line named has its new type on every stage and form, the exceptions above apart; each stage keeps its two Bug moves by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. Norman's rematch and the runs of Normal and Grass are measured by the simulator on the owner's dated yes.

## Steel variety: Sandshrew, Mudbray, Falinks and Phanpy as second Steel types
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4

### What
Steel stands at 41. Mudsdale is Ground's first guardian, so that trial changes. A Steel player would meet a second Sandshrew beside the Alolan one. Alolan Sandshrew and Sandslash keep Ice/Steel. Ground players' own lines gain Steel, so their runs change.

### Expected outcome
With Hisuian Sliggoo (thirteen decided), Steel stands at 46.

### Proposed change
Sandshrew line Ground/Steel (adds Metal Claw 12; Gyro Ball stays). Mudbray line Ground/Steel (adds Iron Head 24; Heavy Slam stays). Falinks and Mega Falinks Fighting/Steel (Smart Strike 15, Iron Head 33), slot 2. Phanpy line Ground/Steel (Metal Claw 12, Iron Head 33). Only Falinks needs a slot.

### Accepted when
Every line named has its new type on every stage and form, the exceptions above apart; each stage has two damaging moves of that type by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. Ground's first guardian and the runs of Ground are measured by the simulator on the owner's dated yes.

## Fire variety: Cubone and Snubbull as second Fire types
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4

### What
Fire stands at 44. A Fire player would meet a second Cubone line beside Alolan Marowak. Cubone gains a 4x Water weakness, and Ground players' runs change.

### Expected outcome
Fire 46.

### Proposed change
Cubone and Marowak Ground/Fire (Flame Wheel 14, Fire Punch 34). Snubbull and Granbull Fairy/Fire (adds Fire Punch 30; Fire Fang stays). No slots. Alolan Marowak is not touched. Alolan Marowak and its totem keep Fire/Ghost. Reserve: Duskull (Phoebe uses it).

### Accepted when
Every line named has its new type on every stage and form, the exceptions above apart; each stage has two damaging moves of that type by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. The runs of Ground are measured on the owner's dated yes.

## Electric variety: Porygon, Klink and Elgyem as second Electric types
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: the variety plan of round ideas-1 (variety-plan-v2.md); agents/work/ideas-1/variety-plan-check.md; agents/work/ideas-1/variety-study.md and variety-study-check.md; agents/work/ideas-1/ledger.md (the owner's words of Dec 31 and Jan 1)
paths: app/src/data/pokemon/species_info/*.h, app/src/data/pokemon/level_up_learnsets/gen_9.h, app/src/monotype/data/wild_lists.h, app/src/monotype/data/exchange.h, app/src/monotype/data/gym_tms.h, app/src/monotype/data/gym_advice.h, app/dev_scripts/monotype_exchange.py, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_gym_advice.py, tests/unit/monotype.c, tests/unit/battle, docs/DESIGN.md, app/src/monotype/data/starters.h
tests: python3 app/dev_scripts/monotype_exchange.py; python3 app/dev_scripts/monotype_gym_tms.py; python3 app/dev_scripts/monotype_gym_advice.py; make check -j4; uv run tests/play/story_check.py -j 4

### What
Electric stands at 43. Porygon and Klink already learn two Electric moves by level. Normal and Psychic players' runs change. Klink as an early catch makes Electric's fullest early map 3 (today 2) and stretch 1 five (today 4), both far under eight.

### Expected outcome
Electric 46.

### Proposed change
Porygon line Normal/Electric, slot 7: Hoenn's tables hold it only on Mirage Island. Klink line Steel/Electric, Electric's early list. Elgyem and Beheeyem Psychic/Electric (Charge Beam 15, Thunderbolt 34), no slot. Reserve: Wooloo.

### Accepted when
Every line named has its new type on every stage and form, the exceptions above apart; each stage has two damaging moves of that type by level; a new test, "Monotype: every second type holds on every stage, with two attacks of it", lists each line named here and fails without the change; no family is given twice; the whole `make check -j4` passes (a base test that names a retyped species is changed with it). The three scripts are rerun. A rerun of the advice script also changes other advice (docs/DESIGN.md, line 216): the difference is read before it is taken. Klink's moves pass the early-line test. The runs of Normal and Psychic are measured on the owner's dated yes.
