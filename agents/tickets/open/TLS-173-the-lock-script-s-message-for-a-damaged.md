---
id: TLS-173
team: tools
owner_team: engineering
title: The lock script's message for a damaged file says what can be checked
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: the Log of DOC-014 (the writer's and the reviewer's note of Dec 30 on guide 11); agents/orchestrator/locks.py (the message for a status file it cannot read)
depends_on: -
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, docs/ops/how-to/11-triage-a-failed-lock.md
assignee: coder-92
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_locks.py; python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
When the file that says who holds a lock cannot be read, `locks.py` tells the reader to delete it "only when
nothing that `locks.py status` could not show you is running". But `status` then shows only that message and no
holder, so the sentence asks for a check that the script itself has just made impossible.

## Expected outcome
The message names what the reader can look at instead: the processes that hold the lock file open, by the
operating system's own list.

## Proposed change
- The message names a read-only command that lists the processes holding the lock file (the one the script's
  own tests use, or `fuser`/`lsof` where the machine has it), and says to delete the status file only when that
  list is empty.
- Guide 11 quotes the new message.

## Accepted when
- A new test, failing without the change: a damaged status file under a held lock gives the new message, and
  the command it names, run in the test, lists the holder.
- The existing tests pass; `python3 agents/orchestrator/reference.py --check`: 0 differ after the pages are
  written again.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: proposed to approved. a fault of a tool shown by a run of Dec 30 (its evidence line); tool fixes are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work; not started under the audit's present scope
- 2026-12-30, orchestrator: assignee set to 'coder-92' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
