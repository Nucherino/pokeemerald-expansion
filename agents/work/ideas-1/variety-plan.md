# Variety plan: 45 families or more for every type

## Result first

- All 18 types can reach 45 or more by the study's column "All". Dragon ends at 45, the other five short types at 46.
- The plan retypes 35 lines: 18 of the 19 already decided, and 17 new ones.
- Take Aggron. Take Lapras and Tropius, each with a condition. Leave Gyarados and use Tynamo instead.
- Ten boss or trial fights change. Rival and Wally teams can change for most types.
- Every addition fits today's eight stretches by my count. None has to wait for a new map.
- Fighting and Dark end at 52, above the wished 50, from the decided items alone.

## The 18 types, by "All"

"Decided" has all four type changes, the four free additions, the nine retypes and the six for Dragon and Ice. "Plan" leaves out Gyarados and adds the new lines.

|Type|Today|Decided|Plan|
|---|---|---|---|
|Normal|56|56|56|
|Fighting|47|52|52|
|Flying|53|51|52|
|Poison|44|44|46|
|Ground|47|47|47|
|Rock|47|46|46|
|Bug|44|44|46|
|Ghost|45|45|45|
|Steel|41|42|46|
|Fire|44|44|46|
|Water|69|68|68|
|Grass|57|57|57|
|Electric|43|43|46|
|Psychic|54|54|54|
|Ice|39|43|46|
|Dragon|38|45|45|
|Dark|49|52|52|
|Fairy|45|48|48|

No type stays under 45. If you take Gyarados anyway, drop Tynamo: Dragon stays 45 and Flying ends at 51.

Seven types end above 50. Five are above it today. Fighting would be 50 without Panpour and Pansage; Dark 50 without Patrat and Yungoos.

## The four type changes

The task gave Mega Aggron as Steel alone and Mega Gyarados as Water/Dark. In this build they are Steel/Rock (`app/src/data/pokemon/species_info/gen_3_families.h` (line 5133)) and Water/Flying (`app/src/data/pokemon/species_info/gen_1_families.h` (line 17973)). So each Mega must take the same new pair as its base.

### Lapras: take, but drop Water and keep Ice

- Today Water/Ice. No Mega. No Dragon move by level. It has Dragon Pulse and Outrage by TM or tutor, Dragon Pulse by egg.
- The cited hack (Radical Red) has Water/Dragon. That drops Ice: Ice would end at 45 here, not 46. It would also give Glacia a non-Ice Pokémon.
- Ice/Dragon drops Water: Water 69 to 68, Dragon plus 1. Your yes is needed, as the precedent is for the other pair.
- No starter, Egg, guardian, spot or trial uses it.
- Bosses: Glacia's own five (all types). Juan's pair "Azumarill, Lapras" (Dragon players only, first fight and rematch). "Gyms keep their type", so that Lapras needs a Water replacement.
- Also changes: Water's gym advice names Lapras. Two unit tests use it as the Water pick (`tests/unit/monotype.c` (lines 494 and 549)).

### Tropius: take, and give Winona another Flying Pokémon

- Today Grass/Flying. Becomes Grass/Dragon (Radical Red). No Mega. Outrage at level 46; needs one more.
- Flying 53 to 52 on its own. No starter, Egg, guardian, spot or trial.
- Bosses: Winona's own team, first fight and rematch (all types). This is the cost.
- Other choice: Flying/Dragon. Winona keeps her team, Grass goes 57 to 56, and I know no hack that does it.

### Aggron: take

- Today Steel/Rock, Mega the same. Becomes Steel/Dragon (Emerald Seaglass). Rock 47 to 46.
- No Dragon move by level on Aron, Lairon or Aggron. Aggron has Dragon Claw, Dragon Pulse and Outrage by TM. Add two.
- Uses: Steel's second guardian, with Aggronite (`app/src/monotype/trials.c` (line 51)), and Steven's team.
- The guardian loses its two 4x weaknesses (Fighting and Ground become 2x). Measure it.

### Gyarados: leave

