# The engineering lead, round ideas-1: bugs and docs (corrected once after the review)

## A saved game of version 1.0 is told that the next version starts anew, instead of being loaded wrongly
team: bugs
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/bugs-engine-room.md, part 1 'Trainer ids' and findings 1 and 3; agents/work/ideas-1/campaign-facts.md, line 151; agents/work/ideas-1/research/bugs-engine.md, part 2; app/src/main_menu.c, lines 677 to 705; app/src/new_game.c, lines 170 to 213; app/src/start_menu.c, lines 1141 to 1143; app/data/scripts/monotype_story.inc, EventScript_BirchNewStudy; agents/results/ideas-1/review-engineering.md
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

### Accepted when
- A stored save of version 1.0 (one of agents/mcp/saves/) started in the new build shows the message and no Continue: a step of tests/play/smoke.py. On a build without the change the step fails, because Continue is offered.
- From there New Game, then the first save: the existing warning before writing over appears; after the save, Continue is offered and loads the new game.
- A unit test: a third block of zeros with only 1.0's first four bytes set reads as an old save; after New Game, and after New Game+, it reads as a new one. It fails without the change.
- A picture of the message was looked at.
- The README says the same in the same words, with the lines on save states and on keeping a copy.
- Option 3 only: a unit test builds the record at its 1.0 places and finds the finished types in the new game.

## The story check walks through each gate of the main road after opening it as a player does
team: bugs
priority: high
size: normal
needs_owner: yes
evidence: tests/play/story_check.py, NEXT_STEP (lines 162 to 206) and next_step (line 302); app/src/monotype/data/quests.h, sStorySteps (53 rows); app/data/maps/FortreeCity/map.json, line 118; app/data/maps/SlateportCity_OceanicMuseum_2F/scripts.inc, lines 79 to 81; app/data/maps/SootopolisCity/scripts.inc, lines 10 and 1470; app/data/maps/LilycoveCity/scripts.inc, line 15; app/data/maps/JaggedPass/scripts.inc, line 13; agents/work/ideas-1/audit/bugs-engine-room.md, part 3 and finding 8; agents/work/ideas-1/research/bugs-engine.md, part 3; agents/results/ideas-1/review-engineering.md
paths: tests/play/story_check.py, tests/README.md

### What
The first version of this proposal said that four road blocks are held by no check. The review showed that this is half true, and I looked it up. After each scene the story check reads the quest log's Next Step and leaves the scene's own step as its script left it. So it already fails when Shelly's scene no longer sets the flag that frees the bridge on Route 119, or Matt's the flag that opens the sea east of Lilycove (read by the reviewer and by me, not run).

What no check holds:
- For no gate at all: that the player can then walk through the place where the block stood. The flag is checked; the lookouts on the bridge and the Wailmer tiles in Lilycove's cove are not.
- Neither the flag nor the walk, for these gates. None of their flags is in the check's table, and a search of the check finds no Kecleon and no Museum:
  - Route 110: Team Aqua's line goes when Capt. Stern has the Devon Goods in the Museum.
  - Fortree City: the unseen Kecleon before the Gym, which goes after Steven's Devon Scope is used on it (two rows of the quest log).
  - Jagged Pass: the hideout's door, which answers to the Magma Emblem from Mt. Pyre.
  - Juan's door in Sootopolis, shut until Maxie and Archie have been spoken to.
  - By the quest log's own comments, not looked up further: Mr. Briney's two sailings, the grunt before the Seafloor Cavern, and the way into the Cave of Origin.
- Route 112: Team Magma's two grunts on the road to Lavaridge. Which scene hides them I did not look up.

The count behind it, by a read-only script that compares names (it does not prove what each step of the check shows): of the 53 rows of the quest log's story steps, 27 have their flag or variable in the check's table; 26 do not. Of those 26, eight are arrival flags of towns, which have no block of their own; 18 are steps a player must do. Seven of the 26 are named elsewhere in the check; whether it sets them by hand or tests them I did not read.

