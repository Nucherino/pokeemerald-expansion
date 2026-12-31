# The Fourteen, version 2: the mixed road

A proposal; nothing is built. It answers both reviews (table at the end). New people's names, "watch Gym" and "seal mark" are my proposals. Place names are B2's working names. Levels are proposals from the ladder below.

## Premise, and what the bosses want

Hoenn's League began with fourteen Gyms. Eight test trainers. Six kept watch over six sleepers, and those six sleepers are the locks on Groudon and Kyogre: Desert Ruins, Ancient Tomb and Terra Cave hold Groudon; Island Cave, Marine Cave and the Cave of Origin hold Kyogre.

Maxie wants Groudon awake to raise new land. Archie wants Kyogre awake to drown the coasts. Each needs one lock broken and one orb from Mt. Pyre. A lock holds while someone keeps it: a watch Gym, or a keeper who carries the sleeper. So a mark lets the player catch the sleeper behind it. Caught, the lock walks with the player and no crew can break it.

The bosses stay the threat to the end. After the storm Groudon and Kyogre do not sleep. They lie unlocked under Terra Cave and Marine Cave, and each boss still holds an orb. The last fights before the League are Maxie and Archie there.

## The road

Gyms in road order. Watch Gyms are 5, 7, 9, 10, 12 and 14.

|#|Gym, place|Ace|Its own rule or step|Villains|Legendary|
|-|-|-|-|-|-|
|1 to 4|Roxanne, Brawly, Wattson, Flannery|11, 16, 25, 33|as today|Chimney as today|none|
|5|Ground, Mirage Tower|39|climb four floors; after the win the tower falls for good|Tabitha 40 in the Ember Dig under it|1, Desert Ruins, 38|
|6|Norman|47|as today|none|none|
|7|Poison, the wreck's decks|53|no bag below decks|Aqua grunts at Island Cave|2, Island Cave, 52|
|8|Winona|59|as today|Shelly 48, Weather Institute|none|
|9|Grass, Canopy Camp|66|every fight beside Wally|Magma grunts at Ancient Tomb|3, Ancient Tomb, 65|
|10|Fairy, Mt. Pyre's floors|70|five mourners, one Pokémon each, in a row; the orbs are taken meanwhile|hideouts: Matt 67, Maxie 68, Groudon stirs; Matt 71 at the Slipway, the submarine leaves|none|
|11|Tate and Liza|78|as today|Maxie 82, Space Center; Archie 80 wakes Kyogre, Seafloor Cavern|none|
|12|Bug, Holdfast Isle|86|rain in every fight; its mark is the Sky Pillar's key|the storm over Sootopolis|the type's, Sky Pillar, 85|
|13|Juan|89|as today|none|6, Cave of Origin, 90|
|14|Steel, Steven's cave|92|no trainers: one fight|Maxie 94 at Terra Cave, Archie 95 at Marine Cave; the orbs go home|4 and 5, at 93 and 94|
|League|Ever Grande|96 to 100|door: six marks and both orbs|none|none|

Three legendaries stand before Mossdeep, and no two watch Gyms share a rule. The engine holds each rule: the tower's fall (`VAR_MIRAGE_TOWER_STATE`), `B_VAR_NO_BAG_USE`, the partner fight (`multi_2_vs_2` at the Space Center), map weather.

New fights: 109. By place: Mirage Tower 11 on four floors, Ember Dig 13, the wreck 11 beside today's 11, Canopy Camp 17, Mt. Pyre 6 beside today's 18, Slipway 13, Holdfast Isle 19, Meteor Falls' far side 8, Steven 1, the Cave of Origin's closed rooms 10. No route gets a trainer. Fight time: 4.6 hours at 2.5 minutes a fight (1.0, 0.5, 0.7, 0.8, 0.8, 0.8 by watch Gym). Walking is not estimated: nobody walked these maps. The grunts at Island Cave and the Ancient Tomb are today's spot grunts, moved and raised, not new. New maps: four outdoors (Ember Dig, Canopy Camp, Slipway, Holdfast Isle) and a Gym room each for Canopy Camp and Holdfast Isle; six, an estimate.

## What is lost for good

The Mirage Tower and Gym 5. The player wins, walks out and watches it fall. The engine has the fall and the layout without the tower. Cost: the tower stops showing at random, the fall's trigger moves from the fossil to the Leader, and the fossils and the tower's wild list need a new home. Brandon leaves for the Frontier; he has no rematch.

Weather is not lost for good. The engine holds one storm on one route, and it ends when the sleeper is caught or beaten (`field_specials.c` lines 3511 to 3600; `TerraCave_End/scripts.inc` line 53). Version 2 keeps that and drops version 1's lasting drought. No new weather code.

