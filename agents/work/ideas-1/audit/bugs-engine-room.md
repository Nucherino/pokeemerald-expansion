# Audit, bugs: what the engine can still carry, and what is broken today

*Paper of the round `ideas-1`, audit, seat `engineering.architect`, by a stand-in (this seat's own model was not available on that day; the seat's next holder may answer it). Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

Round `ideas-1`, seat `engineering.architect` (a stand-in on the opus family). Audit only: nothing here is a proposal.

**How it was measured.** Sizes come from the build of Dec 30, 02:45 in the main checkout. The last commit under `app/src`, `data`, `include` and `graphics` is older (Dec 29), so the build should match today's game; the two were not compared byte by byte. Counts come from read-only scripts over `app/`. "No use found" means that no source file names the thing. Nothing was built, played or loaded.

## The short answer

- The game can take a much longer campaign. ROM space, flags, variables and maps are not the problem.
- Trainer ids are full, but there are ways to make room that leave old saves alone.
- A ninth Badge costs far more than a boss without a Badge.
- The biggest risk is that no check walks the story in order, and that the save test misses the likeliest way to break a save.

## 1. Room

| What | Used | Free | What limits it | Cost of more |
|---|---|---|---|---|
| ROM | 27,416,980 bytes | 6,137,452 (18%) | 32 MiB, `ld_script_modern.ld` | none needed |
| Trainer ids | 864 | 0 | `MAX_TRAINERS_COUNT_EMERALD`, `constants/opponents.h` | see below |
| Lasting flags | the rest of 1,440 | 279 named UNUSED and unused | `constants/flags.h` | none until they run out |
| Lasting variables | the rest of 256 | 35 with no use found | `VARS_END`, `constants/vars.h` | none until they run out |
| Save block 1 | 15,744 bytes | 128 | four sectors, `src/save.c` | only at the end of the block, or old saves shift |
| Save block 2 | 3,884 | 84 | one sector | the same |
| Save block 3 | 4 | 1,620 | 116 bytes in each of 14 sectors, `include/save.h` | small; the save test's number changes |
| Pokémon storage | 34,144 | 1,568 | nine sectors | not needed |
| Large RAM | 234,304 | 27,840 | 256 KiB | watch it with new screens |
| Fast RAM | 27,996 | 4,772, stack included | 32 KiB | tight; the real need is not known |
| Maps | 519 in 34 groups | 18 more in Dungeons (109 now), more in the other groups | group and number are saved as signed bytes (127), `struct WarpData` | append only, or start a new group |
| Map size | largest 8,930 cells with border | up to 10,240 | `MAX_MAP_DATA_SIZE`, `fieldmap.h` | split the map |
| People and objects on a map | at most 47 (Route 111) | 64 | `OBJECT_EVENT_TEMPLATES_COUNT` | it is in the save, so do not raise it |
| Objects awake at once | not counted | 16 | `OBJECT_EVENTS_COUNT` | the same |
| Tiles of a map | second tilesets at up to 512 of 512 blocks | little in the fullest | 512 + 512 blocks, 6 + 7 palettes, `fieldmap.h` | a new second tileset |
| Place names | 211 ids, 100 named by maps | about 40, and the unused Kanto names | one byte in a Pokémon's record, top values reserved | rename an unused one |
| Items | 874 | 149 | 10 bits in a Pokémon's record | not needed |
| Species | 1,573 | 474 | 11 bits | not needed |
| Badges | 8 | 0 in a row | `NUM_BADGES`, `constants/flags.h` | high, see below |
| Story steps | 64 rows | no fixed limit found | `sStorySteps`, `monotype/data/quests.h` | rows, the test's stages, the players' hints |
| Quest log entries | 23 | a byte each | `QUEST_COUNT`; the ids are in the save | append only |
| Wild level cap | 9 entries, one per Badge count | none | `sNextAces`, `monotype.c` | one more with each Badge |