- Today Water/Flying, Mega the same. Would become Water/Dragon.
- Wallace's Mega Gyarados (all types) would lose the 4x Electric weakness and the Rock weakness. It would gain Dragon and Fairy.
- The precedent is one fan case in a search extract; the page was not identified.
- Magikarp has no Dragon move at all. Flying would lose 1.
- Tynamo gives Dragon the same 1. If you want Gyarados: Magikarp learns Dragon Breath at 15 and Dragon Tail at 18, Gyarados Dragon Breath at 15.

## One table per type

Columns: type after and final stat total; who catches it today; the two level moves (`*` = to add, level proposed); TM or egg; place; new weaknesses; why it fits. "S4" is a slot in today's fourth stretch. "Wild S4" means Hoenn's own tables already hold it, first in stretch 4, so it needs no slot. "Early" is before the first Gym. A wild water line needs Surf or a rod, so it can arrive later than its number. Today's S8 becomes S14 on the fourteen-Gym road.

Tangela and Porygon sit in Hoenn's tables only on Mirage Island, which almost nobody sees. So they get slots.

Normal 56, Ground 47, Rock 46, Ghost 45, Water 68, Grass 57, Psychic 54, Flying 52: no addition.

### Fighting, 52 (all decided)

Also the free three: Flamigo (S8), Hisuian Sneasel (S8), Aqua Tauros (S4).

|Line|Caught by|Level moves|TM, egg|Place|New weak|Why|
|---|---|---|---|---|---|---|
|Panpour, Water/Fighting, 498|nobody|Low Sweep 13*, Brick Break 28*|TM both|S6|Flying, Psychic, Fairy|kung fu monkey|
|Pansage, Grass/Fighting, 498|nobody|Low Sweep 13*, Brick Break 28*|TM both|S7|Flying 4x, Psychic, Fairy|its twin|

### Dark, 52 (all decided)

|Line|Caught by|Level moves|TM, egg|Place|New weak|Why|
|---|---|---|---|---|---|---|
|Basculin, Water/Dark, 460|nobody|Bite 16, Crunch 32|TM Crunch|S7|Fighting, Bug, Fairy|vicious fish|
|Patrat, Normal/Dark, raise 420 to 450|nobody|Bite 6, Crunch 16|TM Crunch|S4|Fighting 4x, Bug, Fairy|night lookout|
|Yungoos, Normal/Dark, raise 418 to 450|nobody|Bite 19, Crunch 34|TM Crunch|S5|Fighting 4x, Bug, Fairy|mean mongoose|

### Fairy, 48 (all decided)

|Line|Caught by|Level moves|TM, egg|Place|New weak|Why|
|---|---|---|---|---|---|---|
|Cherubi, Grass/Fairy, 450|nobody|Draining Kiss 13*, Dazzling Gleam 30*|TM both|S4|Poison 4x, Steel|blossom|
|Gossifleur, Grass/Fairy, 460|nobody|Disarming Voice 10*, Dazzling Gleam 30*|none|S6|Poison 4x, Steel|cotton flower|
|Alomomola, Water/Fairy, 470|nobody|Draining Kiss 13*, Play Rough 33*|TM Play Rough|S7|Poison|healing heart fish|

Steel also gets Hisuian Sliggoo (S6), free.

### Poison, 46

|Line|Caught by|Level moves|TM, egg|Place|New weak|Why|
|---|---|---|---|---|---|---|
|Shelmet, Bug/Poison, 495|Bug|Acid 4, Acid Spray 20*|TM Sludge Bomb|Wild S6|Psychic|Accelgor sprays acid|
|Tangela, Grass/Poison, 535|Grass|Acid Spray 14*, Sludge Bomb 36*|TM Sludge Bomb|S7 slot|Psychic|toxic vines|

Reserve: Carnivine.

### Bug, 46

|Line|Caught by|Level moves|TM, egg|Place|New weak|Why|
|---|---|---|---|---|---|---|
|Fomantis, Grass/Bug, 480|Grass|Fury Cutter 1, X-Scissor 30|TM both|Wild S2|Flying 4x, Fire 4x, Rock|it is a mantis|
|Zangoose, Normal/Bug, 458|Normal|Fury Cutter 8, X-Scissor 40|TM both|Wild S5|Flying, Rock, Fire|slashes like a mantis (weak link)|

Changes: Norman's rematch uses Zangoose (all types). Reserve: Klawf.

### Steel, 46

