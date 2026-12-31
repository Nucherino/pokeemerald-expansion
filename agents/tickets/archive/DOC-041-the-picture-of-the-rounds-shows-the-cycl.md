---
id: DOC-041
team: docs
owner_team: documentation
title: The picture of the rounds shows the cycle, an idea round and what each team reads from a play test
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the picture of the rounds after the owner's answers of Dec 31, and follow-ups that reviewers and builders passed on
evidence: `docs/team-setup.html`, its head ("As round 4 ran it") and its band "Reading the round" ("One per team"; an interviewer that asks "about bosses, team and fun"); the owner's request of Dec 31, 04:12 UTC, for the updated diagram, and their four answers of 04:18 UTC (the audit's ledger, rows O91 to O95)
depends_on: -
paths: docs/team-setup.html, docs/team-setup.png, docs/README.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The one picture of how the play testers and the teams fit together shows round 4 as it ran. Since then the
owner set the order of rounds (an idea round, their picks, a build, the simulator, a play test, each team
reading its part), grouped the teams under four leads, chose eight topics for the interviewer and asked that a
play test be read team by team. The owner asked for the updated picture on Dec 31 and was shown it in the chat.

## Expected outcome
One picture, readable on a phone, that shows the cycle, an idea round and a play test from the inside, what
each team gets from a play test and what play cannot show it, and how a change is built.

