---
id: DOC-063
team: docs
owner_team: documentation
title: What a player finds beside the next version: a word on saves, what is new, pictures, and how much reference
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The engineering lead (bugs, docs), round ideas-1
evidence: agents/results/ideas-1/research/docs-for-players-and-makers.md, parts 2 to 4; agents/results/ideas-1/checks.md, its part on that paper; README.md, lines 6 and 36 to 44; showcase/showcase_data.py, lines 5 to 14; docs/WORKFLOWS.md, 'Showcase'; agents/results/ideas-1/review-engineering.md; agents/results/ideas-1/qa-balance-and-engineering.md
depends_on: -
paths: README.md, showcase/showcase_data.py, showcase/data.js, showcase/sprites.png, showcase/look.png, showcase/index.html
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
The README has a one-line pitch, one picture put together from six menu screens, the features and the patch steps. Next to four projects' pages it lacks: a word on saves, a list of what is new, separate pictures, a browser patcher by name and what a white screen means (a wrong base ROM). Hackdex asks for three or more pictures from the emulator, the strongest first (https://www.hackdex.app/faq, read directly by the researcher and the reviewer); PokéCommunity's rules, read through search only, do not count battle, Pokédex and stat screens. Polished Crystal by Rangi42 (https://github.com/Rangi42/polishedcrystal) puts its save warning where the download is; Emerald Legacy by cRz-Shadows (https://github.com/cRz-Shadows/Pokemon_Emerald_Legacy) publishes sheets of encounters and trainers. These are makers' choices. From players: three posts by three posters on one page of one thread (https://www.smogon.com/forums/threads/unpopular-opinions.3530232/page-480): one says a hack's documents can be hard to find, one complains of poor documents of what a hack changed, one wants all information inside the game. And one comment found a document that no longer matched its game (https://gbatemp.net/threads/pokemon-divine-sword-blessed-shield-version-1-1-major-update-exp-candies-return.590250/; the page refused the reviewer's reader). The owner's own research paper (not checked by a second agent) advises publishing boss rules and where key Pokémon are found. Nothing measures what players read.

In this hack the wild lists and the bosses' teams differ by type, so reference written by hand would be 18 sheets and would drift with every chapter. Looking for where such a script would live, I found that the reference already exists: the showcase is a guide for each of the 18 types, and its data is written by a script from the game's own tables (showcase/showcase_data.py: starters, wild picks by Badge, the legendary, each Gym's and League member's team with its swap pairs, the rival's and Wally's fights, the villains' teams, TMs by Badge). Its first part is free of spoilers; teams, places and levels are in its second (docs/WORKFLOWS.md). The README shows one picture from it and links no guide. I did not open the page, and I do not know whether it is shared with the public or whether its data is current.

## Expected outcome
A player of version 1.0 knows before the download what happens to the save and what is new; a new player sees the game in three pictures; and the owner has chosen how much reference stands outside the game.

## Proposed change
The owner chooses one of three; the wording is public and each text needs the owner's yes.

1. The README alone (the usual practice): the word on saves at the download, a short list of what is new, three or more separate pictures of the released build with the type choice first, one browser patcher by name, the white screen line. No other page.
2. The README and the showcase's guide (the best fit, my pick): as option 1, and the README points to the guide for each type, its second part marked as spoiling; the one-file copy for phones can lie beside the patch in the release. No new script: the data file is written anew from the release's files, and the script's lists get the bosses the chosen direction adds. The balance team says first whether the exact teams may stand in public, because the win targets measure first tries; the owner says whether the page is to be public at all.
3. Everything inside the game: the mentor, DexNav and the quest log carry all reference, and the README carries only the word on saves and says where to look in the game. It answers the one poster who wants no browser; it leaves a player with no page to plan a type from before starting.

Why option 2: it gives the reference for all 18 types from a script that exists, so it costs little and cannot drift by hand. Cost: option 1 one doc-keeper and the pictures; option 2 also a run of the script and a few lines of it for new bosses; option 3 the least. All of it is written at the release, with pictures of that build. Where the hack is listed is a question of its own for the owner. Not side by side with: the proposals on old saves and on the base (README.md).

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Both review must-fix points are put right (showcase files in paths; a script check for all 18). README facts hold; data.js is written without a date when no fight files are given, so 'without a difference' can be tested. needs_owner yes. Should-fix: the first acceptance line wants the words of the game's message, which does not exist if the owner picks option 1 of the old-save proposal; say so and order the two, as both write the README's word on saves. Tell the owner that the research paper found PokeCommunity bans AI art and writing (search only): that bears on where the hack can be listed and is not mentioned.

## Accepted when
- A search of the README finds the word on saves at the download steps, in the words of the game's message (the old-save proposal). Today it finds none.
- Three or more separate pictures come from the released build and were looked at.
- Option 2: the script, run on the release's files, writes the stored data file again without a difference, for all 18 types at once; and a comparison by script of each type's Gym teams in that file with the print of `agents/sim/boss_teams.py` for the type lists no difference that is not explained (the orchestrator runs the prints; no tokens).
- `python3 tests/docs_check.py` is clean.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-engineering.md.
