---
id: DOC-012
team: docs
owner_team: documentation
title: How to work with tickets: file one, move it, give it a builder, a reviewer and QA
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: two sets of documents for two readers
evidence: agents/results/audit-dec30/plan.md, section 7; agents/tickets/README.md is the tool's reference and has no step-by-step recipe
depends_on: -
paths: docs/ops/how-to/02-create-a-ticket.md, docs/ops/how-to/03-move-a-ticket.md, docs/ops/how-to/04-assign-a-builder.md, docs/ops/how-to/05-assign-a-reviewer.md, docs/ops/how-to/06-assign-qa.md
assignee: doc-keeper-4
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
`agents/tickets/README.md` says what the ticket tool is. An engineer in the first two years, new to this
repository, needs recipes for the five things done with it every day, with what to do when the tool refuses.

## Expected outcome
Five guides that someone comfortable with Git and a command line can follow on the first day without breaking a
rule of the tool or of the teams.

## Proposed change
Five new guides in `docs/ops/how-to/` (the numbers are those of the owner's list of sixteen):
`02-create-a-ticket.md` (`new`, `propose FILE`), `03-move-a-ticket.md` (each move and what it needs),
`04-assign-a-builder.md` (assignee, paths, the worktree, one ticket a coder, three at once, no shared paths),
`05-assign-a-reviewer.md` (a reviewer that did not build it, however the name is spelled),
`06-assign-qa.md` (how QA's verdict is recorded and what closes a ticket).
Each guide has these eight headings, in this order: Preconditions; Command or action; Expected result; Evidence to
inspect; If it fails; Blast radius; Rollback; Escalation. Each says who may do the step (the orchestrator, the
owner). Rollback names only what the repository defines; where no way back is defined, the guide says "no
rollback is defined" and what that means. Basic Git and programming are not explained.

## Accepted when
- Every command and option exists in `agents/tickets/ticket.py` and behaves as the guide says: a command that
  writes was tried on a scratch copy of the tickets folder, never on the real tickets, and the guide's evidence
  names the test in `agents/orchestrator/tests/test_tickets.py` that shows the behaviour.
- Every refusal a guide quotes is a line the tool prints.
- No guide tells the reader to start an agent as a routine step: starting agents is the orchestrator's.
- The eight headings are in every guide; no rollback command is made up.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, orchestrator: Decision: a page that another ticket writes is named in plain words, without a link or a code span (the documents' check fails a link whose target is not in this checkout), and listed in the builder's report; DOC-018 turns those into links.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-4' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
