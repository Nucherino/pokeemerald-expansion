---
id: TLS-257
team: tools
owner_team: engineering
title: Story and Maps are teams, and a proposal round is run by owner team under its one lead
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: Note that I also added a map and story team, possibly switch around the teams from what you have set up. We can possibly combine a few teams like UI, sprites, maps, and animation under "Art" with 1 fable team lead and do the same to other teams if you believe it to be more efficient and better for communication. Adjust your orchestration tools now that you understand the follow up prompt to improve the game. [...] update the Claude.md and other files to work with this intention [The owner's message of Dec 31, 03:06 UTC, in part; it came with the owner's own draft of the prompt for the next session.]
size: normal
seen: 1
found_by: The orchestrator, Dec 31: what the owner's next round needs from the tools (the owner's message of Dec 31, 03:06 UTC, with the prompt for the next session)
evidence: the owner's message of Dec 31, 2026, 03:06 UTC, with the prompt for the next session (nine teams asked to audit, research and propose, two of them new: Story and Maps); `agents/tickets/ticket.py`, `TEAMS` and `LENS` (read Dec 31): nine teams, so a proposal with `team: story` or `team: maps` is refused; `agents/config/models.yaml`: four leads' seats already stand, one for each of the owner's teams, while `agents/teams/README.md`, "A round", starts one lead for one of the nine teams and rule 2 there allows one team at a time; `agents/orchestrator/tests/test_tickets.py` uses `story` as its example of a name that is no team
depends_on: -
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, .claude/agents/team-lead.md, .claude/agents/analyst.md, .claude/agents/artist.md, agents/tickets/README.md, agents/teams/README.md, agents/teams/story.md, agents/teams/maps.md, agents/teams/research.md, agents/work/README.md, agents/README.md, docs/team-setup.html, docs/team-setup.png, docs/ops/reference/teams.md, docs/ops/reference/ticket-states.md, docs/ops/reference/seats-and-models.md
assignee: coder-217
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets test_reference test_check_config; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
The owner's next round asks every team to audit its side of the game, research other hacks and propose, with
two teams that do not exist yet: Story and Maps. The ticket tool knows nine teams and refuses the two names,
so their proposals could only be filed under another team's name. The teams' guide starts one lead for one of
the nine teams and allows one team at a time, while the seats in force already hold one lead for each of the
owner's four teams. No guide says what a team's researcher may read on the web, how a source or a piece of
art from outside is recorded, or where a running round keeps papers that still change: a file under
`agents/results/` may not change once it is on `dev`.

## Expected outcome
`story` (ids `STY-...`, owner team `player-experience`) and `maps` (ids `MAP-...`, owner team `art`) are
teams of the ticket tool like the other nine, each with a brief. The teams' guide says how a proposal round
runs: by owner team, each under its one lead, side by side, with a researcher for each team from the seats
that exist, reviews, QA and the orchestrator's filing; nothing is built in it and nothing is approved by
anyone but the owner. One guide holds the rules of research: the source list, the rights list for art from
outside, how a page is read, and what is never done. A running round's papers have a folder of their own. No
model, effort, list of tools or limit of turns of any seat changes, and no existing ticket changes.

## Proposed change
- `agents/tickets/ticket.py`: `TEAMS` gains `story: STY` and `maps: MAP`; `LENS` gains `story` to
  `player-experience` and `maps` to `art`; the comment's count of lenses.
- `agents/orchestrator/tests/test_tickets.py`: tests for the two teams (the id's prefix, the owner team, a
  proposals file that names both), that no team's prefix is another's or its beginning, and that every team of
  `TEAMS` has a brief `agents/teams/TEAM.md` and a row in the table of `agents/teams/README.md`. The test that
  uses `story` as a name that is no team gets another made-up name and is as strict as before.
- The three role files: the lead's description and steps name the eleven teams and the owner's teams it may
  lead in a proposal round; the analyst's and the artist's gain one line each that points a researcher to
  `agents/teams/research.md`. No other key of a head changes.
- The documents, in the same commit: the two briefs, the research guide, the teams' guide (two rows, the
  owner's teams, "A proposal round", the row and rule 2 of "Rules that keep the cost down"), the tickets'
  guide (the prefixes and the owner teams), the working papers' folder with its row in `agents/README.md`, the
  operations set's table of lens teams, the setup picture taken again, and the two generated reference pages
  written by `agents/orchestrator/reference.py`.

