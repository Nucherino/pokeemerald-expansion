# Campaign facts

Facts only: a place or thread listed here is not a recommendation. Papers lie in `agents/work/ideas-1/`: audits **A-plot**, **A-shape** (story 1, 2), **A-town**, **A-sea**,
**A-dung** (maps 1 to 3), **A-grow**, **A-boss** (balance 1, 2), **A-eng**, **A-tool**; research **R-**. **CHK** = `agents/work/ideas-1/checks.md`, right where a paper differs.
**ANS-** = `agents/work/ideas-1/answers/`, five papers written the same afternoon on what a campaign depends on (**levels**, **places**, **lines**, **faults**, **forced**), with
their own [`checks.md`](answers/checks.md). **LC** = `python3 agents/orchestrator/level_curve.py`. **r4** = round 4: 126 games by AI players who fly and skip text, before the boss
changes of Dec 29.

## 1. Today's campaign in numbers

| Stage (Leader's top level) | Steps | Places needed (dungeon maps) | Named fights, top level | Trainers: story needs / all | Cannot be walked past | r4 hours | r4 party top / average |
|---|---|---|---|---|---|---|---|
| Badge 1 (11) | 7 | Routes 101-104, Woods (1) | rival 5 | 2 / 26 | 7 | 0.6 | 14 / 13 |
| 2 (16) | 5 | Rusturf Tunnel (1), Dewford | rival 15, optional | 1 / 23 | 5 (3) | 0.5 | 19 / 17 |
| 3 (25) | 7 | Granite Cave (4), Slateport, Route 110 | rival 20, Wally 21 | 4 / 51 | 11 (9) | 0.8 | 26 / 25 |
| 4 (33) | 5 | Fiery Path (1), Meteor Falls (5), Mt. Chimney, Jagged Pass (2) | Tabitha 26, Maxie 28 | 5 / 72 | 18 (17) | 1.1 | 32 / 30.5 |
| 5 (34) | 1 | Petalburg | none | 0 / 7 | 3 | 0.4 | 35 / 33 |
| 6 (42) | 5 | Routes 118-120, Weather Institute, Fortree | Shelly 31, rival 32 | 7 / 88 | 12 (10) | 1.3 | 42 / 39 |
| 7 (50) | 6 | Mt. Pyre (8), Magma (8) and Aqua Hideout (3), Lilycove, Mossdeep | Tabitha 38, Matt 39, Maxie 40; rival 42, optional | 7 / 96 | 29 (25) | 1.8 | 51 / 47 |
| 8 (59) | 14 | Space Center, Seafloor (10), Cave of Origin (3), Sky Pillar (8) | Shelly 44, Archie 50, Maxie 52 | 16 / 88 | 13 | 1.6 | 58 / 54 |
| League (67) | 3 | 3 of 6 legendary spots, 4 of 8 rematches, Victory Road (3) | Maxie 53, Archie 55, Wally 64, rival 66 | 12 / 40 | 18 | 2.9 with League | 71 / 67 |

- Sources: steps counted in `app/src/monotype/data/quests.h` (53 before the credits, 11 after); trainers LC and LC `--share 0`, without Leaders; "cannot be walked past" ANS-forced,
  a model of the maps, not played: with the bodies of beaten trainers in the way, in brackets where they are not; with every turning trainer slipped past 4, 2, 9, 5, 3, 9, 21, 8,
  16; levels `app/src/data/trainers.party` and `app/src/monotype/data/rivals.h`, before shifts by type; the rest A-shape, A-dung.
- Sum: 491 trainers, 953 Pokémon (LC); A-shape says about 890 Pokémon. r4 games beat a median of 369 trainers.
- League tops: 67, 68, 71, 70, Wallace 72. The team is healed after each room.
- **Thin**: Badge 4 to 5, one step and seven Gym trainers at Lv30. The desert opens there, optional; low review scores there prove no cause (CHK).
- **Crowded**: Badge 7 to 8, 14 of 53 steps and the whole climax.
- **Weak foes**: route trainers fall ever further behind; villains lost 94 to 99% of first fights in r4 (A-shape).
- **What blocks the way** (ANS-forced): about 109 to 116 of some 490 fights, with 249 to 260 Pokémon, and 74 to 77 if every turning or walking trainer is slipped past; of 273
  trainers with sight on the outdoor routes 27 to 36. The longest run of fights with no other scene is 22 (19), from Stern's museum to the meteorite; the longest walk with no event
  about 430 steps. The story-required column leaves out who blocks by sight and Petalburg Gym's three.
- **The last climb** is 13 levels, Juan 59 to Wallace 72. Most of its foes stand under Juan: grunts 48 to 54, legends 50 to 55, Victory Road 54 to 57; rematches
  reach 62. r4 medians from Juan to Sidney: 118 game minutes, 31 trainers, 14.5 wild battles (122 games). The League's demand is a default the
  orchestrator chose (`docs/DESIGN.md`, "Defaults").
- Repeatable before the League: wild 61 at most; Totem Den 46 and each Leader again at 62, once a day; from Badge 5 the 64 route trainers with a rematch team, every
  100 steps by Vs. Seeker, up to level 46; the League's rooms, which a loss resets (it costs money). To one of six at level 70 all eight Leaders are worth 55,500 experience,
  a whole League run 44,300, a route trainer 312 in the middle (ANS-levels).

## 2. What 90, 95 and 100 ask for

LC is a model: no wild battles, everyone in the party from the start. Six reach 71 at Sidney with every trainer beaten, 68 with 75% of the optional
ones (`--share 0.75`), 56 with none (`--share 0`); a team that fights only what cannot be walked past reaches 57 there and 43 at Juan (ANS-forced).

**Extra trainers between Juan and the League**, three Pokémon each at the member's own level and all of today's trainers beaten, except where a row says otherwise. These are the
tool's figures, in trainers. The audits count single foes and come out 10 to 20% higher for a team of six (to 90: 254 to 260 against the tool's 216; to 100: 388 to 400 against
351), so read them as rough:

