# The Fourteen: campaign paper for story 1

A proposal. Nothing is built. Names of new places are B2's working names. "Watch Gym" and "seal mark" are my proposals. Estimates are called estimates. The plan is `plan-story-1.txt`; "R5" is row 5 of the road.

## Premise

Hoenn's League was founded with fourteen Gyms. Eight test trainers. Six stood watch over the seals of old Pokémon, and they lapsed. When Maxie's and Archie's crews go for the seals, the League calls keepers back to the six, and only a keeper's mark opens the way to the seal behind a Gym.

Themes: a duty that was forgotten, and a loss the player cannot undo. A broken seal changes the weather over four routes for the rest of the game. That is what the villains threaten.

## Keeps, changes, adds

- Keeps: Gyms 1 to 7 and their levels, the trials, the Totem Den, mentors, the League last, no level cap, Juan as the eighth Badge.
- Changes: Juan moves behind six more Gyms. The storm moves with him. The six legendary spots open one by one. Levels from Mossdeep on are raised.
- Adds: six watch Gyms, 129 new fights, four new maps of B2, seven closed places of B1.

## The road

Hours are estimates from 2.5 minutes a fight plus walking; nobody timed them. Ids are trainer ids. A Leader is also one boss row with 18 teams.

|R|After|Where|What happens|Boss, level|Opens by|Cost|Hours|
|-|-|-|-|-|-|-|-|
|1|start|Littleroot to Mauville|as today; a stone in Rustboro lists fourteen Gyms|Roxanne 11, Brawly 16, Wattson 25|as today|text|0|
|2|Flannery|Mirage Tower|an old keeper's notes; a sleeper seen, not fought|6 trainers at 33|Go-Goggles, as today|6 ids, 1 flag|0.5|
|3|Norman, Winona|as today|villain fights as today|34, 42|as today|0|0|
|4|Tate and Liza|Mossdeep|Space Center as today; two crews leave for two seals; the League calls the keepers|50, Maxie 52|as today|text, 2 flags|0|
|5|R4|Desert Underpass, Ember Dig|Gym 8, Ground; then Tabitha at Desert Ruins; legendary 1|Leader 57, Tabitha 59|Underpass wall: Badge 7, not 8|19 ids, 2 maps, 4 flags|1.5|
|6|mark 1|wreck's lower floor|Gym 9, Poison, in the six cabins; grunts at Island Cave; legendary 2|Leader 63, grunts 62|Dive (held); ruins' doors: mark 1|20 ids, 0 maps, 4 flags|1.5|
|7|mark 2|Safari east, Canopy|Gym 10, Bug; Matt at Ancient Tomb; legendary 3|Leader 69, Matt 71|Safari's east: mark 2|19 ids, 2 maps, 4 flags|1.5|
|8|mark 3|Steven's cave|Gym 11, Steel; Maxie at Terra Cave; the seal breaks|Leader 75, Maxie 77|cave: mark 3; Waterfall: mark 3|18 ids, 0 maps, 5 flags|1.5|
|9|mark 4|S.S. Tidal, Wreckers' Cay|Gym 12, Fairy; Archie at Marine Cave; the seal breaks|Leader 81, Archie 83|ferry: mark 4|18 ids, 2 maps, 5 flags|1.5|
|10|mark 5|Holdfast Isle|Gym 13, Grass; it holds the Sky Pillar's key|Leader 86|ferry's second stop: mark 5|18 ids, 2 maps, 3 flags|1.5|
|11|mark 6|Seafloor Cavern, Cave of Origin's closed rooms|Shelly, Archie; the storm; Maxie; legendary 6|Shelly 86, Archie 88, Maxie 89|Cavern: six marks; Cave: Archie beaten|11 ids, 0 maps, 3 flags|1|
|12|R11|Sky Pillar|the type's legendary ends the storm|wild, 90|key of mark 6|0|0.5|
|13|R12|Sootopolis|Gym 14: Juan, the watch that never lapsed|Juan 92|as today|0|0|
|14|Juan|Victory Road, League|Wally, rival, League, Champion|93 to 98|eight Badges and six marks|0|0|