## Proposed change
`docs/team-setup.html` is redrawn and `docs/team-setup.png` taken again with the command in
`docs/WORKFLOWS.md`. Its row in `docs/README.md` says what it shows now. It is committed only when the two
scripts it shows (the interviewer's topics, the round sorted by team) are merged, so that it is true on its
day; what the owner approved for the next session is marked as such.

## Accepted when
- An inspector has looked at the picture: nothing is cut off, runs over its box or cannot be read at the
  phone's width.
- A reviewer has compared every statement of the picture with the repository at its commit (the teams and
  their leads, the seats' model families in `agents/config/models.yaml`, the steps of a proposal round, the
  eight topics, the owner's four answers as the ledger holds them).
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-31: complete. QA's ready at 7f5a8d94 (Dec 31); notes only, filed as DOC-047.


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bh.md.
- 2026-12-31, orchestrator: proposed to approved. A document; the owner asked for the updated picture on Dec 31, 04:12 UTC, and was shown it at 04:21. Drawn by the orchestrator, looked at by an inspector and read by a reviewer.
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. the owner asked for the updated picture on Dec 31 (04:12 UTC) and answered the four questions it needed at 04:18 UTC; drawn by the orchestrator
- 2026-12-31, orchestrator: Drawn by the orchestrator: docs/team-setup.html rewritten (the cycle's six steps with whose word each needs; an idea round from the inside: four owner teams under one lead each, the steps from scripts to the owner's pick; a play test from the inside: a machine a type, the interviewer's eight topics; what a play test gives each team and what it cannot show; what is approved for the next session, TLS-263 and TLS-264, marked as such; how a change is built). docs/team-setup.png taken with the command of docs/WORKFLOWS.md, "The setup picture" (680 wide, twice the pixels, the whole page: 1360 x 7074 pixels) and looked at whole by the orchestrator in three parts: nothing cut off or overlapping. The owner was shown an earlier drawing of it in the chat on Dec 31; two phrases were corrected since ("screens no report names: listed", "the parts no game reached"). docs/README.md: the picture's row. `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands. A code-reviewer compares every statement with the repository and the owner's answers, and an inspector looks at the picture, before it goes to review.
- 2026-12-31, orchestrator: Two more phrases corrected by the orchestrator before any reader saw the commit: in the box of scripts "screens no report names" (it read "screens nobody looked at": the script counts reports, not looks), and in the box of the leads "write proposals; the orchestrator files them" (it read "file proposals"). The picture was taken again with the same command (1360 x 7114 pixels) and the two changed places were looked at.
- 2026-12-31, code-reviewer: verdict fix for commit 2447bf110db12e75be7d1e7fe67da9a2d054dbf4: Review of DOC-041 at 2447bf11: fix; the caretaker does not restart what dies, the doc-keeper's colour is not its model, and story, balance, screens and bugs/tools rows, "19 checks at the push" and the orchestrator's "never raw logs" differ from their sources.
- 2026-12-31, orchestrator: The line above is the reviewer's own (a code-reviewer that drew none of it read the picture's source statement by statement: about 100 statements, about 88 backed as written, 2 must-fix, 6 should-fix, 5 notes). An inspector looked at the picture itself in three parts: nothing cut off, overlapping or misaligned; five should-fix (a box colour the legend did not name; the two-coloured research box explained nowhere; an empty cell in the last row; two phrases hard to read) and two notes. All of both lists is taken in by the orchestrator: the caretaker "starts the games, watches them and reports" (agents/players/fleet_machine.md: a dead launcher is not started again); the doc-keeper's box has the small model's colour with "Sonnet for architecture" (agents/config/models.yaml); the rows of story, text, maps, screens, animation, balance and bugs/tools follow the table of agents/teams/README.md, "The cycle", as DOC-040 writes it; a line under the table says how answers and reports reach a team and that every count is a floor; "the checks its paths need, at the push"; the orchestrator "brings you the decisions that are yours"; the owner's box names wild lists and spending beyond a session; "at least three whole options"; the interviewer "runs when the round asks for one" and the bold topics have their key; "topics with no answer"; the legend names the largest model's seats and "the game and its tools"; the note on researchers explains the box of two colours. Left as it is, by the orchestrator's choice: `dev` and `master` stay in the colour of what costs no tokens; docs and release have no row (a play test gives them nothing: the guide's table says so). The picture was taken again with the documented command (1360 x 7532 pixels) and looked at whole in parts by the orchestrator.
- 2026-12-31, code-reviewer: verdict fix for commit f7c9c6b3b34449ea1565f49367deec6bc4661999: Second look at DOC-041 at f7c9c6b3: fix; findings 1 to 8 are put right and no table row says more than the guide, but "the four topics added on Dec 31" should be three (story, words, places; "what you saw" was asked before as looks).
- 2026-12-31, orchestrator: The line above is the reviewer's own (the same code-reviewer read the corrected source). Its one point is taken in by the orchestrator: "Bold: the three topics added on Dec 31.", and "what you saw" is drawn like the four older topics (the ledger's row O90 counts three new topics). Its note (the rows of maps, sprites and balance leave out the reports that use their words: the picture says less than the guide there) stays: the line under the table covers every team. The picture was taken again and the changed place looked at.
- 2026-12-31, code-reviewer: verdict accept for commit 5423b79c6bc2877598582176e79900b2cd1f8a6f: Third look at DOC-041 at 5423b79c: accept; only the two lines changed, the bold now marks the three topics added on Dec 31 (story, words, places) and the note says three.
- 2026-12-31, orchestrator: The line above is the reviewer's own (the same code-reviewer, its third look; it read the source, not the drawn picture). The drawn picture at 5423b79c was looked at by the orchestrator (whole, in parts, at f7c9c6b3; the one changed place again at 5423b79c); the inspector saw the drawing of 2447bf11, before the corrections, so QA looks at the final drawing once more. `python3 tests/docs_check.py` at 5423b79c: 91 documents checked, 0 missing paths, 0 stale commands.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. drawn by the orchestrator, read by a code-reviewer three times and by an inspector once; accepted at 5423b79c
- 2026-12-31, orchestrator: testing to review. accepted by its reviewer at this commit; QA reads it with the batch
- 2026-12-31, qa-release: verdict ready for commit 7f5a8d94b389220280b983f45a2e4719b253691e: QA of DOC-041 at 5423b79c: ready; statements checked against the tip at 7f5a8d94; the stored picture equals a fresh render, nothing cut off; notes only (legend omits some largest-model seats, screen redesigns are missing from the owner's box, 'No tokens' does not hold for a cloud job).
- 2026-12-31, orchestrator: The line above is QA's own at 7f5a8d94: ready. Its three notes on the picture and a reviewer's note (the ui team is called 'screens') are DOC-047, proposed, for the picture's next change; the owner is shown the new picture then.
- 2026-12-31, code-reviewer: verdict accept for commit 7f5a8d94b389220280b983f45a2e4719b253691e: Look at the later changes under DOC-041's paths at 7f5a8d94: accept; only 892c8d5a's added NEXT_SESSION.md row in docs/README.md, which leaves the picture and its row as reviewed and contradicts neither.
- 2026-12-31, orchestrator: The line above is the reviewer's own (a code-reviewer that built none of it), for QA's commit 7f5a8d94: the one later change under the ticket's paths is a row for another page in docs/README.md. The tool had refused the close on Dec 31 without this look.
- 2026-12-31, orchestrator: review to complete. QA's ready at 7f5a8d94 (Dec 31); notes only, filed as DOC-047.