| Who | LC plus | N = 90 | 95 | 100 |
|---|---|---|---|---|
| Six, medium-fast | `--need N` | 72 | 94 | 117 |
| same, 75% of optional ones beaten | `--need N --share 0.75` | 82 | 104 | 127 |
| same, foes 10 levels under | `--need N`, row 3xpar-10 | 97 | 125 | 155 |
| same, foes at 62 | `--need N`, row 3x62 | 130 | 184 | 249 |
| Six, medium-slow | `--need N --growth medium-slow` | 80 | 104 | 129 |
| **Six, slow** | `--need N --growth slow` | 105 | 133 | 162 |
| Roster of 48, medium-fast / slow | the same two commands, column roster | 1,194 / 1,539 | 1,370 / 1,760 | 1,555 / 1,992 |
| Thin, Dragon (38), medium-fast / slow | `--need N --roster 38`, `--growth slow` | 910 / 1,179 | 1,049 / 1,354 | 1,196 / 1,537 |
| Wide, Water (69), medium-fast | `--need N --roster 69` | 1,801 | 2,055 | 2,322 |

- Experience for one Pokémon from 67 to 90 / 95 / 100, thousands (`--levels 67 90` and so on): medium-fast 428 / 557 / 699, medium-slow 462 / 603 / 760, fast 343 / 445 / 559, slow
  535 / 696 / 874, erratic 242 / 299 / 350, fluctuating 732 / 964 / 1,249. Above 67 lies 70 to 72% of the way for four rates, 58% erratic, 76% fluctuating (CHK).
- **The growth rate of the six counts more than the type.** Extra trainers to 90 and to 100, all of today's beaten: erratic 26 and 45, fast 47 and 83, medium-fast 72 and 117,
  medium-slow 80 and 129, slow 105 and 162, fluctuating 149 and 235. A random six holds a slow or fluctuating member with a chance of 72% (Bug) to 99% (Dragon). Between
  types a typical six differs by a factor of 1.18 to 90 and 1.15 to 100: Dragon and Fighting need most, Bug and Fairy least (ANS-levels).
