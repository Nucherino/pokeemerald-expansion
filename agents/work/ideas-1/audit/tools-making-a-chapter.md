# Audit, tools: the way from an approved idea to a checked change

*Paper of the round `ideas-1`, audit, seat `engineering.architect`, by a stand-in (this seat's own model was not available on that day; the seat's next holder may answer it). Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

Round `ideas-1`, seat `engineering.architect`. This is an audit only, and nothing here is a proposal. Nothing was built, played or simulated. I read the files, the stored check records and the two Story papers, ran the map script for two pictures, and ran short read-only scripts of my own.

## In short

The project is strong at checking rules, fights and generated text for 18 types. It is weak at making places and at showing a scene as the player sees it. A longer campaign needs both.

Ranked by how much work on the game each gap would hold up:

| Rank | Gap | Stops or slows | What it holds up |
|---|---|---|---|
| 1 | Trainer ids are full (a limit of the game, not a tool) | Stops | Every chapter with more than about four new trainers |
| 2 | No way to write or check a map | Stops large maps, slows small ones | New routes, dungeons, towns, and changes to old maps |
| 3 | Each scene is checked by hand-written code, and its staging is not shown | Slows | Every chapter |
| 4 | A new boss goes into about eight lists | Slows | Every boss, guardian or Gym |
| 5 | The level curve has no single source and no calculator | Slows, and invites mistakes | A League at 90 or 95, and every new stretch |
| 6 | No path from a picture to game tiles, and no sheet for people or trainers | Stops new tilesets, slows sprites | New art only; reuse is possible |
| 7 | The story check is long and grows | Slows | Every landing |

Ranks 1 and 2 come first because the others only make work longer. Without room for trainers or a way to make a map, some chapters cannot be built at all.

## The checks every change to the game meets

| Check | Time | Records behind it |
|---|---|---|
| Unit tests (`make check -j4`) | 9 to 14 minutes | 7 |
| Smoke test (54 first battles) | about 1 minute | 7 |
| Story check, whole, on one machine | 97, 115 and 145 minutes | 3 |
| Story check, one part of five, on five machines | 16 to 32 minutes | 10 |
| Players' tools, when `agents/mcp` changes | 10 to 13 minutes | 6 passes |

A change to `tests/unit/` or to a check's own script also needs a second party's word at the push gate. All six kinds of change below touch one of these, so each needs that word.

The builder can shorten their own runs: `story_check.py --scenes LETTERS`, `--bosses NAMES`, and type names. The push still asks for the whole check.

## Six changes, walked through

### (a) A new scene with text for all 18 types

- **Files:** the map's `scripts.inc` and `map.json`, often a script in `app/data/scripts/monotype_*.inc`, a flag or variable, a step in `quests.h`, and the text in `monotype_mentor_text.py` or `monotype_boss_text.py`. Then `docs/STORY.md` and the hints in `agents/mcp/play/story.py`.
- **Made by:** the two text scripts, for text that depends on the type. The scene itself is written by hand in the game's script language. The project does not use Poryscript.
- **Seen by:** the unit tests that measure the text, and the story check's sheet for each type.
- **Missing or manual:**
  - The scripts know only the shapes that exist. The mentor has exactly six scenes, a number fixed in four places. The boss script replaces text under labels that already exist and stops if one is missing.
  - The story check needs a new method for each scene.
  - The sheet crops to the text box and shrinks whole screens to 84 by 56 pixels. Who stands where, and how they move, is hardly visible.
  - Nothing measures text written by hand in map scripts. Today it is clean: of 30,736 lines, 2 are too wide, both in a debug test. Words inserted at run time were not counted.

### (b) A new map with a layout, a tileset already there, people and a door

- **Files:** `map.json`, `scripts.inc`, `map_groups.json`, `layouts.json`, `map.bin`, `border.bin`, and the map on the other side of the door. With its own name on screen it also needs the region map's list, a popup theme and an entry in `region_map.c`. With wild Pokémon it needs `wild_encounters.json` and a row in `places.h`.
- **Made by:** the build turns the JSON files into code by itself. Nothing makes the layout.
- **Seen by:** `map_table.py --draw NAME --with-events`, which works without a screen in under a second. It shows warps, people and signs, but not walls, tile height, animation or light. Inside the game, a picture is taken only where the story check or a player goes.
- **Missing or manual:**
  - A layout is binary, two bytes a square. Porymap, the usual editor, is not installed and is named only in the base project's install guide. Whether it works in a cloud session was not tested.
  - No sheet shows a tileset's tiles with their numbers.
  - No check looks for a warp to nowhere, a wall that can be walked through, or a spot that cannot be reached. The story check would find it only on a path it walks.
  - The precedent is Totem Den, 18 by 20 squares, built from existing tiles. It was a hard ticket with 343,178 tokens recorded, and no script that made it was kept.
