# The Fourteen, version 4: fourteen Badges, six seal marks, seventeen places

*Corrected on Jan 1, 2027 after the second reading (`agents/work/ideas-1/reviews/story-1-v4-second-reading.md`): thirteen decisions counted, each marked owner's or settled; the owner's six answers written in; costs and consequences added to those six; League aces at 90 and 95 added; the League's door asks nine Badges first; four unread points listed with who settles them.*

A proposal; nothing is built. It is version 3 with the points of its check put right (`agents/work/ideas-1/story-1-campaign-v3-check.md`). Names of new people, "watch Gym" and "seal mark" are proposals. Levels come from the ladder below.

A part that hangs on a decision names its number under "The thirteen decisions". The owner answered six of them on Jan 1; five are still open, and there the plan is written with my recommended option.

## What changed from v3

The check of version 3 had 25 points. 19 are fixed in the text below. The other six became decisions: 5 (the League's aces) and 9 to 13 (the storm's end, the giants, loose sleepers, the League's door, Brandon). With the seven kept from version 3 (1 to 4 and 6 to 8) that makes thirteen.

One more, found on the way: `docs/DESIGN.md` no longer forbids new Badges (lines 27 and 28 changed on Jan 1), so nothing has to go there.

## Premise

Hoenn's League began with fourteen Gyms. Six closed long ago. Under Hoenn lie six sleepers, the locks on Groudon and Kyogre: Desert Ruins, Ancient Tomb and Terra Cave hold Groudon; Island Cave, Marine Cave and the Cave of Origin hold Kyogre. Each sleeper had one Gym as its watch. Four of those Gyms are among the closed ones, and their watches lapsed. Mossdeep and Sootopolis kept theirs.

The other two closed Gyms kept keys: Holdfast Isle the Sky Pillar's, Steven's cave the League's door.

Maxie wants Groudon awake to raise land, Archie wants Kyogre to drown the coasts. Each needs one lock broken and one orb from Mt. Pyre. A lock holds while someone keeps it. A seal mark names the player keeper of one sleeper. Caught, the lock walks with the player. Beaten and not caught, the sleeper sinks back out of reach, and the lock holds too: the mark makes the keeper, not the catch. The game already counts both as done (`docs/STORY.md`, step 27).

**Ground and Water (decision 10).** Today Groudon itself is the Ground player's sleeper in Terra Cave, and Kyogre the Water player's in the Marine Cave. It cannot be its own lock. So inside each type two sleepers change places: Ground gets Sandy Shocks in Terra Cave and Groudon in the Cave of Origin; Water gets Suicune in the Marine Cave and Kyogre in the Cave of Origin. That cave opens last, after the storm. For these two types the giant itself has come to rest there. No type loses or gains a Pokémon.

## The road and the fourteen Badges

|Badge|Leader, type, place|Ace|Field move|Mark, sleeper|Also opens|Own rule|
|-|-|-|-|-|-|-|
|1|Roxanne, Rock|11|Cut|||today's|
|2|Brawly, Fighting|16|Flash|||today's|
|3|Wattson, Electric|25|Rock Smash, Fly||trial 1, Totem Den|today's|
|4|Flannery, Fire|33|Strength||Desert Underpass|today's|
|5|Brandon (decision 13), Ground, Mirage Tower|41||1, Desert Ruins, 40|Ember Dig, when the tower has fallen|four floors; the tower falls after|
|6|Norman, Normal|46|Surf||trial 2|today's|
|7|Koga, Poison, the wreck below deck|50||2, Island Cave, 49||no bag below deck|
|8|Winona, Flying|57|||Canopy Camp's gap|today's|
|9|Sorrel, Grass, Canopy Camp|63||3, Ancient Tomb, 62|later: Safari's east|fights beside Wally|
|10|Lumi, Fairy, Mt. Pyre|68||4, Terra Cave, 67|the first storm at the Weather Institute|five mourners, one Pokémon each|
|11|Tate and Liza, Psychic|76|Dive|5, Marine Cave, 80|trial 3, the wreck's lower floor, the second storm|today's|
|12|Mote, Bug, Holdfast Isle|86|||Sky Pillar: the type's legendary, 85|rain in every fight|
|13|Juan, Water|90|Waterfall|6, Cave of Origin, 91|Steven's cave, Dig|today's|
|14|Steven, Steel, his cave|93|||the ship, then the League's door|no trainers, one fight|

League: five aces set by hand between 98 and 100 (decision 5). Its door asks fourteen Badges and both orbs (decision 12).

Four marks hang on new Gyms, two on today's. Mossdeep keeps the Marine Cave. The cave's mouth moves: it opens on Route 125, 127 or 129 in the east, or on Route 105, far in the west (`app/src/field_specials.c`, lines 3555 to 3562). Juan's city holds the Cave of Origin. Mote gives the Sky Pillar's key and Steven the League's door, so no new Gym is empty.

A sleeper or the type's legendary stands at Gyms 5, 7, 9, 10, 11, 12 and 13. Not every sleeper is a legendary. Three types meet strong regular Pokémon in places (`app/src/monotype/data/legendary_spots.h`):

- Normal: Wyrdeer at 3, Slaking at 4.
- Bug: Scizor at 2, Yanmega at 3, Golisopod at 5.
- Ice: Baxcalibur at 3.

Villains by Badge:

- 5: Tabitha 42 in the Ember Dig.
- 7 to 8: Shelly 46 at the Weather Institute.
- 10: the orbs are taken. Tabitha 64 and Maxie 66 in the Magma Hideout, Matt 65 in the Aqua Hideout, Archie 69 at the Slipway.
- 11: Maxie 78 at the Space Center; Matt 79 on the wreck's lower floor; Shelly 75 and Archie 81 in the Seafloor Cavern.
- 12: Tabitha 87 on Holdfast Isle.
- 13: Aqua's last crew in the Cave of Origin's closed rooms.
- 14: Maxie 95 and Archie 96 on the S.S. Tidal at Lilycove's pier, ready to sail with both orbs. Beaten, the orbs go home.

**The locks.** Two break on screen.

- At 5 the lock holds. Gym 5 gives mark 1 first. Then the Desert Ruins and the Ember Dig are both open, in any order. Tabitha digs for the seal under the fallen tower and fails.
- At 10 Maxie turns his orb on Terra Cave's lock (Emerald's scene in the hideout). Sleeper 4 runs loose. As today, its storm starts when the player asks the scientist upstairs in the Weather Institute.
- At 11 Archie breaks the Marine Cave's lock and wakes Kyogre. Sleeper 5 runs loose; its storm starts the same way, after sleeper 4's.

