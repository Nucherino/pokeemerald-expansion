# The Fourteen, version 3: fourteen Badges, six seal marks, seventeen places

A proposal; nothing is built. Names of new people, "watch Gym" and "seal mark" are proposals. Place names are B2's. Levels come from the ladder below.

## Premise

Hoenn's League began with fourteen Gyms. Six of them kept watch over six sleepers, the locks on Groudon and Kyogre: Desert Ruins, Ancient Tomb and Terra Cave hold Groudon; Island Cave, Marine Cave and the Cave of Origin hold Kyogre. The six lapsed.

Maxie wants Groudon awake to raise land, Archie wants Kyogre to drown the coasts. Each needs one lock broken and one orb from Mt. Pyre. A lock holds while someone keeps it. A seal mark names the player keeper of one sleeper: caught, the lock walks with the player.

## The road and the fourteen Badges

|Badge|Leader, type, place|Ace|Field move|Mark, sleeper|Also opens|Own rule|
|-|-|-|-|-|-|-|
|1|Roxanne, Rock|11|Cut|||today's|
|2|Brawly, Fighting|16|Flash|||today's|
|3|Wattson, Electric|25|Rock Smash, Fly||trial 1, Totem Den|today's|
|4|Flannery, Fire|33|Strength||Desert Underpass|today's|
|5|Brandon, Ground, Mirage Tower|41||1, Desert Ruins, 40||four floors; the tower falls after|
|6|Norman, Normal|46|Surf||trial 2|today's|
|7|Koga, Poison, the wreck's decks|50||2, Island Cave, 49||no bag below decks|
|8|Winona, Flying|57|||Canopy Camp's gap|today's|
|9|Sorrel, Grass, Canopy Camp|63||3, Ancient Tomb, 62|later: Safari's east|fights beside Wally|
|10|Lumi, Fairy, Mt. Pyre|68||4, Terra Cave, 67|the Weather Institute's storms|five mourners, one Pokémon each|
|11|Tate and Liza, Psychic|76|Dive|5, Marine Cave, 80|trial 3, the wreck's lower floor|today's|
|12|Mote, Bug, Holdfast Isle|86|||Sky Pillar: the type's legendary, 85|rain in every fight|
|13|Juan, Water|90|Waterfall|6, Cave of Origin, 91|Steven's cave, Dig|today's|
|14|Steven, Steel, his cave|93|||the League's door|no trainers, one fight|

League: 98 to 100. Its door asks fourteen Badges and both orbs.

Marks hang where the sleeper lies: four on new Gyms, two on today's. Mossdeep looks over the Marine Cave's sea, and Juan's city holds the Cave of Origin: his watch never lapsed. Mote gives the Sky Pillar's key and Steven the League's door, so no new Gym is empty. A legendary now stands at Gyms 5, 7, 9, 10, 11, 12 and 13.

Villains by Badge: 5 Tabitha 42 in the Ember Dig. 8 Shelly 46. 10 the orbs are taken; Tabitha 64, Maxie 66, Matt 65 in the hideouts; Archie 69 at the Slipway. 11 Maxie 78 at the Space Center; Matt 79 on the wreck's lower floor; Shelly 75 and Archie 81 in the Seafloor Cavern. 12 Tabitha 87 on Holdfast Isle. 13 Aqua's last crew in the Cave of Origin's closed rooms. 14 Maxie 95 and Archie 96 on the S.S. Tidal at Lilycove's pier, ready to sail with both orbs. Beaten, the orbs go home.

