---
id: TLS-101
team: tools
owner_team: engineering
title: Tickets: the new fields and states, legal moves, an open folder, proposals filed by one script
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-29: Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation.
size: hard
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
depends_on: -
paths: `agents/tickets/`, `tests/evidence_check.py` (only what the migration needs), `tests/tools_check.py`, `agents/orchestrator/tests/`, `agents/teams/README.md`, `.claude/agents/`, `docs/`
assignee: orchestrator
reviewer: code-reviewer
tests: agents/orchestrator/tests/test_tickets.py; ticket.py check on all 274; tests/evidence_check.py; tests/tools_check.py (Evidence); tests/docs_check.py
tokens: 739711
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

## Decided
2026-12-30: complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.

## Log
- 2026-12-29, the orchestrator: the owner's yes of 2026-12-29 recorded: "Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation."
- 2026-12-29, the orchestrator: depends_on set to '-' (it was 'unknown').
- 2026-12-29, the orchestrator: priority set to 'normal' (it was 'unknown').
- 2026-12-29, the orchestrator: discovered to analyzed.
- 2026-12-29, the orchestrator: analyzed to proposed.
- 2026-12-29, the orchestrator: proposed to approved.
- 2026-12-29, the orchestrator: assignee set to 'orchestrator' (it was 'unknown').
- 2026-12-29, the orchestrator: approved to implementing.
- 2026-12-29, the orchestrator: tests set to 'agents/orchestrator/tests/test_tickets.py; ticket.py check on all 274; tests/evidence_check.py; tests/tools_check.py (Evidence); tests/docs_check.py' (it was 'unknown').
- 2026-12-29, the orchestrator: implementing to testing.
- 2026-12-29, the orchestrator: reviewer set to 'code-reviewer' (it was 'unknown').
- 2026-12-29, orchestrator: built it: ticket.py has the nineteen fields and eleven states, the legal moves with what each needs, open/ and archive/, the words propose, yes, move, log and check, the refusal of one name as builder and reviewer, of a needed yes that is missing, of two tickets being built on a common path, and of writing in a linked worktree. migrate.py carried all 274 tickets over (text untouched, nothing guessed: unknown where the old form recorded nothing) and migration.tsv lists them. tests/evidence_check.py reads a reopened ticket in open/. 18 tests in agents/orchestrator/tests/test_tickets.py; ticket.py check: 274 tickets, 0 faults; evidence_check: 0 changed. Not held by the tool, and said in the guide: a second clone can number tickets, and a name is only a name.
- 2026-12-29, the orchestrator: testing to review.
- 2026-12-29, the orchestrator: Second review, fixes: a header value that looks like the header's end no longer breaks the ticket; a damaged header is reported by check and refused by every other word instead of failing; propose takes back what it wrote whatever goes wrong; seen and tokens are plain digits; paths have one spelling where they are set and where a ticket starts being built; the builder is not the reviewer by any spelling, the builder does not change in testing or review, and an earlier builder is never the reviewer; a reopened ticket sets its old yes, builder, reviewer and tests aside; needs_owner yes is not set back to no; the lock has a limit and a test with eight writers; agents/tickets/proposals/ is tracked. The guide no longer says more than the tool does.
- 2026-12-29, orchestrator: Second review: accept, with notes, now closed: a name with a mark in it (o'neil) is refused, so the Log can always be read again for earlier builders; the word the is taken off a name only as a word of its own (theo is not o); seen and tokens have at most 15 digits; a migration table, a proposals file or a board that cannot be read is refused in one line; every ticket needs its sections What, Proposed change and Log; a test now fails without the write lock.
- 2026-12-30, orchestrator: Third look: accept.
- 2026-12-30, orchestrator: review to complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
