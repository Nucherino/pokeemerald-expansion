# Campaign direction B, variant B2: new ground

*Seat player-experience.lead, Dec 31, 2026. Nothing is built. B's spine stands; this says what differs.*

## The threat in three sentences

The Holdouts build the Great Frame: a machine that drives a cracked seal's power through one legendary of a type and puts every wild Pokémon of that type in Hoenn into the Totem state, a crew that cannot be sent home by letter. If it closes on the legendary of the player's type, that type answers the Holdouts, and the Pokémon inside is spent. The legendary cannot end it because it is the part the machine lacks: each camp it helps to take tunes a frame to its call, and from chapter 4 on it stands inside the machine.

## The legendary: taken, and won back

Today it does not join by itself: after the storm it waits on the Sky Pillar as a wild fight at 50 (`docs/STORY.md`, step 25), caught, beaten or left there. In B2 the Frame pulls it south at the end of chapter 4, from party, PC or Pillar alike. On Holdfast Isle the player beats it in the Totem state and it joins every player, also one who never caught it.

A game should not take a Pokémon away. B2 answers:

- It is told a chapter ahead; the quest log says where it is.
- Its item goes to the Bag; name, moves and training are kept.
- It returns at the party's average level or its own, as the guardians join today.
- Meanwhile the player has up to three freed sleepers (63, 68, 73) and the guardians.
- No boss is fitted to it (standing rule).
- It lasts two chapters, about two hours (estimate).

## Chapters

Arc 1, Mirage Tower and chapter 0 are B's; in chapter 0 the three ruins stand broken open, empty.

|#, after|Where|What happens|Boss, level|New to the player|
|---|---|---|---|---|
|1, Juan|`DesertRuins`, **Ember Dig**|Magma Holdouts hold the ruin's sleeper in a frame. Birch sees it and first asks his question: the type, or the Trainer?|captain 63; sleeper, Totem, 63|a legendary with no trainer|
|2, 1|`DewfordTown`, **Wreckers' Cay**|Dismissed Aqua crew live here with their families. Their captain keeps the second sleeper as a bargain|captain 68; sleeper 68|villains with homes|
|3, 2|`Route120`, **Canopy Camp**|Wally fights beside the player. The third sleeper has broken loose. Tabitha's order lies in a hut: three were too weak, bring the storm's legendary|captain 73; sleeper 73|the warning|
|4, 3|`Route122`, **the Slipway**|The Great Frame was built here; its slip is empty. It starts, and the legendary is pulled south (`sample-b2.md`)|rival 78, Matt 78|the taking|
|5, 4|storm caves, as B|Fought without the legendary. Maxie and Archie each lose to his own admin|Tabitha 82, Shelly 82; cave Pokémon 82|the old leaders pay|
|6, 5|`PacifidlogTown`, **Holdfast Isle**|The Great Frame is the stump of a second Sky Pillar: the Pillar's top ring was always a frame. Tabitha's partner Pokémon leaves him. Then the player's own legendary|Tabitha 87; legendary, Totem, 87|why it slept on the Pillar|

The camps' order is fixed: levels five apart would punish a free one. Matt's Slateport line is gone. The Champion's room answers Birch.

## The places

Five new maps on squares that are empty today (`region_map_layout.h`) and already show land in the map's picture, so nothing is redrawn. Sizes are proposals. Each lacks everything: no file exists.

|Place; squares (column,row)|Size; tile pair; most like|Way in; opened by|What the player finds|Why look around|
|---|---|---|---|---|
|**Ember Dig**; 9,3, beside the Desert Ruins|40x50; General, Lavaridge; `MagmaHideout_1F` under `JaggedPass`'s slopes|a hole in `DesertRuins`' back wall; the first guardian|16 Holdouts at 61; Roxanne heals; a pool of cooled lava; a gallery of bunks|dismissal letters name the next camp|
|**Wreckers' Cay**; 24,12 to 25,13|50x40; General, Dewford; `DewfordTown`'s huts on an island like `BirthIsland_Exterior`|Archie's boat from Dewford; the second guardian|16 at 66; the boat heals; people who are no trainers; a reef walk|each hut tells why its owner stayed|
|**Canopy Camp**; 14,1 and 15,1|60x40; General, Fortree; `FortreeCity`'s tree houses over `FarawayIsland_Interior`'s grass|a gap in `Route120`'s trees, as the Totem Den's; the third guardian|16 at 71; Wally heals; rope bridges, a lookout|the loose sleeper must be found|
|**The Slipway**; 17,5, facing Mt. Pyre|40x40; General, Facility; `AquaHideout_B1F`'s machines on `MtPyre_Exterior`'s slopes|a landing on `Route122`'s east shore, by Surf; the third camp's fall|16 at 76; Birch heals; the empty slip|a shed of drawings shows Holdfast|
|**Holdfast Isle**; 17,11 and 17,12, near the Sky Pillar|60x60; General, Pacifidlog; `SkyPillar_Outside` with `SkyPillar_Top`'s ring|Archie's boat from Pacifidlog; both storm caves|20 at 85; the mentor heals; fallen pillar stones|carvings of the first frame|

