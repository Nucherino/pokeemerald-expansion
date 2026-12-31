---
id: TLS-244
team: tools
owner_team: player-experience
title: The player's last message fits a job that ended at a Badge
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035
evidence: the review of TLS-157 (Dec 31, its Log): a game whose job ends at a Badge is `done` like one that reached the Hall of Fame, and the play tools' last message to the player (`agents/mcp/play/books.py`, the text that asks for "a review of the whole game") asks for a review of the whole game also when only a part was played
depends_on: -
paths: agents/mcp/play/books.py, tests/play/check_play.py
assignee: coder-201
reviewer: code-reviewer
tests: uv run tests/play/check_play.py
tokens: 0
---

## What
Since TLS-157 a players' job may end its games at a Badge. The player is then asked to review "the whole
game", which it has not played; its answer would be read as a judgment of parts it never saw.

## Expected outcome
A game that ended at a Badge short of the Hall of Fame is asked for a review of what it played, and the
message names how far that was. A game that reached the Hall of Fame gets the message it gets now, word for
word.

## Proposed change
`books.py`: the last message is worded from where the game ended (the text that begins "RUN OVER"). A step
for both cases in the play tools' check (`tests/play/check_play.py`, which needs the built ROM).

## Accepted when
- The message for a game ended at Badge 3 names the three Badges and does not say "whole game".
- The message for a Hall of Fame game is unchanged, byte for byte.

## Decided
2026-12-31: complete. QA ready at f59783a3 (QA N, Dec 31); closed on QA's word on the audit's branch (O71), not yet on dev


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews and QA that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, the orchestrator: assignee set to 'coder-201' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. approved under O29 (a follow-up of TLS-157's review); TLS-232, which shares its files, is merged and in review; one coder in a worktree of its own with the finished build
- 2026-12-31, coder-201: coder-201: the last message of a game ended at its job's Badge (flag off, not in the Hall of Fame room) asks for a review of the part played, "Badges: N of 8"; Hall of Fame and stuck messages are the same bytes. New part check_run_over 20/20, whole check_play.py exit 0, tools, evidence, docs, config and ticket checks pass (95ba4681). Unsure: the Badges are given as a count, not by name; no player has played such a job.
- 2026-12-31, code-reviewer: verdict accept for commit 95ba4681c24f5093ba59d91a3dae6e435f3b26bf: Review of 95ba4681: accept. Both acceptance lines met; check_run_over 20/20 and fails on the old and broken wording; whole check_play.py exit 0; only the two ticket files changed. Notes: the Badge-count clause has no failing case; optional sentence for docs/WORKFLOWS.md; the check-scripts guard needs approval at push.
- 2026-12-31, orchestrator: The two lines above are the agents' own (builder and reviewer: two agents, 190,790 tokens by the workflow's own count). Accept at 95ba4681, with notes only, so no second coder ran. The reviewer broke the wording in memory five ways and the new part failed each time; it passed 20 of 20 runs as built. Left as it is, by my decision: the message gives the Badges as a count ("Badges: 3 of 8"), not by name; the two edge cases the reviewer names need a saved state loaded after a run is over, which no player's job does. No document is made untrue; the one sentence the builder offers for the commands document ("An end at a Badge": what such a game is asked at its end) goes to the documents' last pass (DOC-018's Log). No player has played a job that ends at a Badge.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. built at 95ba4681, accepted by its reviewer with notes only, merged as one commit 594c4bf6; its test runs on the merged state
- 2026-12-31, orchestrator: Tests on the merged state (594c4bf6; run by the orchestrator, Dec 31). The ticket's own test, `uv run tests/play/check_play.py`, whole, in a worktree of its own at the merged commit with the finished build (four emulators; started at 01:36:38 when no other run held one): exit 0, every part ok, the last line "ok: a run ended at its job's Badge is asked about the part it played, one that reached the Hall of Fame about the whole game" (ended 01:46:44; the part `check_bag`, known to fail now and then, TLS-246, passed). In the main checkout at the same commit: `python3 tests/tools_check.py`: Ran 183 tests in 61.502s, OK (skipped=3); the new part alone: ok, exit 0; tickets, documents, evidence and settings checks: 0 faults. Both files are the blobs the reviewer accepted at 95ba4681.
- 2026-12-31, orchestrator: testing to review. merged and its test passed on the merged state; waits for QA
- 2026-12-31, qa-release: verdict ready for commit f59783a36cb4391777c0878019cecd6c127fae93: QA of TLS-244 at 594c4bf6: ready; check_run_over passes, fails on the old and four other broken wordings; Hall of Fame and stuck messages equal the old bytes; as the Log says, dropping the Badge-count clause fails no case (no player can load a state, so no wrong count). check_play whole exit 0.
- 2026-12-31, orchestrator: The line above is QA's own. QA N ran at f59783a3 in checkouts of its own: five QA agents for fourteen tickets and two reviewers' looks at nine of them, 1,435,122 tokens by the workflow's own count. QA's note: the ticket's record '20 of 20' counts 20 runs of the part, not 20 cases as my brief to QA said (the part holds about eleven cases); and, as the Log says, no case fails if the Badge-count clause alone is dropped, because no player's job can reach that state.
- 2026-12-31, orchestrator: review to complete. QA ready at f59783a3 (QA N, Dec 31); closed on QA's word on the audit's branch (O71), not yet on dev