Three locks break on screen. At 5 Tabitha's dig brings the tower down; the player reaches the ruin first. At 10 Maxie turns his orb on Terra Cave's lock (Emerald's scene in the hideout); sleeper 4 runs loose with its storm. At 11 Archie wakes Kyogre; sleeper 5 runs loose. Taken for good: the Mirage Tower with Gym 5 and its rematch, and Stern's submarine. Nothing the player carries is taken (decision 4).

A boss is measured against the legendaries the road allows by then: none at Tabitha 42, two at Shelly, three in the hideouts, four at the Space Center, five on Holdfast Isle, seven on the ship. If measuring shows villains fold, the remedy is their level, not a hidden hand.

## What a Badge does when there are fourteen

- Stays with its Gym, because the game reads that Gym's flag: the eight field moves (`field_move.c`), and Juan's flag as "late game" in 25 files. The trials stay after Wattson, Norman and Tate and Liza: `sTrialBadges` changes from 3, 5, 7 to 3, 6, 11.
- Stays with the count, tabled again for fourteen: the wild level rule (`sNextAces`, 15 steps), shops (`shop_criteria.c`), exchanges (one more a Badge, `monotype.c` line 1085: decision 3), boss bands (`sGymLevelShifts`), mentor advice, Gym TMs, quest log, League door.
- Obedience: no meaning. Own catches always obey (`config/battle.h` line 398).
- Moved: the party menu offers an unlearned field move from the third on only with Juan's flag (`party_menu.c` line 3182). Proposed: with its own Badge. That gives Rock Smash for the Desert Ruins at Badge 5. The Weather Institute's storms move from Juan's flag to Badges 10 and 11. The ruins' doors open one flag each by their marks.
- The tower's 2F and 3F have cracked floors. The Gym's path gets solid floor, so no Mach Bike is asked.
- Cost in files: `NUM_BADGES` is used in 28 files of `app/`; 66 files name a Badge flag. The eight flags sit together and town flags follow (`flags.h` line 1367), so six new flags need the system flags moved or a road-order table (decision 2). The card shows eight: a redrawn screen and six Badge pictures (decision 1).

## The seventeen places

On the road, twelve:

|Place|Badge|Gate or cost|
|-|-|-|
|Desert Underpass|4|`Route114_FossilManiacsTunnel` lines 7 and 16, from Badge 8; the unchosen fossil lies here|
|Mirage Tower|5|stops showing at random; the fall moves to the Leader|
|Ember Dig|5|new map; way in: the pit the tower leaves|
|Wreck's lower floor|11|Dive; its four locked doors|
|Canopy Camp|9|new map; a gap in Route 120's trees|
|Mt. Pyre's floors|10|open today; room not settled|
|Aqua Hideout's closed room|10|a door; the submarine's workshop|
|Slipway|10|new map; Surf on Route 122|
|Holdfast Isle|12|new map; a boat, which Pacifidlog lacks today|
|Cave of Origin's closed rooms|13|a door|
|Steven's cave|14|from the credits to Juan's flag|
|S.S. Tidal at the pier|14|the ship shown and boarded; it does not sail|

Later pieces, five, each optional and before the League, none dropped:

- Safari's east, after Badge 9: wild room. Cost: the Safari game, its step limit and its battles switched off there (`hall_of_fame.inc` line 16). B1: hard.
- The sailing ferry, after the ship is freed. Cost: ticket, stops, sailing scenes. B1: hard. It carries the next three.
- Wreckers' Cay: one new map, B2's 16 trainers.
- Southern Island: two maps exist; the old event script goes.
- Navel Rock, 22 maps, and Faraway Island, two: both off the region map. B1: Navel Rock is hard.

## The six Leaders

Brandon, Koga and Steven stay: no review found a clash. Koga's sprite needs its palette fixed. Koga's team is Venomoth, Nidoking, Drapion; against Poison and Steel players Toxic gives way to a hitting move. No team holds Shedinja. Steven fields six Steel.

Three new people, each needing a battle picture and a map sprite drawn for this game, shown to the owner as sketches first:

- **Sorrel**, Grass. About sixty, wiry, a rope-walker. A patched green rain cape over work clothes, bare forearms, heavy boots. She keeps the Canopy's rope bridges. Prop: a coil of rope with a wooden pulley on her shoulder. Stand-in: `aroma_lady`.
- **Lumi**, Fairy. About twelve, the orb-keepers' grandchild. A white mourning robe too long for her, tied with pink cord, hair pinned up. She keeps Mt. Pyre's lamps. Prop: a paper lantern on a short pole. Stand-in: `lady`.
- **Mote**, Bug. About forty, a hermit of the isle. An oilskin coat full of pockets, round storm goggles pushed up, sea boots. He counts Holdfast's burrowers. Prop: a brass insect cage shaped like a storm lamp. Stand-in: `bug_maniac`.

## The ladder

Whose figures: the table is my script's, `ladder_v3.py`, not the tool's. `level_curve.py --plan` cannot raise today's trainers. The script calls the tool's functions, raises each stretch with its Leader, moves the twelve spot grunts to their Gyms, and sets each ace 2 above a six that fights three quarters. So "2 under" is built in. The six on arrival:

|Badge|5|6|7|8|9|10|11|12|13|14|door|
|-|-|-|-|-|-|-|-|-|-|-|-|
|Ace|41|46|50|57|63|68|76|86|90|93|98|
|all fought|41|46|50|58|63|68|77|87|91|94|99|
|three quarters|39|44|48|55|61|66|74|84|88|91|96|
|slow, all|38|43|47|55|60|65|73|83|86|90|94|
|only forced|34|39|44|46|52|55|63|72|75|79|84|

Bands at every stop and at the door: all fought at the ace or 1 over; three quarters 2 under; slow 2 to 4 under. Only forced is 6 to 15 under; the tool puts today's at 34 against Tate and Liza's 50, 16 under.

The tool's own figures, on `plan-story-1-v3.txt`, today's trainers left low: the six reaches Norman at 45, Winona 53, Tate and Liza 70, Juan 83 and the door at 94; three quarters 44, 52, 69, 81 and 91.

The League at 98 to 100 leaves a six that fights everything 1 over Sidney. Measured with today's teams (`next-steps.md` line 42): average hands win 85% of single fights at the aces' level, 94% four above. The later pieces are the way to 100 before the League.

New fights: 107, none on a route. At Badges 5, 7, 9, 10, 11, 12, 13 and 14: 20, 9, 15, 20, 9, 16, 6, 12. At an assumed 2.5 minutes a fight, 4.5 hours.

## What it costs

- 294 of today's trainers rise by the script's count, rival and Wally among them: Norman's stretch by 12, Winona's 15, Tate and Liza's 26, Juan's 31, the League's 31. Their teams need a look.
- Also moved: trials 2 and 3, the Totem Den, wild levels after Lavaridge, TM and exchange steps by Badge, story-check stops, flags, dialogue, `docs/STORY.md`, `docs/DESIGN.md` (the rule against new Badges, lines 27 to 28).
- 30 named fights to measure: ten new (six Leaders, Tabitha twice, Archie, Matt) and twenty raised (Norman, Winona, Tate and Liza, Juan; seven villain fights of today; Maxie and Archie on the ship; the League's five; Wally; the rival). At the reviewer's 74 to 125 minutes each, not measured: 37 to 63 machine hours. Seven legendaries' catch fights are not counted.
- Tool work first: the simulator knows stages by Badge, hands out the type's legendary at seven and gives a Leader there Juan's advice. It must know fourteen Badges and the legendaries held at each.
- The mentor: 108 new advice cells, six Gym TMs, lost-fight TMs, lines.
- Trainer ids: none free of 864; the owner chose a new game, so the limit rises.
- Art: three Leaders, six Badge pictures, the card.

## Walls

Proposals to measure. The tools: the advice cell names a TM of another type and a catch; the Leader's team for that type holds three of the wall type at most; the shift table lowers the ace by 1 or 2.

- Electric at Brandon, Dragon at Lumi, Poison at Steven.
- Rock: five such Gyms, spread at 2, 5, 9, 13, 14.
- Grass: Fire 4, then Koga and Winona back to back, Bug 12. Shifts at 7 and 8; its mirror at 9.
- Ice: Rock, Fighting and Fire as today, then Steven. A shift at 14.
- Wild lists are the variety study's. This road gives it wild room in the Underpass, Ember Dig, Canopy Camp, Holdfast Isle and later the Safari's east and Faraway Island.

## Built in parts

Every part: `make check -j4`, the smoke test, `story_check.py` with its new stops and the hints in `agents/mcp/play/story.py`. Each part shifts all later trainers by script, so Gyms always rise.

|Part|Adds|Unit test|Bosses to simulate|
|-|-|-|-|
|0|tools: level shift, simulator's fourteen Badges|their own|none|
|1|fourteen Badges; Underpass, Gym 5, Ember Dig, mark 1|Badge 5 counts; Rock Smash offered; the ruin's door|Brandon, Tabitha 42|
|2|Gym 7, mark 2|no bag in the Gym (`B_VAR_NO_BAG_USE` is off and needs a variable)|Koga|
|3|Gym 9, mark 3|Wally as partner (only Steven exists)|Sorrel|
|4|Gym 10, the closed room, Slipway, mark 4, storm gate|mourners in a row; storm at Badge 10|Lumi, Archie 69|
|5|mark 5, lower floor, Gym 12|Sky Pillar's key|Mote, Matt 79, Tabitha 87|
|6|mark 6, closed rooms, Gym 14, the ship, League|the door's count|Steven, Maxie 95, Archie 96, then all 30|
|7 on|the later pieces|each its gate|none|

First piece: part 1. It plays from start to credits with nine Badges.

## Open decisions

1. The card. Three pictures: two rows of seven; eight and six with the marks between; two pages.
2. Badge flags. Usual: fourteen in a row, system flags moved. Best fit: a road-order table. Other: marks only, as version 2.
3. Exchanges. Usual: one more a Badge, fifteen. Best fit: decided with the variety study. Other: nine, as today.
4. A harder loss. Usual: none. Best fit: the tower and its Gym. Other: a loose sleeper leaves for good if the player loses to it.
5. The League. Usual: under the player. Best fit: 98 to 100. Other: all at 100.
6. Later pieces first. Usual: none until the road is played. Best fit: the ferry. Other: the Safari's east.
7. Maxie and Archie hold out to the ship. Usual: as today. Best fit: this. Other: one gives up at Sootopolis.
8. Simulations: each run needs a dated yes.

## Where each must-fix point is answered

|Point|Where|
|-|-|
|Balance 1, 2, 3|Premise; The road (locks, taken for good, bosses against legendaries)|
|Balance 4|What a Badge does|
|Balance 5, 6|Walls; costs; The six Leaders|
|Balance 7|The ladder|
|Engineering 1, 2, 3|What a Badge does (Rock Smash, storms)|
|Engineering 4, 5|The seventeen places; the League's door|
|Engineering 6, 7, 8|What it costs|
|Engineering 9|Built in parts|

## The owner's decisions and where they stand

|Decision|Stands|
|-|-|
|The story|The Fourteen|
|The mixed road|new Gyms at 5, 7, 9, 10, 12, 14|
|Fourteen Badges|each new Gym gives one; the old rule goes from `docs/DESIGN.md`|
|Seal marks|six, at 5, 7, 9, 10, Tate and Liza, Juan|
|Three new Leaders with art|Sorrel, Lumi, Mote; sketches to the owner first|
|Both map papers|12 of 17 on the road, 5 as later pieces|
|40 families a type|the variety study's; this road adds wild room and seven legendaries|

## Not verified

No place walked. Room on the wreck, in Mt. Pyre and in Steven's cave. Whether flags are free. The stretch's one raise can misplace a fight inside it. Teams are ideas. Canopy Camp's way in. The file counts are my greps.