**ROM.** Sound takes 10.5 million bytes and Pokémon graphics and data 6.4 million. All event scripts with their text, all maps, map events and tilesets take 2.5 million together. A second campaign of the same size would fit. New music or many new sprites would use the space faster than new maps.

**Level caps.** The base has a switch for level caps. It is off (`config/caps.h`), as the owner wants. `sNextAces` caps wild Pokémon, not the player.

### Trainer ids

Each trainer has a flag that says "beaten". Raising the constant does two things to a save:

1. The system flags start right after the trainer flags. They move, and the Badges are among them.
2. The flag array grows in the middle of save block 1, so everything after it moves.

An old save would load with scrambled Badges and variables. Block 1 also has only 128 bytes left.

Where room could come from instead:

| Source | Ids | What it touches |
|---|---|---|
| No use at all (four route rematch leftovers, two placeholders) | 6 | nothing found |
| Gym Leaders' second to fourth teams; no map script names them, the story uses the fifth | 24 | the rematch table; one unit test uses `ROXANNE_2` |
| Fourth and fifth teams of 64 route rematches | 128 | rematches after the credits only, top levels 28 to 46: the owner's choice |
| The rival's first five fights: six ids each, by gender and starter, while the hack builds the team in code | up to 20 of 30 | the rival's scripts and `rivals.h` |
| New flags in save block 3 | thousands | the flag function in `event_data.c`, the id limit, the save test |

The first two rows give 30 ids. For scale, the Story paper counts 57 to 70 trainers in each of the three stretches between Badges 5 and 8, so 30 ids are one short chapter with a boss, not three.

Two warnings. A reused id also reuses its flag, so in a save that had already beaten the old trainer the new one counts as beaten. And save block 3 should hold zeros in old saves, because the game clears a sector before it writes it. That was read, not tested.

### Flags and variables

The 279 flags are 209 in the story and item range and 70 in the system range. Another 43 unused ones are reset every day, so a story cannot use them. I left out 78 flags of the phone register: no file names them one by one, but the game counts through them.

The Story paper (part 2) says that about two story variables are unused. That holds only for names with "UNUSED". 33 more are state variables of towns and routes that nothing uses, such as `VAR_FORTREE_CITY_STATE`. A chapter usually needs one or two.

### A ninth Badge

`NUM_BADGES` is computed from the first and the last Badge flag, so the flags must stand in a row. The number after the eighth is taken. 69 files in `app/` name or count Badges. One place per Badge exists in: wild lists for 18 types, level shifts per type, the TM shops, the wild level cap, the rematch list, the list of who beat you, and the Trainer Card. The eight field moves each hang on one Badge.

A boss without a Badge needs none of this. The existing League gate already counts deeds (three spots, four rematches), so a gate that is not a Badge has a working model in the game.

### Unused room

- **Kanto:** there are no Kanto maps here. All 519 maps are Hoenn's. 64 FireRed/LeafGreen tilesets and 624 trainer parties remain on disk; almost nothing of them is in the ROM. Kanto maps would have to come from the base project again.
- **Layouts without a map:** 22, among them 14 caves and one outdoor area. Nobody has looked at them as pictures.
- **Places no story uses:** the Story paper lists them (Safari Zone, Mirage Tower, Artisan Cave, the event islands and more). Mt. Pyre 3F to 6F was entered by none of 126 games, 2F by 6.
- **Facilities:** the Battle Frontier and Trainer Hill open after the credits (`docs/STORY.md`).
- **Link features:** the base has switches that give their save bytes back (`config/save.h`). Each removes fields from the middle of a block, so old saves break.

## 2. What is broken

**Open tickets.** One: `BUG-019`, low priority. It is a fault of the player tools, not of the game: `catch` says "NONE Lv0" when it is asked during an evolution.

**Round 4's 103 bug reports.** I matched them by theme, reading 28 in full and the rest as first lines. About 46 are settled:

| Theme | Reports | What became of it |
|---|---|---|
| Title screen after the credits | 6 | known, not a fault |
| "0 Badges" and absurd money after a loss | 5 | tool misread, `TLS-232` complete |
| Ground moves miss Magnezone | 5 | Magnet Rise, known |
| The mentor's name before a line about the Leader | 4 | by design, known |
| Shedinja and Ninjask share a number | 4 | `TLS-081` complete |
| Odd signs on the summary page | 3 | `TLS-075` complete |
| `go` fights a wild Pokémon of your type | 3 | `TLS-080` complete |
| Level digit lost on the party screen | 2 | `UI-028` complete |
| Many critical hits at full friendship | 2 | `BUG-013` rejected |
| "$" in the Hall of Fame; Glalie's Body Slam; the surf mount | 2 each | known, not faults |
| The Expert before the Cave of Origin | 2 | the story's gate: he steps aside later |
| Credits parade form; totem in a cave mouth; Lydia's call; a "dead" stair on Mt. Pyre 1F | 1 each | `BUG-014`, `BUG-015`, `TLS-075`; the last is where one lands when falling from 2F |

Leads for which I found neither a ticket nor a note:

- **The storm caves' inner rooms are washed out to pale cream** (2 games). I looked at one picture: walls and floor are hard to tell apart. Both maps are set to horizontal fog. Whether plain Emerald looks the same is not known. Every run may pass here on the way to the League.
- "X did not learn Y" after a Leader hands over a TM (3 games).
- One report each: a room in Mossdeep Gym that seemed sealed; white dots in the Magma Hideout; an odd water tile on Route 107; a leftover box in the Pokédex list; Alolan Diglett shown in its Kanto form.
- One game reported a loop at "Who comes in?" against Archie. Its log shows that fight as won.

**The two Story findings.**

- *A Sky Pillar catch that failed* (3 games): not a fault. On the first visit the legendary flies off in a scene; it can be caught later. The team's list of known non-faults already says so. Three players still read it as a failed catch, so the scene explains itself badly. That is a point for the Story and Text teams.
- *The Seafloor fight cut off by a scene* (2 games): very probably not a fault. The scene can start only after a won fight; a loss or a draw sends the player to the Pokémon Center. Both games logged Archie as lost, lost, won. One player insists that Mega Sharpedo was still standing, so one replay would close it.

## 3. What breaks when a chapter is put in

| Part | Held by | Not held |
|---|---|---|
| Order of the story's steps | a unit test over 81 stages, which it sets by hand | that the game sets each flag, and that the player can get there |
| Scenes | the story check, all 18 types: 6 mentor scenes, 3 trials, 21 bosses, 8 rival and Wally fights, the League gate, New Game+ | scenes in their real state: the run holds every Badge, a Lv91 legendary, and warps |
| Doors and gates | the League gate, two doors in Petalburg Gym, the dock, the sealed chamber | most road blocks: Route 110, Route 119, the sea east of Lilycove, Juan's door |
| 18 types | many unit tests go through all types: trials, level shifts, wild picks, text that fits its box | a new boss is not in any list until someone adds it |
| Levels | tests for known bosses | route and dungeon trainers against the player's level |
| Saves | four sizes, and one test for the bigger bag | flags, variables, trainers, quests or maps that get new numbers: the sizes stay the same |
| Maps | the build, for names | warps that lead into walls, sight lines, connections, dead ends |
| The way from start to end | players only (tokens) | no script |

Easiest to break, in this order:

1. **Numbers that a save holds.** A map put in the middle of a group moves the numbers behind it, and an old save wakes up in another room. No check would say so.
2. **A chapter in the middle of the road.** Story rows, the 81 stages, the players' hints and the scenes' set-up all name what comes next.
3. **Old saves in a new story.** A save past the new chapter's place has none of its flags. Which way a gate should then fall is a question for every chapter. The League gate's flag stays open in saves that passed it.
4. **Things counted by Badge.** A chapter inside a Badge stretch shares that stretch's wild list, wild level cap and shop stock.

## 4. How much, in which order, at what risk

