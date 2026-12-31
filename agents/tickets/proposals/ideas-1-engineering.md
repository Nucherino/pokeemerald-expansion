# The engineering lead (bugs, docs), round ideas-1

## A saved game of version 1.0 is told that the next version starts anew, instead of being loaded wrongly
team: bugs
priority: high
size: normal
needs_owner: yes
evidence: agents/results/ideas-1/audit/bugs-engine-room.md, part 1 'Trainer ids' and findings 1 and 3; agents/results/ideas-1/campaign-facts.md, line 151; agents/results/ideas-1/research/bugs-engine.md, part 2; app/src/main_menu.c, lines 677 to 705; app/src/new_game.c, lines 170 to 213; app/src/start_menu.c, lines 1141 to 1143; app/data/scripts/monotype_story.inc, EventScript_BirchNewStudy; agents/results/ideas-1/review-engineering.md; agents/results/ideas-1/qa-balance-and-engineering.md
paths: app/src/main_menu.c, app/src/new_game.c, app/src/save.c, app/include/save.h, app/include/global.h, tests/unit/save.c, tests/unit/monotype.c, tests/play/smoke.py, tests/README.md, README.md

### What
The owner chose on Dec 31 that the next version starts as a new game, and under each of the directions A, B and C the trainer limit goes up (campaign-facts.md, line 151; neither the reviewer nor I checked this in the direction papers). Nothing in the game knows which version wrote a save. When the limit goes up, every flag behind the trainer flags moves, the Badges among them, and everything behind the flag array shifts (worked out from the layout by the audit and confirmed by its checker; no old save was loaded). The main menu offers Continue whenever the save's sectors check out (app/src/main_menu.c, the switch on gSaveFileStatus: my reading, not tested), so a player who carries a 1.0 save over would continue a game with wrong Badges and wrong story state, and no word why. How many people hold such a save is not known.

