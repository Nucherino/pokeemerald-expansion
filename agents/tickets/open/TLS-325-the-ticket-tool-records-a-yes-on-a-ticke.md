---
id: TLS-325
team: tools
owner_team: engineering
title: The ticket tool records a yes on a ticket it then cannot move, change or take the yes from
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: TLS-323: 'yes' was accepted while the ticket was analyzed with nothing under 'What'; after it 'section' is refused (yes recorded), 'unyes' is refused (analyzed) and 'move proposed' is refused (nothing under 'What')
depends_on: -
paths: agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py
assignee: coder-66
reviewer: -
tests: python3 -m unittest agents.orchestrator.tests.test_tickets; python3 agents/tickets/ticket.py check; python3 tests/docs_check.py
tokens: 0
---

## What
The ticket tool accepted 'yes' on a ticket in 'analyzed' whose 'What' was empty (TLS-323). After that 'section' was refused (a yes is recorded), 'unyes' was refused (the ticket is analyzed) and 'move proposed' was refused (nothing under 'What'). The ticket could only be rejected and filed again.

## Expected outcome
A yes is recorded only on a ticket that can go on from there, so no ticket can reach a state it cannot leave.

## Proposed change
In agents/tickets/ticket.py: 'yes' is refused, with a line that says what to do first, unless the ticket is in 'proposed' (or later) with all four sections filled. Nothing else changes: no yes that is accepted today on a proposed ticket is refused. agents/tickets/README.md says the order in one sentence.

## Accepted when
A test in agents/orchestrator/tests/test_tickets.py plays TLS-323's steps (new, move analyzed, yes) and sees the refusal with its line, then the right order (sections, analyzed, proposed, yes, approved) pass; the test fails on today's tool; the other tests of the file pass; 'ticket.py check' reports 0 faults on the real tickets.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'python3 -m unittest agents.orchestrator.tests.test_tickets; python3 agents/tickets/ticket.py check; python3 tests/docs_check.py' (it was '-').
- 2027-01-02, the orchestrator: size set to 'small' (it was 'small').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool ticket that makes a check stricter (the owner's standing yes, Jan 1, 2027): the tool refuses one more thing and lets nothing new pass.
- 2027-01-02, the orchestrator: assignee set to 'coder-66' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
