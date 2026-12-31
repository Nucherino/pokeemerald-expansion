# Which fights and stops a player cannot avoid
*Answer paper of the round `ideas-1`, seat balance.experiment-analyst, Dec 31, 2026, afternoon. Read-only.*
*A second agent checked it: where [`checks.md`](checks.md) in this folder differs, that page is right.*

## In short
- On the main path about **109 to 116** fights with trainers cannot be avoided (249 to 260 Pokemon), Leaders not counted; if every turning or walking trainer is slipped past, about 74 to 77. The model's own lower ends, 105 and 70, are too low: four trainers stand face to face with a neighbour (part 1).
- A team of six that fights only those reaches **43 at Juan and 57 at Sidney** (Sidney's top: 67); with turners slipped past, 41 to 42 and 56. No wild battles are counted.
- Route trainers: 27 to 36 are forced, plus 4 to 6 one of a group, of 273 with sight on the outdoor Route maps (turners slipped past: 5 to 11, plus 0 to 3). Gina and Mia count as one.
- `agents/orchestrator/level_curve.py --share 0` (56 at Sidney, from a different set of fights) is not "only what is forced": it leaves out sight-forced trainers and Petalburg Gym's three, and counts some with a way round or not settled.
- The longest walk without an event is 433 steps on foot; with turners slipped past it is 584 (to the top of the Sky Pillar).

**How to read the two numbers.** A trainer's body is either passed by fighting it (*bodies passable*) or a wall (*bodies solid*). A trainer who sees the player walks up and leaves his square, so the truth lies between, except where two trainers face each other over the same squares (Isabel and Kaleb, Edward and Alyssa, Rose and Deandre, Aqua grunts 6 and 8): both see the player at once and both are fought (`app/src/trainer_see.c`, lines 462 to 475), so there the higher number is the true one. **Where two numbers stand as "a (b)", a is bodies solid and b bodies passable.** Solid leads, because a trainer is at home again once its map is loaded anew and it is off screen (`app/src/overworld.c` reloads the object templates; one still near the screen stays where it walked to when the player steps over an edge and back), and one that has not seen the player has not left it.

## 1. Which trainers cannot be passed
Forced: with that trainer's sight and body taken out, no way is left to the next stop. Script fights are stops, in part 3. The table holds 85 fights; with the 10 fights the League gate asks for and 21 script fights (rival, Wally, villain grunts and admins, no Leader) they make 116. `G_` stands for `GRUNT_`; every name is a `TRAINER_` constant. The table is bodies solid. `*` marks a name that is not forced with bodies passable (there it is avoidable or one of a group).

| Badges | Map | Forced, stands and faces one way | Forced only if a turner or walker counts in every direction | One of a group (the one the search took) |
|---|---|---|---|---|
| 0 | `Route102` | CALVIN_1 | - | - |
| 0 | `PetalburgWoods` | - | JAMES_1, LYLE | - |
| 0 | `Route104` | GINA_AND_MIA_1 | WINSTON_1 | - |
| 1 | `Route116` | DEVAN* | CLARK*, JOHNSON, KAREN_1 | - |
| 2 | `Route110` | ALYSSA*, EDWARD, ISABEL_1, KALEB* | JASMINE, TIMMY | - |
| 2 | `MauvilleCity_Gym` | - | - | BEN |
| 3 | `Route114` | LUCAS_1 | ANGELINA, BERNIE_1 | - |
| 3 | `Route112` | - | BRICE, BRYANT*, SHAYLA, TRENT_1 | CAROL |
| 3 | `Route111` | - | IRENE, TRAVIS, WILTON_1 | - |
| 3 | `Route113` | - | MADELINE_1 | SOPHIE |
| 3 | `MtChimney` | G_MT_CHIMNEY_1, G_MT_CHIMNEY_2, TABITHA_MT_CHIMNEY | - | - |
| 3 | `JaggedPass` | - | ETHAN_1 | - |
| 5 | `Route118` | DEANDRE*, ROSE_1* | CHESTER | - |
| 5 | `Route119_WeatherInstitute_2F` | G_WEATHER_INST_2*, G_WEATHER_INST_5* | G_WEATHER_INST_3 | - |
| 5 | `Route119_WeatherInstitute_1F` | - | - | G_WEATHER_INST_1 |
| 5 | `Route120` | - | CLARISSA | - |
| 5 | `FortreeCity_Gym` | EDWARDO, FLINT | - | - |
| 6 | `Route120` | - | COLIN | - |
| 6 | `MtPyre_Summit` | G_MT_PYRE_1, G_MT_PYRE_2, G_MT_PYRE_3, G_MT_PYRE_4 | - | - |
| 6 | `Route121` | - | JESSICA_1 | - |
| 6 | `MagmaHideout_4F` | G_MAGMA_HIDEOUT_11, G_MAGMA_HIDEOUT_12, G_MAGMA_HIDEOUT_13*, TABITHA_MAGMA_HIDEOUT | - | - |
| 6 | `MagmaHideout_3F_1R` | G_MAGMA_HIDEOUT_16, G_MAGMA_HIDEOUT_9 | - | - |
| 6 | `MagmaHideout_1F` | G_MAGMA_HIDEOUT_2 | - | - |
| 6 | `MagmaHideout_2F_1R` | G_MAGMA_HIDEOUT_3 | G_MAGMA_HIDEOUT_4, G_MAGMA_HIDEOUT_5 | - |
| 6 | `AquaHideout_1F` | - | G_AQUA_HIDEOUT_1 | - |
| 6 | `AquaHideout_B1F` | G_AQUA_HIDEOUT_2*, G_AQUA_HIDEOUT_7* | G_AQUA_HIDEOUT_5 | - |
| 6 | `AquaHideout_B2F` | G_AQUA_HIDEOUT_6, G_AQUA_HIDEOUT_8* | G_AQUA_HIDEOUT_4 | - |
| 6 | `Route124` | DECLAN* | GRACE* | - |
| 6 | `MossdeepCity_Gym` | PRESTON* | - | - |
| 7 | `MossdeepCity_SpaceCenter_1F` | G_SPACE_CENTER_2, G_SPACE_CENTER_4* | - | - |
| 7 | `Route129` | - | CHASE | ALLISON |
| 7 | `Route130` | - | RODNEY, SANTIAGO | - |
| 7 | `Route131` | - | - | TALIA |
| 8 | `Route128` | - | CARLEE | - |
| 8 | `VictoryRoad_1F` | EDGAR, HOPE | - | - |
| 8 | `VictoryRoad_B1F` | - | HALLE | SAMUEL |
| 8 | `VictoryRoad_B2F` | JULIE | - | - |
| 4 | `PetalburgCity_Gym` | - | - | one of RANDALL, MARY; one of PARKER, ALEXIA, GEORGE; one of JODY, BERKE (talk trainers behind locked doors) |

**Solid bodies make 6 names forced that were one of a group, and add 11 to the count:** CLARK, DEVAN, KALEB, ALYSSA, BRYANT, DEANDRE, G_WEATHER_INST_5, G_MAGMA_HIDEOUT_13, G_AQUA_HIDEOUT_7, G_AQUA_HIDEOUT_8 and GRACE (all `TRAINER_`). Each can be got round in the model if a forced neighbour has first walked off its square, but KALEB, ALYSSA, DEANDRE and G_AQUA_HIDEOUT_8 (7 Pokemon) cannot: the neighbour watches the same squares and cannot be drawn off alone. For the other seven, whether the neighbour walks far enough was not checked, except BRYANT: no spot was found that draws SHAYLA off and opens the way.

**Maps on the main path with sight trainers and none forced:** `Route103`, `Route106`, `Route109`, `Route119` (none of its 17 outdoors), `Route126`, `Route127`, `RustboroCity_Gym`, `DewfordTown_Gym`, `LavaridgeTown_Gym_1F` and `_B1F`, `SootopolisCity_Gym_B1F` (its 10 stand in the basement; inferred: only a fall on the ice brings the player there), `MtPyre_2F` to `6F` (the way up does not need them), and the Seafloor Cavern rooms (not settled, below).

**Gyms.** Rustboro, Dewford, Lavaridge, Sootopolis: none. Mauville: one of `BEN` or `ANGELO` (searched with the barriers toggling). Petalburg: three. Fortree: `EDWARDO` and `FLINT` even with every gate open, so at least two. Mossdeep: `PRESTON` (passable: one of `PRESTON` or `BLAKE`) in a still model; **not settled**, because switches turn floor and trainers.

**Not settled** (a way was found, but the model cannot say it can be walked): the rest of `FortreeCity_Gym` and `MossdeepCity_Gym`; the Seafloor Cavern (27 boulder objects on the leg; with boulders solid there is no way at all); Magma Hideout (same, 3 boulders); the rest of Victory Road (same for the rival's leg).

## 2. By stretch, and the level it gives
Trainers count where first forced, avoidable ones where the level tool puts them. The 10 gate fights count as forced.

| Stretch (boss top) | Forced: trainers / Pokemon / top level | Turners slipped past | Avoidable | Not settled | Six at the boss: forced | turners slipped past | forced + not settled | `--share 0` | every trainer |
|---|---|---|---|---|---|---|---|---|---|
| to Roxanne (11) | 7 / 12 / 9 | 4 / 5 / 9 | 19 / 32 / 15 | 0 / 0 / - | **7** | 6 | 7 | 6 | 14 |
| to Brawly (16) | 5 (3) / 7 (4) / 11 | 2 / 3 / 11 | 18 (20) / 27 (30) / 26 | 0 / 0 / - | **10** | 9 | 10 | 8 | 17 |
| to Wattson (25) | 11 (9) / 22 (19) / 21 | 9 (7) / 17 (14) / 21 | 40 (42) / 79 (82) / 27 | 0 / 0 / - | **17** | 17 (16) | 17 | 14 | 26 |
| to Flannery (33) | 18 (17) / 38 (36) / 28 | 5 / 12 / 28 | 53 (54) / 83 (85) / 29 | 0 / 0 / - | **24 (23)** | 22 (21) | 24 (23) | 21 | 32 |
| to Norman (34) | 3 / 3 / 30 | 3 / 3 / 30 | 4 / 4 / 30 | 0 / 0 / - | **26** | 25 (24) | 26 | 23 | 34 |
| to Winona (42) | 12 (10) / 30 (25) / 36 | 9 (7) / 23 (18) / 36 | 71 (73) / 125 (130) / 39 | 4 / 8 / 37 | **31** | 30 | 33 | 28 | 42 |
| to Tate and Liza (50) | 29 (25) / 49 (44) / 44 | 21 (18) / 37 (33) / 44 | 51 (54) / 100 (104) / 42 | 18 (19) / 18 (19) / 45 | **38** | 37 (36) | 42 (41) | 34 | 50 |
| to Juan (59) | 13 / 26 / 52 | 8 / 18 / 52 | 68 / 117 / 50 | 6 / 11 / 44 | **43** | 42 (41) | 46 | 41 | 57 |
| to Sidney (67) | 18 / 73 / 66 | 16 / 70 / 66 | 12 / 64 / 62 | 11 / 25 / 57 | **57** | 56 | 61 | 56 | 71 |
| All | 116 (105) / 260 (242) / 66 | 77 (70) / 188 (176) / 66 | 336 (346) / 631 (648) / 62 | 39 (40) / 62 (63) / 57 | | | | | |

## 3. The scripted stops, in order
The 56 rows are a hand list, put in the order of the flags in `sStorySteps` (`app/src/monotype/data/quests.h`). They are not its steps: travel, the trials and some steps (Wallace at the Sky Pillar) are left out, and others (the cable car, the Go-Goggles) are added. The trials (three guardians, wild fights, before stop 48, place depends on the type) are not placed. Passing scenes (other rival fights, Scott, Birch's call) are left out.

| # | Badges | Stop | Map | Kind | Opens by (flag or variable) | Trainers forced on the way there (sight) |
|---|---|---|---|---|---|---|
| 1 | 0 | Save Birch (bag on Route 101) | `Route101` | fight | - | - |
| 2 | 0 | Starter in the lab | `LittlerootTown_ProfessorBirchsLab` | talk | - | - |
| 3 | 0 | Rival, Route 103 | `Route103` | fight | `FLAG_DEFEATED_RIVAL_ROUTE103` | - |
| 4 | 0 | Pokedex in the lab | `LittlerootTown_ProfessorBirchsLab` | talk | `FLAG_SYS_POKEDEX_GET` | - |
| 5 | 0 | Dad in Petalburg Gym (Wally scene) | `PetalburgCity_Gym` | talk | `VAR_PETALBURG_CITY_STATE` | 1 |
| 6 | 0 | Aqua grunt, Petalburg Woods | `PetalburgWoods` | fight | - | 1 |
| 7 | 0 | Roxanne | `RustboroCity_Gym` | fight | `FLAG_BADGE01_GET` | 3 |
| 8 | 1 | Stolen goods (Rustboro street) | `RustboroCity` | walk | `VAR_RUSTBORO_CITY_STATE` | - |
| 9 | 1 | Grunt in Rusturf Tunnel | `RusturfTunnel` | fight | `FLAG_RECOVERED_DEVON_GOODS` | 4 (2) |
| 10 | 1 | Goods back; Mr. Stone's letter | `RustboroCity` | item | `FLAG_RECEIVED_POKENAV` | - |
| 11 | 1 | Briney's cottage (boat to Dewford) | `Route104_MrBrineysHouse` | talk | `FLAG_VISITED_DEWFORD_TOWN` | - |
| 12 | 1 | Brawly | `DewfordTown_Gym` | fight | `FLAG_BADGE02_GET` | - |
| 13 | 2 | Steven, Granite Cave (letter) | `GraniteCave_StevensRoom` | talk | `FLAG_DELIVERED_STEVEN_LETTER` | - |
| 14 | 2 | Briney at Dewford (boat to Slateport) | `DewfordTown` | talk | `FLAG_VISITED_SLATEPORT_CITY` | - |
| 15 | 2 | Dock, Stern's shipyard | `SlateportCity_SternsShipyard_1F` | talk | `FLAG_DOCK_REJECTED_DEVON_GOODS` | - |
| 16 | 2 | Stern in the Museum (2 grunts) | `SlateportCity_OceanicMuseum_2F` | fight | `FLAG_DELIVERED_DEVON_GOODS` | - |
| 17 | 2 | Rival, Route 110 | `Route110` | fight | - | 4 (3) |
| 18 | 2 | Wally at the Mauville Gym door | `MauvilleCity` | fight | `FLAG_DEFEATED_WALLY_MAUVILLE` | 2 (1) |
| 19 | 2 | Wattson | `MauvilleCity_Gym` | fight | `FLAG_BADGE03_GET` | - |
| 20 | 3 | Magma takes the meteorite, Meteor Falls | `MeteorFalls_1F_1R` | talk | `FLAG_MET_ARCHIE_METEOR_FALLS` | 12 (11) |
| 21 | 3 | Cable car up Mt. Chimney | `Route112_CableCarStation` | talk | - | 1 |
| 22 | 3 | Maxie on Mt. Chimney | `MtChimney` | fight | `FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY` | 3 |
| 23 | 3 | Flannery | `LavaridgeTown_Gym_1F` | fight | `FLAG_BADGE04_GET` | 1 |
| 24 | 4 | Go-Goggles from the rival (Lavaridge) | `LavaridgeTown` | item | `FLAG_RECEIVED_GO_GOGGLES` | - |
| 25 | 4 | Norman | `PetalburgCity_Gym` | fight | `FLAG_BADGE05_GET` | - |
| 26 | 5 | Surf from Wally's father | `PetalburgCity_WallysHouse` | item | `FLAG_RECEIVED_HM_SURF` | - |
| 27 | 5 | Steven on Route 118 | `Route118` | talk | - | 2 (1) |
| 28 | 5 | Shelly, Weather Institute | `Route119_WeatherInstitute_2F` | fight | `FLAG_HIDE_ROUTE_119_TEAM_AQUA` | 5 (4) |
| 29 | 5 | Rival, Route 119 (Fly HM) | `Route119` | fight | - | - |
| 30 | 5 | Fortree: the unseen thing | `FortreeCity` | walk | `FLAG_VISITED_FORTREE_CITY` | - |
| 31 | 5 | Steven, Route 120 (Devon Scope, wild Kecleon) | `Route120` | fight | `FLAG_RECEIVED_DEVON_SCOPE` | 1 |
| 32 | 5 | Use the Scope in Fortree (wild Kecleon) | `FortreeCity` | fight | `FLAG_KECLEON_FLED_FORTREE` | - |
| 33 | 5 | Winona | `FortreeCity_Gym` | fight | `FLAG_BADGE06_GET` | 2 |
| 34 | 6 | Mt. Pyre summit (Magma Emblem) | `MtPyre_Summit` | item | `FLAG_RECEIVED_RED_OR_BLUE_ORB` | 6 |
| 35 | 6 | Cable car up (to Jagged Pass) | `Route112_CableCarStation` | talk | - | - |
| 36 | 6 | Guard at the hideout door, Jagged Pass | `JaggedPass` | fight | - | - |
| 37 | 6 | Maxie, Magma Hideout | `MagmaHideout_4F` | fight | `FLAG_GROUDON_AWAKENED_MAGMA_HIDEOUT` | 10 (9) |
| 38 | 6 | Harbor scene, Slateport | `SlateportCity_Harbor` | walk | `FLAG_MET_TEAM_AQUA_HARBOR` | - |
| 39 | 6 | Matt, Aqua Hideout | `AquaHideout_B2F` | fight | `FLAG_TEAM_AQUA_ESCAPED_IN_SUBMARINE` | 7 (5) |
| 40 | 6 | Reach Mossdeep | `MossdeepCity` | walk | `FLAG_VISITED_MOSSDEEP_CITY` | 2 (1) |
| 41 | 6 | Tate and Liza | `MossdeepCity_Gym` | fight | `FLAG_BADGE07_GET` | 1 |
| 42 | 7 | Space Center: Maxie and Tabitha (with Steven) | `MossdeepCity_SpaceCenter_2F` | fight | `VAR_MOSSDEEP_CITY_STATE` | 2 |
| 43 | 7 | Dive from Steven | `MossdeepCity_StevensHouse` | item | `FLAG_RECEIVED_HM_DIVE` | - |
| 44 | 7 | Archie, Seafloor Cavern | `SeafloorCavern_Room9` | fight | `FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN` | - |
| 45 | 7 | Sootopolis: the clash (dive on Route 126) | `SootopolisCity` | walk | `FLAG_VISITED_SOOTOPOLIS_CITY` | - |
| 46 | 7 | Steven in Sootopolis | `SootopolisCity` | talk | `FLAG_STEVEN_GUIDES_TO_CAVE_OF_ORIGIN` | - |
| 47 | 7 | Wallace, Cave of Origin | `CaveOfOrigin_B1F` | talk | `FLAG_WALLACE_GOES_TO_SKY_PILLAR` | - |
| 48 | 7 | Sky Pillar top (after three trials) | `SkyPillar_Top` | talk | `VAR_SKY_PILLAR_STATE` | 5 |
| 49 | 7 | Maxie and Archie at the Gym door | `SootopolisCity` | talk | `FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE` | - |
| 50 | 7 | Waterfall from Wallace | `SootopolisCity` | item | `FLAG_RECEIVED_HM_WATERFALL` | - |
| 51 | 7 | Juan | `SootopolisCity_Gym_1F` | fight | `FLAG_BADGE08_GET` | - |
| 52 | 8 | League gate, Ever Grande | `EverGrandeCity` | talk | `FLAG_LEAGUE_GATE_OPEN` | 1 |
| 53 | 8 | Wally, inside Victory Road | `VictoryRoad_1F` | fight | - | - |
| 54 | 8 | Rival before the League | `EverGrandeCity` | fight | `FLAG_HIDE_EVER_GRANDE_CITY_RIVAL` | 5 |
| 55 | 8 | League hall | `EverGrandeCity_PokemonLeague_1F` | walk | - | - |
| 56 | 8 | Three of six legendary spots (two grunts and a legend each), four of eight Gym rematches | spots, Gyms | fight | `FLAG_LEAGUE_GATE_OPEN` (before stop 52) | not walked |

**Three or more stops with no fight between them** (the same with bodies solid or passable):
- Steven in Granite Cave, Briney at Dewford, Dock in Slateport (stops 13 to 15).
- Sootopolis: the clash, Steven, Wallace in the Cave of Origin.
- Sootopolis again: Sky Pillar top, Maxie and Archie, Waterfall from Wallace.
- With turners slipped past, the last two join into one run of six (the clash to the Waterfall).

**Three or more fights with no other scene between them** (forced trainers and script fights in walking order):

| Fights in a row | Turners slipped past | Where |
|---|---|---|
| 22 (19) | 9 (7) | from Stern's museum: Route 110, Wally, Wattson, then Routes 111, 112, 113, 114 up to the meteorite scene |
| 15 (12) | 11 (9) | Aqua Hideout, Route 124, Mossdeep Gym, Space Center |
| 12 | 9 | from Steven on Route 120: Fortree Gym, Route 121, Mt. Pyre summit |
| 12 (11) | 10 (9) | the guard on Jagged Pass to Maxie in the Magma Hideout |
| 7 (6) | 5 (4) | Route 118 to the rival on Route 119 |
| 7 | 6 | Victory Road: Wally to the rival |
| 6 | 3 | Petalburg Woods to Roxanne |
| 6 | 5 | Mt. Chimney to Flannery |
| 5 (3) | - | Route 116 and Rusturf Tunnel |
| 5 | - | Routes 129 to 131 before the Sky Pillar |
| 4 | 4 | Petalburg Gym: three room trainers and Norman |

## 4. Walking
Shortest way in squares; a door costs one step, a ledge two. Water steps need Surf. Fly (from the third Badge) starts at a visited town's Center. Rides are not steps.

| Stretch | Stops | Steps on foot | of them on water | Steps if Fly is used | Longest stop-to-stop walk (steps, ends at) |
|---|---|---|---|---|---|
| to Roxanne | 7 | 698 (694) | 0 | 698 (694) | 178 (176), Roxanne |
| to Brawly | 5 | 449 (447) | 0 | 449 (447) | 181, Briney's cottage (boat to Dewford) |
| to Wattson | 7 | 772 (768) | 0 | 772 (768) | 262, Steven, Granite Cave (letter) |
| to Flannery | 4 | 1272 (1266) | 0 | 957 (953) | 593 (591), Magma takes the meteorite, Meteor Falls |
| to Norman | 2 | 70 | 0 | 49 | 48, Norman |
| to Winona | 8 | 637 (629) | 30 | 610 (602) | 259 (251), Shelly, Weather Institute |
| to Tate and Liza | 8 | 1427 | 211 | 1417 | 487, Mt. Pyre summit (Magma Emblem) |
| to Juan | 10 | 1730 | 681 | 1484 | 584, Sky Pillar top (after three trials) |
| to Sidney | 4 | 604 (602) | 283 (282) | 604 (602) | 287, League gate, Ever Grande |
| All | 55 | 7659 (7633) | 1205 (1204) | 7040 (7016) | |

**The three longest walks without an event** (a stop or a forced fight), on foot:
1. 433 (431) steps: after the meteorite scene in `MeteorFalls_1F_1R`, back over Route 114, Fallarbor, 113, 111 and Fiery Path to the first trainer on Route 112 (`BRICE`). With Fly the whole leg to the cable car is 155.
2. 363 steps: Steven's house to Archie, over Routes 127 and 128 and through the Seafloor Cavern (boulder puzzle not modelled, so the real walk is at least this).
3. 283 steps: the last trainer on Route 131 to the top of the Sky Pillar.

With turners slipped past the three are: 584 (Wallace in the Cave of Origin to the top of the Sky Pillar), 542 (546) (Wattson to `LUCAS_1`), 472 (Winona to the first grunts on Mt. Pyre's summit).

## How it was counted
- My script builds one graph of walkable squares from the layouts, with `agents/orchestrator/map_check.py`'s rules (elevation, ledges, water), plus warps, map edges, dives, currents, cracked floors and the cable car. It searches a hand-written list of 55 legs and feeds the functions of the level curve tool. It runs as `run.py solid` or `run.py passable`, with `world.py` and `legs.py`; the three are kept as text in [`walk-model.md`](walk-model.md).
- Sight is range and facing, stopped by walls and people, as in `app/src/trainer_see.c`. Walkers see from their whole patrol.
- Bodies solid: every standing trainer's square is a wall, beaten ones too. Walkers block nothing in either setting. A team that has left after its scene is gone. `G_SPACE_CENTER_2` has no sight: it guards the stairs, is talked to, fights and steps aside, so it counts as forced in both.
- A trainer fought once is gone for later legs. Field moves by Badge. Strength boulders count as open.
- Not modelled: the player's timing, rotating gates, push puzzles, scripts that move people, where a trainer stands after walking up. `GINA_AND_MIA_1` is a double battle and only challenges a player with two Pokemon able to fight.
- Nothing was played. No result was checked against a running game.

## Not answered
- Whether a player really can slip past each turner, or draw a neighbour off his square: a timed walk in the emulator.
- Walkers block nothing here. Closing their starting squares too adds `TRAINER_` CALE, COBY, HARRISON, KATIE, KEVIN and TAMMY (122 fights, same levels). TAMMY, on Route 121, stands still but is forced only while CALE is in the way.
- The boulder, gate and switch maps: a puzzle solver, or one played walk each.
- Where the trials send each type, and which three spots a player takes: a table by type from `app/src/monotype/trials.c`.
- Scenes that hold the player but are no story step: a read of every `coord_events` script on the legs.
- How many avoidable trainers players fight anyway: the rounds' logs.
