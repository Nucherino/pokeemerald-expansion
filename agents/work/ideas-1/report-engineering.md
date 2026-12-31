# The engineering lead's report (round ideas-1, step proposals, Dec 31, 2026)

The agent's own words, as it handed them in with its proposals file ([`proposals-engineering.md`](proposals-engineering.md)).

## Report

ENGINEERING LEAD, round ideas-1. Seven proposals (five of bugs, two of docs), strongest first; nothing was built, run or written in the repository. The reviews' file is not in any evidence line yet: the orchestrator adds it before filing.

BUGS
1. Read: the engine audit, both answer papers, the engine research, checks.md and open.md (my teams' tables), the tools audit in part, the owner's paper in part (summary, 1.7, 1.8, 2.3, 3.7, 3.8, 6, 7.6). Searched open/ and archive/ for every proposal.
2. Much of what the audits asked for was built on Dec 31 already and is not proposed again: the map check (TLS-284), the level curve (TLS-285), tests on a changed map (TLS-289), BUG-020 and BUG-021 in work.
3. Saves, held today: four size tests and the bag test; the credits leave the save whole; a snapshot in mid-save does no damage (tests/README.md).
4. Saves, a player could still meet: a 1.0 save misread by the next version (proposal 1); a save moved by a later update (proposal 4); a save made in mid-story that cannot go on (proposal 2).
5. Warps and collisions, held since Dec 31: agents/orchestrator/map_check.py names doors to nowhere, edges that do not fit, people and items on walls, places nobody can walk to, for the maps a change names (I read the guide's sentence, not the script). Not held: boulders, turning gates, people a script moves, story flags; 7 warps outside their maps were taken for the base's own and never compared.
6. Softlocks, held: the League gate, two doors of Petalburg Gym, the dock, the sealed chamber, lost boss fights; the fleeing legendary once BUG-021 lands. Not held: Route 110, Route 119, the sea east of Lilycove, Juan's door, and the whole road in order (players only; TLS-299 is proposed and waits).
7. All seven hold under A, B and C by the brief's definitions and campaign-facts.md line 151 (the trainer limit goes up in each). The three direction papers were not among my papers.
8. Strength of the evidence: the save findings were worked out from the layout, no old save was loaded; other hacks' ways rest on one maker's own account (Pokémon World) and two project pages; players' views on broken saves on four single remarks seen through search.
9. Sheets for an inspector: bug-18.png of agents/saved_runs/fire-average-1-r4s and bug-15.png of agents/saved_runs/ground-average-2-r4s (MarineCave_End): can wall and floor be told apart? Then a pair of the same room from the base game and ours, at a day and a night hour, taken by the orchestrator when emulators are free.
10. No question for players: neither bugs nor docs reads a topic's answers.
11. Not proposed for want of a repeat (the brief asks for one, the round forbids emulators): 'X did not learn Y' after a Leader's TM (3 games) and five single reports of round 4. Their stored saves can be loaded later, no tokens.
12. The owner's paper was not checked by a second agent. I took one thing from it: distrust of a save is rare in its sample (isolated reports) but grave. No evening paper on hacks the owner named was in my list.
13. Needs the owner: the choice for proposal 1; a yes for a longer story check; the caves' look if it is the base's own; whether any later fix of the base is taken.
14. Next and cost: proposal 1 is one coder ticket of normal size plus a new start save for the tools; proposal 2 one coder ticket and some minutes more of story check if its steps run with one type; proposal 3 one inspector. No players, no simulation.

DOCS
1. Read: the docs audit, the docs research, their parts of checks.md and open.md.
2. The audit's main findings are closed: DOC-054 (one page where each thing is), DOC-055, DOC-056 (seven untrue lines), DOC-059, DOC-061. Two lines of docs/STORY.md that the audit had named read right today.
3. Left for the next chapter: twelve topics are told in both DESIGN.md and STORY.md, and every direction rewrites them (proposal 5).
4. Left for players: the README has no word on saves, no list of what is new, and one composite picture (proposal 6, three whole options).
5. Five documents call the base 1.18.1; the checker found no such tag upstream (proposal 7, with bugs).
6. Voices behind the player findings: documents hard to find, 1 poster; a document that had drifted, 1 comment; four makers' own choices of what to publish. Nothing measures what players read.
7. For the owner's own browser: the AI rules of the places where hacks are listed. PokéCommunity was read through search only and its pages disagree; Hackdex was read directly. It is one researcher's reading, not a moderator's.
8. No sheet for an inspector. If proposal 6 is taken: pictures of the released build, the type choice first.
9. Not reached: docs/ops, docs/learn, DESIGN.md's dated play figures; the open DOC tickets were read by title only.
10. Next and cost: proposal 5 is one doc-keeper and a reviewer once the direction is picked; proposal 6 comes at the release, and its option 2 adds one coder ticket for a script.

## What this owner team needs from another

- {"team": "tools", "from_team": "bugs", "what": "The start save that the smoke test, the simulator and the players' launcher use (agents/mcp/saves/route101-bag.sav) is a save of version 1.0 and is held fixed by the evidence check. Once the next version's save layout changes, and more so if old saves are refused, the tools need a start save of the new layout and a reviewed exception for the stored file. This blocks work on the game, so it does not fall under the pause on tool tickets."}
- {"team": "text", "from_team": "bugs", "what": "The words of the one text box a player with a version 1.0 save reads (the next version starts a new game; the old save belongs to version 1.0), and the same words for the README's line on saves."}
- {"team": "story", "from_team": "bugs", "what": "For each chapter of the chosen direction: which gate closes the road, what the player does to open it, and where inside the chapter a player can save. The story check's steps for gates and for save-and-continue are written from this."}
- {"team": "maps", "from_team": "bugs", "what": "Whether the last rooms of Terra Cave and Marine Cave keep their fog in the chosen direction, and a look at the pair of pictures (base game against ours) once the orchestrator has taken it."}
- {"team": "balance", "from_team": "docs", "what": "Whether a page for players may print the exact team each boss fields against a type, or only broad words: the win targets measure first tries, and a published team works like full advice."}
- {"team": "release", "from_team": "docs", "what": "Where the next version is to be listed, once the owner has said: it decides which pictures the README needs (Hackdex asks for three or more; PokéCommunity's rules, read through search only, do not count menu, battle and Pokédex screens)."}
- {"team": "bugs", "from_team": "bugs", "what": "From the engineering architect's answer to the three directions (answer-engineering.md): the new layout of the save for each direction, so that the version number of the old-save proposal has its place in it from the first build on."}

## Seen again (tickets that exist)

- {"ticket": "TLS-299", "evidence": "agents/work/ideas-1/audit/bugs-engine-room.md, finding 8 and part 3: no check walks the campaign in order, and four road blocks (Route 110, Route 119, the sea east of Lilycove, Juan's door) are held by none. agents/work/ideas-1/research/bugs-engine.md, part 3: one maker's scripted run led to eleven blockers named in one region. The ticket says itself that it cannot see story flags; my second proposal covers those by steps in the story check."}
- {"ticket": "TXT-034", "evidence": "agents/work/ideas-1/answers/doubtful-faults.md, part 3: app/data/maps/LilycoveCity/scripts.inc, line 732, 'a DRAGON-type POKéMON flying way up in the sky', is shown to every type and is not named in the ticket. The paper itself marks it doubtful (it may not mean Rayquaza), and the checker did not look at it."}

## For the owner

- What should a player meet who brings a version 1.0 save to the next version? (a) Only words in the README and the release notes: the usual practice. (b) The game also says it: no Continue for an old save, one message, and New Game asks before it writes over the old file: my pick, one coder ticket. (c) The old save is converted: the dearest, and it goes against your choice of Dec 31.
- May the story check get five more steps (the four gates of the main road opened from a real state, and one save-and-continue in a League room), though the check gets some minutes longer? (a) Now, with today's four gates: my pick. (b) With the first chapter of the direction you choose. (c) Not: players find such faults, which costs tokens.
- The last rooms of Terra Cave and Marine Cave look washed out in two games' reports. If the pair of pictures shows that the base game looks the same: (a) leave it and note it as the base's own; (b) a weather that keeps the mood and shows the walls, shown to you as a picture first: my pick; (c) no weather in the two rooms?
- How much should stand beside the game for players? (a) The README alone: a word on saves, what is new, three pictures, a patcher by name. (b) That, and one page for each type written by a script from the game's files, behind a link marked as spoiling: my pick; it needs a small new script, so you say whether the pause on tools covers it. (c) Everything inside the game, and the README only says where to look.
- The base project has about 40 battle fixes newer than our copy; one of them (Palafin does not change form after a switch by hand) is known to be missing here, and the rest was not compared. After a list is made: (a) take none, the base stays frozen; (b) take only the fixes that touch a Pokémon or a move a player can have: my pick; (c) move to the base's next tagged version when it exists?
- Where may the next version be shown? One researcher reads PokéCommunity's rules (seen through search only, and its pages disagree) as barring work written by AI, and Hackdex's (read directly) as taking it with a disclosure form. (a) GitHub and Hackdex with the form. (b) Ask PokéCommunity's moderators first, after you have read their thread yourself. (c) GitHub and the showcase only. Nothing is posted anywhere without your word.

## Not reached

- The three campaign direction papers (A, B, C) were not among my papers: that each proposal holds under all three is judged from the campaign brief's definitions and from campaign-facts.md, line 151.
- The owner's research paper: read were its summary and parts 1.7, 1.8, 2.3, 3.7, 3.8, 6 and 7.6; not read were parts 2.1, 2.2, 3.1 to 3.6, 4, 5, 7.1 to 7.5, 8 and 9. No evening paper on hacks the owner named was in my list of papers.
- The tools audit (audit/tools-making-a-chapter.md): read were its head, the table of limits, what is covered and the table of findings; its six walk-throughs only in part. No tool proposal was written, by the owner's rule of Dec 31.
- Round 4's reports without a ticket were not proposed, because the brief asks for a repeat first and this round starts no emulator: 'X did not learn Y' after a Leader hands over a TM (3 games); one report each of a sealed room in Mossdeep Gym, white dots in the Magma Hideout, an odd water tile on Route 107, a leftover box in the Pokédex list and Alolan Diglett shown in its Kanto form. The audit read 28 of the 103 reports in full and the rest as first lines. The orchestrator can load the reports' stored saves when emulators are free, without tokens.
- Whether Archie's last Pokémon still stood in the two Seafloor Cavern reports: one replay of the stored state of fairy-average-0-r4f would settle it.
- Whether a save made on a map that later gains a person shows a stray sprite in this game, as one other project saw: it needs two builds and was left out of the proposal on updates.
- Whether an old save really holds zeros in the third save block, on which the old-save message rests: read in the code by the auditor, not tested.
- Whether the story check continues from a save anywhere but after the credits: I read only its row in tests/README.md and the names of its steps.
- Whether Palafin misbehaves in this game, which types can obtain it, and the other 36 or so entries of the base's fix list.
- Docs: docs/ops, docs/learn, the dated play figures of docs/DESIGN.md (from before the boss changes of Dec 29), and whether a newcomer can do each kind of work from the page DOC-054 made. The open DOC tickets (038, 042, 044, 045, 047, 052) were read by title only.
- The path of each proposal's reviews is not in its evidence line yet: the reviews do not exist while the lead writes.

## After the review: the one correction (Dec 31, 2026, about 20:00 UTC)

A fresh agent on the same seat corrected the proposals file once by its review; [`proposals-engineering.md`](proposals-engineering.md) is now that corrected file, and the first version is the file's earlier state in the repository's history. Its words:

### Report

ENGINEERING LEAD, round ideas-1, the one correction after the review (Dec 31, 2026). Seven proposals come back, none taken out; every must-fix of the review is met and each was looked up before writing. Nothing was built, run, played or written in the repository; my only files are two downloads in my scratch folder.

BUGS
1. Looked up myself: tests/play/story_check.py (NEXT_STEP, next_step, its options), app/src/monotype/data/quests.h (all 53 rows of sStorySteps, compared with NEXT_STEP by a read-only script), the map files and scripts of the road blocks, app/src/main_menu.c, new_game.c, start_menu.c, overworld.c, global.h, save.h, tests/unit/save.c, the base's tags (git ls-remote), its version file and changelog at the tag, and the plain game's two cave maps at pret.
2. Old saves (changed): paths now name the menu, New Game, the save code, the tests and the README; the loss of the New Game+ record for a finished 1.0 save is said and a fourth option carries it over; the mark's place, the existing overwrite warning, the clock reset behind the empty status and save states are answered.
3. Gates (rewritten): Route 119 and the sea east of Lilycove have their flags held today; what is missing there is the walk through. Fortree's Kecleon, Route 110, Juan's door, the Jagged Pass door and four more are held in neither way. The list is derived from quests.h: 27 of 53 rows held by name, 26 not (8 arrival flags, 18 others). Each acceptance line now fails for something that passes today.
4. Updates check (changed): needs_owner is now yes with a plain question (it adds a check and a row of the push gate's table); the rule is every name keeps its value, a free number may be taken, none is used twice; trainer ids, layout ids, species, items and moves are in; the outside rule is credited to Super Emerald and the researcher.
5. Base (rewritten): the tag expansion/1.18.1 exists upstream (ls-remote: commit c64fd307; its version file says tagged TRUE, ours says 1.18.1 and FALSE). checks.md is wrong on this point and the research paper was right. Option 3 is now to move to the tag, and is my pick; the list covers all 52 Fixed and 17 Changed entries; Palafin is Water's.
6. Caves (changed, now last): the plain game has the same fog and map type in both rooms (fetched), and the time-of-day colours cannot reach an underground map (overworld.c, MapHasNaturalLight). So I expect the base's own look, put the owner's three choices first and now pick: leave it and note it. Day and night pictures are dropped.
7. For the orchestrator: checks.md needs two corrections (the tag exists; the reviewer read 438/438 and 406/406 on Pokémon World's page). The tag's commit day is the reviewer's reading: github.com refused my reader.
8. Sheets for an inspector: bug-18.png (agents/saved_runs/fire-average-1-r4s/shots) and bug-15.png (agents/saved_runs/ground-average-2-r4s/shots), both MarineCave_End: can wall and floor be told apart? Then, when emulators are free, one picture each of MarineCave_End and TerraCave_End in our game and in the plain game.
9. Tickets that must not be built side by side: old saves, player documents and base all edit README.md; old saves, gates and the updates check all edit tests/README.md; one home and base both edit docs/README.md; base under option 2 or 3 spans app/ and tests/unit/ and runs alone.
10. No question for players: bugs and docs read no topic's answers.
11. Next and cost: old saves one coder ticket (hard if the record is carried over); gates one coder ticket at the upper end of normal plus scratch builds; the base's list one reader. No players, no simulation.

DOCS
1. One home per topic (accepted, two wording points done): the scene counts are now said to be a judgement, not a count of topics. The reviewer's second point is already met: docs/STORY.md line 104 reads 'at least 25, 36 or 46' today, so no step 14 fix is in the ticket.
2. Player documents (changed): looking for the script's path I found that the showcase is already a guide for each of the 18 types, written by showcase/showcase_data.py from the game's tables, and that the README links no such guide. Option 2 now uses it: no new script, so the question about the pause on tools is gone. Paths are complete; all 18 types are compared by script.
3. Not looked at: the showcase page itself, whether it is shared with the public, and whether showcase/data.js is current. I read the script's head, its section in docs/WORKFLOWS.md and three lines of index.html.
4. The three Smogon posts are now three posts by three posters; no poster is named.
5. Every evidence line now names the review under the path it will have, agents/results/ideas-1/review-engineering.md; the orchestrator should check that the proposals tool accepts a path that does not exist yet.
6. Next and cost: one home is one doc-keeper and a reviewer after the direction is picked; player documents come at the release, one doc-keeper plus the pictures.

### Needs

- team: tools; from_team: bugs; what: The five stored saves under agents/mcp/saves/ (route101-bag, cable-car, league, victory-road, wally) are saves of version 1.0. Once the next version's save layout changes, and more so if old saves are refused, the tools need stored saves of the new layout and a reviewed exception for the stored files. One 1.0 save must stay as it is: it is the old save of the old-save proposal's test.
- team: text; from_team: bugs; what: The words of the one text box a player with a version 1.0 save reads (this version starts a new game; the old save belongs to version 1.0; the list of finished types is not carried over, unless the owner chooses that it is), and the same words for the README, with one line each on save states and on keeping a copy of the save file.
- team: story; from_team: bugs; what: For each chapter of the chosen direction: which gate closes the road, what the player does to open it, what stands in the way until then (people, tiles, a door's script), and where inside the chapter a player can save. The story check's steps for gates and for save-and-continue are written from this.
- team: bugs; from_team: bugs; what: From the engineering architect's answer to the three directions: the new layout of the save for each direction, with a place for the old-save mark that reads zero in every 1.0 save and that no later change moves; and, if the owner chooses to carry the New Game+ record over, the places of the finished types, the Pokédex, the play time and the trainer ID in a 1.0 save.
- team: balance; from_team: docs; what: Whether the exact team each boss fields may stand in public (the showcase's second part already holds each Gym's and League member's team with its swap pairs): the win targets measure first tries, and a published team works like full advice.
- team: balance; from_team: bugs; what: Whether the stored simulator tables would be measured again for the new League in any case. If so, moving the base to its release 1.18.1 before that measurement costs the tables nothing; if not, its 17 changed entries may make today's tables stale.
- team: maps; from_team: bugs; what: Whether the last rooms of Terra Cave and Marine Cave keep their fog in the chosen direction, and a look at the four pictures (our rooms and the plain game's) once the orchestrator has taken them.
- team: release; from_team: docs; what: Where the next version is to be listed, once the owner has said, and whether the showcase's guide is shared with the public today: it decides which pictures the README needs and whether the README may link the guide.

### Seen again

- ticket: TLS-299; evidence: Named in the lead's first report already; new here, from agents/work/ideas-1/review-engineering.md and my own lookup: of the 53 rows of sStorySteps (app/src/monotype/data/quests.h), 26 have no entry in NEXT_STEP of tests/play/story_check.py, among them Fortree's Kecleon (FLAG_RECEIVED_DEVON_SCOPE, FLAG_KECLEON_FLED_FORTREE), Route 110 (FLAG_DELIVERED_DEVON_GOODS) and Juan's door (FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE); for no gate does any check walk through after the flag is set. Counted by a read-only script that compares names.

### For the owner

- What should a player meet who brings a version 1.0 save to the next version? (a) Only words in the README and the release notes: the usual practice. (b) The game also says it: one message and no Continue for an old save; a player who finished types in 1.0 loses that list, and the message says so: my pick, one coder ticket. (c) As b, and the list of finished types (if the cost allows also the Pokédex, play time and trainer ID) is carried from the old save into the new game: a hard ticket, and it can only come with the release. (d) The whole old save is converted: the dearest, and against your choice of Dec 31.
- May the story check get steps that open each gate of the main road as a player does and then walk through it (about ten gates today, among them Fortree's Kecleon, Route 110 and Juan's door), and one save-and-continue in a League room, though the check gets longer? (a) Now, with today's gates: my pick. (b) With the first chapter of the direction you choose. (c) Not: players find such faults, which costs tokens.
- From the next release on, may a new quick check in the push gate refuse any change that moves a number a saved game holds (flags, variables, trainers, quests, maps, layouts, species, items, moves)? It will stop other people's changes until they are put right. (a) A rule in the documents only, kept by hand. (b) The check in the push gate from the release day on: my pick. (c) No rule: an update that must move a number starts as a new game again and says so.
- How much should stand beside the game for players? (a) The README alone: a word on saves, what is new, three pictures, a patcher by name. (b) That, and the README points to the showcase's guide for each type, its second part marked as spoiling: my pick; the guide exists and is written by a script, so nothing new is built. (c) Everything inside the game, and the README only says where to look. With b: may the exact boss teams stand in public?
- Our copy of the base is not its release 1.18.1 but a state shortly before it; the release exists since Dec 31 and holds 52 fixes, of which at least one (Palafin's form change, a Water Pokémon) is missing here. After a list of what is missing is made: (a) stay frozen and let the documents name the exact state; (b) take only the single fixes that touch something a player or a foe can use; (c) move to the release at the start of building the next version, which makes the documents true and runs every check again: my pick?
- The last rooms of Terra Cave and Marine Cave look washed out in two games' reports, and the plain game sets the same fog there. If the pictures show that ours looks like the plain game's: (a) leave it and note it as Emerald's own look: my pick; (b) another weather for the two rooms, shown to you as pictures first; (c) no weather in the two rooms?
- Carried over from the lead's first report and not looked up again: where may the next version be shown? (a) GitHub and Hackdex with its disclosure form. (b) Ask PokéCommunity's moderators first, after you have read their rules yourself. (c) GitHub and the showcase only. Nothing is posted anywhere without your word.

### Questions for players

- nothing

### Not reached

- Nothing was run: that today's story check fails when the Route 119 or Lilycove flag is no longer set is read from the code by the reviewer and by me.
- The 26 rows of the quest log's story steps that the story check's table does not name were found by comparing names with a script. Whether the seven of them that the check names elsewhere are set by hand or tested, and which scene hides Route 112's grunts, I did not read.
- The day of the base's tag 1.18.1 (Dec 31 by the reviewer): github.com refused my reader, so I confirmed only that the tag exists (git ls-remote) and what its version file and changelog say. Which of the 52 fixes our copy lacks, beyond Palafin's, is not worked out; the reviewer's count of files (12 same, 12 old, 37 different) was not repeated.
- The showcase: I read the head of showcase/showcase_data.py, its section in docs/WORKFLOWS.md and three lines of showcase/index.html. I did not open the page, and I do not know whether it is shared with the public, whether showcase/data.js is current, or how its boss teams compare with what agents/sim/boss_teams.py prints.
- That an old save holds zeros in the third save block beyond its first four bytes: read by the auditor and the reviewer; I did not find the clearing line in my own short look at app/src/save.c, and nobody tested it.
- My reading that the warning before writing over another game's file is reached only when a file is known to be there (app/src/start_menu.c) rests on three lines and was not followed through the whole function.
- Whether one type is enough for the gate steps at Juan's door, whose scene shows the type's legendary.
- campaign-facts.md, line 151 (the trainer limit goes up under A, B and C), and the three direction papers were not read by me; the reviewer did not check that claim either.
- The pages of Crossroads, ProjectDitto, Polished Crystal, Emerald Legacy and the gbatemp comment were not opened again by the reviewer or by me; the Smogon page and Pokémon World's pages rest on the reviewer's direct reading.
- Whether the proposals tool accepts an evidence path that does not exist yet (agents/results/ideas-1/review-engineering.md), and whether its size line takes a word for a hard ticket: I did not read the tool.
- The twelve doubled topics of DESIGN.md and STORY.md were not read again one by one; I looked up only the trials' line (docs/STORY.md, line 104).
- Round 4's reports without a ticket ('X did not learn Y' after a Leader's TM, and five single reports) stay unproposed for want of a repeat, as in the first report; TXT-034's new evidence from the first report was not looked at again and is not repeated under seen again.
