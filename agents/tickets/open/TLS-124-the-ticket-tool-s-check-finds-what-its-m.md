---
id: TLS-124
team: tools
owner_team: engineering
title: The ticket tool's check finds what its moves refuse
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings tix-1, tix-4, tix-5, tix-6, tix-7 and the verifier's "missed" 1 (all confirmed), tix-3 (partly)
depends_on: TLS-123
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md
assignee: coder-11
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
`ticket.py check` is said to report every ticket that is not as the tool would have left it. It does not notice a
reviewer who built the ticket earlier, a ticket being built whose dependency is not complete, dependencies in a
circle, or a ticket past `proposed` with an empty "Accepted when": a hand edit or `set depends_on` gets these
past it. With two files of one id, `log`, `set` and `move` write into whichever sorts first. `--by` may hold a
new line, which writes a heading into a ticket's Log. A ticket in `testing` reaches `rejected` by way of
`blocked`, which the README's table says cannot be. A write computes the standing faults once for every fault.
When the board cannot be written after the ticket was, the tool says "refused" although the ticket changed. And
no command writes a section, so a ticket made with `new` needs a hand edit before it can be proposed.

## Expected outcome
`check` reports each of these, the tool refuses to write to an id that two files share, and no argument can
write a line of its own.

## Proposed change
- `faults()`: an earlier builder as reviewer; from `implementing` on, a dependency that is not complete; a circle
  of dependencies; from `proposed` on, an empty "What" or "Accepted when" (tickets brought over from the old form
  excepted, as today).
- `find()`: two files with one id is a refusal for `log`, `set`, `move` and `yes`, naming both files.
- `--by` must be one line of the names the tool already knows as a "who".
- A held ticket is rejected only where its `resume` state could be; the README's table says the same.
- The standing faults are computed once a write.
- A failure after the ticket was written says what was written and what was not.
- `ticket.py section ID NAME TEXT` writes "What", "Expected outcome", "Proposed change" or "Accepted when" of a
  ticket that is not yet `approved`, with a Log line.

## Accepted when
- One test for each line above that fails on today's tool (the report shows that run).
- `ticket.py check` on the real tickets still reports 0 faults, or the report lists each fault it now finds: none
  is repaired by the coder.
- Every test of `agents/orchestrator/tests` passes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, orchestrator: assignee set to 'coder-11' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