- **What shortens the way today:** 16 Rare Candies before the League (15% of the way from 67 to 90, 11% to 100), friendship (x1.2), a traded Pokémon (x1.5, three at most). No
  Lucky Egg, Exp. Candy or Exp. Charm can be had. No type has a stretch without a new family; the thin ones have one or two new wild ones (ANS-levels).
- **Rosters** (A-grow): 38 families (Dragon) to 69 (Water), mean 48, 39 of them wild; exchanges not counted. Slow or fluctuating: Bug 18%, Dragon 53%. The choice of
  six moves the need more than the type: 2.5 to 6.0 million to 100.
- **Second sum for a roster** (A-grow, each joining at its highest wild level): 33 (Dragon) to 59 million (Water), about 3,700 foes on average, 7 to 13 times a
  team of six. No player is known to raise every family (CHK).
- **A League at 90**: its tops rise 18 to 23 levels. Either the tables of part 6 move, or 31 levels lie between Juan and Wallace. Shifts by type, swaps and items were
  fitted at 67 to 72 (A-boss).
- **What levels above the League are worth** (simulator, Dec 31, 4,140 fights, `agents/results/rounds/league-above/`; today's five teams, all 18 types, a team with the usual
  coverage): single fights won at the first try by the average player: 85% at the aces' own level, 94% four above, 98% eight above. All five in a row were not fought; multiplied
  out by type that is about 43%, 75% and 89%. Four above an ace of 70 is what 100 is above 95, eight what 100 is above 90 (levels, stats and damage grow alike). Eight above, 76 of
  the 90 pairings of a type and a boss were won every time (12 fights each); the stubborn ones: Normal against Phoebe (6 of 12), Fighting against Phoebe (7 of 12), Psychic against
  Sidney (10 of 12), Psychic against Wallace (10 of 12). Phoebe stays the hardest of the five (94% there).
- **What decisions are worth there**: the same fights in weak hands (any move that is not useless) 56% at level and 90% eight above; in strong hands (switches, knows the foe's
  moves) 84% and 98%. In a single fight eight levels count for more than play: weak hands eight above win more often than any hands at the aces' level. Over all five in a row play
  still counts (weak 58%, average 89%, multiplied out). Four above was fought in average hands only.
- **Not known**: any fight against a League with other teams, sets or items than today's, at any level. It needs a build, so the owner's yes for the change first.

## 3. Where new content can stand

