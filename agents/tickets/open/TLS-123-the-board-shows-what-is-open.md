---
id: TLS-123
team: tools
owner_team: engineering
title: The board shows what is open
status: implementing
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
reviewer: -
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


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, orchestrator: assignee set to 'coder-7' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