| Step | Why then | Risk |
|---|---|---|
| 1. The owner says whether today's saves must load | it decides every later step | none |
| 2. Fix the numbers a save holds in a test | before anything is added | none; checks only |
| 3. Make room for trainers | each chapter needs it | reuse: low. Block 3: medium. Raising the constant: old saves lost |
| 4. A check that follows the doors in order | before the road changes | none; its cost is not known |
| 5. New maps, at the end of a group or in a new one | after 2 | low for saves, high for reachability |
| 6. Story rows, mentor lines for 18 types, boss shifts | with each chapter | the story check grows (about 85 minutes on four cores today) |
| 7. A ninth Badge, if at all | last | highest |

If old saves may be given up, steps 2 and 3 become simple: the constant can be raised, and the link features' bytes come free. That is one decision, best taken once.

What any later proposal has to answer: how many trainer ids it needs and from which source; which flags and variables it takes; what an old save sees; which check fails if its door never opens.

## Questions for the researcher

1. How do other pokeemerald-expansion projects get past 864 trainers: by moving the flags, by a second range, or by trainers without a flag? What did it do to saves?
2. Does a later version of the base change trainer flags or the save blocks, and could that part be taken alone into 1.18.1?
3. Which projects use the third save block for flags or story state, and what problems did they report?
4. How do they handle saves between versions: a version number with a conversion, a warning, or "start again"? What do players say about it?
5. Which longer hacks use bosses or gates without Badges, and how do they show progress to the player?
6. Has anyone moved field moves off the Badges in this base, and how much had to change?
7. Which projects check a story's order by script, such as a walk through maps, doors and flags? Is there a tool that could be used here?
8. What do projects with many new maps say about RAM, second tilesets and palettes, rather than ROM size?
9. Is a white fog in the storm caves known from plain Emerald or from the expansion's day and night colours?

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | Trainer ids are full, and raising the constant in place breaks old saves twice: TRAINER_FLAGS_END moves, so all system flags (the Badges among them) and daily flags get new numbers, and the flag array grows in the middle of SaveBlock1, so everything after it shifts. | app/include/constants/opponents.h (TRAINERS_COUNT_EMERALD, MAX_TRAINERS_COUNT_EMERALD); app/include/constants/flags.h (TRAINER_FLAGS_END, SYSTEM_FLAGS); app/include/global.h (struct SaveBlock1, flags[]) | 864 ids for 864 numbers, none missing. SYSTEM_FLAGS is defined as TRAINER_FLAGS_END + 1. flags[] is followed by vars, game stats, berry trees and the rest. | all 864 ids, by script; code reading, no old save was loaded | high |
| 2 | There is room for trainers without raising the constant. 30 ids are in no fight I could find. Another 128 are the fourth and fifth teams of 64 route rematches, which need two flags that are set only after the League. 30 more serve the rival's first five fights, whose teams the hack builds in code. | app/src/battle_setup.c (gRematchTable); app/src/vs_seeker.c (GetGameProgressFlags); app/src/monotype/data/rivals.h (sRivalTrainers) | No use at all: CINDY_2, AMY_AND_LIV_3, GINA_AND_MIA_2, LUCAS_2 and two rival placeholders (6). The Gym Leaders' _2 to _4 (24) are named by no map script; the story uses _5, and ROXANNE_2 is also used in a unit test. The 128 have top levels of 28 to 46. | 864 ids searched in src, data, include, tests and agents; not tested in play | high |
| 3 | The third save block is almost empty: 4 of 1,624 bytes are used. Flag access goes through one function, and only two other lines touch the flag array directly (they clear temporary and daily flags). New flags could live there without moving anything in the old blocks. | app/include/global.h (struct SaveBlock3); app/include/save.h (SAVE_BLOCK_3_CHUNK_SIZE); app/src/event_data.c (GetFlagPointer) | Symbol sizes in the built ROM: SaveBlock1 15,744 of 15,872 bytes, SaveBlock2 3,884 of 3,968, SaveBlock3 4 of 1,624, Pokemon storage 34,144 of 35,712. The save code clears a sector before writing it, so an old save should hold zeros there. | 4 save blocks measured; the zeros were read in the code, not tested on a save | high |
| 4 | Flags and variables are not short. 279 lasting flags are named UNUSED and used nowhere (209 in the story and item range, 70 in the system range). 35 lasting variables have no use, 33 of them town and route state variables. This corrects the Story paper's 'about 2 unused story variables'. | app/include/constants/flags.h; app/include/constants/vars.h | A script resolved every flag and variable number and searched src, data, include, asm and tests for its names. Left out of the count: 78 phone-registration flags and 7 VAR_MONOTYPE_BEATEN_BY variables (both reached by counting from the first one), 10 move tutor flags, 8 unnamed numbers and 43 daily flags. | 1,440 story, item and system flags and 256 variables | high |
| 5 | The ROM has 6.1 million bytes free (18%). Sound (10.5 million) and Pokemon graphics and data (6.4 million) fill it, not the campaign. | app/pokeemerald.map, app/pokeemerald.elf, app/ld_script_modern.ld | __rom_end is 0x09A25594, so 27,416,980 of 33,554,432 bytes are used. Event scripts and text 1,005,289, tilesets 688,440, maps 686,816, map events 104,196: 2,484,741 together. RAM: 27,840 of 262,144 bytes free in the large block; 4,772 of 32,768 left for the stack and everything else in the fast one. | one build, dated Dec 30, 02:45; the last commit under app/src, data, include and graphics is from Dec 29 | high |
| 6 | A ninth Badge is the most expensive single addition. NUM_BADGES is computed from the first and last Badge flag, so the flags must stand in a row, and the number after the eighth is taken. | app/include/constants/flags.h (NUM_BADGES); app/src/field_move.c; app/src/monotype/monotype.c (sNextAces, sGymLevelShifts); app/include/monotype.h (gMonotypeSegmentMons); app/src/shop_criteria.c; app/src/trainer_card.c | 69 files in app name or count Badges, and 171 lines name a Badge flag. Wild lists for 18 types, level shifts, TM stock, the wild level cap, the rematch list and the Trainer Card all have one place per Badge. Eight field moves each hang on one Badge. | text count over app, FRLG files left out by name; not every line was read | high |
| 7 | The save test does not catch the likeliest save break. It compares four sizes. Renumbering flags, variables, trainers or quests, or putting a map in the middle of a group, keeps every size and passes. | tests/unit/save.c; app/include/global.h (struct WarpData) | The file holds four tests, each one sizeof comparison, and says of itself that it is 'not 100% foolproof'. The save stores the player's place as group and map number. The only test of an old save's content I found is the one for the bigger bag pocket. | 4 tests read | high |
| 8 | No scripted check walks the campaign in order. The story check holds every Badge, wins with a Lv91 legendary, sets the state for each scene and warps there. The Next Step unit test sets 81 stages by hand. A chapter whose door waits for a flag that nothing reachable sets would pass both. | tests/play/story_check.py; tests/unit/monotype.c ('Next Step leads from the lab to the credits and on') | The script's own description and its run() order, and the test's body. What they do hold for all 18 types: 6 mentor scenes, 3 trials, 21 named bosses, 8 rival and Wally fights, the League gate and New Game+. | both files read in part; 18 types | high |
| 9 | Neither Story finding looks like a game fault. At the Sky Pillar the legendary flies off in a scene; the catch comes on a later visit. In the Seafloor Cavern the Kyogre scene can start only after a won fight, and both reporting games logged two losses and then a win. | app/data/maps/SkyPillar_Top/scripts.inc; app/data/maps/SeafloorCavern_Room9/scripts.inc; app/src/battle_setup.c (IsPlayerDefeated); agents/teams/known_not_faults.md | battles.csv of fairy-average-0-r4f and grass-average-0-r4e: ARCHIE lost, lost, won. A loss or a draw counts as defeat. The fairy player says the Mega Sharpedo was still standing, which contradicts its own log. | Sky Pillar: 3 games (1 bug report, 2 reviews); Seafloor: 2 games. Not replayed | normal |
| 10 | Round 4's bug reports hold leads with no ticket or known-non-fault entry I could find. The strongest: the inner rooms of Terra Cave and Marine Cave are washed out to pale cream. | agents/saved_runs/fire-average-1-r4s/bugs.md:18; agents/saved_runs/ground-average-2-r4s/bugs.md:15; app/data/maps/MarineCave_End/map.json and TerraCave_End/map.json (WEATHER_FOG_HORIZONTAL) | One picture looked at: walls and floor are hard to tell apart. Others: 'X did not learn Y' after a Leader's reward (3 games), and one report each of a sealed room in Mossdeep Gym, white dots in the Magma Hideout, an odd water tile on Route 107, a leftover Pokedex box, and Alolan Diglett shown as the Kanto form. | 103 reports: about 46 matched by theme to a closed ticket or a known non-fault, 28 read in full, the rest seen only as first lines | normal |
| 11 | The bugs team's only open ticket concerns a player tool, not the game: after a catch that starts an evolution, `catch` names the caught Pokemon as 'NONE Lv0'. | agents/tickets/open/BUG-019-catch-names-the-pok-mon-it-caught-when-i.md | The ticket names agents/mcp/play/wild.py as the cause. The other 18 BUG tickets are in the archive; of the nine whose status I read, seven are complete and two rejected. | 19 BUG tickets listed, 10 statuses read; the fault was seen twice | low |
| 12 | No Kanto map is in this repository, so none is waiting to be opened. What is left on disk is 64 FireRed/LeafGreen tilesets and 624 trainer parties, almost none of it in the ROM. In Hoenn, 22 finished layouts belong to no map, among them 14 caves and one outdoor area. | app/data/maps/map_groups.json; app/data/layouts/layouts.json; app/src/data/tilesets/headers.h; app/src/data/trainers_frlg.party | 519 maps, all marked REGION_HOENN; 442 layouts, all Emerald's; files with frlg in their name add 7,556 bytes to the ROM. | 519 maps, 442 layouts, 139 tileset names; the unused layouts were not looked at as pictures | normal |