New maps are an estimate: an outdoor map and a Gym room for each of B2's four places. Added play: about 10 hours, an estimate.

## The gates

Checked in the files. Each is a line or two to move.

- Desert Underpass: `Route114_FossilManiacsTunnel/scripts.inc` lines 7 and 16 ask for Badge 8. Proposed: Badge 7.
- The three ruins: `braille_puzzles.c`, `CheckRelicanthWailord`, asks for Badge 8. Proposed: mark 1.
- Wreck's lower floor: Dive, Badge 7. No change. Its room map is 44 by 15 with six cabins: five trainers and the Leader. No new room.
- Safari's east: a flag cleared at the credits (`hall_of_fame.inc` line 17). Proposed: mark 2.
- Steven's cave: `MeteorFalls_1F_1R/scripts.inc` line 11 asks for the credits. Proposed: mark 3. The way needs Waterfall, so Waterfall comes with mark 3.
- S.S. Tidal: `LilycoveCity_Harbor/scripts.inc` lines 12 and 430 ask for the credits. Proposed: mark 4, to the Cay only. The Frontier stays after the credits.
- Cave of Origin: the Sootopolis expert steps aside at Badge 8 (`SootopolisCity/scripts.inc` line 133). Proposed: when Archie is beaten.
- Seafloor Cavern: today after Mossdeep. Proposed: six marks. This needs a new check.

## Field moves over fourteen Gyms

|Gym|Gives|
|-|-|
|1 to 5|Cut, Flash, Rock Smash and Fly, Strength, Surf, as today|
|6 Winona|nothing, as today|
|7 Tate and Liza|Dive, as today|
|8 Ground|the ruins' doors|
|9 Poison|the Safari's east pass|
|10 Bug|Waterfall, moved from Juan|
|11 Steel|the ferry ticket|
|12 Fairy|the ferry's second stop|
|13 Grass|the Sky Pillar's key|
|14 Juan|the League's door|

Waterfall then opens Ever Grande before Juan. The League's door still asks for everything. A field move behind a mark needs a fourth unlock kind in `gFieldMoveUnlocks` (`app/src/field_move.c`), a small change to the base. The engine also holds Rock Climb and Defog, switched off (`OW_ROCK_CLIMB_FIELD_MOVE`). I do not use them: nobody has tried them on these maps.

## The six Leaders

None is a mentor. "Both" means the game holds a battle picture and a map sprite.

|Gym|Candidates|Pick|Team idea|
|-|-|-|-|
|8 Ground|Brandon (both); Giovanni (both); a new keeper as `ruin_maniac` with the `maniac` sprite|Brandon: he digs ruins|Claydol, Golurk, Flygon; sand and Earthquake|
|9 Poison|Koga (both); Lucy (both, her Frontier team leads with Seviper); a new keeper as `ninja_boy`|Koga: Kanto's Poison Leader, father of the Poison mentor|Crobat, Weezing, Muk; Toxic and stalling|
|10 Bug|Greta (both; Heracross and Shedinja in her Frontier team); a new keeper as `bug_maniac` with the `bug_catcher` sprite; Burgh or Viola, to be drawn|Greta, the weakest fit of the six|Heracross, Shedinja, Ninjask; fast first hits|
|11 Steel|Steven (both); Noland (both; Metang, Skarmory, Aggron); a new keeper as `engineer_frlg`|Steven: it is his cave|his Skarmory, Aggron, Metagross and three more Steel; today half his six are not Steel|
|12 Fairy|Anabel (both); a new keeper as `lady` with the `beauty` sprite; Opal, to be drawn|Anabel: she reads hearts; a stretch|Gardevoir, Togekiss; screens and Calm Mind|
|13 Grass|Spenser (both; he lives in the woods); a new keeper as `aroma_lady`; Gardenia, to be drawn|Spenser|Venusaur, Shiftry; sun, after the drought|

