# Places that stand ready, and towns that can change
*Answer paper of the round `ideas-1`, seat art.environment-artist, Dec 31, 2026, afternoon. Read-only.*
*A second agent checked it: where [`checks.md`](checks.md) in this folder differs, that page is right.*

## In short
- The closed places have walkable floors. Old scripts were read, not run. Six unused rooms have no way in.
- An island needs three things today: the Champion flag, its own ship flag and its ticket item.
- Only two towns change tiles by their story today: Lilycove and Sootopolis (Fortree's bridges move under the feet). A second layout, tile swaps, weather, music and objects all exist already.
- With tiles that exist: ash on the ground fits Fallarbor (a little on Lavaridge), flood and blockage fit any town, machines fit Lavaridge.
- Room for new town tiles is good in most town tilesets, tight in Mauville's (Mauville, Verdanturf) and Slateport's.
- There are 35 variables and about 200 saved flags that nothing uses.

## 1. The closed places
All of them have their floor walkable from the door to the far end by collision, except where the row says otherwise. "Credits" = `FLAG_SYS_GAME_CLEAR`.

| Place | What opens it today | Floor, door to end | Old scripts, and what happens | Missing |
|---|---|---|---|---|
| Southern Island | credits, `FLAG_ENABLE_SHIP_SOUTHERN_ISLAND`, `ITEM_EON_TICKET` (cable club, record mixing), then `LilycoveCity_Harbor_EventScript_FerryAttendant` | yes: ferry, door, stone | `SouthernIsland_Interior_EventScript_TryLatiEncounter`: reading the stone brings Latios or Latias, Lv50 | people, wild, a way there |
| Birth Island | credits, `FLAG_ENABLE_SHIP_BIRTH_ISLAND`, `ITEM_AURORA_TICKET` (`app/data/scripts/gift_aurora_ticket.inc`) | yes | `BirthIsland_Exterior_EventScript_Triangle`: the triangle puzzle, then Deoxys Lv30 | music (`MUS_NONE`), people, wild, a way |
| Faraway Island | credits, `FLAG_ENABLE_SHIP_FARAWAY_ISLAND`, `ITEM_OLD_SEA_MAP` (`app/data/scripts/gift_old_sea_map.inc`) | yes, to Mew | **runs on entry:** `FarawayIsland_Interior_EventScript_FindMew`, Mew hides in the grass, Lv30 | people, wild, a way |
| Navel Rock, 22 maps | credits, `FLAG_ENABLE_SHIP_NAVEL_ROCK`, `ITEM_MYSTIC_TICKET` (`app/data/scripts/gift_mystic_ticket.inc`) | yes: harbour to peak and pit | `NavelRock_Top_EventScript_HoOh` fires on a step; `NavelRock_Bottom_EventScript_Lugia` on talk; both Lv70; a Sacred Ash | people, wild, variety, a way |
| Aqua Hideout unused 1 to 3 | nothing: no warp leads in or out | room 1 is one floor (315 of 328 squares, north door to south arrow). Rooms 2 and 3 are warp-pad puzzles in many parts with no warp written | none | doors, pad warps, people, wild. Music is there |
| Cave of Origin unused 1 to 3 | nothing leads in. Exits lead one way to 1F and B1F | yes: room 1 to room 3 and out | only `CaveOfOrigin_EventScript_DisableTriggers` on an unused flag. Dark (Flash), wild lists, music | one door in, people, story |
| Altering Cave | credits: `Route103_EventScript_OpenAlteringCave` sets the mouth at (45, 5) | yes | only a landmark flag. Wild list follows `VAR_ALTERING_CAVE_WILD_SET` | people, a gate earlier |
| Artisan Cave | credits and the ferry to the Battle Frontier (two doors there) | yes: 1F door to B1F far door | none. 2 balls, 4 hidden items, wild | people, a way not through the Frontier |
| Steven's cave | credits: `MeteorFalls_1F_1R_EventScript_OpenStevensCave` | yes | `MeteorFalls_StevensCave_EventScript_Steven`: talk, one fight (`TRAINER_STEVEN`, top Lv78), then one line | a gate earlier; Steven must be hidden if he is used before |
| Safari North-east, South-east | credits: `EverGrandeCity_HallOfFame_EventScript_SetGameClearFlags` hides two workers in `SafariZone_South` | yes. From North only a pocket of 21 squares of North-east is reachable | people talk (scripts in `SafariZone_South`); South-east attendant says the expansion is finished. Wild, items | a gate flag of its own, trainers |
| Trainer Hill | credits (`TrainerHill_Entrance` attendant), from Route 111 | floors are built while running (not checked) | the challenge: timer, generated trainers | floors as ordinary maps (inferred) |
| S.S. Tidal decks | credits and `FLAG_RECEIVED_SS_TICKET`, Slateport or Lilycove harbour | yes; the 8 cabins are separate by design | the voyage (`SSTidalCorridor_OnFrame`), a bed, 9 trainers, a TM | a voyage state that is not the ferry (inferred), wild none |
| Trick House | **not closed**: Route 110. Room n+1 needs badge n+2 (`..._CheckReadyForPuzzle2` to `7`), room 8 needs the credits | rooms 1 to 8 give no fault; rooms 3 and 7 have parts the checker cannot judge | the base puzzles and prizes | nothing but a story reason |

`FLAG_DEFEATED_MEW`, `_DEOXYS`, `_LATIAS_OR_LATIOS`, `_LUGIA`, `_HO_OH` are cleared in the Hall of Fame, so a fight used in a chapter comes back after it.

**What would have to be written first**
- Southern, Birth, Faraway, Navel: a way there before the credits that skips the ticket menu (a sailor's warp), and what becomes of each old encounter.
- Aqua unused: the warps, above all the pad pairs of rooms 2 and 3. Room 1 needs only two doors.
- Cave of Origin unused: one warp into room 1 and the returns; the two exits already point at live doors.
- Altering, Artisan: why the player goes, and a new load condition or door.
- Steven's cave: a flag on Steven, then a new load condition in `MeteorFalls_1F_1R`.
- Safari NE and SE: a flag for the two workers that the chapter sets.
- Trainer Hill: new maps; the facility code is not a room.
- S.S. Tidal: how a chapter boards and leaves without the harbour states.
- Trick House: nothing technical; only words and a reward.

## 2. Towns that can show what happened
**The ways in use** (519 maps, counted in the maps' script files; FireRed layouts left out):

| Way | Maps (label) |
|---|---|
| Second layout, `setmaplayoutindex` (14) | `SootopolisCity_EventScript_SetLegendariesLayout`; `Route111_EventScript_SetLayoutNoMirageTower`; `Route130_EventScript_SetMirageIslandLayout`; `Route131_EventScript_SetLayout`; `LittlerootTown_ProfessorBirchsLab_EventScript_SetJohtoStarterLayout` (and `SetAfter...`); `SootopolisCity_MysteryEventsHouse_1F_EventScript_SetTrainerVisitingLayout`; `ShoalCave_LowTideEntranceRoom` and `InnerRoom` `..._SetHighTide`; `SkyPillar_1F` to `5F` `..._CleanFloor`; `SkyPillar_Top_EventScript_SetCleanLayout` |
| Tile swaps in towns | `LilycoveCity_EventScript_SetWailmerMetatiles`; `SootopolisCity_EventScript_SetRoughWater`, `_LockHouseDoors`, `_LockGymDoor` |
| Tile swaps elsewhere (41 more) | see the second table |
| Storm tiles at load | `AbnormalWeather_EventScript_PlaceTilesRoute...` on Routes 105, 114, 115, 116, 118, 125, 127, 129 |
| Weather by script (10) | `SootopolisCity_EventScript_SetDownpour`; `Route111_EventScript_SetSandstorm`; `Route113_EventScript_CheckSetAshWeather`; `Route120_EventScript_SetRainyWeather`; `JaggedPass_EventScript_SetWeatherAsh`; `MtPyre_Exterior_EventScript_FogTrigger`; `SeafloorCavern_Room9_EventScript_ArchieAwakenKyogre`; `SkyPillar_Outside_EventScript_WallaceScene`; `FarawayIsland_Entrance_EventScript_SetCloudsWeather`; `NavelRock_Top_EventScript_HoOh` |
| Music by story, in C (`app/src/overworld.c`, `GetLocationMusic`) | Sootopolis silent, legendary storm, held Space Center, held Weather Institute; night music per map |
| Step effects (13) | ash grass Route 113; Fortree bridges; Pacifidlog logs; Sootopolis Gym ice; cracked floors (`..._OnResume`, `..._SetHoleWarp`) |
| People and things hidden by flags | 160 maps have an object with a story flag (item balls, temporary and decoration flags left out) |

| Tile swaps elsewhere (label prefix = map name) |
|---|
| Route103 `OpenAlteringCave`; Route105 `CloseRegiEntrance`; Route111 `CloseDesertRuins`, `ShowTemporaryMirageTower`; Route120 `CloseAncientTomb`, `SetBridgeClearMetatiles`; Route114_FossilManiacsTunnel `CloseDesertUnderpass`; MeteorFalls_1F_1R `OpenStevensCave`; JaggedPass `ConcealHideoutEntrance`; DesertRuins, IslandCave, AncientTomb `HideRegiEntrance`; SealedChamber_OuterRoom `CloseInnerRoomEntrance`; SkyPillar_Outside `OpenDoor`; Underwater_SeafloorCavern `SetSubmarineGoneMetatiles`; ShoalCave LowTide Inner, Stairs, Lower `SetShoalItemMetatiles`; NewMauville Entrance `CloseDoor`, Inside `SetBarrierState...`; AbandonedShip Corridors_B1F, HiddenFloorCorridors locks |
| Gyms of Petalburg, Mauville, Mossdeep, Sootopolis; Champion's room; Trainer Hill entrance; Trick House (Entrance, End, rooms 1, 2, 3, 7); Lilycove Museum 2F and Contest Lobby; both Littleroot house 1F; Steven's house; Space Center 1F; Battle Tower corridor; Battle Pike room; `InsideOfTruck_OnLoad` |

**Which state, with which tiles, on which town.** A town can draw only the shared set (`gTileset_General`) and its own town set. Objects work in every town.

| State | Tiles and things that exist (metatile numbers) | Town that can wear it |
|---|---|---|
| Ash-covered | ash field `0x218`, ash grass `0x20A`, boulders in ash `0x219`, `0x21A`; `WEATHER_VOLCANIC_ASH` | Fallarbor (its set, shared with Route 113). Lavaridge has one ash grass `0x207`. Others: falling ash only |
| Flooded, storm | shared water, rough water `0x14E`, `0x14F`; downpour; half and fully sunk logs `0x252` to `0x255` and `0x259`, `0x261`, `0x262` | any town for water; Pacifidlog can sink its rafts; Sootopolis already does this |
| Damaged, blocked | shared boulders `0x0E0` to `0x0E2`; objects `BREAKABLE_ROCK`, `PUSHABLE_BOULDER`, `CUTTABLE_TREE` | any town. They clear with Rock Smash, Strength, Cut, so the town can be dug out |
| Fenced, guarded | shared posts and chain fence `0x140` to `0x142`, `0x148` to `0x14A`; Fallarbor wood rails `0x285` to `0x288`, `0x342` to `0x345`; grunts as objects; held-town music | any town; rails only Fallarbor |
| Camp | Battle Tent buildings (Slateport, Fallarbor, Verdanturf sets); Slateport stalls and umbrellas | those towns |
| Occupied by machines | Mt. Chimney machinery `0x360` to `0x39F` | Lavaridge only |
| Fallen trees, broken houses, debris heaps | none seen in the shared or town sets (by eye) | new art: owner's yes |

The cheapest full picture of damage is a second layout: same size, same doors, set in `OnTransition`, with `FLAG`-hidden people. A second layout could also name a copy of the town's tileset with changed tiles (inferred, no such pair exists today).

## 3. Room for new tiles
Every town set has a palette slot no metatile refers to. The shared set is full (512 of 512 metatiles), so new pieces go in a town set. Slot 12 is also loaded by a spotlight effect (`app/src/field_effect.c`, line 3457).

| Town set (towns) | Free tiles (longest run) | Free metatile slots | Unused by any layout or label | Free palette slots | Verdict |
|---|---|---|---|---|---|
| Petalburg (Littleroot, Oldale, Petalburg) | 366 (188) | 368 | 45 | 7, 11, 12 | ample |
| Rustboro | 222 (49) | 162 | 81 | 6, 12 | good |
| Dewford | 316 (153) | 133 | 244 | 6, 11, 12 | good |
| Slateport | 72 (7) | 106 | 86 | 12 | tight: small pieces only |
| Mauville (Mauville, Verdanturf) | 31 (5) | 2 | 107 | 12 | none, unless unused ones are reclaimed |
| Fallarbor | 248 (49) | 145 | 102 | 12 | good |
| Lavaridge | 283 (39) | 71 | 124 | 12 | fair |
| Fortree | 315 (65) | 232 | 46 | 6, 7, 12 | good |
| Lilycove | 242 (64) | 161 | 80 | 6, 10, 11, 12 | good |
| Mossdeep | 266 (23) | 58 | 130 | 6, 12 | fair |
| Sootopolis | 280 (160) | 258 | 73 | 11, 12 | ample |
| Pacifidlog | 243 (80) | 309 | 35 | 11, 12 | good |
| Ever Grande | 351 (176) | 344 | 33 | 6, 7, 12 | ample |

A town set serves its routes too, so a changed metatile (not a new one) shows there as well.

## 4. Marks that a save keeps
Nothing in `app/src`, `app/data`, `app/include` uses these, by name or by number (FireRed headers aside).

**Flags** (39 of 195 saved ones listed here): `FLAG_UNUSED_0x049` to `0x04F`, `0x054`, `0x055`, `0x068`, `0x0E9`, `0x1AA`, `0x1AB`, `0x1DE` to `0x1E3`, `0x493` to `0x4A6`.
- Leave out: the 33 unused daily flags (`0x920` to `0x95F` are cleared each day), temporary ones, and the few from `0x265` (next after the last hidden item, `0x263`).
- Not listed, and by name as unused as these: `FLAG_UNUSED_0x4A7` to `0x4EF`, 73 more (added after the check). So 39 is a list, not the supply.

**Variables** (35 in all; 12 whose names suit states): `VAR_DEWFORD_TOWN_STATE` `0x4052`, `VAR_VERDANTURF_TOWN_STATE` `0x4055`, `VAR_PACIFIDLOG_TOWN_STATE` `0x4056`, `VAR_MAUVILLE_CITY_STATE` `0x4059`, `VAR_FORTREE_CITY_STATE` `0x405B`, `VAR_LILYCOVE_CITY_STATE` `0x405C`, `VAR_EVER_GRANDE_CITY_STATE` `0x405F`, `VAR_ROUTE111_STATE` `0x406A`, `VAR_ROUTE113_STATE` `0x406C`, `VAR_ROUTE120_STATE` `0x4073`, `VAR_ROUTE124_STATE` `0x4077`, `VAR_UNUSED_0x40E5`.
- `0x40F8` to `0x40FE` look unused by name but are read as `VAR_MONOTYPE_BEATEN_BY_1 + gym`. `0x401B` to `0x401D` belong to object graphics.

## How it was counted
The scripts and sheets named here were scratch files and are not stored.
- Floors: `walk.py`, `chain.py` run the flood of `agents/orchestrator/map_check.py` from arrivals through warps; the checker itself gave 0 faults on the maps given to it. People standing in the way, scripts and one-sided walls are not seen.
- Ways of change: `changes.py` counts script commands per label.
- Room: `room.py`. Free tiles are of 512, less tiles any metatile shows, animated slots (`app/src/tileset_anims.c`) and the last 16 (door animation). "Unused by any layout or label" may still be used by number in C.
- Marks: `marks.py` resolves each number with the preprocessor, then searches names, numeric arguments and `NAME + n` ranges.
- Pictures looked at: seven sheets of the unused rooms, the islands and the towns' tilesets.

## Not answered
- Whether the old island scripts and the old rooms work in play: an emulator walk, on the owner's yes.
- How a damaged town would look: a mock-up picture of one town from these tiles (three options), on the owner's word.
- Whether a swapped tileset in a second layout survives save and load: a trial build and an old save.
- What a chapter's legendary fight means for a monotype party: the design's call.
- Trainer Hill's floors: reading `app/src/trainer_tower.c` and `app/src/trainer_hill.c` for what can be reused.
