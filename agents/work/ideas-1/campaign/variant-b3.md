# Direction B, variant B3: the legendary last ("The Empty Summit")

*Round `ideas-1`, seat player-experience.lead, Dec 31, 2026. Beside it: `plan-b3.txt`, `sample-b3.md`. B's spine stands (`proposals-campaign-b.md`); this page says what differs.*

## The threat in three sentences

The Holdouts want the type's legendary itself: the one cry Groudon and Kyogre backed away from, shut in Tabitha's frame, calls the two back and lets him choose which one stays. If they get it, the storm returns with nothing left to part it, and the player's type loses its legendary to a machine. It cannot end this because it is not the player's yet: parting the two hurt it, it left to heal where no chart shows, and hurt it belongs to whoever arrives first.

## The storm today, and what arc 1 loses

- **Stays:** the trials, the waking on the summit (`SkyPillar_Top_EventScript_AwakenRayquaza`), the scene over Sootopolis (`SootopolisCity_EventScript_LegendaryCalmsClash`; Dragon's drawn one). It already flies off there.
- **Changes:** today it then waits on the summit as a wild fight at 50, behind cracked floors that need the Mach Bike (`SkyPillar_Top_EventScript_Rayquaza`, `SetMonotypeLegendaryBattle`). In B3 the summit stays empty (`SkyPillar_Top_EventScript_TryShowRayquaza`). Steven's line (`SootopolisCity_Text_SoThatsRayquaza`) says it flew off low and hurt. The meeting, and Rock's Diancite, move to the arc's last scene.
- **Moves with it:** Next Step's row "waits on top of the SKY PILLAR", `mentor.c` (line 937), `LEGENDARY_BADGES` and `LEGENDARY_LEVEL` in `teams.c`, the story check, the showcase, `docs/STORY.md` 24 and 25. The League's gate opens when it has joined.
- **Arc 1 loses** one optional catch between the storm and Juan; no agent's game has made it (`docs/DESIGN.md`, "Not played by agents"). The simulator's teams hold it from Badge 7, so Juan is measured again without it.

## Chapters

Healers, lost fights and 4b (Mirage Tower, 35) as in B. Each place names the next one.

|#, after|Where|What happens; boss|New to the player|
|---|---|---|---|
|0, Juan|`SootopolisCity`, `Route119_WeatherInstitute_2F`|The League has shut its road; its four are out searching. Wallace: the summit is empty. The scientist: it came down three times on its way. Holdouts took his charts|an empty summit|
|R1, 0|`Route114`, `DesertUnderpass`|Magma Holdouts dig where it first went to ground; the first guardian leads. Captain (63); a Pokémon of the type, grown into Totem state where it lay (63)|the tunnel|
|R2, R1|`Route121`, the Safari's far areas|Aqua Holdouts net wild Pokémon of the player's type to feed the frame. Wally fights beside the player. Captain (68), Totem (68). It is seen on the ridge|the type's own wild Pokémon taken|
|R3, R2|`PacifidlogTown`, Faraway Island|Archie's boat. It hides in the grass from whoever chases it; the third guardian calms it. Matt (72) wants it as a gift for Archie, and leaves with him. Totem (72). It lets the player near, then flies on|a first meeting|
|4, R3|`LilycoveCity_Harbor`, S.S. Tidal|The League's ship. At the rail Birch asks: was it the type that parted them, or a Trainer? Holdouts aboard, their captain (78). The rival tests the player (78)|Birch's question|
|5, 4|Navel Rock, down|Tabitha landed first and holds it in the frame: rain, then hard sun. Eleven rooms down, a Holdout each. Shelly (82) sees both wake, and shows the stair|they got there first|
|6, 5|Navel Rock, up|Tabitha alone (86); his partner Pokémon leaves him. The frame opens and it joins. The League opens its road; in the Champion's room Birch answers: the Trainer|the legendary|

The six legendary spots stay side places, none required, their Pokémon and 12 scouts at about 74. Matt's Slateport line goes. **The loss that stays:** the summit has no keeper again; Sootopolis's lower ring stays flooded (B).

## Places new to the player

|Place|Map square|Size; tiles|Way in|Holds|Lacks today|Why look around|
|---|---|---|---|---|---|---|
|`DesertUnderpass`|2,0|139x23; Cave|Route 114, open from Badge 8|16 Holdouts (61), captain, Totem; a fossil|trainers, items|ledges, side pockets, a sand hollow at its east end|
|`SafariZone_Northeast`, `SafariZone_Southeast`|16,2|40x40 each; Lilycove|two workers step aside; no Safari rules|18 (66), captain, Totem; 2 item balls, 4 hidden items|trainers, a plain entry|a river, ridges, wild lists of their own|
|`FarawayIsland_Entrance`, `FarawayIsland_Interior`|none today; 15,13, empty sea|34x46, 29x26; Rustboro, Fortree|boat from Pacifidlog|8 (70), Matt, Totem; cliff paths, ponds|a way there, a new script|hide and seek in a grass ring (`faraway_island.c`)|
|`SSTidalCorridor`, `SSTidalRooms`, `SSTidalLowerDeck`|none: at sea|18x13, 36x18, 17x13; InsideShip|Lilycove's harbour, a story sailing|14 (76), 8 of them today's passengers (22 to 45); captain, rival|a story state|eight cabins|
|Navel Rock, 22 maps|none today; 25,13, empty sea|fork 27x86, 15 rooms 9x8, peak 25x28, bottom 22x22; NavelRock|the ship lands|22 (80, 84), Shelly, Tabitha|a way there, new scripts, variety|a peak under open sky; thin for exploring|

All exist. `map_check.py` on the 30 maps: 0 faults, 8 places not judged (the cabins).

## Compactness, in numbers

- 30 map files new to the player, in five places; no new map file. Four looks beside the cave set.
- Arc 2: about 7 hours, 2.5 walking and looking, 4.5 fighting (my estimate, from round 4's 118 minutes for 31 trainers).
- The chapters lie at columns 11, 2, 16, 15 and 25 of 28: the arc crosses the map twice.

## Levels

`python3 agents/orchestrator/level_curve.py --plan plan-b3.txt`, medium-fast; arrival is read before each boss.

|Rung|Level|Six: all fought, forced|
|---|---|---|
|Captain, Underpass|63|67, 53|
|Captain, Safari|68|74, 60|
|Matt|72|77, 63|
|Ship's captain, rival|78|85, 68|
|Shelly|82|90, 74|
|Tabitha|86|92, 76|
|League's door|B's 88, 89, 92, 91, 93|94, 79|

- The door: 94; three quarters 91; forced 79. Slow: 90, 87, 75. Fluctuating 85. B: 91, slow 86.
- With shifts by type the League's top ace is 95, where the balance team's rule points.
- Missing to 100: about 25 more four-Pokémon trainers at 86 (slow: 60). B: 40.
- All fought, the six stands 4 to 8 above each boss (B: 3 to 5); forced, 8 to 10 under.
- The legendary joins at the party's average level, at least 84 (proposed; the guardians' rule, `trials.c`).

## What it costs

- New maps: 0. Trainer ids: 106 (84 new; 22 used again: 12 spot scouts, Maxie's and Archie's, 8 passengers); limit 864 to 948. About 44 flags, 3 variables (my count).
- Layouts: B's two. Ways in: the Safari's workers and plain entry, Pacifidlog's boat, the ship's sailing, two map squares.
- Old scripts rewritten: Mew's, Ho-Oh's, Lugia's.
- Seven bosses built for 18 types (B: eight).
- Drawn: nothing; the frame is people, weather and text. A drawn frame, or islands drawn on the map's sea, would each need the owner's yes.
- Tickets: B's about 46 (a count of an earlier plan), plus 5 (the join, Safari, ship, islands, squares), less 3 (B's closed rooms and gates): about 48, an estimate.

