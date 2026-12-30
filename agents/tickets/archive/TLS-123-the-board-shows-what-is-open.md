---
id: TLS-123
team: tools
owner_team: engineering
title: The board shows what is open
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, finding tix-2 (confirmed): BOARD.md is 55,075 bytes, all of it closed tickets, and every session is told to look at it
depends_on: -
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md
assignee: coder-7
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
`agents/tickets/BOARD.md` lists every ticket ever closed in full. At the commit on `master` that is 274 rows and
55,075 bytes (about 14 thousand tokens) with nothing open, and `CLAUDE.md` tells every session to look at the
board. It grows with every ticket.

## Expected outcome
The board holds the open tickets in full and, for the closed ones, a count for each state and a link; the closed
tickets' rows are in a second file that nobody is told to read at the start.

## Proposed change
`ticket.py board` (and every write, which calls it) writes `BOARD.md` as today for the states that are open, then
one line for each closed state with its count, and writes the closed tickets' tables to
`agents/tickets/CLOSED.md`. The test that the board lists every ticket becomes: every open ticket is on the
board, every closed one in the second file, and the counts fit.

## Accepted when
- On a copy of today's tickets the board is under 8,000 bytes and the two files together hold every ticket once.
- The changed test fails when a ticket is in neither file, and when a count is wrong.
- Every test of `agents/orchestrator/tests` passes. The coder regenerates no file of the main checkout: the
  orchestrator runs `ticket.py board` after the merge.

## Decided
2026-12-30: complete. built by a coder, read by a code-reviewer that did not build it (accept), and found ready by QA that did neither, at b8290246; the Log has each one's runs. The whole folder of orchestrator tests had 2 failures in QA's run, both of tests that depend on the machine's load while a story check runs (TLS-127), none in this ticket's files

## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, orchestrator: assignee set to 'coder-7' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: built in its own worktree (25803a47): board writes the open tickets' tables and one count line for each closed state to BOARD.md, and the closed tickets' tables to CLOSED.md; the test that the board lists every ticket became: every open ticket on the board, every closed one in the second file, each once, and the counts fit. Review: ACCEPT. On scratch copies the board is 7,816 bytes (309 tickets) and 7,774 (312), every ticket once across the two files; the new tests fail on the old tool and on three deliberate breaks (a wrong count, a closed row dropped, closed tables put on the board). Notes: the board is about 200 bytes under the ticket's 8,000 and grows with open tickets only; a damaged header stops the Real listing test with KeyError instead of naming the ticket (check names it). After the merge the orchestrator ran board in the main checkout: BOARD.md 7,814 bytes (it was 55,075 at the commit on master), CLOSED.md 55,720; test_tickets 31 OK, docs_check and evidence_check pass
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA at b8290246, in a checkout of its own: READY. Counted by a script of its own: 312 tickets, 35 on the board only, 277 in CLOSED.md only, none in both or neither; the counts 257 and 20 fit; board on a scratch copy gives both files byte for byte; a dropped closed row and a wrong count each fail the tests; 31 tests pass. Correction: the board at that commit is 7,827 bytes, not the 7,814 the commit message and the line above give (measured before the reviewer's name was set); 55,075 before is right. 173 bytes are left under the ticket's 8,000, about one more open row
- 2026-12-30, orchestrator: review to complete. built by a coder, read by a code-reviewer that did not build it (accept), and found ready by QA that did neither, at b8290246; the Log has each one's runs. The whole folder of orchestrator tests had 2 failures in QA's run, both of tests that depend on the machine's load while a story check runs (TLS-127), none in this ticket's files