Items and wild lists are not set (the owner's yes).

**The map screen.** A square reads blank until its place is found, then shows the name and can be flown to, as the Battle Frontier's does (`region_map.c`, lines 1500 to 1503).

**Room.** The dungeon group takes 18 more maps (facts, part 5). The tree's FireRed tile sets belong to a FireRed build: not used.

## Compactness, in numbers

- New in arc 2: 5 maps, about 11,600 squares, twice Route 119. B: none.
- Arc 2: about 7 hours (B: about 6), 5 fighting and 2 walking and looking. An estimate from B's rate and 448 foe Pokémon; no time per fight or step is stored.
- The new places lie 6 to 24 squares apart (rows plus columns) on a map of 28 by 15.

## Levels

`python3 agents/orchestrator/level_curve.py --plan plan-b2.txt`. The six on arrival: all fought, three quarters, forced (half of each road blocks).

|Rung|Level|Medium-fast|Slow|
|---|---|---|---|
|Dig captain|63|67, 64, 53|63, 61, 50|
|Cay captain|68|73, 70, 60|69, 67, 56|
|Canopy captain|73|78, 76, 65|74, 72, 62|
|Rival, Matt|78|84, 81, 70|79, 77, 66|
|Tabitha, Shelly|82|88, 85, 74|83, 81, 70|
|Tabitha, legendary|87|94, 91, 80|89, 86, 76|
|League's door|Sidney 88|96, 94, 83|91, 89, 79|

- B's door: 91, 88, 79. A fluctuating six: 87.
- If one road trainer in ten blocks: 17 to 23 under each boss, door 68.
- Missing to 100: 15 more trainers of four at 88 (medium-fast, all fought), 50 for a slow six (question 2).
- The League is B's, top ace 95: the balance lead's rule keeps 100 unless the forced six arrives under about 92, and B2's arrives at 83. A six that fights everything then stands 8 above Sidney (today 4).

## What it costs

- 5 maps, 5 map sections, 3 changed layouts for ways in (plus B's 2), 2 boat scripts.
- 114 trainer ids (B: 90), 100 new; limit 864 to 964. About 54 flags (B: 42), my count.
- Taking and returning the legendary (party, PC, Day Care); the simulator's team builder must leave it out meanwhile (`teams.c`, line 112).
- Falls away: B's closed Aqua room and the Cave of Origin's door.
- About 13 tickets on B's about 46, a count of an earlier plan (my arithmetic).
- Drawn: nothing, unless question 3 says so.

## For all 18 types

By type: the sleepers and cave Pokémon (today's spot table), the legendary taken and fought, the bosses' pairs and shifts, the mentor's boxes, the wild picks. Maps, order and scenes do not differ.

## What a player loses, and the biggest risk

Against B: the legendary for two chapters, the seals' free order, the Aqua room, Mt. Pyre's chapter, an hour more behind the last Gym. Biggest risk: five maps nobody has drawn or walked, in a project that has built one (the Totem Den, 18x20).

## Three questions for the owner

1. **The legendary.** Hunted, never taken (usual). Taken for chapters 5 and 6 and won back (fits). Gone of itself from chapter 0 to hold the Cave of Origin shut.
2. **How much ground.** Three maps: Dig, Slipway, Holdfast (usual). All five (fits). Five and a sixth seal: 15 optional trainers at 88 in the Cave of Origin's closed rooms, by the tool 100 at the door (three quarters 96, slow 95).
3. **A frame on the Cay and in the Canopy,** whose tile sets hold no machine. Told, not shown (usual here, fits). One sprite drawn in the project. Both camps on the Facility set, alike.

## Marks for the map sketch

- 1; Ember Dig; 9,3; captain 63; new map
- 2; Wreckers' Cay; 24,12; captain 68; new map
- 3; Canopy Camp; 14,1; Wally, captain 73; new map
- 4; The Slipway; 17,5; rival, Matt 78, the taking; new map
- 5; storm caves; as B's sketch; Tabitha, Shelly 82; known
- 6; Holdfast Isle; 17,11; Tabitha, the legendary 87; new map

## Not verified

- No map was sketched. Tile pairs are from `map_table.py`; whether each set's parts fit on one map is unchecked.
- The ways in, the boats, a Fly spot on a new square, room for 16 to 20 trainers.
- The taking in code, and players' view of it: the research's nearest line (`research/balance-level-and-league.md`, line 48, one article, on species withheld) stands under "called cheap".
- Win rates, hours, flags, tickets: unmeasured.
