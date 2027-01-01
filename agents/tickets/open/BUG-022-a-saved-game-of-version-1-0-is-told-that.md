---
id: BUG-022
team: bugs
owner_team: engineering
title: A saved game of version 1.0 is told that the next version starts anew, instead of being loaded wrongly
status: proposed
resume: -
priority: high
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The engineering lead (bugs, docs), round ideas-1
evidence: agents/results/ideas-1/audit/bugs-engine-room.md, part 1 'Trainer ids' and findings 1 and 3; agents/results/ideas-1/campaign-facts.md, line 151; agents/results/ideas-1/research/bugs-engine.md, part 2; app/src/main_menu.c, lines 677 to 705; app/src/new_game.c, lines 170 to 213; app/src/start_menu.c, lines 1141 to 1143; app/data/scripts/monotype_story.inc, EventScript_BirchNewStudy; agents/results/ideas-1/review-engineering.md; agents/results/ideas-1/qa-balance-and-engineering.md
depends_on: -
paths: app/src/main_menu.c, app/src/new_game.c, app/src/save.c, app/include/save.h, app/include/global.h, tests/unit/save.c, tests/unit/monotype/, tests/play/smoke.py, tests/README.md, README.md
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
The owner chose on Dec 31 that the next version starts as a new game, and under each of the directions A, B and C the trainer limit goes up (campaign-facts.md, line 151; neither the reviewer nor I checked this in the direction papers). Nothing in the game knows which version wrote a save. When the limit goes up, every flag behind the trainer flags moves, the Badges among them, and everything behind the flag array shifts (worked out from the layout by the audit and confirmed by its checker; no old save was loaded). The main menu offers Continue whenever the save's sectors check out (app/src/main_menu.c, the switch on gSaveFileStatus: my reading, not tested), so a player who carries a 1.0 save over would continue a game with wrong Badges and wrong story state, and no word why. How many people hold such a save is not known.

What is lost when an old save gets no Continue, which the first version of this proposal did not say: New Game+ can only be started from inside a continued game (Birch's new study, after the credits) and carries over the finished types, the Pokédex, the play time and the trainer ID (app/src/new_game.c, lines 176 to 213). A player who finished one or more types in version 1.0 could not bring that record along. The direction asks to keep New Game+ unless a proposal addresses it: this one does, and asks the owner. The New Game+ system itself stays as it is.

A save state of an emulator is a second way in: a 1.0 state loaded into the new game passes no menu, so no check in the game can speak. Only words outside the game reach that player.

What other hacks do: Pokémon World by evilchinesefood (https://github.com/evilchinesefood/PKMN-World/releases) converted old saves for several releases and since its version 1.8 refuses them with a message in the main menu; its release rules (https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/RELEASING.md) put a change of the save at the head of the notes and warn that New Game erases the old save (both read directly by the reviewer). That is one maker's own account. Crossroads by eonlynx (https://github.com/eonlynx/pokecrossroads) and ProjectDitto by Sasb-Industries (https://github.com/Sasb-Industries/ProjectDitto/pull/4) say on their pages that old saves do not work (not opened again by the reviewer). The thread of Pokémon Super Emerald, seen through search, asks players to save in the game and to keep a copy of the save file before an update. What players say: four single remarks, all seen through search; they show that players ask, not what they prefer.

It is the same for all 18 types. It touches the tools: the five stored saves under agents/mcp/saves/ are of version 1.0 and must be made anew once the layout changes, whichever option is taken; one of them serves this proposal's test as the old save.

## Expected outcome
Nobody plays the next version on a misread save. A player with an old save reads in one text box that this version starts a new game and what is not carried over, and the old file is not written over without the player's word.

## Proposed change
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

## Accepted when
- A stored save of version 1.0 (one of agents/mcp/saves/) started in the new build shows the message and no Continue: a step of tests/play/smoke.py. On a build without the change the step fails, because Continue is offered.
- From there New Game, then the first save: the existing warning before writing over appears; after the save, Continue is offered and loads the new game.
- A unit test: a third block of zeros with only 1.0's first four bytes set reads as an old save; after New Game, and after New Game+, it reads as a new one. It fails without the change.
- A picture of the message was looked at.
- The README says the same in the same words, with the lines on save states and on keeping a copy.
- Option 3 only: a unit test builds the record at its 1.0 places and finds the finished types in the new game.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-engineering.md.
- 2027-01-01, the orchestrator: paths set to 'app/src/main_menu.c, app/src/new_game.c, app/src/save.c, app/include/save.h, app/include/global.h, tests/unit/save.c, tests/unit/monotype/, tests/play/smoke.py, tests/README.md, README.md' (it was 'app/src/main_menu.c, app/src/new_game.c, app/src/save.c, app/include/save.h, app/include/global.h, tests/unit/save.c, tests/unit/monotype.c, tests/play/smoke.py, tests/README.md, README.md').
