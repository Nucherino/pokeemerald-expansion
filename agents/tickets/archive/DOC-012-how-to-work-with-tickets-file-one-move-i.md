---
id: DOC-012
team: docs
owner_team: documentation
title: How to work with tickets: file one, move it, give it a builder, a reviewer and QA
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. written, reviewed by an agent that wrote none of it (three fix rounds), and found ready by QA on the merged state (fa64aab4)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, orchestrator: Decision: a page that another ticket writes is named in plain words, without a link or a code span (the documents' check fails a link whose target is not in this checkout), and listed in the builder's report; DOC-018 turns those into links.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-4' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: doc-keeper-4 (f31ba489): guides 02 to 06 in docs/ops/how-to/. doc-keeper-10 (c6a60b93): the review's five points. doc-keeper-14 (09ba97b3, 04a93497): what set and move really do, the tests for section and for the owner's yes named, three smaller points.
- 2026-12-30, code-reviewer: Review: ACCEPT with two should-fix points at f31ba489 (16 commands run again, 140 statements read against ticket.py); FIX asked at c6a60b93 (two points) and at 09ba97b3 (one point, three notes); ACCEPT at 04a93497: every changed sentence agrees with ticket.py and with the test it names; the eight headings are in order on all five pages; no rollback is made up; the unit tests were read, not run.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as 66f7aa8a; in the main checkout the documents' check reads 61 documents with 0 missing paths and 0 stale commands. DOC-018 runs every shown output once more on the merged state.
- 2026-12-30, qa-release: QA of the merged guides (66f7aa8a), read at fa64aab4 in a checkout of its own: READY. Every shown command and move of guides 02 to 06 was tried on a throwaway copy and none was refused on its normal path; 45 quoted refusals provoked, all word for word; the moves table of the code matches guide 03; the tool refuses the builder as reviewer and has no QA state, as the guides say; the five worktree refusals match; 47 links resolve; docs check 0 and 0; 42 ticket tests OK. Six should-fix points and four notes go to DOC-018 (first: a move from review back to implementing needs free paths).
- 2026-12-30, orchestrator: review to complete. written, reviewed by an agent that wrote none of it (three fix rounds), and found ready by QA on the merged state (fa64aab4)
