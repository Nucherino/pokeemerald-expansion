---
id: TLS-158
team: tools
owner_team: player-experience
title: The interviewer asks a player that reads the game as text nothing about looks
status: complete
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-30: Heavily recommended: only shown. Questions about looks are asked only of what a player was shown a picture of; you see the new list of questions before it is used. [The option the owner chose, as it was put to them on Dec 30; answered at 19:50 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: the verifier's missed points (139 of 194 answers on looks are second-hand; the next round's interviewer is another model)
depends_on: -
paths: agents/players/interview.py, tests/tools_check.py
assignee: coder-219
reviewer: code-reviewer
tests: python3 tests/tools_check.py
tokens: 0
---

## What
Players read the game as text and see pictures only of new places, bosses, catches and menus. The interviewer's
brief still asks about animations, the aura and the VS screen, and the answers on looks have the highest share of
second-hand ones. What a round asks its players is part of the round, which the owner starts.

## Expected outcome
An interview asks only what its player could have seen.

## Proposed change
The questions about looks are asked only of what a player was shown a picture of; the rest go to the picture
sheets and an inspector. The owner sees the changed list of questions first.

## Accepted when
- A test: the brief built for a text player holds no question about an animation.
- The owner's yes for the changed questions is recorded in the ticket.

## Decided
2026-12-31: complete. QA's ready at 7f5a8d94 (Dec 31): built through TLS-261; the gap between two sessions is TLS-269 (approved, before the first play test).


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Heavily recommended: only shown. Questions about looks are asked only of what a player was shown a picture of; you see the new list of questions before it is used. [The option the owner chose, as it was put to them on Dec 30; answered at 19:50 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: This ticket's rule is built as part of TLS-261 (one change of the interviewer's brief for both; one coder, one ticket): TLS-158 follows TLS-261 through review and QA with the same commits, and its two bullets of "Accepted when" are read there. The owner's yes for the changed questions: the eight topics were shown to the owner on Dec 31, about 04:05 UTC; they answered at 04:11 UTC "Option 1: all eight topics in turn".
- 2026-12-31, orchestrator: assignee set to 'coder-219' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built by TLS-261's commits (coder-219 built them, coder-222 and coder-224 fixed review points); merged as f7e22ac8
- 2026-12-31, code-reviewer: verdict accept for commit f7e22ac88c4e0494d9f88d2700fec418915a5db6: Review of TLS-158 at f7e22ac8: accept; both bullets met (16 tests OK). Follow-up: between sessions `looks` can be asked of the next session, which saw no picture; no test fails if the forbidding sentence goes or facts() adds an animation question.
- 2026-12-31, orchestrator: The line above is the reviewer's own: a code-reviewer that built none of it, started by the orchestrator for this ticket alone at the merged commit (TLS-261's reviewers read the branch). It named the test for the first bullet (test_nothing_asks_about_what_a_player_cannot_see_or_hear, which failed on its changed copy when a question about a move's animation was put into the brief) and four tests for the owner's rule. Its two should-fix points go into one follow-up ticket for the next session, before the first play test: (1) after a session has ended and before the run's next one starts, the script still offers `looks` (and a fight) from the ended session's pictures, and the question waits for the next session, which was shown none of them; (2) the test reads the fixed texts, not the brief as built, and no test fails when the forbidding sentence is taken out. Its note (a picture counts as shown when the reply was written, also if the client gave the call up) goes there too.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. built by TLS-261's commits, merged as f7e22ac8; the reviewer's accept for this ticket names that commit
- 2026-12-31, orchestrator: The merged state f7e22ac8, the orchestrator's run in the main checkout on Dec 31, 04:38:55 to 04:51:07 UTC (the same run as recorded on TLS-261): `python3 tests/tools_check.py`: Ran 202 tests, OK (skipped=3), the sixteen tests of the class Interviewer among them; `uv run tests/play/check_play.py` whole with real emulators: 31 ok lines, exit 0; `uv run tests/play/check_server.py`: all checks passed.
- 2026-12-31, orchestrator: testing to review. reviewed at the merged commit and checked there; QA reads it with the batch
- 2026-12-31, qa-release: verdict ready for commit 7f5a8d94b389220280b983f45a2e4719b253691e: QA of TLS-158 at f7e22ac8: ready; looks needs a picture in shown.csv from the running session's time on; the brief invites no animation or sound. Between two sessions the ended one's pictures are still listed (reproduced; TLS-269, build before the first play test).
- 2026-12-31, orchestrator: The line above is QA's own at 7f5a8d94: ready. The gap between two sessions that QA reproduced is TLS-269 (approved, to be built before the first play test); the new list of questions is shown to the owner before it is used, as the owner ruled on Dec 30.
- 2026-12-31, orchestrator: review to complete. QA's ready at 7f5a8d94 (Dec 31): built through TLS-261; the gap between two sessions is TLS-269 (approved, before the first play test).