A door that waits for a flag which nothing on the way sets, or a block that stays after its flag, would be found first by a player, as a place where the game does not go on.

Other projects: the scripted run of Pokémon World by evilchinesefood (https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/test/overworld/world-playthrough/README.md) led to a review that named eleven blockers in one region (https://github.com/evilchinesefood/PKMN-World/pull/358), among them a League door nobody could reach and a save in a cleared Elite Four room whose doors were shut again (both read directly by the reviewer; one maker's own account). The owner's own research paper (not checked by a second agent) names a Gym softlock and a route blocked by grunts in the launch reports of Emerald EX, a few voices.

Each direction moves or adds gates: A the fewest, C the most. The gates' scripts do not ask for the type, so the steps can run with one type; Juan's door follows the scene with the type's legendary, and the coder says whether one type is enough there (my reading, not checked).

### Expected outcome
A gate that cannot open, a block that stays after its flag, or a save made at a bad moment that cannot go on fails a check before a player meets it.

### Proposed change
No new tool: steps in the story check that exists, under a scene letter of their own so that they run alone (`--scenes`), with the walking planner the players' tools already have (agents/mcp/play/maps.py).
1. First, reading only and part of the ticket: one table of all 53 rows of the quest log: is there a block, is its flag held today, is the walk held. My count above is its start.
2. For each gate whose flag is not held: start with the flag clear, show that the way is shut, do what the player does there (a talk, a handing over, the scope; a fight may be forced, as the check does today), then walk through.
3. For each gate whose flag is held: only the second half, the walk through after the scene.
4. One step that saves, resets and continues in a League room between two members, and compares the doors.
5. The rule for every new chapter: its gate comes with such a step.

Not part of it: a walk of the whole campaign in order (TLS-299, proposed, waits for the direction) and the shape of maps (agents/orchestrator/map_check.py).

The owner chooses when: now, with today's gates (my pick: the steps are the pattern every chapter copies); with the first chapter of the chosen direction; or not, and players find such faults, which costs tokens and tries one path a game. Cost: one coder ticket at the upper end of normal (about ten gates), and one scratch build for each acceptance case below; the check grows by the steps' time with one type, which nobody has measured. Risk: a step that sets too much by hand proves nothing, so the reviewer reads each start state. Not side by side with: the proposals on old saves and on the updates check (tests/README.md).

### Accepted when
- The table of the 53 rows stands in the ticket.
- Gates whose flag was not held (Route 110, Fortree, Jagged Pass, Juan's door, and those of the table): on a scratch build without the line that sets the opening flag, the new step fails while the check's scenes of today pass; on today's game both pass.
- Gates whose flag was held (Route 119, Lilycove): on a scratch build in which the scene still sets its flag but the block stays (one lookout no longer hidden by the flag; the Wailmer tiles set whatever the flag says), the new step fails while the check's scenes of today pass.
- After save, reset and Continue in the League room the player stands in the same room with the same doors open; the step fails on a scratch build in which a door is shut again after the load.

## Each topic of design and story has one home before the campaign is rewritten
team: docs
priority: normal
size: normal
needs_owner: no
evidence: agents/work/ideas-1/audit/docs-for-the-design-phase.md, 'Said in two places' and finding 10; agents/work/ideas-1/campaign-brief.md, 'What must be rewritten at the least'; docs/STORY.md, line 104; agents/results/ideas-1/review-engineering.md
paths: docs/DESIGN.md, docs/STORY.md, docs/README.md

### What
About twelve topics are told in both docs/DESIGN.md and docs/STORY.md: the lost Gym fight, the advice before a Gym, no money lost, the one that beat you, the rival's heal, the exchange aides and the gift, the trials, the Totem Den, the quest log, the mentor's scenes, the early wild kinds, and the levels after Badge 8 and in the League. The auditor read both pages once and its checker confirmed the double telling. The one point where the audit found them apart (the guardian's lowest level in the trials) reads the same on both pages today: docs/STORY.md, line 104, names 25, 36 and 46. The project's rule is that a fact lives in one document. Every direction rewrites scenes: at the least 13 under A, 19 under B and 72 under C (campaign-brief.md), with new chapters on top. Those are counts of scenes, not of these twelve topics; that the topics are among what gets rewritten is my judgement, and nobody counted it. Each such change would be written twice, by writers who work side by side. Seven untrue lines of these pages were put right on Dec 31 (DOC-056); that double telling makes more of them is my reading, not a count.

### Expected outcome
A writer of a chapter changes a rule or a number in one place, and the other page points there.

### Proposed change
docs/README.md says which page owns what: DESIGN.md the rules and the numbers, STORY.md the order of the scenes and who says what. In each of the twelve topics the page that does not own it keeps one sentence and a link. Best done after the owner has picked the direction and before the first chapter's documents. Cost: one doc-keeper and a reviewer. Risk: a reader of STORY.md alone no longer sees a number; the link is the answer. The other way, to leave both and compare them after each change, costs a reviewer's time with every chapter. Not side by side with: the proposal on the base (docs/README.md).

### Accepted when
- For each of the twelve topics a search finds its numbers and its rule on one of the two pages only. Today the search finds them on both, so the test fails without the change.
- `python3 tests/docs_check.py`: no missing path, no stale command.

## From the next version's release on, a check refuses a change that moves a number a saved game holds
team: bugs
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/bugs-engine-room.md, finding 7 and part 3; agents/work/ideas-1/checks.md, its part on that paper; tests/unit/save.c (four tests of sizes); app/include/global.h, line 1134; app/src/overworld.c, lines 617 to 619; agents/work/ideas-1/research/bugs-engine.md, line 49 and row 2; agents/results/ideas-1/review-engineering.md
paths: tests/save_numbers_check.py, tests/save_numbers.tsv, agents/config/test-routing.yaml, tests/README.md, docs/WORKFLOWS.md

### What
The save test compares four sizes. A flag, a variable, a trainer or a quest that gets a new number keeps every size and passes; so does a map put into the middle of its group. The save then wakes in another room or with other flags set (the audit; its checker confirmed it and corrected one point: a raised trainer limit does change a size and is caught). The review added a number the audit had not named: the save also keeps the number of the map's layout and reads the layout by it (app/include/global.h, line 1134; app/src/overworld.c, line 619), so a layout put into the middle of the list moves saved places too. A save also holds species, items and moves, in every Pokémon and in the Bag.

While the next version is being made this does no harm, because it starts as a new game. From its release on every fix is loaded with saves from the middle of a campaign that is much longer than today's under A, B and C alike. It is the same for all 18 types.

Other hacks: Pokémon Super Emerald by LiderMorti00 puts its new flags and trainers in a range at the end of the first save block, so older saves keep their layout (the researcher's reading of https://raw.githubusercontent.com/LiderMorti00/SuperEmerald/HEAD/include/constants/flags.h; one maker). That a zero should mean 'not yet' is the researcher's own lesson, not a maker's rule. The first version of this proposal credited both to Pokémon World; its pages hold no such rule (the reviewer fetched them). No project was found that holds the rule by a check.

### Expected outcome
A change that would move a number a save holds is refused on the machine of whoever made it, before it reaches a player's save.

### Proposed change
A check only; the game does not change. On the day the next version is released a list is stored: every name with its number, for flags, variables, trainer ids, quest ids, map groups and maps, layouts, species, items and moves. From then on a quick script compares the game's files with the list. Its rule, corrected by the review:
- every name on the list keeps its number;
- a number that was free on that day may be given a name (this is how a new flag is made here: an unused one is renamed, and 279 lasting flags are unused by the audit's count);
- a number that had a name is never given another, also after its name is gone: the list keeps it as retired.
So adding passes, in a free slot or at the end; moving and using twice fail. Out of the check: the four sizes (the save test holds them) and the inside of packed fields such as the Bag's pockets, the PC, mail and secret bases, which the audit did not reach.

It is a new check, and it gets a row in the push gate's table, so it will refuse other people's changes. That needs the owner's yes. The owner chooses: a rule kept by hand in the documents, as the one maker above does it (the usual practice as far as the research goes); the check in the push gate from the release day on (the best fit, my pick: it costs seconds and no build, and a rule kept by hand fails silently); or no rule, and an update that must move a number starts as a new game again and says so with the mark of the old-save proposal.

Built for the release, not before the chapters, because until then the numbers may still be laid out anew. The two file names are my suggestion. Cost: one coder ticket. Risk: the list must be renewed on purpose when a later version again starts as a new game, and the check's text says so. Not side by side with: the proposals on old saves and on gates (tests/README.md).

Not part of it, because it is not shown here: Pokémon World saw a stray sprite on Continue after a map gained a person (https://github.com/evilchinesefood/PKMN-World/issues/1044). The researcher read that our code keeps the old list in the same way; it was not tested.

### Accepted when
- On scratch copies the check fails for each of: two flags that swap numbers; a trainer id that gets a new number; a map put into the middle of a group; a layout put into the middle of the list; a retired number given a new name.
- It passes for each of: an unused flag renamed; a map added at the end of a group; a layout added at the end.
- `python3 agents/orchestrator/pre_push.py --list` names the check for a change to the flags' file.

## What a player finds beside the next version: a word on saves, what is new, pictures, and how much reference
team: docs
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/research/docs-for-players-and-makers.md, parts 2 to 4; agents/work/ideas-1/checks.md, its part on that paper; README.md, lines 6 and 36 to 44; showcase/showcase_data.py, lines 5 to 14; docs/WORKFLOWS.md, 'Showcase'; agents/results/ideas-1/review-engineering.md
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

### Accepted when
- A search of the README finds the word on saves at the download steps, in the words of the game's message (the old-save proposal). Today it finds none.
- Three or more separate pictures come from the released build and were looked at.
- Option 2: the script, run on the release's files, writes the stored data file again without a difference, for all 18 types at once; and a comparison by script of each type's Gym teams in that file with the print of `agents/sim/boss_teams.py` for the type lists no difference that is not explained (the orchestrator runs the prints; no tokens).
- `python3 tests/docs_check.py` is clean.

## Our copy of the base stands shortly before its release 1.18.1: the documents say so, the missing fixes are listed, and the owner chooses whether to move to the tag
team: bugs
priority: low
size: normal
needs_owner: yes
evidence: app/include/constants/expansion.h, lines 5 to 11; CLAUDE.md, line 3; README.md, line 57; docs/ARCHITECTURE.md, line 21; app/README.md, line 4; docs/README.md, line 40; app/src/monotype/data/wild_lists.h, line 128; agents/work/ideas-1/research/bugs-engine.md, part 6 and row 12; agents/results/ideas-1/review-engineering.md
paths: CLAUDE.md, README.md, docs/ARCHITECTURE.md, app/README.md, docs/README.md, app/include/constants/expansion.h, app/src/, app/include/, app/data/, tests/unit/

### What
Five documents say the game stands on pokeemerald-expansion 1.18.1, frozen there. The first version of this proposal said, with the round's checker, that no tag 1.18.1 exists upstream. That is wrong, and I looked it up on Dec 31: the base's repository (https://github.com/rh-hideout/pokeemerald-expansion) lists the tags expansion/1.18.0 and expansion/1.18.1, and the version file at the tag reads 1.18.1, tagged release TRUE. Ours reads 1.18.1, tagged release FALSE. So our copy is a state on the way from 1.18.0 to the release, not the release. The reviewer dates the tag's commit to Dec 31; I could not read the day myself.

How far apart they are, by the reviewer's comparison of the files that changed between the two tags: 12 files in app/ are the same as the release, 12 are still as in 1.18.0, and 37 differ from both (the hack's own edits, or part of the changes). Which fixes sit in which file was not worked out. The release's list of changes (https://raw.githubusercontent.com/rh-hideout/pokeemerald-expansion/expansion/1.18.1/docs/changelogs/1.18.x/1.18.1.md) names 52 fixes: 32 of battles, 10 of the overworld, 5 general, 2 of Pokémon, 2 of the test runner and 1 of sprites; and 17 entries marked as changed (my count of the page; the reviewer's count of the fixes is the same).

One fix is known to be missing here: Palafin does not change form after a switch by hand (https://github.com/rh-hideout/pokeemerald-expansion/pull/11312/files). It touches Water runs: Finizen is in Water's wild list and in the exchange list. Whether the fault shows in this game was not tested. A fault of the base is met by whichever type holds or faces the Pokémon or the move, under A, B and C alike, and more often in a longer game.

### Expected outcome
The documents say exactly which state of the base the game holds, the owner sees one list of what the release has and our copy lacks, and the choice between staying and moving is made once, before the next version is built.

### Proposed change
First, reading only, for every option: each entry of the release's list, fixed or changed, is compared with our code and gets a row: here or not (file and line), what it touches, and whether a player or a foe can use it in this game. Cost: one reader.

Then the owner chooses one of three.
1. Stay (what the project's rule says today): nothing is taken, and the five documents name the exact state in place of 1.18.1. Cost: a few lines. Risk: the faults of the list stay in a longer game.
2. Take single fixes: each fix that touches anything a player or a foe can use, with the base's own test for it. Risk: a fix that leans on other changes of the base; the list says so for each entry.
3. Move to the release (the base's own advice at the head of its list, and my pick): our copy becomes 1.18.1 with the hack's edits on top. It makes the five documents true as they stand, and it takes a tested whole instead of parts picked by hand. Cost: the 37 files that differ are joined by hand, and every check runs again. Risk: the 17 changed entries may change how a fight goes, and the stored simulator tables were measured on today's code; the balance team says whether they are measured again for the new League anyway. Best done at the start of the building of the next version and before any new table is measured.

Not side by side with: the proposals on old saves and on player documents (README.md), the proposal on one home (docs/README.md), and, under options 2 and 3, any ticket that changes the game's code.

### Accepted when
- The list has a row for every fixed and every changed entry.
- Option 1: a search finds 1.18.1 in no document without the words that say it is a state before the release. Today it finds five such lines.
- Option 2: for each fix taken, the base's own test fails before the change and passes after it, and the unit tests pass.
- Option 3: the version file reads tagged release TRUE; a comparison by script of every file the release changed finds none left as in 1.18.0, and none that differs from the release except by the hack's own lines; the base's test for Palafin passes (that it fails today is to be shown first, since nobody ran it); the unit tests, the smoke test and the story check pass.

## The inner rooms of Terra Cave and Marine Cave are washed out: walls and floor are hard to tell apart
team: bugs
priority: low
size: small
seen: 2
needs_owner: yes
evidence: agents/saved_runs/fire-average-1-r4s/bugs.md, line 18 (bug-18.png); agents/saved_runs/ground-average-2-r4s/bugs.md, line 15 (bug-15.png); app/data/maps/MarineCave_End/map.json, lines 9 and 10; app/data/maps/TerraCave_End/map.json, lines 9 and 10; app/src/overworld.c, line 1781; agents/work/ideas-1/audit/bugs-engine-room.md, finding 10; agents/results/ideas-1/review-engineering.md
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

### Accepted when
- The four pictures were looked at by an inspector, who says whether ours and the plain game's differ.
- Option 1: a search of the known non-faults finds both rooms' fog. Today it finds no such line.
- Options 2 and 3: a picture of each inner room stands beside its entrance room, and the owner has said it reads as a cave. A measure goes with it: the difference in brightness between a wall cell and a floor cell of the picture, taken on today's picture first; it counts only if today's picture fails the bound that the new one passes. The story check's scene in each room still plays.
