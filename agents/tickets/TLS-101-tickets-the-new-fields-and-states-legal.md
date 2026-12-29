---
id: TLS-101
team: tools
title: Tickets: the new fields and states, legal moves, an open folder, proposals filed by one script
status: open
needs_owner: no
size: hard
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
tokens: 0
---

## What
The audit's step 3.1 and the owner's directive, section 5: today's tickets have 10 fields and 6 states with no order enforced; anyone with a shell can number a ticket.

## Proposed change
`ticket.py` gets the fields and states of the audit's section 10, the legal moves between states, the refusal of one name as builder and reviewer, the refusal to pass `proposed` without a dated owner's yes where one is needed, `agents/tickets/open/` for open tickets, a `check` word, a `propose` word that files a team's proposals from one file, and a refusal to start a ticket whose paths overlap one that is being built. One script migrates the old files: every old field and every line of text is kept.

## Accepted when
- `ticket.py check` passes on every ticket after the migration; `tests/evidence_check.py` passes (the text of closed tickets has only gained lines).
- An illegal move, the same name as builder and reviewer, a needed yes that is missing, and two building tickets with a path in common are each refused (tests).
- A proposals file with three proposals becomes three tickets numbered by the tool; a proposal that names a number is refused.
- The board lists every ticket.

## Paths
`agents/tickets/`, `tests/evidence_check.py` (only what the migration needs), `tests/tools_check.py`, `agents/orchestrator/tests/`, `agents/teams/README.md`, `.claude/agents/`, `docs/`

## Log