- **Already covered:** the players' tools read the map files, and their check already plans a trip into Totem Den.

A data check is cheap. A scratch script compared sizes, warps, script labels and connections of all 519 maps in seconds. It found no clear fault: 12 labels that a macro makes, and 7 warps outside their maps that look like the base game's own (not compared with the base).

### (c) A new tile or tileset

- **Files:** `tiles.png`, `palettes/`, `metatiles.bin` and `metatile_attributes.bin`, three headers in `app/src/data/tilesets/`, and entries for doors and animation where there are any.
- **Made by:** `gbagfx` turns a PNG with the right palette into tiles. Nothing makes the metatiles, the squares of eight small tiles that a map is built from.
- **Seen by:** the map drawer, once a map uses the tile.
- **Missing or manual:** everything between a picture and a metatile. The room left is also not visible:

| Tileset | Metatiles used of 512 |
|---|---|
| General (most outdoor maps) | 512 |
| Facility | 511 |
| Mauville | 510 |
| Cave | 414 |
| Dewford | 379 |
| Rustboro | 350 |
| Petalburg | 144 |

The source also holds 64 tilesets of FireRed and LeafGreen that the Emerald build leaves out. The ROM has room (about 26.1 of 32 MiB used), but those sets divide their tiles differently, so they cannot simply be switched on.

### (d) A new or changed sprite

- **A Pokémon:** well covered. `monotype_sprite_looks.py` draws comparison sheets and applies a chosen look, and the build makes and checks the richer colours.
- **A person on the map:** a PNG and at least five C files. No script draws the walking frames as a sheet.
- **A trainer's portrait:** a PNG and an entry in `trainers.h`. No sheet either; it is seen in a battle.
- **Rights:** the round's rights list handles them. The sprites team's brief says plainly that agents do not draw new pixel art well.

### (e) A new boss with a team against the player's type, and its simulation

- **Files and lists, by hand:** the id in `opponents.h`; the team in `trainers.party`; swaps and level shifts in `bosses.h`; lines in `monotype_boss_text.py`; `BOSS_NAMES` in the story check; `BOSSES` and `BOSS_SIZES` in the simulator; and, where it applies, `targets.json` and the League levels in `sim.c`.
- **Checked by:** the move check `check_sets.py`, the unit tests, the story check for 18 types, `boss_teams.py` for the real teams, and the simulator through its queue.
- **Missing or manual:**
  - **Trainer ids are full:** 864 of 864. Four are named nowhere else, and two are placeholders.
  - `sim.py` and `sim.c` are files the evidence check keeps unchanged. Each new boss needs a reviewed exception.
  - The class of a matchup (strong, neutral, weak) comes from measured fights. A new boss has none until it has been fought.
  - The gate runs the move check for 13 bosses only, the Gyms and the League. A villain or guardian is left out unless named.
- **Time of the simulation:** 60 fights for each of 18 types, 3 kinds of advice and 5 level steps make 16,200 fights. At the documented speed that is 74 to 125 minutes on four cores, about one job of the queue. This is arithmetic, not a measurement.

### (f) A changed level curve from Badge 8 to the League

- **Files:** `trainers.party`, `sNextAces` (wild Pokémon), `sDenLevels` (Totem Den), `sLeagueLevels` (simulator), the shifts in `bosses.h` and `rivals.h`, and several unit tests that hold levels as numbers.
- **Seen by:** the simulator, for win rates. The level a party arrives with is seen only from played games.
- **Missing or manual:**
  - No single source. The den's table says "that Gym's ace" and holds 46 after Badge 8, while Juan's ace is 59. The den's level after the Champion is 66, Wallace's ace 72.
  - No stored calculator for experience. The model in `story-2-shape.md` was a scratch script. Every later proposal about levels will need the same sums.
  - The simulator has no switch for the ace's level, by the owner's rule. A League at 90 can be fought only after the teams are changed and built.
  - The owner's 27 cells end at the ace's level. A level 100 party stands outside them.

## The limits under the tools