## Accepted when
- The tests above pass, and the new tests fail without the change (shown for at least two of them).
- In a made-up ticket folder: `new story` makes `STY-001` with owner team `player-experience`, `new maps`
  makes `MAP-001` with owner team `art`, and `propose` files a file that names both teams.
- `python3 agents/tickets/ticket.py check` shows no fault and no existing ticket file differs
  (`git status --short agents/tickets` is empty after it).
- `check_config.py`: five lines, each "0 faults"; of the three role files only `description` and lines of the
  body differ (`git diff` shown); `reference.py --check`: 0 differ; `tests/docs_check.py`: 0 missing paths, 0
  stale commands.
- Every path and command the new guides name exists; the setup picture was taken again and looked at.

## Decided
2026-12-31: complete. QA's ready and a reviewer's look at 7f5a8d94 (Dec 31); nothing must be fixed; notes to DOC-046, TLS-268, DOC-047 and DOC-036.


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-be.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "Note that I also added a map and story team, possibly switch around the teams from what you have set up. We can possibly combine a few teams like UI, sprites, maps, and animation under "Art" with 1 fable team lead and do the same to other teams if you believe it to be more efficient and better for communication. Adjust your orchestration tools now that you understand the follow up prompt to improve the game. [...] update the Claude.md and other files to work with this intention [The owner's message of Dec 31, 03:06 UTC, in part; it came with the owner's own draft of the prompt for the next session.]"
- 2026-12-31, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: What the owner left to the orchestrator in those words ("if you believe it to be more efficient"), and how it is decided here: the teams are grouped as the ticket tool and the seats already group them, by owner team, each under the one lead its seats hold since Dec 30 (art: ui, sprites, animation, maps; player-experience: story, text; balance; engineering: bugs, tools; docs and release without a lead). No seat is added, and no model, effort, list of tools or limit of turns changes. Maps goes under art as the owner named it; what the story needs of the maps travels through one campaign brief the orchestrator keeps. A researcher for each team is a seat that exists. Measured on Dec 31 before this ticket: an analyst's and an artist's seat, each started once from this session, load the web tools through the tool search; a search worked for both; a direct read worked on smogon.com and was refused by pokecommunity.com (HTTP 403). From this machine, pokecommunity.com and reddit.com answer an automated reader with 403, and old.reddit.com's robots file disallows every automated reader. The owner asked at 03:21 UTC whether an account would help and offered to make one: answered no (the refusal comes before any login, and a password has no safe place here), with three ways instead; the research guide holds the one that needs no setup.
- 2026-12-31, orchestrator: assignee set to 'coder-217' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-217: coder-217: 5f7415d6 makes story (STY) and maps (MAP) teams, adds their briefs, the research guide, "A proposal round" and agents/work/; test_tickets/test_reference/test_check_config 230 OK, check_config 0 faults, reference --check 0 differ, docs_check 0/0, ticket check 0 faults, tools_check OK (4 skipped), picture looked at; not run: the whole orchestrator-tests folder; CLAUDE.md "one team at a time" still needs the proposal-round exception.
- 2026-12-31, code-reviewer: verdict fix for commit 5f7415d6f932d019d8ed972c24f992803a3f974b: Review of 5f7415d6: fix. The tool, tests, role files and checks hold. Must-fix: research.md lets outside art in on a row that was only checked, not one whose rights allow it. Should-fix: the researcher 'changes nothing' against 'adds its rows'; the reddit measurement is attributed to the seats; story.md omits monotype_mentor.inc; CLAUDE.md's 'one team at a time' is to be updated at the merge.
- 2026-12-31, coder-218: TLS-257 review fixes (1c381266): outside art needs rights that allow changing and passing on; a researcher returns its rows and the orchestrator writes them; seat and machine measurements separated; story.md lists the mentor's and the aide's scripts. 230 orchestrator tests OK, check_config 0 faults, reference 0 differ, docs_check 0/0, ticket check 0 faults, sets_check exit 0, tools_check OK (4 skipped).
- 2026-12-31, code-reviewer: verdict accept for commit 1c381266ece5827b2f5297a1be9832ae0a9250b0: Re-review of TLS-257 at 1c381266: accept. All four findings are fixed; 230 tests, config, reference, docs, tickets, sets and tools checks pass; only the ticket's paths changed. For the merge: CLAUDE.md still says "one team at a time".
- 2026-12-31, orchestrator: The lines above are the builder's, the reviewer's, the fixing coder's and the second look's own words. The reviewer's must-fix was in a document I wrote (the research guide let art from outside in on a row that was only read, not one whose rights allow the use), and so were three should-fix points (who writes the rows of the two lists; a measurement named for the seats that was made from the machine; the mentor's scripts missing from the story brief): all four are put right in 1c381266 and were looked at again. I read the whole change myself and looked at docs/team-setup.png (story and maps stand in the strip of teams, nothing is cut off). The builder also corrected two sentences of my texts (the album's pictures are only on the machine that played; teams meet in the campaign brief, 'not in messages between agents'). Notes, each passed on: (1) CLAUDE.md still says 'one team at a time' for every round: its change is the owner's (row O88 of the audit's ledger) and goes in with DOC-036, shown to the owner first; (2) the row of the picture in docs/README.md and the picture's own head line ('As round 4 ran it', 'One per team') name round 4 while the strip shows today's teams: a proposal follows; (3) the guide asks for neither a hack's state of completion nor an improved adaptation for this game, which the owner's draft asks of every researcher: both are in the next session's prompt (DOC-039); (4) the seat that researches for docs runs on the doc-keeper's role file, which does not point to the research guide, and its web tools were not tried: named in the same prompt; (5) the gate for art from outside asks for the right to change a piece as well as to pass it on, which is stricter than the reviewer asked: I keep it (a piece is fitted to the game's palettes and sizes, which is a change), and the owner can relax it; (6) the first reviewer removed a made-up folder inside its own scratch folder before the test the rule asks for: counted among the audit's slips.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. merged onto the audit branch as one commit (6b0b41b9); its 17 files are as at the reviewed tip 1c381266
- 2026-12-31, orchestrator: Checks on the merged state 6b0b41b9 (Dec 31, 03:49 to 03:51 UTC, this machine): cd agents/orchestrator/tests && python3 -m unittest test_tickets test_reference test_check_config: Ran 230 tests, OK; python3 agents/orchestrator/check_config.py: five lines, each 0 faults, exit 0; python3 agents/orchestrator/reference.py --check: 6 reference pages checked, 0 differ; python3 tests/docs_check.py: 89 documents checked, 0 missing paths, 0 stale commands; python3 agents/tickets/ticket.py check: 461 tickets, 0 faults; the two sets' link check: 12 and 33 pages, 0 not reached, 0 links to missing files, 0 into the other set; python3 tests/evidence_check.py: 0 changed or missing; python3 tests/tools_check.py: Ran 186 tests, OK (skipped=3). Not run here: the whole folder of the orchestrator's tests (once for the batch, before QA), the build and anything that plays the game (the ticket changes no file of the game). The picture docs/team-setup.png was looked at by the builder, both reviewers and me.
- 2026-12-31, orchestrator: testing to review.
- 2026-12-31, code-reviewer: verdict accept for commit 7f5a8d94b389220280b983f45a2e4719b253691e: Look at the later changes under TLS-257's paths at 7f5a8d94: accept; its teams table, seats and proposal round are unchanged, the new parts and picture name the same teams and leads, test_tickets 88 OK, ticket check 0 faults.
- 2026-12-31, qa-release: verdict ready for commit 7f5a8d94b389220280b983f45a2e4719b253691e: QA of TLS-257 at 6b0b41b9: ready; old and new tool read all 477 tickets alike, story and maps need the yes like any team, two new tests fail without the change, checks pass; four notes (role-file wording, one-team glossary lines, no date column for rights, results files that may grow).
- 2026-12-31, orchestrator: The lines above are a reviewer's look at what later merges did under this ticket's paths and QA's own verdict, both at 7f5a8d94: ready, nothing must be fixed. What is done with the notes: the three glossary lines that still say a round is one team's, and the sentence that every file under the results folder may not change, go to DOC-046 (built now); that the rights list has no column for the day a licence was read is passed on to TLS-268; the picture's name 'screens' for the ui team is DOC-047; CLAUDE.md's 'one team at a time' changes with DOC-036, on the owner's yes of Dec 31. The summary of the three role files that QA was given was the orchestrator's and was not exact; the ticket's own text is right (the analyst's and the artist's files gain a line on reading the web as a researcher, the lead's file the two teams and 15 report lines a team).
- 2026-12-31, orchestrator: review to complete. QA's ready and a reviewer's look at 7f5a8d94 (Dec 31); nothing must be fixed; notes to DOC-046, TLS-268, DOC-047 and DOC-036.