## The gates

- Ruins' doors: today all three open from the Sealed Chamber, which needs Dive, Dig and Badge 8 (`party_menu.c` line 3186 offers Dig only then). Proposed: one flag a door, set by marks 1, 2 and 3.
- Storm caves, Weather Institute, Cave of Origin, Dig: all wait for Badge 8 today. Juan is still Badge 8 and still late. Nothing moves.
- Steven's cave: from the credits to Badge 8. Waterfall stays with Juan.
- League: `CheckMonotypeLeagueGate` (`monotype.c` line 896; `EverGrandeCity/scripts.inc` line 15) asks three spots and four rematches. Proposed: six marks and both orbs. The rematches (ace 62) leave the gate.
- Ways in: Ember Dig by the pit the tower leaves; Canopy Camp by a gap in Route 120's trees; the Slipway by Surf on Route 122; Holdfast Isle by a boat from Pacifidlog.
- Left out as hard (B1 says so): the Safari's east, which needs the Safari game switched off, and the ferry with Wreckers' Cay, which needs ticket, ship and stops. Also the Underpass, the wreck's lower floor, Southern Island, Navel Rock, Faraway Island, the Aqua room.

Field moves stay where they are. A watch Gym's mark opens a place.

## The six Leaders

|Gym|Pick|Pictures|Team|
|-|-|-|-|
|5 Ground|Brandon|both in the game; his Frontier entry stays|Claydol, Golurk, Flygon|
|7 Poison|Koga|both; his sprite's palette needs a small fix (`event_object_movement.c` lines 535 to 551)|Venomoth, Nidoking, Drapion: not the bosses' Crobat, Weezing, Muk|
|9 Grass|Sorrel, new|`aroma_lady`, a stock sprite|Venusaur, Shiftry, Tropius|
|10 Fairy|Lumi, new|`lady`, the `beauty` sprite|Gardevoir, Togekiss, Granbull|
|12 Bug|Mote, new|`bug_maniac`, the `maniac` sprite|Heracross, Scizor, Ninjask|
|14 Steel|Steven|both; his fight after the credits becomes his rematch|six Steel; today three of his six|

Swaps: no row holds Shedinja. Against Poison and Steel players Koga's Toxic gives way to a hitting move of another type.

## Seal marks, not Badges

Unchanged pick: six flags beside the eight Badges and one more row on the card. Juan stays Badge 8, and with this road the Badge 8 gates keep their place too. `docs/DESIGN.md` lists extra Gyms as dropped and says never to raise the Badge count; the owner's choice of this story lifts the first line, and marks keep the second.

## The ladder

The tool's `--plan` cannot raise today's trainers, and this road must. `ladder_v2.py` beside this paper calls the tool's own functions, raises each stretch by the same number as its Leader, and sets each ace 2 above a six that fights three quarters. A model, not a measurement. Six on arrival at Gyms 5 to 14, then the League's door:

|Reading|5|6|7|8|9|10|11|12|13|14|door|
|-|-|-|-|-|-|-|-|-|-|-|-|
|Ace|39|47|53|59|66|70|78|86|89|92|96|
|all fought|39|47|52|59|66|71|79|87|90|93|100|
|three quarters|37|45|51|57|64|68|76|84|87|90|99|
|slow, all|37|44|49|56|63|67|75|82|85|88|97|
|only forced|32|39|46|48|56|58|65|72|74|77|86|

The three bands hold: at the ace (all fought, 1 under to 1 over), 2 below (three quarters), 2 to 4 below (slow). Only forced is 7 to 15 under; today it is 14 under Tate and Liza. Run on `plan-story-1-v2.txt` alone, the tool leaves today's trainers low and puts the same six at 87 at the door (three quarters).

The League stands at 96 to 100. A full six can only be at or above it. Measured with today's teams (`next-steps.md` line 42): average hands win 85% of single fights at the aces' level and 94% four above; all five in a row is an estimate, 43 in 100 and 75. Version 1's 93 to 98 was the easy end of that.

## What the mixed road costs more than version 1

