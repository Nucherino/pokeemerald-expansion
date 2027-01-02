---
id: TLS-329
team: tools
owner_team: engineering
title: A ticket whose paths name a file the evidence check watches is flagged when it is written, and the builder's brief runs the evidence check
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator
evidence: BUG-025 named app/src/monotype/sim.c in its paths; the fault was found only by the push gate, after the candidate was built, planned and on five check machines (agents/results/rounds/landing-16-first)
depends_on: TLS-325, TLS-326
paths: agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/BUILDER.md, agents/orchestrator/tests/test_tickets.py
assignee: coder-86
reviewer: -
tests: python3 -m unittest agents.orchestrator.tests.test_tickets agents.orchestrator.tests.test_build_parts; python3 agents/tickets/ticket.py check; python3 tests/docs_check.py
tokens: 0
---

## What
BUG-025 named app/src/monotype/sim.c in its paths. The evidence check (tests/evidence_check.py, FILES) watches that file's bytes, so the change could never reach dev without the owner's yes for the check's table; nobody saw it until the push gate, after the candidate was built, planned and on five check machines.

## Expected outcome
Such a ticket is seen when it is written, and a builder's own checks find a changed watched file before it publishes.

## Proposed change
(1) agents/tickets/ticket.py: 'set ID paths' and 'check' print a warning line for a ticket whose paths name one of the evidence check's FILES or a path under its FOLDERS that may not change ('this file is watched by the evidence check: the change needs the owner's yes for its table, or another way'); the list is read from tests/evidence_check.py as text or through a small shared table, never by importing a script that runs something. A ticket so flagged cannot move to 'approved' unless needs_owner is yes. (2) agents/orchestrator/BUILDER.md: the builder's checks before publishing include python3 tests/evidence_check.py for every ticket, and a failure is a must-fix. (3) agents/orchestrator/CHECKER.md is not changed.

## Accepted when
Tests in agents/orchestrator/tests/test_tickets.py: a ticket with app/src/monotype/sim.c in its paths gets the warning and is refused at 'approved' without needs_owner; BUG-031 (needs_owner yes, with its yes) passes; a ticket with other paths gets no warning; they fail on today's tool. 'ticket.py check' on the real tickets: 0 faults (warnings are not faults). The brief names the evidence check.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/BUILDER.md, agents/orchestrator/tests/test_tickets.py' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'python3 -m unittest agents.orchestrator.tests.test_tickets agents.orchestrator.tests.test_build_parts; python3 agents/tickets/ticket.py check; python3 tests/docs_check.py' (it was '-').
- 2027-01-02, the orchestrator: size set to 'normal' (it was 'small').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool ticket that makes a check stricter (the owner's standing yes, Jan 1, 2027): one more refusal in the ticket tool and one more check for a builder.
- 2027-01-02, the orchestrator: depends_on set to 'TLS-325, TLS-326' (it was '-').
- 2027-01-02, the orchestrator: assignee set to 'coder-71' (it was '-').
- 2027-01-02, the orchestrator: assignee set to 'coder-86' (it was 'coder-71').
- 2027-01-02, orchestrator: approved to implementing.
