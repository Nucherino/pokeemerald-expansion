---
id: TLS-171
team: tools
owner_team: engineering
title: A verdict names the commit it is about, and the tool shows a closed ticket whose files changed afterwards
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 3
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: agents/results/audit-dec30/audit/groups.json (the QA group's findings 2 and 6, the orchestrator group's finding 1); agents/results/audit-dec30/ledger.md, section 10 (06:30 UTC: the orchestrator recorded a reviewer's accept for a commit the reviewer had not seen); commit d203ebf7 (three lines of `agent_cost.py` changed after TLS-126 was closed, read by no reviewer)
depends_on: -
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md
assignee: -
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check; python3 tests/docs_check.py
tokens: 0
---

## What
A reviewer's or QA's verdict reaches the ticket as a Log line that the orchestrator types, with a free `--by` and
free text. Nothing says which commit the verdict is about, so a line can say accept for a commit its author never
saw: on Dec 30 this happened once, was refused by the permission system and put right by another review. And
when a file of a closed ticket is changed again, nothing shows it: the closed ticket still reads as verified.

## Expected outcome
A verdict line holds the commit it was given for in a fixed form, the tool refuses a move that rests on a verdict
for another commit than the one named, and `ticket.py check` lists closed tickets whose files have a later commit.

## Proposed change
- `ticket.py log` takes `--verdict accept|fix|reject|ready|not-ready --commit SHA`; the line is written in one
  fixed form. `move ID review` and `move ID complete` take `--commit SHA` and are refused when the newest verdict
  of the reviewer (for `complete`: of the reviewer, and of QA where the ticket has one) names another commit or
  is not an accept or a ready.
- `ticket.py check` prints, as notes and not as faults, each ticket closed since a given base whose `paths` have
  a commit later than its closing. It only reads.
- `agents/tickets/README.md` says both. Tickets closed before the change keep their free lines.

## Accepted when
- New tests, each failing without the change: a verdict for commit A and a move with commit B is refused; a
  verdict `fix` followed by a move to complete is refused; a closed ticket with a later commit on one of its
  paths is listed and one without is not.
- `python3 agents/tickets/ticket.py check` on the repository: 0 faults, and the list holds TLS-126 (its file
  changed in d203ebf7).
- The existing tests pass unchanged.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: paths set to 'agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md' (it was 'agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md').
- 2026-12-30, orchestrator: The change reaches `move`, whose text `agents/orchestrator/reference.py` holds a fingerprint of, and two pages that script writes: all three added to the paths before the approval (the pages are written by the script, never by hand).
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