**One storm for a loose sleeper at a time (decision 11).** The game holds one such storm at one place (`app/include/constants/vars.h`, line 81). It stays until its sleeper is met (`app/src/field_specials.c`, line 3577). Today it picks land or sea by chance (line 3517). Proposed: the first storm is always sleeper 4's, from Badge 10. Sleeper 5's starts from Badge 11, and only when sleeper 4 was met. The scientist says so. Sleepers are not asked for the League, so a player who skips 4 misses 5 and is not stuck. **A storm nobody meets never ends**, not at the credits either. That is so today too, where three of six spots are enough. The plan leaves it: it changes the weather, the music and one cave mouth on one route, and waits. Mark 5 then names a keeper whose sleeper has not been seen, so its words must say that sleeper 4 comes first. Part 4 tests both.

Taken for good: the Mirage Tower with Gym 5 and its rematch, and Stern's submarine. Nothing the player carries is taken (decision 4).

**A boss is measured against what the road allows by then**, at most:

|Boss|Sleepers|The type's legendary|
|-|-|-|
|Tabitha 42|1|no|
|Shelly 46, Winona|2|no|
|Tabitha 64, Maxie 66|3|no|
|Matt 65, Archie 69, Maxie 78, Shelly 75, Archie 81|4|no|
|Matt 79 (if left for last), Mote 86|5|no|
|Tabitha 87 (if the Pillar comes first), Juan 90|5|yes|
|Steven 93, the ship, the League|6|yes|

The trials' guardians come on top, as today. If measuring shows villains fold, the remedy is their level, not a hidden hand.

## The storm and the end

Decision 9. It is Emerald's storm, as the game plays it today, with one new step and a later goodbye.

1. **Badge 11.** Archie wakes Kyogre in the Seafloor Cavern. The storm stands over Sootopolis. Groudon, awake since Badge 10, is there too. The houses and Juan's Gym are shut, as today (`app/data/maps/SootopolisCity/scripts.inc`, line 10).
2. Steven leads the player to Wallace in the Cave of Origin. Wallace knows who can end it: the legendary of the player's type, asleep on the Sky Pillar.
3. **The new step.** Its door has a keeper: Mote, on Holdfast Isle. His Gym stands in this storm's rain; that is its rule.
4. **Badge 12.** Mote gives the key. Wallace opens the Pillar. The top answers only after the three trials; the third opens at Badge 11, so there is time.
5. The legendary wakes, flies to Sootopolis, and Groudon and Kyogre back away. The storm ends. The legendary then waits on the Pillar at 85 (today 50), to catch or beat.
6. Wallace gives HM Waterfall before Juan's door, as today. Juan is Gym 13.
7. **The later goodbye (decision 7).** Today Maxie and Archie are sorry here and bring the orbs back to Mt. Pyre. In this plan they leave with the orbs, and the two scenes get new words. A proposed reason: each orb failed alone, so they now want to use both, far out at sea.
8. **Badge 14.** They hold the S.S. Tidal at Lilycove's pier. Beaten, they give up and bring the orbs home. The scene at Mt. Pyre that exists moves here.
9. The League opens. The type's legendary has no scene of its own on the ship. A player who caught it may bring it.