Sizes in squares (`python3 agents/orchestrator/map_table.py`). `python3 agents/orchestrator/map_check.py` on 100 of these maps (Safari's four areas before the credits, Abandoned
Ship, Shoal Cave, New Mauville, Mt. Pyre 3F-6F, Mirage Tower, Scorched Slab, Desert Underpass, ruins, storm caves, the listed routes, Underwater 105, 125, 127-129, Trick House,
both sets of unused rooms, Southern, Faraway, Birth Island's outside, Navel Rock): 0 faults in doors and ways, 42 places not judged. It runs no script. Every row has tiles; only
Birth Island lacks music. "Games" = r4 games that went in. New trainers need ids (part 5).

| Place | Size | What stands there | Reachable today | Lacks | How sure |
|---|---|---|---|---|---|
| Safari Zone, 4 areas | 40x40 each | 3 balls, wild picks | after Badge 5, Route 121, Case and fee | trainers | read; 0 games |
| Abandoned Ship, 13 maps | deck 23x21 | 8 trainers Lv25-26, 10 balls, keys; trial 2 of 3 types | Badge 5, Surf; lower part Dive | foes at level | seen; 21 games |
| Shoal Cave, 7 maps | to 46x38 | tides, ice room, 5 balls; trial 3 of 4 types | after Badge 6, Route 125 | trainers | seen; 28 games |
| New Mauville, 2 maps | 41x41 | switches, 8 balls; trial 2 of 2 types | Badge 5, Surf, key | trainers | read; 37 games |
| Mt. Pyre 3F-6F | 13x13 each | 7 trainers | after Badge 5 | a reason to enter | read; 0 games |
| Mirage Tower, 4 maps | 21x17 | a fossil | Badge 4; shows at random | trainers, items, steady door | seen; 0 games |
| Scorched Slab | 15x20 | 1 ball; trial 2 of Fire | Route 120, Surf | trainers | read; 8 games |
| Desert Underpass | 139x23 | a fossil, wild 35-45 | Badge 8, Route 114 | trainers, items, type picks | seen; 1 game |
| 3 ruins, 2 storm caves | 17x33; to 27x30 | two grunts and a legend each; the storm caves also Maxie or Archie | Badge 8 | variety | seen |
| Routes 105, 107, 108, 115, 125, 132-134 | 60x20 to 80x40 | 6 to 10 trainers each | Badge 5, Surf; the last four later | landmarks | read |
| Underwater 105, 125, 127, 128, 129 (124 and 126 also have seaweed, wild lists and 15 hidden items) | 40x80 to 80x80, 120x40 | bare rock, 6 hidden items | Dive, Badge 7 | trainers, people | seen |
| Battle Tents, contest halls, harbours, flats | rooms | little or no story use | with their town | a use | read; most 0 games |
| Trick House, 11 maps | rooms | 24 trainers | Route 110; the first room from Badge 2, one more with each later Badge, the eighth room (3 trainers) after the credits | no paper looked | counted |
| Aqua Hideout unused 1-3 | 28x30, 62x24, 34x24 | whole rooms with machines; room 1 is one floor, rooms 2 and 3 are warp-pad puzzles | **no door** | doors (room 1 needs two), every pad's warp, people, scripts, wild | seen |
| Cave of Origin unused 1-3 | 23x23, 21x21, 19x21 | rings joined to each other, wild 30-36, ways out | **no way in** | one door, people, scripts | seen |
| Pictures without a map | Origin lava 19x19, Seafloor lava 27x46 | layout only | no | map files, doors, scripts | seen |
| Southern Island | 33x30, 27x24 | old event script | Champion flag, a flag of its own and a ticket: gift, link or record mixing (CHK) | a way there | floor walkable, script untested |
| Faraway, Birth Island | 34x46; 30x30 | jungle; bare triangle | ticket | a way there | as above |
| Navel Rock, 22 maps | peak 25x28 | tunnels, 15 near-equal rooms | ticket | a way there, variety | as above |
| Safari NE and SE, Steven's cave, Altering and Artisan Cave, Trainer Hill, S.S. Tidal, Frontier (47) | 40x40, 30x32, 32x24, 46x54, Frontier outside 72x72 | wild lists; 9 trainers on the ship | **after the credits** | a gate before them | read |

- **Field moves** need only their Badge: Cut 1, Flash 2, Rock Smash and Fly 3, Strength 4, Surf 5, Dive 7, Waterfall 8 (`docs/STORY.md`).
- **What opens the next stretch today**, by flag, for each of seven gaps between two Leaders or story steps: the table "Where a chapter could stand" in A-shape. Between Juan
  and Victory Road it is `FLAG_LEAGUE_GATE_OPEN`: there the player has every field move, no villain presses, the gate already counts deeds, and a save that
  passed it stays open.
- Unusable: UnusedOutdoorArea (no tileset), 14 "unused caves" of one square. Verdanturf and Pacifidlog have no required step; Fallarbor is only passed (A-town).
- **A place that changes with the story** (ANS-places): 14 maps have a second layout that a script sets, Sootopolis the one town among them; Lilycove and Sootopolis swap single
  tiles. With tiles that exist: ash on Fallarbor, flood and blockage in any town, machines in Lavaridge; no broken house exists. A town set takes new tiles well, but for Mauville's
  (Verdanturf shares it: none) and Slateport's (hardly any). A fight with a legendary of a closed island comes back after the credits: the Hall of Fame clears five of their flags.
- **No Hoenn place offers** a town that keeps a mark of what happened (none of 16, A-town), a damaged-town tileset with clear rights (few searches, R-places, CHK), Kanto
  maps, or a new look: 43 of 109 dungeon maps share one cave set (A-dung).

## 4. Threads the story leaves open

From A-plot, lines read in the game's files. Each can be told before the Champion. CHK agrees unless noted.

| Thread | Told | Not told | Scenes that touch it |
|---|---|---|---|
| Magma, Aqua | a reason each ("room to live"), an apology, a last fight | the harm is never shown; nothing is lost; Maxie's volcano plan clashes with his reason | Museum to Seafloor, the spots. "Fufufu" is Archie's line (CHK) |
| Admins, grunts | "he forgot what we promised each other!"; disbanded by letter; kindness in Lavaridge | why Tabitha, Shelly and Matt follow | hideouts, the spots |
| Rival | wants the Champion's seat | "…I'll think about it." (Route 104) is never picked up; absent from the storm | six fights |
| Wally | leaves in secret, grows; named by 52 of 112 reviewing r4 games, 47 with praise | his parents do not believe he got so far; absent from the storm | Mauville, Victory Road |
| Mentor | six scenes, trial calls, goodbye | no word on villains; one shared storm line for all 18; own past only hinted | the six scenes, Sootopolis, Totem Den |
| Birch's study | "Was it the type that made a CHAMPION, or the TRAINER?" | no midpoint; it ends after the credits, 5 of 6 boxes alike | the lab |
| Norman | "you are the TRAINER HOENN needs. Not me." | nothing named | Petalburg, Sootopolis |
| Steven, Wallace | Steven as in Emerald, a searching letter after the credits | Wallace appears only after Badge 7; Champion scene is Emerald's but one line | Granite Cave, Space Center, Cave of Origin |
| Type's legendary | one mentor scene in Lilycove; wakes at Sky Pillar | why it cares about Groudon and Kyogre; Mewtwo and Genesect are made by people | Cave of Origin, Sky Pillar. "Thinly explained" is a reading; leftover green lines are real (CHK) |
| Three guardians | "It's guarding something old."; the rule, after Badge 7 | why they appear; no place of their own | Badges 3, 5, 7, on 20 maps |
| Totem Den | daily fight, training | no story | from Badge 3 |
| Other legendaries | six spots | why the League asks for them; no line for Water and Ground, who meet Kyogre and Groudon again | after Badge 8 |

**What a direction must rewrite at the least** (ANS-lines): today's plot stands in 100 scenes with 1,511 text boxes at most, and in 200 boxes outside them. A touches 13 scenes and
about 98 boxes (a judgement), B 19 and 145, C 72 and 543. That is not the writing load: a line with a type's name exists 18 times, a mentor's scene is 18 texts, and new chapters
are new text. Threads that lie unused: the cave in Sootopolis "made to keep something from getting out", the link between Sootopolis and Mt. Pyre, Drake's "virtuous heart".

## 5. What one new thing costs

**Today's saves need not load** (the owner, Dec 31, O132): the trainer limit goes up, and the link features' bytes come free (A-eng). The last paragraph of this part says what
keeping them would have asked. Whether a longer campaign endangers saves depends on its design (CHK).

| New thing | Goes through (A-tool, A-eng) |
|---|---|
| Scene | the map's `scripts.inc` and `map.json`; a flag; a row in `app/src/monotype/data/quests.h`; words in `app/dev_scripts/monotype_boss_text.py` or `app/dev_scripts/monotype_mentor_text.py` (fixed at six scenes); a step in `tests/play/story_check.py`; `docs/STORY.md`; `agents/mcp/play/story.py` |
| Trainer fight | an id in `app/include/constants/opponents.h`, a team in `app/src/data/trainers.party`, the map's files |
| Named boss, 18 types | the same; swaps and shifts in `app/src/monotype/data/bosses.h`; lines; lists in the story check and `agents/sim/sim.py` (guarded). First measure about 16,200 fights, 74 to 125 minutes (arithmetic) |
| Dungeon from today's tiles | a plan with `agents/orchestrator/map_sketch.py`, checked by `agents/orchestrator/map_check.py` (both newer than the papers); then as a new map |
| New map | `app/data/maps/map_groups.json`, `app/data/layouts/layouts.json`, its own files, the other door; wild in `app/src/data/wild_encounters.json` and `app/src/monotype/data/places.h`. One precedent: Totem Den, 18x20 |
| New flag | an unused one in `app/include/constants/flags.h` |
| Ninth Badge | 69 files name Badges |

- Checks per change: unit tests 9 to 14 minutes, smoke 1, story check 97 to 145 on one machine.
- **Free**: trainer ids 0 of 864, but 6 are used nowhere and 24 rematch teams (the Leaders' second to fourth) are named by no map script, though the base's rematch table lists them
  and a unit test uses ROXANNE_2 (not tried in play); up to 128 late route rematches and 20 rival ids if the owner gives them up. The 30 are one short chapter with a boss (A-eng:
  57 to 70 trainers stand in each stretch between Badges 5 and 8); part 2 asks for 72 to 117 more, or many more. Flags 279, variables 35. ROM 6.1 of 33.5 million bytes (27,415,956
  used, CHK). Save: 128 bytes in block 1, 1,620 in block 3. Maps: 18 more in the dungeon group; 10,240 cells and 64 people and things a map.
- **Breaks old saves**: a higher trainer limit; new numbers for flags, variables, trainers or quests; a map put into the middle of a group. The save test sees only the first (CHK).
  A reused trainer id counts as beaten where the old one was. A person added to a map may show wrongly in a save made there (R-bugs-engine, untested). A save past a new
  chapter's door has none of its flags.

## 6. What must move together when levels change

| File | Holds today |
|---|---|
| `app/src/data/trainers.party` | every fixed team: Leaders 11 to 59, rematches 60 and 62, villains, Victory Road, League, Steven 78 |
| `app/src/monotype/data/rivals.h` | rival 5, 13, 18, 30, 40, 64; Wally 19, 62; shifts by type |
| `app/src/monotype/data/bosses.h` | shifts by type for Gyms, League, storm caves; swaps |
| `app/src/monotype/monotype.c` | wild cap `sNextAces` 13 to 63 (line 312); type's legendary Lv50 (line 833) |
| `app/src/monotype/trials.c` | guardians 25, 36, 46 (line 37); Totem Den 15 to 46, then 66 (lines 257, 258) |
| `app/src/monotype/data/legendary_spots.h` | spots 50 to 55 |
| `app/src/monotype/teams.c`, `app/src/monotype/sim.c` | the simulator's Lv50 legendary (line 31) and League arrival levels (line 96) |
| `app/include/constants/monotype_quests.h` | the League's gate: 3 spots, 4 rematches |
| `app/src/monotype/mentor.c`, `app/src/monotype/data/quests.h` | the Lv40 side quest (line 1140) and its words |
| `app/src/data/wild_encounters.json`, `app/src/monotype/data/wild_lists.h`, `app/src/monotype/data/places.h` | wild levels, picks by Badge, maps by stretch |
| `app/src/shop_criteria.c`, `app/src/vs_seeker.c` | shop goods by Badge; route rematch tiers |
| `app/dev_scripts/monotype_gym_advice.py` | arrival levels (line 44); writes `app/src/monotype/data/gym_advice.h` |
| `app/dev_scripts/monotype_gym_tms.py` | power bands by Gym; writes `app/src/monotype/data/gym_tms.h` |
| `app/dev_scripts/monotype_exchange.py` | wild caps (line 33), already unlike `sNextAces`; writes `app/src/monotype/data/exchange.h` |
| `tests/unit/monotype.c` | levels written out: wild (line 294), guardians (1764), bosses (3358), League (3931), rematches (3972) |
| `tests/play/story_check.py` | a Lv91 lead (line 519), Lv50 (line 881), spots (line 932) |
| `agents/mcp/play/story.py`, `agents/orchestrator/level_curve.py` | "Lv48-54" (line 291); the stretches |
| `agents/sim/calibration/targets.json`, `agents/sim/calibration/matchups_measured.csv` | the 27 targets; classes measured at today's levels |
| `showcase/index.html`, `showcase/data.js` | Lv50 (line 213), spots (line 345), rematches "Lv56 to 58" (line 222; the game has 60 and 62) |
| `docs/DESIGN.md`, `docs/STORY.md` | all of these in words |

No table leads the others; copies have drifted (A-tool): the wild cap counts Juan at 57 and the League at 63.

## 7. What other long hacks do

Levels come mostly from one fan site; the makers' own papers were not checked (CHK).

| Hack | Last Gym | Champion | Climb |
|---|---|---|---|
| **This game** | 59 | 72 | 13 |
| Radical Red; Inclement Emerald (foes scale) | 81; 94 | 85; 98 | 4; 4 |
| Elite Redux; Black Pearl; Lucid | 70; 78; 77 | 80; 90; 90 | 10; 12; 13 |
| Renegade Platinum; Emerald Kaizo | 62; 77 | 78; 100 | 16; 23 |
| Omega Ruby Origins; Yellow Kaizo; Blaze Black & Volt White | 76; 90; 66 | 100; 115; 100 | 24; 25; 34 |

- With Juan at 59 and the Champion at 90 the climb is 31. "Longer than any hack" is not shown (CHK).
- **Hours**: Unbound about 32 (14 players), 86 with extras (6); Gaia 27 (1); Insurgence 46.5 (one site) or 65 (one writer); Reborn 130 (1). None found for an Emerald hack with
  a high League.
- **Added story**: Unbound puts most between Gyms 4 and 6 (one walkthrough). Insurgence puts four stages after the last Gym; one writer calls it overlong, with three hours
  of grinding. Gaia: five villain fights, then the League; two reviewers praise it. Black Pearl: nine bosses in Victory Road; no player's word found.
- **Level 100 by fights alone**: one maker claims it for two 3DS hacks. Most others sell or give candies. No hack found raises a whole roster by fights.
- **Tone**: one to eight voices a point, mostly search extracts. Unbound's story: about six reviewers against, two for.

## 8. What nobody knows yet

Answered by the owner on Dec 31: today's saves need not load (the next version starts as a new game), and level 100 before the League is for the
team of six, not for nearly the whole roster.

| Not known | What settles it |
|---|---|
| Win rates of a League with changed teams, by type, and the band that judges a level-100 team there | simulator after a build, on the owner's dated yes for the change; the band: the owner |
| Hours a person needs; whether people like this story | human testers |
| Levels players reach on today's bosses | a play round, on the owner's yes |
| Whether the closed islands' old scripts still work | an emulator test |
| What the mentor's advice is worth at the League (there is none) | simulator, once written |
| Whether flags in save block 3 leave an old save whole | a trial build and an old save |

## 9. What every direction must keep (`docs/DESIGN.md`)

- All 18 types viable by one rule; no legendary as a counter, no buff for one type ("Standing rules").
- Only the type's Pokémon in the party; field moves need only their Badge ("Core rules").
- No faster experience, no level cap without the owner's yes, no heavy grinding ("Core rules", "Where the game is going").
- The League closes the story; New Game+ stays ("Where the game is going").
- A level-100 team must still need good decisions, and each type keeps a journey of its own ("Where the game is going").
- A new Gym only where the story needs one, never to raise the Badge count ("Where the game is going").
- The 27 win targets, moved by no hidden hand ("Bosses and balance").
- Darker, but no gore; no outside art without its rights ("Where the game is going").
- Dropped ideas return only with what is different now ("Dropped"); story, maps, balance and art wait for the owner's yes ("Standing rules").