| Limit | Used | Left | Note |
|---|---|---|---|
| Trainer ids | 864 of 864 | 4 never named, 2 placeholders | More ids move all later flags, so old saves break unless converted |
| Save block 1 | 15,744 of 15,872 bytes | 128 bytes | One byte holds eight trainers |
| Named unused flags | | about 340 by name | Not every one was checked |
| Story variables | | 33 town and route states named nowhere | `story-2-shape.md` says about 2; I disagree |
| Maps in the largest group (dungeons) | 109 | 18 | A new group can be added |
| ROM | about 26.1 of 32 MiB | about 5.9 MiB | One stored build of Dec 30 |

The trainer limit touches more than players' saves. The start save that the smoke test, the simulator and the players' launcher name is a stored file that the evidence check keeps unchanged.

## What is already covered

- Text for 18 types that fits its box, for the mentor, bosses, rival and quest log.
- Pictures of the menus (`screens.py`), of a move (`anim_sheet.py`) and of any map (`map_table.py`).
- A game started on any map through the debug menu, inside the story check.
- Boss teams printed as the game builds them, and win rates by type, advice and level.
- A queue that holds every simulator job until the owner's dated yes. The standing yes for this machine ends on Jan 7, 2027.
- A long check shared out over five machines.

Open tickets touch some of this: TLS-160 (pictures kept where a clone can see them), TLS-161 (redrawn screens compared), TLS-163 (a standing check of animations) and TLS-267 (the map script, in review). By its title, none of the open tools tickets covers ranks 1 to 5.

## What a proposal would have to answer

1. **Trainers:** must saves of version 1.0 still load? If yes, how are they converted? If no, who tells the players?
2. **Maps:** does a person draw in Porymap, or does an agent write a text plan that a script turns into a layout? How is a finished map judged: data check, picture, then a walk in the game?
3. **Reuse first:** `story-2-shape.md` lists places no player entered, such as the Safari Zone, Mirage Tower and the Abandoned Ship. A chapter there needs scenes, not maps, and avoids rank 2.
4. **Scenes:** can a scene be described once, so that the check, the full-size pictures and the hints read the same description?
5. **Bosses:** can one list feed the others without changing how stored fights are read?
6. **Levels:** which table leads, and which ones follow it?

## Questions for the researcher

1. How do other Emerald hacks on the decompilation build maps when several people work together: Porymap only, or scripts as well? Does anyone run Porymap without a screen, or write layouts by script?
2. Are there tools that turn a drawn picture into tiles and metatiles for this engine (Porytiles is one name to check)? What are their licences, and do they run from a command line?
3. What do makers use Poryscript for, and what do they say it saves? Does it work beside hand-written scripts and generated text?
4. How do large hacks check maps and scenes: automatic tests, map linters, or testers only?
5. How have others gone past 864 trainers on this base, and what did they do about old saves?
6. How long do makers say a town, a route and a dungeon take, and what share of that is art?
7. Which public tilesets and overworld sprites for this engine have clear rights to change and pass on? The rights list needs maker, source and licence.
8. How do hacks with a high final level plan their curve: a spreadsheet, a script or play tests?

## What I did not check

