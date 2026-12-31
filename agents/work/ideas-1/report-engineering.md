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
