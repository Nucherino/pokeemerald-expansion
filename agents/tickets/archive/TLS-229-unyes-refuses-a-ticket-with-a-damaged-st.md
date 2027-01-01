---
id: TLS-229
team: tools
owner_team: engineering
title: `unyes` refuses a ticket with a damaged status in one line, and the page of the ticket states shows the way back from a yes
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews of TLS-180 and TLS-215 (Dec 30, 21:35 UTC)
evidence: the code review of TLS-180 at `efb5bdb2` (Dec 30), two notes: on a ticket whose head has a yes and a status the tool does not know (typed by hand), `unyes` ends in a traceback and not in a line that begins "refused:" (nothing is written); a ticket held from `implementing` whose paths another ticket is now building cannot be moved back, so its yes cannot be taken back until the other ticket leaves; the builder's note: the state table of `docs/ops/reference/ticket-states.md` shows `move` only, so the step from approved to proposed that `unyes` takes is not on it
depends_on: TLS-180
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/ticket-states.md
assignee: coder-28
reviewer: tools.reviewer-13
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets test_reference; python3 agents/tickets/ticket.py check; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
Three small points left by TLS-180. `unyes` on a ticket with an unknown status ends in a traceback. A held
ticket whose way back is blocked by another ticket's paths keeps its yes until that ticket leaves, and the
refusal does not say so. The generated page of the ticket states does not show that `unyes` takes an approved
ticket back to proposed.

## Expected outcome
Each refusal of `unyes` is one line that says what to do, and the page shows the step.

## Proposed change
Test the status before the tool looks it up. Where the way back is refused for a shared path, say in the
refusal which ticket holds it. Add the step to the page through its script, with its pin in the script's test.
No refusal of the tool is taken away.

## Accepted when
- Tests in made-up ticket folders for the first two points that fail before.
- `reference.py --check`: 0 differ; the page names the step; `ticket.py check` on the repository: 0 faults.

## Decided
2027-01-01: complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578): the reviewer's accept and QA's ready stand for the files as landed.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-as.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-30, orchestrator: For this ticket's builder and writer, from the documents' review of TLS-180 (Dec 30): docs/learn/diagrams/2-a-changes-way.md (the picture and the table of moves) does not show that `unyes` takes an approved ticket back to proposed; docs/ops/how-to/14-escalate-owner-gated-work.md (Rollback) and agents/tickets/README.md (the paragraph on `unyes`) do not say that a ticket held from implementing cannot go back while another ticket is building its paths. Both are written with this ticket's documents.
- 2026-12-31, orchestrator: For this ticket's builder, from QA of TLS-180 (Dec 31, at 3674d175): the refusal of `unyes` for a ticket in implementing, testing or review names 'move ID implementing, then move ID approved'; for a ticket in review whose path another ticket is building, 'move ID implementing' is itself refused (they share a path), so its yes cannot be taken back until the other has left. Cover the state review as well as a ticket held from implementing: the line says what can be done then, and docs/ops/how-to/14-escalate-owner-gated-work.md, Rollback, names the exception (the writer's).
- 2027-01-01, the orchestrator: assignee set to 'coder-28' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-28: Built on a machine of its own (branch claude/build-slot-5, ac290017, 10 minutes): unyes refuses, in one line, a status the tool does not know (it was a traceback) and names the file and the states to write; where the way back is closed by another ticket building a shared path, the line names that ticket and the steps to take. 5 of 5 checks. Not fixed: older edges of unyes the report lists (a held ticket with an unknown resume; a held review ticket with verdicts and no holder; a reviewer's name with a space).
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-13' (it was '-').
- 2027-01-01, tools.reviewer-13: verdict accept for commit ac290017456664ab69070e5303e970fd26b5aa5f: The machine's reviewer: accept after 1 fix round (for a held review ticket with a verdict the new line named a move without --commit; fixed).
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit c4a0bdafc6187481db99e85b4256476ae548e1f9: QA of the tools batch at c4a0bdaf: ready. The old ticket.py fails the new tests; a page edited by hand is reported; reference.py --check 0 differ. Should-fix: docs/ops/how-to/14, Rollback, leaves out the exception for shared paths. Paper: agents/work/ideas-1/reviews/qa-tools14.md.
- 2027-01-01, the orchestrator: review to complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578): the reviewer's accept and QA's ready stand for the files as landed.