Music for new places, the effect of a new map on each type's catches, walls and reachability on the 519 maps, and whether Porymap runs here. A full build's time is also unknown, because the stored records are of trees that were already built.

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | No tool in the repository writes, lists tiles for, or checks a map layout. Layouts are binary (two bytes a square). The project has Porymap's file format but not Porymap, no saved settings for it, no sheet of a tileset's numbered tiles, and no check of warps, walls or reachability. An agent without a screen can only write bytes and look at the drawing. | app/data/layouts/, app/data/maps/, app/tools/mapjson, agents/orchestrator/map_table.py (--draw), app/.gitignore (porymap.*.cfg) | A search of the project's scripts and guides for map.bin or metatiles.bin finds only the map drawer's test and three art scripts that do not make maps; 'Porymap' is named in one document, the base project's INSTALL.md. No porymap or poryscript program on this machine. The one new map, TotemDen (18 by 20), is a ticket marked hard with 343,178 tokens recorded, and no script that made it is in the repository. | 1 new map in the hack's history; 519 maps, 442 layouts | high |
| 2 | Trainer ids are full, and raising the limit moves the system and daily flags that come after them, so old saves would be misread unless converted. The save itself has a little room. | app/include/constants/opponents.h; app/include/constants/flags.h (SYSTEM_FLAGS follows TRAINER_FLAGS_END); app/src/save.c | 864 of 864 ids defined. A name search over app/data, app/src and app/include finds 6 that nothing else names: AMY_AND_LIV_3, CINDY_2, GINA_AND_MIA_2, LUCAS_2 and the two rival placeholders. The stored build's save block 1 is 15,744 bytes of 15,872, so 128 bytes are free; one byte holds eight trainers. The start save that the smoke test, the simulator and the players' launcher name (agents/mcp/saves/route101-bag.sav) is one the evidence check holds fixed. | 864 ids; one stored build of Dec 30 | high |
| 3 | Every new scene needs a hand-written step in the story check, and the sheet it leaves does not show staging. It crops to the text box, and whole screens are shrunk to 84 by 56 pixels. | tests/play/story_check.py (2,034 lines; run(), contact_sheet(), BOSS_NAMES, SCENE_BADGES) | run() calls named methods scene by scene. The mentor's six scenes are fixed in four places: MENTOR_SCENES and sSceneBadges in mentor.c, SCENE_BADGES and range(6) in the story check, and scene < 6 in the unit test. contact_sheet() crops to rows 104 to 160 and resizes other tiles to 84 by 56. Full screenshots are kept in the run's own folder, which is not in git. | 11 scene groups, 18 types | high |
| 4 | Text for 18 types is generated and its fit is tested, but only for the shapes that exist. The boss script replaces text under labels that are already there and stops when a label is missing. Text written by hand in map scripts has no fit check of its own, though it is clean today. | app/dev_scripts/monotype_boss_text.py main(); app/dev_scripts/monotype_mentor_text.py; tests/unit/monotype.c TextFits (208 pixels) | My read-only scan with the game's own letter widths: 30,736 lines in map and script text, 2 wider than 216 pixels, both in a debug font test. Names put in at run time were counted as no width (the player's and rival's names as seven W), so lines with other inserted words are not proven. | 30,736 lines | normal |
| 5 | A new boss must be entered by hand in about eight lists before it is built, checked and simulated. Two of them are in agents/sim/sim.py, which the evidence check holds unchanged, so each new boss also needs a reviewed exception there. | opponents.h, trainers.party, bosses.h, monotype_boss_text.py, story_check.py BOSS_NAMES, agents/sim/sim.py BOSSES and BOSS_SIZES, agents/sim/calibration/ (matchup classes, targets.json one_band), sLeagueLevels in sim.c; tests/evidence_check.py FILES | Read in the files named. sim.py and sim.c are two of the five fixed files in evidence_check.py. The matchup classes come from a table measured on today's bosses, so a new boss has no strong, neutral or weak class before it has been fought. | 13 tailored first fights plus 19 others in the simulator's default list (32), 8 rematches | high |
| 6 | The check that a boss's moves can be learned covers only the eight Gyms and the League when the gate runs it. Villain bosses, rematches and any new boss are left out unless named. | agents/sim/check_sets.py DEFAULT; agents/config/test-routing.yaml, check 'sets' | DEFAULT lists 13 trainers; the gate's command passes no names. | 13 of the simulator's 40 bosses | normal |
| 7 | The level curve has no single source and no stored script that computes where a party ends up. Copies of it have already drifted apart. | trainers.party; sNextAces (monotype.c); sDenLevels and DEN_CHAMPION_LEVEL (trials.c); sLeagueLevels (sim.c); level shifts (bosses.h, rivals.h); unit tests with written levels | sDenLevels says 'that Gym's ace' and holds 15, 19, 24, 29, 31, 33, 42, 46, while the aces are 11, 16, 25, 33, 34, 42, 50, 59. DEN_CHAMPION_LEVEL is 66, Wallace's ace 72. sNextAces holds 57 for Juan (ace 59) and 63 for the League's first (67); for Roxanne and Brawly the difference is meant and commented. The experience model in story-2-shape.md was a scratch script, not a tool of the repository. | 9 Badge stages, 4 tables compared | high |
| 8 | The simulator can fight a League at 90 or a level 100 party only after trainers.party is changed and built. The owner's cells stop at 'at ace level'; above the ace is exploratory only. | agents/sim/README.md 'The switches'; app/src/monotype/sim.c (level limited to MAX_LEVEL); agents/sim/calibration/targets.json | No switch moves the ace's level, by the owner's rule that levels are not a lever. By the README's speed of 130 to 220 fights a minute, a first pass of 60 fights for 18 types, 3 kinds of advice and 5 level steps is 16,200 fights, about 74 to 125 minutes a boss; five League bosses about 6 to 10 hours on four cores. A job may last 120 minutes. | arithmetic on the documented speed; nothing measured at these levels | normal |
| 9 | A small read-only check of all maps is possible in seconds and finds today's maps clean, so a standing check would start without old faults to clear. | app/data/maps/*/map.json, app/data/layouts/layouts.json | My scratch script compared layout sizes, warp targets and numbers, script labels and two-way connections. It found 12 labels that a macro makes and 7 warps outside their map (five in Battle Dome and Harbor rooms, one more in Slateport City, all taken by me for the base game's own; not checked against the base). It did not check walls, reachability or tile height. | 519 maps | normal |
| 10 | No script makes game tiles from a picture, and none draws people on the map or trainer portraits as a sheet. A new person on the map touches at least five C files; a new tileset three, plus its door and animation entries. | app/src/data/object_events/ (4 files), app/include/constants/event_objects.h, app/spritesheet_rules.mk; app/src/data/tilesets/ (graphics.h, metatiles.h, headers.h), app/src/field_door.c | Traced one person (Devon employee) and one tileset (Rustboro) by name. monotype_sprite_looks.py draws sheets of Pokemon only. gbagfx turns a PNG with the right palette into tiles but does not make metatiles. | 1 person and 1 tileset traced; 172 entries in the people folder, 75 tilesets in the Emerald build | normal |
| 11 | 64 FireRed and LeafGreen tilesets lie in the source but are left out of the Emerald build. The ROM has room, but they divide tiles between the two halves differently, so they are not drop-in. | app/src/data/tilesets/headers.h (#if !IS_FRLG … #else), app/include/fieldmap.h | NUM_TILES_IN_PRIMARY is 512 against 640 for FRLG, and 6 against 7 palettes. The stored ROM's data ends at about 26.1 of 32 MiB. | 64 tilesets; one stored build | low |
| 12 | Free tile room differs a lot by tileset, and no table shows it. A new tile is easy to add to Petalburg's set and nearly impossible in Mauville's or the general one. | app/data/tilesets/*/*/metatiles.bin | Metatiles used of 512: general 512, facility 511, Mauville 510, cave 414, Dewford 379, Rustboro 350, Petalburg 144. Totem Den had to overwrite three unused tiles of Mauville's set. | 7 of 75 tilesets measured | normal |
| 13 | Any change to the game needs the unit tests, the smoke test and the story check. The story check is the long part and grows with every scene and boss, times 18. | agents/results/checks/*/; docs/WORKFLOWS.md, 'Which checks for which change' | Whole story check: 97, 115 and 145 minutes. In five parts on five machines: 16 to 32 minutes a part. Unit tests 9 to 14 minutes, smoke about 1. --scenes and type names shorten the builder's own runs but do not count for the push. | 3 whole passes, 10 part records, 7 unit, 7 smoke | normal |
| 14 | Correction to story-2-shape.md: story variables are not as short as it says. It counts about 2 unused; 33 town and route state variables are defined and named nowhere else. | app/include/constants/vars.h | Name search over app/data, app/src and app/include. A use by number or offset would not be seen. The array of 'beaten by' variables, which is used by offset, was left out by hand. | 240 variables in the 0x40xx range | normal |

## Not known (as handed in)

- Whether Porymap runs in a cloud session on a hidden display, or whether its files can be written well by script alone. Find out: the researcher reads its documentation; then a trial by a coder on a scratch map (one ticket, no players).
- How good a layout an agent makes with a tile sheet and the map drawer. Find out: one small trial map, its picture shown to an inspector and to the owner. It costs one coder's ticket and needs the owner's yes, since it is a new map.
- Whether the four never-named trainer ids and the 33 variables are free in every sense (use by number or offset). Find out: a read-only script over the code that computes ids, such as the Vs. Seeker table.
- Whether old saves must keep loading in the next version. This decides whether the trainer limit can be raised simply. A question for the owner.
- How long a full build from nothing takes: the stored build records are of trees that were already built (1 to 2 seconds). A timed clean build on a check machine would answer it.
- Win rates for a League at 90 or 95, and for a level 100 party: no number exists. It needs simulator jobs on the owner's yes, after a build with changed teams. Cost in kind: about one 2-hour job a boss for a first pass on four cores.
- How much longer the story check gets with each new scene or boss. The records keep only totals; a time for each scene group in its output would show it.
- Whether the 7 warps outside their maps are the base game's own. Compare those map files with the base project's 1.18.1.
- Whether a person sees the drift in the Totem Den's levels as a fault or whether it is meant. A question for the balance team.

## Not reached (as handed in)

- The six art scripts for screens were not read line by line; ticket TLS-161 already asks for a check that redraws them.
- Music and sound for new places: how a track is added and heard was not looked at.
- Wild lists for a new map were read only as far as places.h and wild_encounters.json; the effect on the order of catches was not worked out.
- Walls, tile height and reachability of the 519 maps; only their data links were checked.
- The web: the researcher answers the questions at the end of the paper.
