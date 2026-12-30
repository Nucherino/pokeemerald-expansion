---
id: TLS-139
team: tools
owner_team: engineering
title: The ticket tests judge the real tickets by the day the tests were written
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. built by a coder, read by a code-reviewer that did not build it (accept), and found ready by QA that did neither, at b8290246; the Log has each one's runs. The whole folder of orchestrator tests had 2 failures in QA's run, both of tests that depend on the machine's load while a story check runs (TLS-127), none in this ticket's files

## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-d.md.
- 2026-12-30, orchestrator: proposed to approved. a red check is put right before anything else; a test fault, shown by the failing run and by ticket.py check passing on the same tickets
- 2026-12-30, orchestrator: assignee set to 'coder-4' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-4: built in its own worktree (commit 138dd328 on the ticket's branch): the loader takes the fixed day as an option that only the made-up tickets use; Real loads the tool with the real day; a new test (RealDay) shows a yes dated tomorrow is refused and one dated today accepted. Before: 29 tests, 1 failure (Real.test_check, 9 entries 'owner_yes is dated 2026-12-30, after today'). After: 30 tests OK. With Real given the fixed day again the same failure returns. ticket.py is untouched; no assertion is removed or loosened
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, code-reviewer: review of 138dd328: ACCEPT. The old test was wrong and the edit hides no fault of the tool: ticket.py takes today from the real UTC date and flags a yes only when its day is later; the old loader pinned 2026-12-29 also for the repository's own tickets. No assertion removed or loosened (the only removed lines are the old loader's head, its docstring, the unconditional pin and Real's load call). The base fails and the head passes 30 tests; Real still catches a yes dated tomorrow in a real ticket; undoing the fix brings the original failure back. Note: the new test could fail if UTC midnight passes between its two readings of the day
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA at b8290246, in a checkout of its own: READY. 31 tests pass; at the parent commit 29 tests with the 1 failure the evidence file keeps; Real given the fixed day again fails as before; an open ticket with a yes dated tomorrow makes Real fail and check report 1 fault. The diff is the loader, Real, the new test and one import: no assertion removed
- 2026-12-30, orchestrator: review to complete. built by a coder, read by a code-reviewer that did not build it (accept), and found ready by QA that did neither, at b8290246; the Log has each one's runs. The whole folder of orchestrator tests had 2 failures in QA's run, both of tests that depend on the machine's load while a story check runs (TLS-127), none in this ticket's files