What is lost when an old save gets no Continue, which the first version of this proposal did not say: New Game+ can only be started from inside a continued game (Birch's new study, after the credits) and carries over the finished types, the Pokédex, the play time and the trainer ID (app/src/new_game.c, lines 176 to 213). A player who finished one or more types in version 1.0 could not bring that record along. The direction asks to keep New Game+ unless a proposal addresses it: this one does, and asks the owner. The New Game+ system itself stays as it is.

A save state of an emulator is a second way in: a 1.0 state loaded into the new game passes no menu, so no check in the game can speak. Only words outside the game reach that player.

What other hacks do: Pokémon World by evilchinesefood (https://github.com/evilchinesefood/PKMN-World/releases) converted old saves for several releases and since its version 1.8 refuses them with a message in the main menu; its release rules (https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/RELEASING.md) put a change of the save at the head of the notes and warn that New Game erases the old save (both read directly by the reviewer). That is one maker's own account. Crossroads by eonlynx (https://github.com/eonlynx/pokecrossroads) and ProjectDitto by Sasb-Industries (https://github.com/Sasb-Industries/ProjectDitto/pull/4) say on their pages that old saves do not work (not opened again by the reviewer). The thread of Pokémon Super Emerald, seen through search, asks players to save in the game and to keep a copy of the save file before an update. What players say: four single remarks, all seen through search; they show that players ask, not what they prefer.

It is the same for all 18 types. It touches the tools: the five stored saves under agents/mcp/saves/ are of version 1.0 and must be made anew once the layout changes, whichever option is taken; one of them serves this proposal's test as the old save.

### Expected outcome
Nobody plays the next version on a misread save. A player with an old save reads in one text box that this version starts a new game and what is not carried over, and the old file is not written over without the player's word.

### Proposed change
The owner chooses one of four.

1. Words outside the game only (the usual practice: three projects above). The README and the release notes begin with: start a new game; save in the game and not with a save state; keep a copy of the save file; version 1.0 stays for download so a game can be finished. Cost: a few lines. Risk: who does not read them meets the wrong game.
2. The game says it too (the best fit, my pick). Every save of the next version carries a mark. A save without it gets one message and no Continue. The words of option 1 come with it. The record of finished types of a 1.0 save is lost, and the message says so. Cost: one coder ticket of normal size.
3. As option 2, and the old save's New Game+ record is carried over: the game reads the finished types (and, if the cost allows, the Pokédex, play time and trainer ID) from the old file at their old places and starts the new game with them. Cost: a hard ticket, because the old places must be written down and tested one by one; not designed here. It can only come with the release: once a new game is saved over the old file the record is gone.
4. Convert the whole old save at load (pret's guide by tustin2121: https://github.com/pret/pokeemerald/wiki/How-to-Support-Savefile-Backwards-Compatibility). It costs most, and it goes against the choice of Dec 31; it is named so that the four stand side by side.

Why option 2: it is the only cheap one in which a player who reads nothing is still told, and the owner has already chosen a new start. I would pick option 3 instead if the owner knows of players who finished types in 1.0 and wants them to keep that record.

What options 2 and 3 must hold to, from the review:
- The mark is a value that is not zero, at a place that reads zero in every 1.0 save and that no later change of the layout moves. Version 1.0 uses the first four bytes of the third save block; the rest reads zero because the save code clears a sector before it writes it (read by the auditor and the reviewer, not tested: it is the first thing the test shows, with a stored 1.0 save).
- The mark is written where New Game clears the third block (app/src/new_game.c, after ClearSav3), which New Game+ passes too.
- An old save is not passed off as an empty one: the empty status also resets the clock (app/src/new_game.c, lines 170 and 171) and, by my reading, the warning before writing over a file is reached only when a file is known to be there. The old save gets a status of its own.
- No new question box: the first save of the new game already asks before it writes over another game's file (app/src/start_menu.c, gText_DifferentSaveFile). The test shows that it does.
- The message stands with the menu's other messages in app/src/main_menu.c; its words come from the text team.

First must happen: the architect's layout of the new save, so that the mark has its place from the first build on; the tools get stored saves of the new layout. Not side by side with: the proposals on player documents and on the base (README.md), the proposals on gates and on the updates check (tests/README.md), and the base under its options 2 or 3 (app/).

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Both review must-fix points are put right (main_menu.c, new_game.c and tests in paths; the New Game+ loss stated, carry-over offered as option 3). Line references hold; the third save block is 4 bytes; the save layout files are unchanged in git since Dec 26; all of A, B and C raise the trainer limit (I looked). needs_owner yes, testable. Should-fix before the yes: paths hold no place for a kept 1.0 save once the five under agents/mcp/saves/ are made anew (add a fixture path); and those five are held by the evidence check, so whoever remakes them needs ALLOWED lines. My research: another approach is to ship the next version under a new file name, so that an emulator does not pair the old save with it (the pairing by name for GBA emulators is my knowledge, not tested; the source speaks of PC fan games). Player comments on other games, search only: old saves often break, some finish on the old build.

### Accepted when
- A stored save of version 1.0 (one of agents/mcp/saves/) started in the new build shows the message and no Continue: a step of tests/play/smoke.py. On a build without the change the step fails, because Continue is offered.
- From there New Game, then the first save: the existing warning before writing over appears; after the save, Continue is offered and loads the new game.
- A unit test: a third block of zeros with only 1.0's first four bytes set reads as an old save; after New Game, and after New Game+, it reads as a new one. It fails without the change.
- A picture of the message was looked at.
- The README says the same in the same words, with the lines on save states and on keeping a copy.
- Option 3 only: a unit test builds the record at its 1.0 places and finds the finished types in the new game.

## Each topic of design and story has one home before the campaign is rewritten
team: docs
priority: normal
size: normal
needs_owner: no
evidence: agents/results/ideas-1/audit/docs-for-the-design-phase.md, 'Said in two places' and finding 10; agents/results/ideas-1/campaign-brief.md, 'What must be rewritten at the least'; docs/STORY.md, line 104; agents/results/ideas-1/review-engineering.md; agents/results/ideas-1/qa-balance-and-engineering.md
paths: docs/DESIGN.md, docs/STORY.md, docs/README.md

### What
About twelve topics are told in both docs/DESIGN.md and docs/STORY.md: the lost Gym fight, the advice before a Gym, no money lost, the one that beat you, the rival's heal, the exchange aides and the gift, the trials, the Totem Den, the quest log, the mentor's scenes, the early wild kinds, and the levels after Badge 8 and in the League. The auditor read both pages once and its checker confirmed the double telling. The one point where the audit found them apart (the guardian's lowest level in the trials) reads the same on both pages today: docs/STORY.md, line 104, names 25, 36 and 46. The project's rule is that a fact lives in one document. Every direction rewrites scenes: at the least 13 under A, 19 under B and 72 under C (campaign-brief.md), with new chapters on top. Those are counts of scenes, not of these twelve topics; that the topics are among what gets rewritten is my judgement, and nobody counted it. Each such change would be written twice, by writers who work side by side. Seven untrue lines of these pages were put right on Dec 31 (DOC-056); that double telling makes more of them is my reading, not a count.

### Expected outcome
A writer of a chapter changes a rule or a number in one place, and the other page points there.

### Proposed change
docs/README.md says which page owns what: DESIGN.md the rules and the numbers, STORY.md the order of the scenes and who says what. In each of the twelve topics the page that does not own it keeps one sentence and a link. Best done after the owner has picked the direction and before the first chapter's documents. Cost: one doc-keeper and a reviewer. Risk: a reader of STORY.md alone no longer sees a number; the link is the answer. The other way, to leave both and compare them after each change, costs a reviewer's time with every chapter. Not side by side with: the proposal on the base (docs/README.md).

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** The review accepted it. The twelve topics match the audit, STORY.md line 104 reads 25, 36 and 46, the scene counts 13, 19 and 72 match the brief, docs_check.py is clean (174 documents). Documents only, needs_owner no, testable. It shares docs/README.md with the base proposal; best after the direction is picked.

### Accepted when
- For each of the twelve topics a search finds its numbers and its rule on one of the two pages only. Today the search finds them on both, so the test fails without the change.
- `python3 tests/docs_check.py`: no missing path, no stale command.

## What a player finds beside the next version: a word on saves, what is new, pictures, and how much reference
team: docs
priority: normal
size: normal
needs_owner: yes
evidence: agents/results/ideas-1/research/docs-for-players-and-makers.md, parts 2 to 4; agents/results/ideas-1/checks.md, its part on that paper; README.md, lines 6 and 36 to 44; showcase/showcase_data.py, lines 5 to 14; docs/WORKFLOWS.md, 'Showcase'; agents/results/ideas-1/review-engineering.md; agents/results/ideas-1/qa-balance-and-engineering.md
paths: README.md, showcase/showcase_data.py, showcase/data.js, showcase/sprites.png, showcase/look.png, showcase/index.html

### What
The README has a one-line pitch, one picture put together from six menu screens, the features and the patch steps. Next to four projects' pages it lacks: a word on saves, a list of what is new, separate pictures, a browser patcher by name and what a white screen means (a wrong base ROM). Hackdex asks for three or more pictures from the emulator, the strongest first (https://www.hackdex.app/faq, read directly by the researcher and the reviewer); PokéCommunity's rules, read through search only, do not count battle, Pokédex and stat screens. Polished Crystal by Rangi42 (https://github.com/Rangi42/polishedcrystal) puts its save warning where the download is; Emerald Legacy by cRz-Shadows (https://github.com/cRz-Shadows/Pokemon_Emerald_Legacy) publishes sheets of encounters and trainers. These are makers' choices. From players: three posts by three posters on one page of one thread (https://www.smogon.com/forums/threads/unpopular-opinions.3530232/page-480): one says a hack's documents can be hard to find, one complains of poor documents of what a hack changed, one wants all information inside the game. And one comment found a document that no longer matched its game (https://gbatemp.net/threads/pokemon-divine-sword-blessed-shield-version-1-1-major-update-exp-candies-return.590250/; the page refused the reviewer's reader). The owner's own research paper (not checked by a second agent) advises publishing boss rules and where key Pokémon are found. Nothing measures what players read.

In this hack the wild lists and the bosses' teams differ by type, so reference written by hand would be 18 sheets and would drift with every chapter. Looking for where such a script would live, I found that the reference already exists: the showcase is a guide for each of the 18 types, and its data is written by a script from the game's own tables (showcase/showcase_data.py: starters, wild picks by Badge, the legendary, each Gym's and League member's team with its swap pairs, the rival's and Wally's fights, the villains' teams, TMs by Badge). Its first part is free of spoilers; teams, places and levels are in its second (docs/WORKFLOWS.md). The README shows one picture from it and links no guide. I did not open the page, and I do not know whether it is shared with the public or whether its data is current.

### Expected outcome
A player of version 1.0 knows before the download what happens to the save and what is new; a new player sees the game in three pictures; and the owner has chosen how much reference stands outside the game.

### Proposed change
The owner chooses one of three; the wording is public and each text needs the owner's yes.

1. The README alone (the usual practice): the word on saves at the download, a short list of what is new, three or more separate pictures of the released build with the type choice first, one browser patcher by name, the white screen line. No other page.
2. The README and the showcase's guide (the best fit, my pick): as option 1, and the README points to the guide for each type, its second part marked as spoiling; the one-file copy for phones can lie beside the patch in the release. No new script: the data file is written anew from the release's files, and the script's lists get the bosses the chosen direction adds. The balance team says first whether the exact teams may stand in public, because the win targets measure first tries; the owner says whether the page is to be public at all.
3. Everything inside the game: the mentor, DexNav and the quest log carry all reference, and the README carries only the word on saves and says where to look in the game. It answers the one poster who wants no browser; it leaves a player with no page to plan a type from before starting.

Why option 2: it gives the reference for all 18 types from a script that exists, so it costs little and cannot drift by hand. Cost: option 1 one doc-keeper and the pictures; option 2 also a run of the script and a few lines of it for new bosses; option 3 the least. All of it is written at the release, with pictures of that build. Where the hack is listed is a question of its own for the owner. Not side by side with: the proposals on old saves and on the base (README.md).

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Both review must-fix points are put right (showcase files in paths; a script check for all 18). README facts hold; data.js is written without a date when no fight files are given, so 'without a difference' can be tested. needs_owner yes. Should-fix: the first acceptance line wants the words of the game's message, which does not exist if the owner picks option 1 of the old-save proposal; say so and order the two, as both write the README's word on saves. Tell the owner that the research paper found PokeCommunity bans AI art and writing (search only): that bears on where the hack can be listed and is not mentioned.

### Accepted when
- A search of the README finds the word on saves at the download steps, in the words of the game's message (the old-save proposal). Today it finds none.
- Three or more separate pictures come from the released build and were looked at.
- Option 2: the script, run on the release's files, writes the stored data file again without a difference, for all 18 types at once; and a comparison by script of each type's Gym teams in that file with the print of `agents/sim/boss_teams.py` for the type lists no difference that is not explained (the orchestrator runs the prints; no tokens).
- `python3 tests/docs_check.py` is clean.

## The inner rooms of Terra Cave and Marine Cave are washed out: walls and floor are hard to tell apart
team: bugs
priority: low
size: small
seen: 2
needs_owner: yes
evidence: agents/saved_runs/fire-average-1-r4s/bugs.md, line 18 (bug-18.png); agents/saved_runs/ground-average-2-r4s/bugs.md, line 15 (bug-15.png); app/data/maps/MarineCave_End/map.json, lines 9 and 10; app/data/maps/TerraCave_End/map.json, lines 9 and 10; app/src/overworld.c, line 1781; agents/results/ideas-1/audit/bugs-engine-room.md, finding 10; agents/results/ideas-1/review-engineering.md; agents/results/ideas-1/qa-balance-and-engineering.md
paths: agents/teams/known_not_faults.md, app/data/maps/MarineCave_End/map.json, app/data/maps/TerraCave_End/map.json

### What
Two of 126 games of round 4 reported that the last room of each storm cave is pale cream to near white under an overlay, 'like snow or sand dunes'; the entrance rooms look right. Both reports were written in Marine Cave's room and name both caves; neither says the player was held up. The auditor and the reviewer looked at the two pictures: clearly washed out, the wall columns faint but there. No picture of Terra Cave's room is among them.

What the first version left open is answered by the files. Both rooms are set to the weather 'horizontal fog' and are underground maps, and the plain game sets the same for both (pret's pokeemerald, https://raw.githubusercontent.com/pret/pokeemerald/master/data/maps/MarineCave_End/map.json and its sibling for Terra Cave, which I fetched; the reviewer read that the fog's blend is the same too). The hack's colours by time of day cannot be the cause: they reach only towns, cities, routes and sea routes (app/src/overworld.c, MapHasNaturalLight). So this is most likely the base game's own look. Not compared: the rooms' tiles and colours, and no picture of the plain game was taken. Every run passes one of these rooms on the way to the League, and Maxie or Archie is fought there; the rooms stay under A, B and C. It does not depend on the type, except for which cave a type enters.

### Expected outcome
The owner has decided, with one picture of our rooms beside the plain game's, whether the fog stays; and either the look is entered as the base's own or the rooms read as caves.

### Proposed change
One comparison first, with no tokens beyond one inspector: a picture of each of the two rooms in our game and in the plain game (the ROM the patch is made against), taken by the orchestrator when emulators are free.
- If ours differs from the plain game, it is a fault of the hack and is put right as one, with no choice for the owner.
- If it is the same, the owner chooses one of three:
  1. Leave it and enter both rooms in the list of known non-faults (the usual practice, and now my pick: it is Emerald's own scene, nobody was held up, and two of 126 games spoke of it).
  2. Another weather the engine has for the two rooms, such as the diagonal fog or shade: each is shown to the owner as a picture of the room with the scene running before anything is chosen.
  3. No weather in the two rooms, as in their entrance rooms.

Cost: one small ticket. Risk under 2 and 3: the fog may be part of the scene, so the picture is taken with the scene running.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review points are put right. Both maps are underground with horizontal fog, the natural-light rule excludes them, and both bug lines exist. needs_owner yes, paths fit. Should-fix: the comparison needs a plain Emerald ROM, which I did not find on this machine (search to depth 4); say who supplies it. The bound for the brightness measure is still to be set from today's picture.

### Accepted when
- The four pictures were looked at by an inspector, who says whether ours and the plain game's differ.
- Option 1: a search of the known non-faults finds both rooms' fog. Today it finds no such line.
- Options 2 and 3: a picture of each inner room stands beside its entrance room, and the owner has said it reads as a cave. A measure goes with it: the difference in brightness between a wall cell and a floor cell of the picture, taken on today's picture first; it counts only if today's picture fails the bound that the new one passes. The story check's scene in each room still plays.
