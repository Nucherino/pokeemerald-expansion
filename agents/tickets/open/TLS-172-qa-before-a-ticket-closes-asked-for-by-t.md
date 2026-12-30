---
id: TLS-172
team: tools
owner_team: engineering
title: QA before a ticket closes: asked for by the tool, or left to the orchestrator
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: agents/results/audit-dec30/audit/groups.json (the QA group's finding 1: `ticket.py` closes a ticket with a reviewer and no QA, and the gate asks for none; TLS-103 to TLS-106 were closed before the audit with no QA line)
depends_on: TLS-171
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md, agents/teams/README.md
assignee: -
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
The owner's rule of Dec 30 is that builder, reviewer and QA are three different agents for every change. The
ticket tool holds the first two (a move to `review` needs a reviewer who is not the builder). QA is held by the
orchestrator's habit alone: the tool closes a ticket that has no QA line. QA on one ticket costs about half a
million weighted tokens, so a rule in the tool is also a rule about cost, and that is the owner's to decide.

## Expected outcome
The owner has said which tickets need QA before they close, and the tool holds exactly that.

## Proposed change
For the owner to choose between: the tool refuses to close any ticket without a QA verdict for its last commit;
the tool refuses it only for tickets whose `paths` touch the game, a check or the gate, and lets documents and
records close on the reviewer's word; or nothing changes in the tool and the rule stays the orchestrator's.
Built only after the owner's choice, as the chosen form.

## Accepted when
- The owner's choice is in the ticket (`owner_yes`), and a test for each case of the chosen form fails without
  the change.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: depends_on set to 'TLS-171' (it was '-').
