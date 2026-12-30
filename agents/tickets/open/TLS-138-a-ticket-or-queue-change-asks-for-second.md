---
id: TLS-138
team: tools
owner_team: engineering
title: A ticket or queue change asks for seconds of checks, not a minute
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, finding gate-5 (partly: the board is compared with the tickets only in the orchestrator's tests)
depends_on: TLS-124, TLS-120
paths: agents/config/test-routing.yaml, agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/tests/test_routing.py
assignee: coder-94
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
Every push of a ticket file or of the queue's file runs the orchestrator's tests, about 60 seconds, because the
only comparison of the board with the tickets lives there. The always-run checks take 3 seconds.

## Expected outcome
`ticket.py check` compares the board with the tickets itself, and a change of ticket files or of the queue's
file asks for the always-run checks only.

## Proposed change
- `ticket.py check` compares `BOARD.md` with what the tool would write and names a difference as a fault. It still only reads.
- The routing table asks, for a change of ticket files, the board, the closed list or the queue's file, for the always-run checks only. A change of `ticket.py` itself, or of any script, asks for the orchestrator's tests as today. The test that compares the board with the tickets stays.
- The table is guarded, and this change asks for less: the push that brings it carries a second party's word for `gate`, given after reading that `ticket.py check` now holds the comparison.

## Accepted when
- A board that lacks a ticket fails `ticket.py check`; `needed()` for a ticket file holds no `orchestrator-tests`.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: section 'Proposed change' written.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json). It makes the routing table ask for less on a ticket file: the push that brings it needs a second party's word for `gate`.
- 2026-12-30, orchestrator: paths set to 'agents/config/test-routing.yaml, agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/tests/test_routing.py' (it was 'agents/config/test-routing.yaml, agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py').
- 2026-12-30, orchestrator: Made exact before the build. (1) `agents/orchestrator/tests/test_routing.py` is added to the paths: the test of the second half of 'Accepted when' (what a ticket file asks) belongs beside the table's other tests. pre_push.py is not in the paths and is not changed: the table alone says what a path asks. (2) 'Ticket files, the board, the closed list or the queue's file' are named by exact patterns in the builder's report, each with the checks it asks before and after; `agents/tickets/ticket.py`, `agents/tickets/README.md` and every script ask what they ask today. (3) Before the queue's file asks for less, the builder names every test of the orchestrator's folder that reads the real `agents/orchestrator/queue.json`, the real tickets or the real board, and says what protects the same thing afterwards; where nothing would, that file's rule stays as it is and the report says so. (4) `ticket.py check` compares the board and the closed list with what `board` would write, by the same code and not a second one, and still only reads.
- 2026-12-30, orchestrator: assignee set to 'coder-94' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
