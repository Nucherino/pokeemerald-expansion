---
id: TLS-139
team: tools
owner_team: engineering
title: The ticket tests judge the real tickets by the day the tests were written
status: implementing
resume: -
priority: blocker
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: a test that fails by the calendar
evidence: agents/results/audit-dec30/evidence/test-tickets-pinned-day.txt (the failing run); agents/orchestrator/tests/test_tickets.py line 68; found by the reviewer of TLS-109 and reproduced by the orchestrator
depends_on: -
paths: agents/orchestrator/tests/test_tickets.py
assignee: coder-4
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
`test_tickets.py` gives every copy of the ticket tool it loads the day 2026-12-29, so that its made-up tickets
have a fixed "today". The test of the repository's own tickets (`Real.test_check`) loads the tool the same way:
since Dec 30 it reports every ticket whose owner's yes is dated Dec 30 as "dated after today" and fails, while
`ticket.py check` itself, with the real day, reports no fault. The check `orchestrator-tests` is red for every
commit that holds such a ticket, whatever the commit changes.

## Expected outcome
The repository's own tickets are judged with the real day; the made-up tickets keep their fixed day.

## Proposed change
The loader takes the fixed day as an option that only the tests with made-up tickets use; `Real` loads the tool
as it is. Nothing in `agents/tickets/ticket.py` changes, and no assertion is taken out or loosened.

## Accepted when
- `python3 -m unittest agents/orchestrator/tests/test_tickets.py` passes on the session's branch, and fails
  again when `Real` is given the fixed day (the report shows both runs).
- A new test: a real-day copy of the tool refuses a yes dated tomorrow and accepts one dated today.
- The other 28 tests are unchanged: the diff touches only the loader, `Real` and the new test.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-d.md.
- 2026-12-30, orchestrator: proposed to approved. a red check is put right before anything else; a test fault, shown by the failing run and by ticket.py check passing on the same tickets
- 2026-12-30, orchestrator: assignee set to 'coder-4' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