The storm over Sootopolis is a switch of its own (`FLAG_SYS_WEATHER_CTRL`), beside the storm of a loose sleeper. Both can stand between Badges 11 and 12. On Routes 125, 127 and 129 they may overlap. By the scripts the sleeper's rain is set last there; how that looks is not checked.

Maxie in Terra Cave and Archie in the Marine Cave, today's last fights, move to the ship.

## What a Badge does when there are fourteen

- Stays with its Gym, because the game reads that Gym's flag: the eight field moves (`app/src/field_move.c`), and Juan's flag as "late game" in 25 files. The trials stay after Wattson, Norman and Tate and Liza: `sTrialBadges` changes from 3, 5, 7 to 3, 6, 11.
- Stays with the count, tabled again for fourteen: the wild level rule (`sNextAces`, 15 steps), shops (`app/src/shop_criteria.c`), exchanges (one more a Badge, `app/src/monotype/monotype.c` line 1085: decision 3), boss bands (`sGymLevelShifts`), mentor advice, Gym TMs, quest log, League door.
- Obedience: no meaning. Own catches always obey (`app/include/config/battle.h` line 398).
- Moved: the party menu offers an unlearned Dig or Rock Smash only with Juan's flag (`app/src/party_menu.c` line 3196). Proposed: Rock Smash with its own Badge, Wattson's. That gives it for the Desert Ruins at Badge 5. Dig stays with Juan. The Weather Institute's storms move from Juan's flag to Badges 10 and 11. The ruins' doors open one flag each by their marks.
- The tower's 2F and 3F have cracked floors. The Gym's path gets solid floor, so no Mach Bike is asked.
- Cost in files: `NUM_BADGES` is used in 28 files of `app/`; 56 files name a Badge flag. No flag has to move: seven unused ones stand in a row (`app/include/constants/flags.h` lines 1390 to 1396), and six are needed. They do not follow the first eight, so a table in road order is needed (decision 2). The card shows eight: a redrawn screen and six Badge pictures (decision 1).

## The seventeen places

On the road, twelve:

|Place|Badge|Gate or cost|
|-|-|-|
|Desert Underpass|4|the Fossil Maniac's tunnel, two checks (lines 7 and 16), from Badge 8; the fossil not chosen lies here once the tower has fallen, so after Gym 5|
|Mirage Tower|5|stops showing at random; it falls after the Leader, or when the fossil behind him is taken (CAMP-9)|
|Ember Dig|5|new map; way in: the pit the tower leaves|
|The wreck's lower floor|11|Dive; its four locked doors|
|Canopy Camp|9|new map; a gap in Route 120's trees|
|Mt. Pyre's floors|10|open today; room not settled|
|Aqua Hideout's closed room|10|a door; the submarine's workshop|
|Slipway|10|new map; Surf on Route 122|
|Holdfast Isle|12|new map; a boat, which Pacifidlog lacks today|
|Cave of Origin's closed rooms|13|a door|
|Steven's cave, with Meteor Falls' far side before it|14|from the credits to Juan's flag; five trainers on the far side, behind the waterfall, where the cave's mouth is|
|S.S. Tidal at the pier|14|the ship shown and boarded; it does not sail|

**The wreck is used twice, in two parts.** The second guardian of Poison, Water and Dark waits on the open deck (`app/src/monotype/trials.c`, lines 46, 53 and 59), from Norman's Badge on. So Gym 7 begins behind the deck's doors, and the deck stays free.

Later pieces, five, each optional and before the League, none dropped:

- Safari's east, after Badge 9: wild room. Cost: the Safari game, its step limit and its battles switched off there (`app/data/scripts/hall_of_fame.inc` line 16). B1: hard.
- The sailing ferry, after the ship is freed. Cost: ticket, stops, sailing scenes. B1: hard. It carries the next three.
- Wreckers' Cay: one new map, B2's 16 trainers.
- Southern Island: two maps exist; the old event script goes. Its Latias is Psychic's sleeper 6, its Latios Dragon's.
- Navel Rock, 22 maps, and Faraway Island, two: both off the region map. B1: Navel Rock is hard. Its old scripts hold Ho-Oh and Lugia at 70 (`app/data/maps/NavelRock_Top/scripts.inc` line 58, `app/data/maps/NavelRock_Bottom/scripts.inc` line 54). Those are the Sky Pillar legendaries of Fire and Flying, who would meet them twice. So both scripts go too, or hold something else for these types.