## For all 18 types

The same: places, order, scenes, levels. By type: the three Totem Pokémon, the bosses' teams, the mentor's boxes, and the legendary, as today (`gMonotypeLegendaries`; sprite, name and cry already follow the type): Normal Arceus, Fighting Zamazenta, Flying Lugia, Poison Eternatus, Ground Landorus, Rock Diancie, Bug Genesect, Ghost Giratina, Steel Dialga, Fire Ho-Oh, Water Palkia, Grass Zarude, Electric Zekrom, Psychic Mewtwo, Ice Kyurem, Dragon Rayquaza, Dark Yveltal, Fairy Xerneas. Ground and Water still meet Groudon or Kyogre at a side spot; no line is written for that.

## What a player loses, and the biggest risk

- Against B: the legendary through arc 2 (here it serves Victory Road, Wally, the rival and the League); the six spots as story; the closed Aqua and Cave of Origin rooms.
- Risk: seven hours behind the last Gym with the type's prize held back. Then: island scripts that never ran here.

## Three questions for the owner

1. **How it joins:** a wild fight, caught or beaten (usual; a knockout must not lose it for good); of itself after Tabitha, no ball (fits); as the player's partner against Tabitha, then for good.
2. **When:** at the arc's end (fits the threat); one chapter earlier, the peak fought with it; on Faraway Island at 72, hunted from then on.
3. **The last place:** Navel Rock as it is (exists; thin); a new peak map from its tiles (more to explore; a new map); the Sky Pillar's summit again (known; cheapest).

## Marks for the map sketch

- `0; Weather Institute; 11,1; the charts; known`
- `4b; Mirage Tower; 8,2; Totem 35; opened`
- `R1; Desert Underpass; 2,0; captain 63, Totem; opened`
- `R2; Safari Zone, far areas; 16,2; captain 68, Totem, Wally; opened`
- `R3; Faraway Island; 15,13; Matt 72, Totem; opened`
- `4; S.S. Tidal; 19,3 to 25,13; ship's captain 78, rival, Birch's question; opened`
- `5; Navel Rock, bottom; 25,13; Shelly 82; opened`
- `6; Navel Rock, peak; 25,13; Tabitha 86, it joins; opened`

## Not verified

- Nothing was built, walked or measured.
- Whether Mew's hide and seek carries another sprite; whether a Safari area takes trainer fights; the ship's state (`VAR_SS_TIDAL_STATE`, 21 lines); Wally's double.
- What the map screen draws at 15,13 and 25,13 (Southern Island's name shows by a flag: `region_map.c`, line 1502).
- Flags, tickets and hours are estimates. Of `proposals-balance.md` only the rule (line 36) was read.