## Not known (as handed in)

- Whether an old save loads correctly once new flags live in the third save block. Needs a small trial build and a stored save, or a unit test that writes an old-style sector and reads it. Machine time only, after the owner's word on saves.
- Whether the 30 trainer ids are really out of reach in play. A read-only script that follows every call into the rematch table would settle most of it; one check in the emulator would settle the rest.
- Whether the washed-out storm caves are the base game's fog or the hack's colours. A picture of the same room in plain Emerald beside ours, for an inspector.
- Whether Archie's last Pokemon was really still standing in the two Seafloor reports. The orchestrator can load the stored save of fairy-average-0-r4f (states/bug-11.sav) if it lies before the fight, or play the fight's end once in the emulator. No tokens for players.
- Whether the campaign can be walked from start to end without a player. No script tries. A read-only script could list, for each flag a door waits on, the scripts that set it and the Badge they need.
- How much of the fast RAM the stack really uses at its deepest. 4,772 bytes are left after the fixed data. A measuring build would show it.
- Which link and record features (union room, record mixing, Trainer Hill) a player can still reach. If the owner gave them up, their save bytes could be freed, but switching them off moves later fields and breaks old saves.
- How many people hold saves of the public version. Only the owner can say whether those must keep working.

## Not reached (as handed in)

- The 103 reports one by one: 28 were read in full, the rest only as first lines, so the share that is settled is a matching by theme.
- The other packed fields of the save beyond the block sizes (bag, PC, mail, secret bases).
- The size of text by itself: it is counted together with the scripts.
- docs/WORKFLOWS.md beyond the parts on checks, and the full bodies of the 151 tests in tests/unit/monotype.c (names only, apart from a few).
- The object event picture ids (388 in use) and their limit, and how many palettes one map can show at once with the hack's extra colours.
- Pictures of the 22 unused layouts, which the Maps team would need.