All six picks need no drawing. Four are Frontier heads: the story says the Frontier's heads were the League's last keepers. Their Frontier fights stay as they are. Steven's fight after the credits (78 today) becomes his rematch. Brandon's Frontier team holds three legendaries that some types meet behind seals: one line of text must cover it. Drawing Bug, Fairy or Grass Leaders from the shows is the owner's question below.

## Badges 9 to 14, or seal marks

|Way|Gates|Costs|
|-|-|-|
|Badges 9 to 14|everything, by Badge count|`NUM_BADGES` is 8 flags; 69 files name Badges; 25 read Badge 8 as "late game", and Juan would be Badge 14; a redrawn trainer card; `docs/DESIGN.md` lines 27 to 28 say "never to raise the Badge count"|
|Seal marks beside the eight Badges|the six new gates above, by mark count|six flags or one counter; one more row on the card or a line in the quest log; the wild cap's table grows from 9 to 15 steps|

My pick: seal marks. Juan stays Badge 8, so every file that reads Badge 8 still means what it says. The design rule stands as written. The player still sees fourteen Gyms, fourteen Leaders and fourteen tokens.

## Legendaries along the road

Today all six spots and the type's legendary come at the end, at 50 to 55. Proposed: one behind each Gym from Gym 8 on.

|Legendary|Where|After|Level today|Proposed|
|-|-|-|-|-|
|1|Desert Ruins|Gym 8|51|58|
|2|Island Cave|Gym 9|52|62|
|3|Ancient Tomb|Gym 10|53|70|
|4|Terra Cave, loose|Gym 11|54|76|
|5|Marine Cave, loose|Gym 12|55|82|
|6|Cave of Origin|the storm|50|88|
|the type's|Sky Pillar|the storm|50|90|

Trials stay after Badges 3, 5 and 7 at 25, 36 and 46. The Totem Den stays. Before Mossdeep the player meets guardians and Totems, and sees one sleeper behind its seal at Mirage Tower without a fight. A catch before Mossdeep is possible, but Gyms 5 to 7 were measured against teams without one. It is the owner's question.

## The ladder

`python3 agents/orchestrator/level_curve.py --plan plan-story-1.txt`. A model, not a measurement. The six's level on arrival:

|Reading|Gyms 8 to 13|Archie|Maxie|Juan|League door|
|-|-|-|-|-|-|
|Aces|57, 63, 69, 75, 81, 86|88|89|92|93 to 98|
|medium-fast, all fought|60, 67, 73, 79, 85, 90|92|95|97|100|
|`--share 0.75`|58, 65, 71, 77, 82, 88|89|92|94|99|
|`--share 0`, only the forced|48, 56, 62, 68, 74, 79|80|83|85|89|
|`--growth slow`|57, 63, 69, 75, 80, 85|87|90|92|96|

|Stretch|Top today|Proposed|Added, and why|
|-|-|-|-|
|to Tate and Liza|50|50|Mirage Tower's six, for the story|
|Gyms 8 to 13|none|57 to 86|108 Gym and road fights, 4 new villain fights|
|the storm|52|89|closed rooms, 11 fights|
|Juan|59|92|raised|
|League|67 to 72|93 to 98|raised|

A six that fights everything reaches 100 at the League's door with no grinding. A slow six stands at 96. A forced-only six is 9 under Gym 8's ace; today it is 14 under Tate and Liza's. The plan takes 129 new fights and 40 raised ones. The others of the type stand near 61 at the door by the tool's roster column.

## The seals that break

Terra Cave and Marine Cave. The engine already moves these two caves between four routes each with heavy weather (`field_specials.c` line 3546).

The player is inside Gym 11 when Maxie reaches Terra Cave. Steven says so with the mark. The player beats Maxie at 77, and the cave behind him is open and empty. The break wakes the second one: when the ferry lands on the Cay, the downpour has begun. The player beats Archie at 83 at a seal already cracked from inside.

