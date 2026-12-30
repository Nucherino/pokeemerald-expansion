---
id: DOC-011
team: docs
owner_team: documentation
title: Four pictures for the student: the parts, a change's way, the layers of safety, locks and what fails
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: two sets of documents for two readers
evidence: agents/results/audit-dec30/plan.md, section 7; docs/team-setup.png shows round 4's fleet, not the parts and their rules
depends_on: -
paths: docs/learn/diagrams/
assignee: doc-keeper-3
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The one picture in the documents (`docs/team-setup.png`) shows the fleet of round 4. Nothing shows how the
repository, its two branches, the game, the simulator, the evidence, the tickets, the queue and the push gate
hang together, which steps a change takes, where the safety is thin, or what a lock does when a job hangs.

## Expected outcome
Four diagrams a student can read on a phone, each true line by line.

## Proposed change
Four new pages, each with one Mermaid diagram (GitHub draws it), a paragraph on how to read it, and a table
"where each line comes from" that gives, for every arrow, the file and place that shows the relation:
1. `docs/learn/diagrams/1-the-parts.md`: the repository, `dev`, `master`, the game and its ROM, the simulator,
   the store of a round's evidence, the ticket tool, the queue, the push gate. Only relations the repository
   shows.
2. `docs/learn/diagrams/2-a-changes-way.md`: ticket, builder, independent reviewer, QA, push gate, `dev`: the
   ticket tool's real states and allowed moves, and the ways back (a review finds a fault, a check fails, a ticket
   is blocked, deferred or rejected).
3. `docs/learn/diagrams/3-layers-of-safety.md`: the hook on the pushing machine, GitHub's own checks, the
   branches' protection, and the places where one failure is enough. What is built, what is switched off and what
   waits for the owner are told apart by shape and words, not by colour alone.
4. `docs/learn/diagrams/4-locks-and-failures.md`: a live emulator, the build that asks `locks.py busy`, waiting,
   running, the time limits, the failure states, and `agents/teams/worktree.sh` noticing a source file that a
   later commit took away. With one comparison from everyday life, tied to the real states by their names.

## Accepted when
- Each diagram is drawn without an error by mermaid-cli, and the builder and the reviewer each looked at the
  picture.
- Every arrow has a row in its table, and the reviewer read the place each row names.
- The names of states are those of `agents/tickets/ticket.py` and `agents/orchestrator/locks.py`.
- A diagram has at most about 25 boxes, so that it can be read on a phone.
- Nothing is drawn as built that is switched off, missing or waiting for the owner.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, orchestrator: Decision: a page that another ticket writes is named in plain words, without a link or a code span (the documents' check fails a link whose target is not in this checkout), and listed in the builder's report; DOC-018 turns those into links.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-3' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