- 305 of today's trainers rise with their Gyms, from Lavaridge to the League: Norman by 13, Winona 17, Tate and Liza 28, Juan 30. Their teams need a look, since raised Pokémon should be evolved. Version 1 raised 40.
- Trials 2 and 3 (36, 46), the Totem Den (42), the rival, Wally, the twelve spot grunts and the wild levels of every later route move too. `sNextAces` grows to 15 steps.
- 28 named fights to measure: six Leaders, Tabitha and Matt new, and 20 raised. At the reviewer's 16,200 fights and 74 to 125 minutes each: 35 to 58 machine hours. Version 1 was 21 fights and 26 to 44 hours by the same count.
- The simulator needs work first. It knows stages by Badge, hands out the type's legendary at seven Badges, and gives a Leader there Juan's advice. It must know fourteen stops, the legendaries the player may hold at each, and advice for each. `sGymLevelShifts` gets six rows.
- The mentor: 108 new advice cells (`gym_advice.h`, generated), the old cells of Gyms 5 to 8 again, six Gym TMs, lost-fight TMs and lines.
- Trainer ids: 0 of 864 are free. The owner chose a new game (`docs/DESIGN.md`), so the limit rises; old saves need no rule.
- The level tool needs the raise as an option.

New fights are fewer than version 1's 129.

## Walls

Proposals for the simulator to check; none is proven.

- Electric at Ground (5), Dragon at Fairy (10), Poison at Steel (14): the advice cell names a TM of another type and a catch; the Leader's team for that player holds three of the wall type at most; the shift table lowers the ace by 1 or 2, as Dragon has today.
- Rock's five Gyms are spread: 2, 5, 9, 13, 14. Shifts on the last two.
- Wild lists for the walled types are the variety study's work.

A player may hold three legendaries by Mossdeep and seven at the League. Every boss is measured against that, which is the tool work above.

## Built in parts

Tools first: a script that shifts trainers' levels by stretch, and the simulator's fourteen stops. Then one watch Gym a part, in road order. Each part adds its Gym, its mark and its gates, and shifts every later trainer, so the game always plays from start to credits with Gyms in rising order. The League's door asks for the marks built so far and, until the last part brings the orbs home, for today's three spots.

First piece: Gym 5 at Mirage Tower with the tower's fall and legendary 1.

Checks for every part: a unit test in `tests/unit/monotype.c` (the mark is set, the door counts it, the ruin's door opens); a new stop in `tests/play/story_check.py` and its hint in `agents/mcp/play/story.py`; `make check -j4`; the smoke test; then the simulator on that part's Leader and the bosses it moved, on a dated yes.

## Open decisions for the owner

1. Legendaries on the road. Usual: fought on the road, caught after the credits. Best fit: caught behind each mark, as above. Other: only seen until Juan.
2. The token. Usual: Badges 9 to 14. Best fit: seal marks. Other: a quest log line only.
3. The Leaders' rematches at 62. Usual: raise them, eight more fights to measure. Best fit: after the credits. Other: drop them.
4. The League against a 100 team. Usual: under the player, 93 to 98. Best fit: 96 to 100. Other: fewer fights, so the six arrives at 96.
5. Pictures. Usual: draw three new Leaders. Best fit: the stock pictures above. Other: Frontier heads.
6. How mixed. Usual in long hacks: new Gyms after the old ones, version 1. Best fit: this road. Other: only Gyms 5 and 7 mixed, with levels raised from Winona on.
7. Maxie and Archie no longer give up at Sootopolis. Usual: as today. Best fit: they hold out to the caves. Other: one gives up, one holds out.
8. Simulations: 35 to 58 machine hours. Each run needs a dated yes.

## Where each must-fix point is answered

|Point|Where|
|-|-|
|Balance 1, motive|Premise|
|Balance 2, the loss|What is lost for good|
|Balance 3, two chapters; why a keeper may catch|The road; Premise; decision 1|
|Balance 4, Badge 8|The gates; decision 3|
|Balance 5, mentor and walls|Costs; Walls|
|Balance 6, Shedinja and Toxic|The six Leaders|
|Balance 7, bands and the League|The ladder; decision 4|
|Engineering 1, Dig|The gates|
|Engineering 2 and 3, storm caves, two storms|The gates; What is lost|
|Engineering 4, Safari and ferry|The gates, left out|
|Engineering 5, League gate|The gates|
|Engineering 6 and 7, simulator, boss rows|Costs|
|Engineering 8, ids and saves|Costs|
|Engineering 9, playable parts and checks|Built in parts|

## Not verified

No place was walked. A stretch is raised by one number, so a fight early in it can stand too high: the Space Center's Maxie at 82 is 4 above Tate and Liza and wants a level of its own. Wild Pokémon above 60 are harder to catch until Juan (the engineering review); legendaries 1 and 2 stand below that, 3 and the type's do not. Room for a Gym on the wreck's decks, in Mt. Pyre and in Steven's cave is unchecked. The stock sprite for Sorrel is not chosen. The Leaders' teams are ideas, not checked against any list. Map and flag counts were not redone: the engineering review found about 31 flags and eight maps fit.