What stays changed: drought on Routes 114 to 118 and downpour on Routes 105, 125, 127 and 129 until the credits. The Weather Institute tracks both. Each loose sleeper can be found in its cave and caught.

What the player could not have done: be at two seals on one day, or hold a mark the Leader had not yet given.

## The others

- Villains: seals 1 to 3 are held and teach the rule. Maxie and Archie win twice. The storm is their third try.
- Rival and Wally: as today, raised to 93. The rival carries the League's news between Gyms.
- Mentor: unchanged. The mentor's old Leader is a different person from every keeper.
- League and ending: the Champion names the player the fifteenth keeper. The quest log then counts fourteen tokens and the legendaries caught.

## What it touches

Badges: none. Field moves: Waterfall's gate and one unlock kind. Wild levels: six more steps in `sNextAces`. Quests: Next Step and the Field Moves entry. Boss bands: six new rows and eight raised ones (Maxie and Archie at the caves, Juan, the League's five), each measured again; a new row is about 16,200 simulated fights. Flags: about 30, an estimate. Saves: an old save past Mossdeep needs a rule. Text: the hints in `agents/mcp/play/story.py`.

## How 18 types keep a journey

Every keeper has a team for each player type, as every boss has. Ground, Poison, Bug, Steel, Fairy and Grass players each meet a mirror Gym. Super effective Gyms run from 0 (Ghost) to 5 (Rock); today from 0 to 3. Rock, Grass and Ice need the closest look.

## Left out, and risks

Left out: Slipway, the Aqua room, Southern Island, Navel Rock, Faraway Island, Mt. Pyre's upper floors.

Risks: six Gyms in a row can feel like a list, so each has its own way in and its own seal. Two Leaders fit their type weakly. Legendaries at 58 to 90 change every measured band. `docs/DESIGN.md` lists "Act 2 with extra Gyms" as dropped: the owner's choice of this story lifts that line.

## Built in parts

Each part ends in a game that plays from start to credits.

1. Seal marks and gates: the flags, the card's row, the moved gates, with marks handed out by a test script. No new fight.
2. Gym 9 on the wreck. It needs no new map and no moved field move. It proves a keeper, a mark and a seal fight.
3. Gyms 8 and 10 with B2's Ember Dig and Canopy.
4. Gym 11 and the first break.
5. Gyms 12 and 13 with the ferry and two islands.
6. The storm, Juan and the League raised.

Until part 6 the unbuilt Gyms' marks are given by the League's clerk in Mossdeep, so the road never stops.

## Open decisions for the owner

1. What a watch Gym gives. Usual: Badges 9 to 14. Best fit: seal marks. Other: no token, a quest log line only.
2. The Leaders' pictures. Usual: draw each Leader. Best fit: the six picks above, no drawing. Other: draw only Bug and Fairy, from the shows or new.
3. A legendary before Mossdeep. Usual: none. Best fit: seen at Mirage Tower, not fought. Other: one caught after Norman, with Gyms 5 to 7 measured again.
4. Legendaries' levels. Usual: fixed, raised to the stretch as above. Best fit: the same. Other: keep 50 to 55 and let them be weak when met.
5. Waterfall. Usual: keep it with the last Badge and change Meteor Falls' map. Best fit: move it to mark 3. Other: switch on Rock Climb for Steven's cave.
6. The simulations: 14 boss rows to measure. Each run needs a dated yes.

## Not verified

- No place was walked. Room for a Gym in Steven's cave (30 by 32) is read from the map table only.
- The gates of Mirage Tower and the Seafloor Cavern today, and that today's Terra Cave and Marine Cave fights come after Badge 8.
- Spenser's Venusaur and Shiftry, Koga's family and the shows' Leaders are from memory; no web was used.
- Hours, flags and new maps are estimates.
- The stand-ins' sprite names beyond those listed in the two picture folders.