## The six Leaders

Koga and Steven stay: no review found a clash. Koga's sprite needs its palette fixed. Koga's team is Venomoth, Nidoking, Drapion; against Poison and Steel players Toxic gives way to a hitting move. No team holds Shedinja. Steven fields six Steel.

**Brandon leads Gym 5 (decision 13).** He is also a head of the Battle Frontier, like Greta, Spenser and Anabel, whom the owner took out. Asked about him, the owner said yes on Jan 1. His battle picture and his walking figure are both in the game.

Three new people, each needing a battle picture and a map sprite drawn for this game, shown to the owner as sketches first. Until then, stand-ins from the game:

- **Sorrel**, Grass. About sixty, wiry, a rope-walker. A patched green rain cape over work clothes, bare forearms, heavy boots. She keeps the Canopy's rope bridges. Prop: a coil of rope with a wooden pulley on her shoulder. Battle stand-in: `aroma_lady`. Map stand-in: `expert_f`, the old lady.
- **Lumi**, Fairy. About twelve, the orb-keepers' grandchild. A white mourning robe too long for her, tied with pink cord, hair pinned up. She keeps Mt. Pyre's lamps. Prop: a paper lantern on a short pole. Battle stand-in: `lady`. Map stand-in: `girl_3`.
- **Mote**, Bug. About forty, a hermit of the isle. An oilskin coat full of pockets, round storm goggles pushed up, sea boots. He counts Holdfast's burrowers. Prop: a brass insect cage shaped like a storm lamp. Battle stand-in: `bug_maniac`. Map stand-in: `maniac`.

## The ladder

Whose figures: the table is a script's, `agents/work/ideas-1/campaign/ladder_v3.py.txt`, not the tool's. I ran it again for this version; every figure is as in version 3. `level_curve.py --plan` cannot raise today's trainers. The script calls the tool's functions, raises each stretch with its Leader, moves the twelve spot grunts to their Gyms, leaves the rematches out, and sets each ace 2 above a six that fights three quarters. So "2 under" is built in. The six on arrival:

|Badge|5|6|7|8|9|10|11|12|13|14|door|
|-|-|-|-|-|-|-|-|-|-|-|-|
|Ace|41|46|50|57|63|68|76|86|90|93|98|
|all fought|41|46|50|58|63|68|77|87|91|94|99|
|three quarters|39|44|48|55|61|66|74|84|88|91|96|
|slow, all|38|43|47|55|60|65|73|83|86|90|94|
|only forced|34|39|44|46|52|55|63|72|75|79|84|

Bands at every stop and at the door: all fought at the ace or 1 over; three quarters 2 under; slow 2 to 4 under. Only forced is 6 to 15 under; the tool puts today's at 34 against Tate and Liza's 50, 16 under.

The tool's own figures, on `agents/work/ideas-1/campaign/plan-story-1-v3.txt`, today's trainers left low: the six reaches Norman at 45, Winona 53, Tate and Liza 70, Juan 83 and the door at 94; three quarters 44, 52, 69, 81 and 91.

**The Gyms rise. Not every fight between them does.** One number raises a whole stretch, so it keeps today's shape, with easier fights on the way:

- Before Winona: 87 raised trainers at 29 to 54, median 41. Koga stood at 50. Shelly is at 46.
- Before Juan: 86 raised trainers at 61 to 83, median 65. Tate and Liza stood at 76. Shelly in the cavern is at 75.

Shelly today is 31 against Norman's 34, so this is nothing new. If a villain folds when measured, his level is set by hand.

**Level 100.** The League at 98 to 100 leaves a six that fights everything 1 over Sidney. Measured with today's teams (`agents/work/ideas-1/next-steps.md` line 42): average hands win 85% of single fights at the aces' level, 94% four above. The road alone does not reach 100. My runs of the same script, at the League's door:

|Added before the door|all fought|three quarters|slow, all|
|-|-|-|-|
|nothing|99|96|94|
|today's eight rematches, raised to 95|100|99|97|
|24 more trainers, four Pokémon each, at 95|100|100|100|
|the eight rematches and 16 such trainers|100|100|100|

So the rematches (decision 12) bring a six that fights everything to 100, and the later pieces close the rest. Wreckers' Cay has 16 trainers in B2. The other later pieces have no trainer figures yet.

New fights: 107, none on a route. At Badges 5, 7, 9, 10, 11, 12, 13 and 14: 20, 9, 15, 20, 9, 16, 6, 12. Of the 12 at Gym 14, five stand on Meteor Falls' far side, one is Steven, six are on the ship. At an assumed 2.5 minutes a fight, 4.5 hours.

## What it costs

