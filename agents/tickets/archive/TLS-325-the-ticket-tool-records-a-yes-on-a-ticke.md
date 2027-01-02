---
id: TLS-325
team: tools
owner_team: engineering
title: The ticket tool records a yes on a ticket it then cannot move, change or take the yes from
status: complete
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
reviewer: tools.reviewer-32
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
2027-01-02: complete. Landed on dev with the seventeenth landing (19 checks here and five story parts on check machines, five guards' words from a second party); QA's ready and the reviewer's accept are on the ticket.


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
- 2027-01-02, coder-66: Built in a worktree of its own (15ce9df6, cherry-picked). 'yes' is refused unless the ticket is proposed or later with all four sections; the line says what to write and to move first. Tests: 95 pass; six new ones fail on the old tool. Existing tests that recorded a yes at 'discovered' got their sections or the move first. ticket check 633 tickets, 0 faults; docs check, reference check, test_reference 48, test_workflows 28 pass. Noted: real yeses were taken at 'discovered' before (BAL-047, BAL-051) and one with an empty section (TLS-320); such a yes is refused from now on. Not edited, outside the paths: how-to pages 03 and 14 do not mention the order.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-32' (it was '-').
- 2027-01-02, tools.reviewer-32: verdict accept for commit 31228239f14b25168ecc40b1e23370d70bf72c48: Accept, no must-fix. TLS-323's steps are refused at 'yes', and section and move then work; yes is refused at discovered, analyzed and proposed with an empty section, accepted at proposed and later; no state was found that a ticket cannot leave; approved still asks a needs_owner ticket for its yes; no changed test lost an assertion; 95 tests pass and the new ones fail on the old tool; check 0 faults. Notes: two how-to pages (03, 14) show an order that is now refused; real tickets with an earlier yes stay valid.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit df8628db233ee151e486784d74ff1dea2384edbe: Ready. On a scratch copy the refusal's own steps led a blocked ticket to its yes and to approved; six new tests fail on the old tool. Note: a ticket that already holds a yes below proposed is told to write sections, which 'section' refuses there; no real ticket is in that state. Orchestrator tests: 326 pass (test_scheduler run by discover: named as a module it fails on an import of test_locks, the same on dev).
- 2027-01-02, orchestrator: review to complete. Landed on dev with the seventeenth landing (19 checks here and five story parts on check machines, five guards' words from a second party); QA's ready and the reviewer's accept are on the ticket.