|Line|Caught by|Level moves|TM, egg|Place|New weak|Why|
|---|---|---|---|---|---|---|
|Sandshrew, Ground/Steel, 450|Ground|Metal Claw 12*, Gyro Ball 36|Metal Claw TM, egg|Wild early|Fighting, Ground, Fire|Alolan form is Steel|
|Mudbray, Ground/Steel, 500|Ground|Iron Head 24*, Heavy Slam 32|TM both|Wild S1|Fighting, Ground, Fire|iron hooves|
|Falinks, Fighting/Steel, 470|Fighting|Smart Strike 15*, Iron Head 33*|TM both|S2|Fighting, Ground, Fire|armoured ranks|
|Phanpy, Ground/Steel, 500|Ground|Metal Claw 12*, Iron Head 33*|TM Iron Head, egg Heavy Slam|Wild S6|Fighting, Ground, Fire|armour plates|

Changes: Mudsdale is Ground's first guardian, so that trial changes. Mega Falinks takes Steel too. A Steel player would meet a second Sandshrew beside the Alolan one.

### Fire, 46

|Line|Caught by|Level moves|TM, egg|Place|New weak|Why|
|---|---|---|---|---|---|---|
|Cubone, Ground/Fire, 450|Ground|Flame Wheel 14*, Fire Punch 34*|TM Fire Punch|Wild S1|Water 4x, Ground|Alolan Marowak burns|
|Snubbull, Fairy/Fire, 450|Fairy|Fire Fang 1, Fire Punch 30*|TM both|Wild early|Ground, Rock, Water|fire-fanged dog|

A Fire player would meet a second Cubone line beside Alolan Marowak. Reserve: Duskull (Phoebe uses it).

### Electric, 46

|Line|Caught by|Level moves|TM, egg|Place|New weak|Why|
|---|---|---|---|---|---|---|
|Porygon, Normal/Electric, 515 to 535|Normal|Thunder Shock 15, Discharge 40|TM Thunderbolt|S7 slot|Ground|a program on current|
|Klink, Steel/Electric, 520|Steel|Thunder Shock 1, Discharge 24|TM Thunderbolt|Early list, Rusturf Tunnel|Ground 4x|gears that spark|
|Elgyem, Psychic/Electric, 485|Psychic|Charge Beam 15*, Thunderbolt 34*|TM Thunderbolt|Wild S5|Ground|saucer electronics|

Reserve: Wooloo.

### Ice, 46

|Line|Caught by|Level moves|TM, egg|Place|New weak|Why|
|---|---|---|---|---|---|---|
|Remoraid, Water/Ice, 480|Water|Aurora Beam 16, Ice Beam 32|TM Ice Beam|S2|Fighting, Rock|learns ice already|
|Buizel, Water/Ice, 495|Water|Ice Fang 15*, Ice Spinner 33*|TM both|Wild (Surf)|Fighting, Rock|winter swimmer|
|Krabby, Water/Ice, 475|Water|Ice Fang 13*, Ice Hammer 36*|TM Ice Beam|Wild (rod, Surf)|Fighting, Rock|cold-water crab|
|Finneon, Water/Ice, 460|nobody|Icy Wind 13*, Ice Beam 33*|TM both, egg Aurora Beam|S8|Fighting, Rock|deep cold sea (weak link)|
|Oshawott, Water/Ice, 528|Water|Aurora Beam 14*, Ice Beam 36*|TM Ice Beam|Ice's rare list|Fighting, Rock|sea otter|
|Finizen, Water/Ice, 457|Water|Ice Fang 14*, Ice Punch 34*|TM Ice Punch|S3|Fighting, Rock|cold-sea dolphin (weak link)|
|Arrokuda, Water/Ice, 490|Water|Ice Fang 15*, Icicle Crash 35*|TM Ice Fang|S2|Fighting, Rock|ice-fanged hunter (weak link)|

Palafin's Hero form must take Ice too. Floatzel already has Ice Fang at level 1. Reserve: Wailmer (Wallace and Matt use it). Darumaka is left out: its Zen Mode is Fire/Psychic and could not take Ice. Seven Water/Ice lines is a narrow list.

### Dragon, 45

