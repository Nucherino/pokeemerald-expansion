# The engineering lead, round ideas-1: bugs and docs

## A saved game of version 1.0 is told that the next version starts anew, instead of being loaded wrongly
team: bugs
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/bugs-engine-room.md, part 1 "Trainer ids" and finding 1; agents/work/ideas-1/campaign-facts.md, lines 151 and 169; agents/work/ideas-1/research/bugs-engine.md, part 2; agents/work/ideas-1/research/docs-for-players-and-makers.md, part 2; agents/work/ideas-1/checks.md, "What every lead should know first"
paths: app/src/save.c, app/include/global.h, README.md

### What
The owner chose on Dec 31 that the next version starts as a new game, and under each of the directions A, B and C the trainer limit goes up (campaign-facts.md, line 151). Nothing in the game knows which version wrote a save: one researcher searched app/ for a version number and found none. When the limit goes up, every flag behind the trainer flags moves, the Badges among them, and everything behind the flag array shifts (the audit worked this out from the layout and a checker confirmed the reading; no old save was loaded). So a player who carries the save file of version 1.0 over and presses Continue would get a game with wrong Badges and wrong story state, and no word why. How many people hold such a save is not known.

What other hacks do: Pokémon World by evilchinesefood (https://github.com/evilchinesefood/PKMN-World/releases) converted old saves for several releases and since its version 1.8 refuses them with a message in the main menu; its release rules (https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/RELEASING.md) put a change of the save at the head of the notes and keep the last state of the old format for download. That is one maker's own account. Crossroads by eonlynx (https://github.com/eonlynx/pokecrossroads) and ProjectDitto by Sasb-Industries (https://github.com/Sasb-Industries/ProjectDitto/pull/4) say on their pages that old saves do not work. What players say: four single remarks, all seen through search; they show that players ask, not what they prefer. The owner's own research paper (not checked by a second agent) counts a save that cannot be trusted among the reasons to leave a hack for good: isolated reports, grave where it happens.

It is the same for all 18 types. It touches the tools: the start save that the smoke test, the simulator and the players' launcher use is a save of version 1.0 (agents/work/ideas-1/audit/tools-making-a-chapter.md, finding 2) and must be made anew once the layout changes, whichever option is taken.

### Expected outcome
Nobody plays the next version on a misread save. A player with an old save reads in one text box that this version starts a new game and that the old save belongs to version 1.0, and the old file is not written over without the player's word.

### Proposed change
The owner chooses one of three.

1. Words outside the game only (the usual practice, three projects above). The README and the release notes begin with: start a new game; version 1.0 stays for download so a game can be finished. Cost: a few lines. Risk: who does not read them meets the wrong game.
2. The game says it too (the best fit, my pick). Every save of the next version carries a version number in the third save block, which is almost empty (4 of 1,624 bytes used) and moves nothing. A save without the number gets no Continue and one message; New Game asks before it writes over the old file. The words of option 1 come with it. Cost: one coder ticket of normal size and one text box. Risk: a number read wrongly would lock out a good save, so the test covers both cases. The audit read that an old save holds zeros in that block; this was not tested and is the first thing to show.
3. Convert the old save at load (pret's guide by tustin2121: https://github.com/pret/pokeemerald/wiki/How-to-Support-Savefile-Backwards-Compatibility). The player keeps team and Badges. It costs most: a table for every moved number; the guide itself does not carry over the state of a map; a save that stands past the place of a new chapter has none of its flags. It goes against the choice of Dec 31 and is named so that the three stand side by side.

Option 2 is the only one in which a player who reads nothing is still told, and it costs one ticket. First must happen: nothing for the number; the message's words come from the text team; the tools get a start save of the new layout.

### Accepted when
- A stored save of version 1.0 gets the message and no Continue; a save written by the new build continues. A unit test or a step of a play check shows both.
- A picture of the message was looked at.
- The README says the same in the same words.

## The gates of the main road open in the story check from the state a player really has
team: bugs
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/bugs-engine-room.md, part 3 and finding 8; agents/work/ideas-1/checks.md, its part on that paper and on research/bugs-engine.md; agents/work/ideas-1/research/bugs-engine.md, part 3; agents/work/ideas-1/research/owner-retention-and-two-hoenn-hacks.md, parts 1.7 and 3.7; tests/README.md, the row of story_check.py
paths: tests/play/story_check.py

### What
What today's checks hold against a dead end: the League gate, two doors of Petalburg Gym, the dock, the sealed chamber, lost boss fights and the credits with a whole save. What they do not hold: the road blocks on Route 110 and Route 119, the sea east of Lilycove and Juan's door. The story check holds every Badge, wins with a Lv91 legendary, sets the state of each scene by hand and warps there; the unit test of Next Step sets its 81 stages by hand. A door that waits for a flag which nothing on the way sets would pass every check, and the first to find it would be a player, as a place where the game does not go on. The audit read both files in part.

Other projects: the scripted run of Pokémon World by evilchinesefood (https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/test/overworld/world-playthrough/README.md) led to a review that named eleven blockers in one region (https://github.com/evilchinesefood/PKMN-World/pull/358), among them a League door nobody could reach and a save in a cleared Elite Four room whose doors were shut again. That is one maker's own account; the round's checker corrected the counts the research paper gave for the run. The owner's own research paper (not checked by a second agent) names a Gym softlock and a route blocked by grunts in the launch reports of Emerald EX, a few voices.

Each direction moves or adds gates: A the fewest, C the most. The gates are the same for every type, so the steps can run with one type.

### Expected outcome
A gate that cannot open, or a save made at a bad moment that cannot go on, fails a check before a player meets it.

### Proposed change
No new tool: steps in the story check that exists.
- Four steps, one for each gate named above: start without the flag that opens it, do what the player does there (a fight may be forced, as the check does today), then walk through.
- One step that saves, resets and continues in a League room between two members, and compares the doors.
- The rule for every new chapter: its gate comes with such a step, started from the real state.

Not part of it: a walk of the whole campaign (TLS-299, proposed, waits for the direction) and the shape of maps (agents/orchestrator/map_check.py).

The owner chooses when: now, with the four gates of today (my pick: the steps are the pattern every chapter copies); with the first chapter of the chosen direction; or not, and players find such faults, which costs tokens and tries one path a game. Cost: one coder ticket of normal size; the story check grows by some minutes if the steps run with one type (97 to 145 minutes today for the whole check on one machine). Risk: a step that sets too much by hand proves nothing, so the reviewer looks at each start state.

### Accepted when
- Each of the four steps fails on a scratch copy in which the line that sets the opening flag was taken out, and passes on today's game.
- After save, reset and Continue the player stands in the same room with the same doors open.

## The inner rooms of Terra Cave and Marine Cave are washed out: walls and floor are hard to tell apart
team: bugs
priority: normal
size: small
seen: 2
needs_owner: yes
evidence: agents/saved_runs/fire-average-1-r4s/bugs.md, line 18 (bug-18.png); agents/saved_runs/ground-average-2-r4s/bugs.md, line 15 (bug-15.png); agents/work/ideas-1/audit/bugs-engine-room.md, finding 10; agents/work/ideas-1/research/bugs-engine.md, part 7
paths: app/data/maps/MarineCave_End/map.json, app/data/maps/TerraCave_End/map.json

### What
Two of 126 games of round 4 reported that the last room of each storm cave is pale cream to near white under an overlay, "like snow or sand dunes"; the entrance rooms look right. The auditor looked at one of the pictures and agrees. Both maps are set to the weather "horizontal fog". Nobody knows whether the plain base game looks the same or whether the hack's colours by time of day cause it. The research found no report from another project; one project suspects, without proof, how fog mixes colours by day. Today every run passes one of these rooms on the way to the League, and the rooms stay in the game under A, B and C, whatever happens in them. It does not depend on the type, except for which of the two caves a type enters.

### Expected outcome
The room reads as a cave: an inspector tells wall from floor in a picture of each room.

### Proposed change
First a pair of pictures, with no tokens beyond one inspector: the same room in the base game and in ours, at a day and a night hour. Then:
- If ours differs from the base, it is a fault of the hack and is put right as one.
- If the base looks the same, the owner chooses: leave it and enter it in the list of known non-faults (the usual practice); a weather that keeps the storm's mood and shows the walls (my pick, shown as a picture first); or no weather in the two rooms.

Cost: one small ticket. Risk: the fog may be part of the scene with the legendary, so the picture is taken with the scene running.

### Accepted when
- An inspector tells wall from floor in a picture of each of the two rooms, by day and by night.
- The scene with the legendary still plays (the story check's step for it).

## From the next version's release on, an update cannot quietly move what a save holds
team: bugs
priority: normal
size: normal
needs_owner: no
evidence: agents/work/ideas-1/audit/bugs-engine-room.md, finding 7 and part 3; agents/work/ideas-1/checks.md, its part on that paper; agents/work/ideas-1/research/bugs-engine.md, part 2, "Saves that load and are still wrong"
paths: tests/unit/save.c

### What
The save test compares four sizes. A flag, a variable or a quest that gets a new number, or a map put into the middle of its group, keeps every size and passes; the save then wakes in another room or with other flags set (the audit; the checker confirmed it and corrected one point: a raised trainer limit does change a size and is caught). While the next version is being made this does no harm, because it starts as a new game. From its release on every fix is loaded with saves from the middle of a campaign that is much longer than today's under A, B and C alike. Pokémon World's rule after such faults is to add only at the end and to let a zero mean "not yet" (one maker; https://github.com/evilchinesefood/PKMN-World/releases). It is the same for all 18 types.

### Expected outcome
A change that would move a number a save holds fails the unit tests on the machine of whoever made it.

### Proposed change
A test only; the game does not change. On the day the next version is released, a unit test holds the numbers a save keeps as they stand that day: flags, variables, quest ids, map groups and maps. Adding at the end passes; a change in the middle fails. Built for the release, not before the chapters, because until then the numbers may still be laid out anew. Cost: one coder ticket. Risk: the list must be renewed on purpose when a later version again starts as a new game, and the test's text says so.

Not part of it, because it is not shown here: Pokémon World saw a stray sprite on Continue after a map gained a person (https://github.com/evilchinesefood/PKMN-World/issues/1044, 26 maps). The researcher read that our code keeps the old list in the same way; it was not tested.

### Accepted when
- On a scratch branch the test fails with a flag put into the middle of its range and with a map put into the middle of a group, and passes when either is added at the end.

## Each topic of design and story has one home before the campaign is rewritten
team: docs
priority: normal
size: normal
needs_owner: no
evidence: agents/work/ideas-1/audit/docs-for-the-design-phase.md, "Said in two places" and finding 10; agents/work/ideas-1/campaign-brief.md, "What must be rewritten at the least"
paths: docs/DESIGN.md, docs/STORY.md, docs/README.md

### What
About twelve topics are told in both docs/DESIGN.md and docs/STORY.md: the lost Gym fight, the advice before a Gym, no money lost, the one that beat you, the rival's heal, the exchange aides and the gift, the trials, the Totem Den, the quest log, the mentor's scenes, the early wild kinds, and the levels after Badge 8 and in the League. The auditor read both pages once; they agree today. The project's rule is that a fact lives in one document. Every direction changes these topics: at the least 13 scenes under A, 19 under B and 72 under C, with new chapters on top. Each change would be written twice, by writers who work side by side. Seven untrue lines of these pages were put right on Dec 31 (DOC-056); that double telling makes more of them is my reading, not a count.

### Expected outcome
A writer of a chapter changes a rule or a number in one place, and the other page points there.

### Proposed change
docs/README.md says which page owns what: DESIGN.md the rules and the numbers, STORY.md the order of the scenes and who says what. In each of the twelve topics the page that does not own it keeps one sentence and a link. Best done after the owner has picked the direction and before the first chapter's documents. Cost: one doc-keeper and a reviewer. Risk: a reader of STORY.md alone no longer sees a number; the link is the answer. The other way, to leave both and compare them after each change, costs a reviewer's time with every chapter.

### Accepted when
- For each of the twelve topics a search finds its numbers and its rule on one of the two pages only.
- `python3 tests/docs_check.py`: no missing path, no stale command.

## What a player finds beside the next version: a word on saves, what is new, pictures, and how much reference
team: docs
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/research/docs-for-players-and-makers.md, parts 2 to 4 and rows 3, 5, 6 and 7; agents/work/ideas-1/checks.md, its part on that paper; agents/work/ideas-1/research/owner-retention-and-two-hoenn-hacks.md, part 2.3 and row P1.1; README.md, line 42
paths: README.md

### What
The README has a one-line pitch, one picture put together from six menu screens, the features and the patch steps. Next to four projects' pages it lacks: a word on saves, a list of what is new, separate pictures, a browser patcher by name and what a white screen means (a wrong base ROM). Hackdex asks for three or more pictures from the emulator, the strongest first (https://www.hackdex.app/faq, read directly); PokéCommunity's rules, read through search only, do not count battle, Pokédex and stat screens. Polished Crystal by Rangi42 (https://github.com/Rangi42/polishedcrystal) puts its save warning where the download is; Emerald Legacy by cRz-Shadows (https://github.com/cRz-Shadows/Pokemon_Emerald_Legacy) publishes sheets of encounters and trainers. These are makers' choices. From players there are two voices: one poster finds a hack's documents hard to find and wants everything inside the game (https://www.smogon.com/forums/threads/unpopular-opinions.3530232/page-480); one comment found a document that no longer matched its game (https://gbatemp.net/threads/pokemon-divine-sword-blessed-shield-version-1-1-major-update-exp-candies-return.590250/). The owner's own research paper (not checked by a second agent) advises publishing boss rules and where key Pokémon are found, so that preparing rests on knowledge. Nothing measures what players read.

In this hack the wild lists and the bosses' teams differ by type, so a sheet written by hand would be 18 sheets, and it would drift with every chapter of A, B or C.

### Expected outcome
A player of version 1.0 knows before the download what happens to the save and what is new; a new player sees the game in three pictures; and the owner has chosen how much reference stands outside the game.

### Proposed change
The owner chooses one of three; the wording is public and each text needs the owner's yes.

1. The README alone (the usual practice): the word on saves at the download, a short "What is new", three or more separate pictures of the released build with the type choice first, one browser patcher by name, the white screen line. No other page.
2. The README and one page for each type, written by a script from the game's files, behind a link marked as spoiling (the best fit, my pick): where each Pokémon of the type is found by Badge, and what each boss fields against the type. The script is new, so the owner says whether it falls under the pause on tools; I count it as a page for players. The balance team says first whether exact teams may be published, because the win targets measure first tries.
3. Everything inside the game: the mentor, DexNav and the Quest log carry all reference, and the README carries only the word on saves and says where to look in the game. It answers the one poster who wants no browser; it leaves a player with no page to plan a type from before starting.

Cost: option 1 one doc-keeper and the pictures; option 2 also one coder ticket; option 3 the least. All of it is written at the release, with pictures of that build. Where the hack is listed is a question of its own for the owner (the places' rules on work made by AI).

### Accepted when
- Every sentence of the word on saves is true of the released build (the test of the old-save proposal shows it).
- The pictures come from the released build and were looked at.
- Option 2: the page of one type was compared by hand with the game's wild list and with the print of `agents/sim/boss_teams.py` for that type.
- `python3 tests/docs_check.py` is clean.

## The documents name the state of the base the game stands on, and the base's later battle fixes are listed against it
team: bugs
priority: low
size: small
needs_owner: yes
evidence: agents/work/ideas-1/research/bugs-engine.md, part 6 and row 12; agents/work/ideas-1/checks.md, its part on that paper; CLAUDE.md, line 3; README.md, line 57; docs/ARCHITECTURE.md, line 21; app/README.md, line 4; docs/README.md, line 40
paths: CLAUDE.md, README.md, docs/ARCHITECTURE.md, app/README.md, docs/README.md

### What
Five documents say the game stands on pokeemerald-expansion 1.18.1. The researcher read that our copy marks itself as untagged after 1.18.0, holds fixes merged on Dec 2 and Dec 9, and lacks at least one of Dec 30: Palafin does not change form after a switch by hand (https://github.com/rh-hideout/pokeemerald-expansion/pull/11312/files). The checker found that no tag 1.18.1 exists upstream; a list of about 40 battle fixes under that name stands on the base's main branch without a date (https://raw.githubusercontent.com/rh-hideout/pokeemerald-expansion/master/docs/changelogs/1.18.x/1.18.1.md). Four of its entries were compared with our code, by one reader. Whether the Palafin fault shows in this game was not tested, and no paper says which types can obtain Palafin. A battle fault of the base is met by whichever type holds the Pokémon or the move, under A, B and C alike, and more often in a longer game.

### Expected outcome
The documents say exactly which state of the base the game holds, and the owner sees one list of the base's later fixes with the Pokémon and moves each one touches.

### Proposed change
1. Reading only: each entry of the list is compared with our code; each missing fix is named with a file and line, the Pokémon or move it touches and whether a player can have it.
2. The five documents name the exact state in place of "1.18.1".
3. The owner chooses: take none, the base stays frozen (the usual practice for a hack on a frozen base); take only the fixes that touch a Pokémon or a move a player can have, each with the base's own test (my pick); or move to the tagged 1.18.1 once it exists, which runs every check again and brings risks of its own.

Cost: one reader for the list; one small ticket for each fix taken. Risk: a fix that leans on other changes of the base; the list says so for each entry.

### Accepted when
- The list names a file and line for every entry.
- For each fix taken, its test fails before the change and passes after it, and the unit tests pass.
- No document says 1.18.1 where that is not exact.
