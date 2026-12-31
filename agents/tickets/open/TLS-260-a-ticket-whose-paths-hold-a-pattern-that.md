---
id: TLS-260
team: tools
owner_team: engineering
title: A ticket whose paths hold a pattern that can reach a `.claude/` folder is not a documents-only ticket
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31: two follow-ups from QA of the fourteen tickets closed at f59783a3 (QA N)
evidence: `agents/tickets/ticket.py`, `documents_only()` (read Dec 31): a pattern counts by its fixed start alone, so `docs/*/.claude/a.py` counts as a record under `docs/`, and a ticket with only such paths closes without QA's word; the generated page `docs/ops/reference/ticket-states.md` says so since TLS-214; the review of TLS-214 named it (the ticket's Log, the orchestrator's note (3)) and QA of TLS-214 found the announced proposal not filed; no `.claude/` folder exists below `docs/`, `agents/results/` or `agents/tickets/proposals/` today
depends_on: -
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, agents/tickets/README.md, docs/ops/reference/ticket-states.md
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets test_reference; python3 agents/orchestrator/reference.py --check; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
A ticket whose paths are all documents or records closes without QA's word. Nothing in a `.claude/` folder
counts as a document, because those files steer agents. The test reads a pattern only up to its first
wildcard: a pattern such as `docs/*/.claude/a.py` has the fixed start `docs/` and counts as a record, though
it can name a file in a `.claude/` folder below `docs/`. No such folder exists today, so nothing is open
now; the rule has a gap that a later folder would fall into. Closing it changes which tickets need QA's
word, which is the owner's rule, so the owner decides.

## Expected outcome
The owner has chosen one of: (a) a pattern that names `.claude` in any of its parts is never
documents-only (the strict reading: such a ticket needs QA's word); (b) the ticket tool refuses such a
pattern in `paths` outright; (c) it stays as it is, with the gap named on the reference page as today.
The tool, its tests and its reference page say what was chosen.

## Proposed change
- For (a): `documents_only()` reads every part of a pattern, not only its fixed start; tests for patterns
  with the folder's name after a wildcard, in capitals, and as a part's beginning; the fingerprints in
  `agents/orchestrator/reference.py` and the page written again.
- For (b): `paths_fault()` refuses the pattern, with the same tests; no ticket in the folder has such a path
  today (to be shown).
- For (c): nothing changes; this ticket is rejected with the owner's words.

## Accepted when
- The owner's choice is recorded on the ticket with its day.
- For (a) or (b): the new tests fail without the change; `reference.py --check`: 0 differ; `ticket.py check`:
  0 faults, and no existing ticket changes its answer (shown by a list before and after).

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bf.md.