|Line|Caught by|Level moves|TM, egg|Place|New weak|Why|
|---|---|---|---|---|---|---|
|Dondozo, Water/Dragon, 530|Water|Order Up 50, Dragon Tail 20*|TM Outrage|S6|Dragon, Fairy|Tatsugiri's partner|
|Ekans, Poison/Dragon, 455|Poison|Dragon Tail 14*, Dragon Claw 33*|Arbok TM Breaking Swipe|Wild early|Ice, Dragon|serpent|
|Clauncher, Water/Dragon, 500|Water|Dragon Breath 15*, Dragon Pulse 34*|TM Pulse|S4|Dragon, Fairy|Clawitzer fires Dragon Pulse|
|Lapras, Ice/Dragon, 535|Water, Ice|Dragon Breath 15*, Dragon Pulse 35*|TM Pulse|Wild (Surf)|Steel, Dragon, Fairy|lake monster|
|Tropius, Grass/Dragon, 535|Grass, Flying|Dragon Breath 15*, Outrage 46|TM Pulse|Wild S5|Bug, Dragon, Fairy|sauropod|
|Aron, Steel/Dragon, 530|Rock, Steel|Dragon Tail 15*, Dragon Claw 34*|TM Claw (Aggron)|Wild S1|none|armoured beast|
|Tynamo, Electric/Dragon, 515|Electric|Dragon Breath 20*, Dragon Claw 44*|TM Claw (Eelektross)|Wild S3|Ice, Dragon, Fairy|sea serpent shape|

Changes: Eelektross is Electric's second guardian. Mega Eelektross takes Dragon too.

## One line, one new type

|New type|Lines|
|---|---|
|Fighting|Panpour, Pansage|
|Dark|Basculin, Patrat, Yungoos|
|Fairy|Cherubi, Gossifleur, Alomomola|
|Poison|Shelmet, Tangela|
|Bug|Fomantis, Zangoose|
|Steel|Sandshrew, Mudbray, Falinks, Phanpy|
|Fire|Cubone, Snubbull|
|Electric|Porygon, Klink, Elgyem|
|Ice|Remoraid, Buizel, Krabby, Finneon, Oshawott, Finizen, Arrokuda|
|Dragon|Dondozo, Ekans, Clauncher, Lapras, Tropius, Aron, Tynamo|

Earlier clashes are settled so: Clauncher is Dragon (not Steel), Phanpy is Steel, Duskull stays unused.

Of the 35 lines, 27 need one or two moves added. Eight need none: Basculin, Patrat, Yungoos, Remoraid, Fomantis, Zangoose, Porygon, Klink.

## Where they stand

By my script, no stretch of a type holds more than six listed kinds and no map more than eight. Fighting's S8 and Ice's S2 reach six kinds. A fullest map grows by one in six places: Fighting S4, Poison S7, Electric S7, Dark S4, Fairy S4 and S6. Every addition can go in today. The uncaught lines can move to new road maps once those exist. Map counts cover the hack's picks only, not retyped species in Hoenn's own tables.

## Fights to measure

Team or typing changes: 10.

- All types (5): Glacia; Winona first; Winona rematch; Steven; Norman rematch.
- Dragon players (2): Juan first; Juan rematch.
- Trials (3): Steel's second guardian (Aggron), Ground's first (Mudsdale), Electric's second (Eelektross).

With Gyarados in place of Tynamo: Wallace joins, Electric's trial leaves, still 10.

The player's side also changes. Thirteen types have new or lost lines: all but Normal, Ground, Ghost, Grass and Psychic. Their whole runs should be measured again. The rival's teams draw from changed lists for 14 player types (6 fights each), Wally's for 13 (2 each). About 52 ordinary trainer entries hold a retyped species.

## What this does not show

- Nothing was built, tested or fought. Limits were checked with a copy of the study's counting, not the game's tests.
- Whether every earlier pick still comes back on later maps was not tested.
- Precedents were not read again (no web).
- Added moves and levels are proposals, not measured.
- Gym advice was not regenerated. A rerun would also change advice for other reasons (`docs/DESIGN.md` (line 216)).
- Seen in passing: Alolan Marowak has 425, under the 450 rule, and is in a list today (`app/src/data/pokemon/species_info/gen_1_families.h` (line 13902)).