- 294 of today's trainers rise by the script's count, rival and Wally among them: Norman's stretch by 12, Winona's 15, Tate and Liza's 26, Juan's 31, the League's 31. Their teams need a look.
- The League by hand. Raised by 31, today's 67, 68, 71, 70 and 72 would be 98, 99, 102, 101 and 103. 100 is the end. The shifts for each type go up to 2 above the ace today, so that table is set again too (decision 5).
- Also moved: trials 2 and 3, the Totem Den, wild levels after Lavaridge, TM and exchange steps by Badge, story-check stops, flags, dialogue, the two storms, the goodbye at Sootopolis, the cave fights of Maxie and Archie, `docs/STORY.md`, `docs/DESIGN.md` (the spots, the gate and the levels).
- 32 named fights to measure: ten new (six Leaders, Tabitha twice, Archie, Matt) and 22 raised (Norman, Winona, Tate and Liza, Juan; seven villain fights of today; Maxie and Archie on the ship; the League's five; Wally; the rival three times). At the reviewer's 74 to 125 minutes each, not measured: 39 to 67 machine hours. With the eight rematches 40 fights, 49 to 83 hours. The catch fights are not counted.
- Tool work first: the simulator knows stages by Badge, hands out the type's legendary at seven and the sleepers at eight, and gives a Leader there Juan's advice. It must know fourteen Badges and the sleepers held at each.
- The mentor: 108 new advice cells, six Gym TMs, lost-fight TMs, lines.
- Trainer ids: none free of 864; the owner chose a new game, so the limit rises.
- Art: three Leaders, six Badge pictures, the card.

## Variety

The owner's goal since Jan 1: 45 to 50 families for every type, counted with gifts, the Egg, guardians and legendaries.

- This road's legendaries add nothing to that count. The six sleepers and the Sky Pillar's legendary are in today's game and already counted (`agents/work/ideas-1/variety-study.md`, "The count").
- The variety plan reaches 45 or more for all 18 types with today's maps (`agents/work/ideas-1/variety-plan.md`). No addition waits for this road.
- What the road gives is room, not families: the Underpass, Ember Dig, Canopy Camp and Holdfast Isle, later the Safari's east and Faraway Island. Each new stretch needs a list. The variety papers set it, not this one.

## Walls

Proposals to measure. The tools: the advice cell names a TM of another type and a catch; the Leader's team for that type holds three of the wall type at most; the shift table lowers the ace by 1 or 2.

- Electric at Brandon, Dragon at Lumi, Poison at Steven.
- Rock: five such Gyms, spread at 2, 5, 9, 13, 14.
- Grass: six Gyms resist it: Fire 4, Koga and Winona back to back at 7 and 8, its mirror at 9, Bug 12, Steel 14. Shifts at 7, 8 and 14.
- Bug: six Gyms resist it: Fighting 2, Fire 4, Poison 7, Flying 8, Fairy 10, Steel 14. Shifts at 7, 8 and 14; its mirror is 12.
- Ice: Rock, Fighting and Fire as today, then Steven. A shift at 14.

## Built in parts

Every part: `make check -j4`, the smoke test, `story_check.py` with its new stops and the hints in `agents/mcp/play/story.py`. Each part shifts all later trainers by script, so Gyms always rise.

|Part|Adds|Unit test|Bosses to simulate|
|-|-|-|-|
|0|tools: level shift, simulator's fourteen Badges|their own|none|
|1|fourteen Badges; Underpass, Gym 5, Ember Dig, mark 1|Badge 5 counts; Rock Smash offered; the ruin's door|Brandon, Tabitha 42|
|2|Gym 7, mark 2|no bag in the Gym (`B_VAR_NO_BAG_USE` is off and needs a variable)|Koga|
|3|Gym 9, mark 3|Wally as partner (only Steven exists)|Sorrel|
|4|Gym 10, the closed room, Slipway, mark 4, storm gate|mourners in a row; storm at Badge 10 is always sleeper 4's|Lumi, Archie 69|
|5|mark 5, lower floor, Gym 12|storm 5 only after sleeper 4; Sky Pillar's key|Mote, Matt 79, Tabitha 87|
|6|mark 6, closed rooms, Gym 14, the ship, League|the door's count; the two swapped sleepers|Steven, Maxie 95, Archie 96, then all 32|
|7 on|the later pieces|each its gate|none|

The swap for Ground and Water (decision 10) belongs to part 4, when sleeper 4 first runs loose before the storm.

**The League's door and the story check, part by part:**

|Part|The door asks|New stops of the story check|
|-|-|-|
|1|all nine Badges, and as today three sleepers and four rematches|Underpass shut at three Badges, open at four; the tower climbed; Norman's doors at five; mark 1 and its sleeper; Tabitha in the Dig|
|2|ten, the same|Koga with the bag shut; the guardian on the deck; mark 2's door|
|3|eleven, the same|the gap to Canopy Camp; the pair fight with Wally; mark 3's door|
|4|twelve, the same|five mourners, then Lumi; the closed room; Archie at the Slipway; sleeper 4's storm|
|5|thirteen, the same|the lower floor by Dive; sleeper 5's storm after 4; the boat; the Pillar shut without Mote's Badge, open with it; the storm ends|
|6|fourteen Badges and both orbs|the closed rooms; Steven after Juan; the ship; the orbs at Mt. Pyre; the door shut without them|

**Why the door asks for Badges from part 1 on.** Today it asks for none (`CheckMonotypeLeagueGate`, `app/src/monotype/monotype.c` line 890). Only the guards further in ask, and only for Winona's, "the only one that can be skipped" (`app/data/maps/EverGrandeCity_PokemonLeague_1F/scripts.inc` line 46). Every option of decision 12 counts Badges, and a new Gym that may be skipped is no Gym of the League. So the door asks for all the Badges the game has: nine in part 1, then more without new code. Today's two demands stay beside it until part 6. CAMP-10 builds it, with a test.

Until part 6 Maxie and Archie give up at Sootopolis as today and keep their fights in the two caves, at that stretch's level, with words that fit. Part 6 moves both to the ship.

First piece: part 1. It plays from start to credits with nine Badges.

## The thirteen decisions

The numbers are the old ones, as other papers use them. Six are answered, two are settled without the owner, five are open.

|No.|What|Whose|Where it stands|
|-|-|-|-|
|1|the Trainer Card|owner: a redrawn screen|**open**; holds CAMP-6|
|2|how Badges are stored|not the owner's: code|settled. The owner's "have the gyms give new badges and the seal marks" (`agents/work/ideas-1/ledger.md`, Dec 31) rules out marks only. The rest no player sees|
|3|exchanges|owner: balance|**open**; holds CAMP-10|
|4|a harder loss|owner: story|**open**; holds CAMP-9|
|5|the League's aces|owner: balance|yes, as recommended|
|6|which later piece first|owner|**open**; holds nothing before part 7|
|7|Maxie and Archie hold out to the ship|owner: story|**open**; holds part 6. The yes to 12 leans on it: "both orbs" means little if they come home at Badge 12|
|8|simulator runs|owner|settled for now: the standing yes of Dec 31 covers the queue on our own machine until Jan 7, 2027 (`docs/WORKFLOWS.md`, "Balance"); then it is asked again|
|9|how the storm ends|owner: story|yes, as recommended|
|10|Ground's and Water's giant|owner: balance, story|yes, as recommended|
|11|the loose sleepers' storms|owner: story|yes, as recommended|
|12|the League's door and the rematches|owner: balance, story|yes, as recommended|
|13|who leads Gym 5|owner: story, art|yes: Brandon|

The yes: "Yes to all the recommendations for the six story decisions" (ledger, Jan 1, 18:00 UTC). It was given **before** this correction. What the owner could not know then stands under "A player meets", "It costs" and "With the others". Any of the six can still be changed: nothing is built. Only part 1 is cut into tickets (16 drafts). For parts 2 to 7 no tickets are counted: "not sized".

**Still open**

- **Decision 1.** The card. Three pictures: two rows of seven; eight and six with the marks between; two pages. What moves: the card's drawing only.
- **Decision 3.** Exchanges. Usual: one more a Badge, fifteen. Best fit: decided with the variety tickets. Other: nine, as today. What moves: one rule and its test.
- **Decision 4.** A harder loss. Usual: none. Best fit: the tower and its Gym. Other: a loose sleeper leaves for good if the player loses to it. What moves: the tower's rematch, or the two storms and the catch counts.
- **Decision 6.** Later pieces first. Usual: none until the road is played. Best fit: the ferry. Other: the Safari's east. What moves: how a slow six gets from 97 to 100.
- **Decision 7.** Maxie and Archie hold out to the ship. Usual: as today. Best fit: this. Other: one gives up at Sootopolis. What moves: part 6, the two scenes at Sootopolis and Mt. Pyre, and the orbs at the League's door.

**Answered on Jan 1**

**Decision 5: The League's five aces** (Sidney, Phoebe, Glacia, Drake, Wallace). `docs/DESIGN.md` (lines 29 and 30) says around 90, and that 90, 95 and higher are compared before one is chosen. The six at the door stands at 99 (all fought), 96 (three quarters) or 94 (slow).

|Aces|Against that six|What it means for the ladder|
|-|-|-|
|86, 87, 88, 89, 90|9, 6 or 4 over Wallace|Steven (93) and the ship (95, 96) stand above the League. Either they and the Gyms before them come down, and the six no longer nears 100, or the League is the easy part|
|93, 94, 94, 95, 95|4 or 1 over, or 1 under|the Gyms stay; the ship and the rematches come down to 94 or less|
|96, 97, 98, 99, 100 (usual)|1 or 4 under, or 6 under|nothing else moves; the full six is 3 over Sidney|
|**98, 98, 99, 99, 100 (chosen)**|the same under Wallace|nothing else moves; close from the first room|
|all five 100|the same|nothing else moves; the hardest first room|

- Why not lower: in today's League average hands win 85 of 100 single fights at the aces' level, 94 four above, 98 eight above (`agents/work/ideas-1/next-steps.md` line 42). The real levels were never run.
- **Type shifts.** Today each of the five moves by type, from 4 down to 2 up (`app/src/monotype/data/bosses.h` lines 119 to 123). At 90 and 95 all shifts fit. At 99 only 1 up fits, at 100 none: Wallace loses his, and with "all five 100" everyone does. Nothing in the code stops it: `app/src/battle_setup.c` line 2293 adds the shift without a limit. So a ceiling of 100 with a test must come first.
- It costs: five teams, one shift table, the ceiling; not sized. Five fights to simulate, 6 to 10 machine hours by the reviewer's estimate.

**Decision 9: How the storm and the type's legendary end the game.** Chosen: the storm after Badge 11, ended by the type's legendary after Badge 12. Long hacks in our research also put a climax just before the last Gyms (`agents/work/ideas-1/research/story-6-villains-and-legendaries-through-the-game.md`).

- A player meets: Sootopolis shut in the rain, then a detour: Mote's Gym on Holdfast Isle must be won before the Sky Pillar opens. If sleeper 4's storm is still up, both stand, on different routes (114, 115, 116 or 118 against the eastern sea). Only sleeper 5's can overlap with the big one.
- It costs: parts 5 and 6, not sized. By my count three new scenes (Mote's key; Maxie and Archie leave with the orbs; their end on the ship), one that moves (Mt. Pyre), and new words for Wallace.
- With the others: if the storm comes last, Juan's door and HM Waterfall need a new reason, Mote's key goes, and the legendary (about 95) helps in no fight before the League. If it comes twice, one more scene must work for 18 types.

**Decision 10: Ground's and Water's own sleeper.** Chosen: the two sleepers change places inside the type, so the giant waits in the Cave of Origin at 91.

- A player meets: as Ground, Sandy Shocks at Badge 10 and Groudon only after Juan (Badge 13); as Water, Suicune at Badge 11 and Kyogre only after Juan. One Gym, the ship and the League are left to use it in. The other 16 types notice nothing.
- It costs: four cells of one table (`app/src/monotype/data/legendary_spots.h`), that cave's words, and a picture to see whether so large a figure fits at the pit. Part 4, not sized.
- With the others: if the giant stays in its cave until the plot is over, Ground has no sleeper at Badge 10 and Water none at 11, and the boss counts differ for them. If the giants are nobody's, two new picks are needed and these players never own theirs.

**Decision 11: The loose sleepers' storms.** Chosen: one storm at a time, sleeper 4 first, then 5.

- A player meets: nothing until they ask the scientist (`app/data/maps/Route119_WeatherInstitute_2F/scripts.inc` lines 134 and 144). Then a storm on one route until what is inside is caught or beaten (`app/src/field_specials.c` line 3577). Who skips sleeper 4 keeps its storm through the finale and after the credits, and never gets sleeper 5's.
- It costs: the choice by chance (one function), two Badge checks in the Institute, the scientist's words and mark 5's, two tests. Part 4, not sized.
- With the others: with fixed caves the Institute loses its part. With two storms at once a second variable and all eight storm routes are touched, the dearest. A storm that ends by itself at Badge 12 would take sleeper 4 away for good: that is decision 4.

**Decision 12: The League's door and the rematches.** Today: three sleepers and four rematches (`app/src/monotype/monotype.c` lines 890 to 897). Chosen: fourteen Badges and both orbs; the eight rematches stay before the League, optional, with aces at 95.

- A player meets: no duty to catch or to fight again. The rematches open after Badge 14, no longer after Juan. Only today's eight Leaders have one. The six new ones have none in this plan, and Brandon's tower is gone. Six more would be six teams and six fights to measure.
- It costs: in part 1 the door's Badges (CAMP-10) and the rematches' levels (CAMP-11); in part 6 the orbs, Juan's and the official's words and the quest log, not sized. Eight more fights to measure, 10 to 17 machine hours by the same estimate.
- With the others: with rematches after the credits the six comes to the door at 99, not 100. If today's demands stay, four fights are a duty, and who fights only what is forced arrives at 86, not 84.

**Decision 13: Who leads Gym 5.** Chosen: Brandon.

- A player meets: a ruins explorer at 41, who leaves for the Frontier when the tower falls. After the credits the same man heads the Battle Pyramid and greets the player as a stranger: "I'm BRANDON!" (`app/data/maps/BattleFrontier_BattlePyramidTop/scripts.inc` line 257). So he needs a second greeting for someone who beat him.
- It costs: no art. Three of the sixteen drafts carry him (CAMP-7, 9, 13); the second greeting joins CAMP-9.
- With the others: a new person needs sketches, a picture and a walking figure first, and nine drafts wait for it (CAMP-7 to 14 and 16). The Ruin Maniac has a battle picture but needs a name.

Where I name a usual practice from the research I say so; else it is my own knowledge and not looked up.

## Where each must-fix point of the first two reviews is answered

|Point|Where|
|-|-|
|Balance 1, 2, 3|Premise; The road (locks, taken for good, bosses against sleepers)|
|Balance 4|What a Badge does; decision 12|
|Balance 5, 6|Walls; costs; The six Leaders|
|Balance 7|The ladder; decision 5|
|Engineering 1, 2|What a Badge does (Rock Smash, storms)|
|Engineering 3|The road, one storm at a time; decision 11|
|Engineering 4, 5|The seventeen places; the League's door; decision 12|
|Engineering 6, 7, 8|What it costs|
|Engineering 9|Built in parts|

## The owner's decisions and where they stand

|Decision|Stands|
|-|-|
|The story|The Fourteen|
|The mixed road|new Gyms at 5, 7, 9, 10, 12, 14|
|Fourteen Badges|each new Gym gives one; `docs/DESIGN.md` says so since Jan 1|
|Seal marks|six, at 5, 7, 9, 10, Tate and Liza, Juan|
|Three new Leaders with art|Sorrel, Lumi, Mote, in place of Greta, Spenser and Anabel; sketches to the owner first|
|Both map papers|12 of 17 on the road, 5 as later pieces|
|Six story decisions (5, 9 to 13)|yes to all recommendations, Jan 1|
|45 to 50 families a type|the variety tickets, on today's maps; this road adds wild room, no families|

## Not verified

- No place was walked. Room on the wreck below deck, in Mt. Pyre, in Steven's cave and on Meteor Falls' far side. Canopy Camp's way in.
- Nothing was built, played or simulated. The code was read. The ladder is a model; the rematches and later trainers were added to it by me and never played. It leaves out wild battles.
- How the two storms look where they overlap, and whether ending the small one clears the sky while the big one stands.
- Whether Wallace's scene at the Pillar can wait for Mote's Badge without a stuck player.
- Whether Groudon's and Kyogre's figures fit at the edge of the pit in the Cave of Origin.
- Whether the guardian of Fighting, Ground and Rock on Route 111 stands clear of the pit the tower leaves.
- Whether the seven unused flags are free in every tool.
- The usual practice in decisions 10, 11 and 13: my knowledge, not looked up. For the door's demands the research found no hack that asks for a number of legendaries.
- The stand-ins: I looked at the walking figures; the battle pictures were checked by name only. The teams are ideas.
- Hours and machine hours rest on assumed minutes a fight.

## Not covered by any reading

|Point|What is known|Who settles it, and how|
|-|-|-|
|The other five sleepers and the Totem Den in the nine-Badge piece|five sleepers stay at 50 to 55 while Juan rises to 65; the Den is 46 at eight Badges (`app/src/monotype/trials.c` line 257) and has no row for nine|balance, in CAMP-11: figures from `level_curve.py`, then the owner's yes, since levels are balance|
|New Game+ with fourteen Badges|only the Pokédex, finished types, play time and trainer ID are carried over, the rest is cleared (`app/src/new_game.c` lines 190 to 214). Not read: which new scenes a second run should cut short|engineering: a unit test in CAMP-10 (a new run starts with no Badge); later parts name their scenes|
|Whether a save from one built part loads in the next|today's saves need not load (`docs/DESIGN.md` line 41). Between parts nothing is promised|a ticket with part 2: nothing renumbered, new maps at the end of their group, and QA loads a stored save of part 1. Whether to promise it to players is the owner's|
|The showcase's data|`showcase/showcase_data.py` line 81 reads `legendary_spots.h` by the order of its columns, as do the story check and `agents/sim/real_teams.py`. The swap of decision 10 shows there|tools: a line in the swap's ticket: run the script, look at the page|

## The first piece

The sixteen drafts are in `agents/work/ideas-1/campaign-piece-1.md`, brought onto this version on Jan 1. Its last table says what waits and what may be built. Decisions 9 to 11 begin with part 4 and hold up no draft. Decision 5 is needed only once the script lifts a League ace past 100.
