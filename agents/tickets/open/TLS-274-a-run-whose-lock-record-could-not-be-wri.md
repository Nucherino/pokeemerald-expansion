---
id: TLS-274
team: tools
owner_team: engineering
title: A run whose lock record could not be written does not end with the command's own 0
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: three notes of the last landing's second readers
evidence: The second reader of the guard `gate` at the audit's last landing (Dec 31; QA, range 531e5929..d0984785), a note in its own words: "A run that was 127 or a traceback on dev can now exit 0 when the lock record fails after the command started and the command has already ended. The exit code is the command's real one, and it needs a disk or holders-file fault plus a command that ends first (possible while bind waits up to 30 s for the guard). No earlier QA sentence names it. It does not stop the push; a follow-up ticket could decide whether it should be 2." It tried the old script against the new in made-up lock folders with `bind` made to wait 1 s and fail and the command `true`: the old one raised or ended with 127, the new one ended with 0. The line is in `run()` of `agents/orchestrator/locks.py`: `code = own if by_itself and not leaves else 2` (since TLS-127).
depends_on: -
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, docs/WORKFLOWS.md, docs/ops/reference/lock-states.md
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_run_job
tokens: 0
---

## What
Since TLS-127, `run()` of the lock script starts the command and then writes the holder's record. When that record cannot be written (a damaged holders file, a full disk, or another program that holds the lock folder's guard longer than the script waits) and the command has already ended by itself, the run returns the command's own exit code, 0 included. This holds for the kinds of job that leave no program running; a players' kind, which leaves its games running, already ends with 2 there. Before TLS-127 such a run ended with 127 or with a traceback. So a check or a job whose lock was never recorded can be recorded as passed (`pre_push.py`) or as done (`run_job.py`). The test of the change must use a kind that leaves no program running. (Made exact on Dec 31 after QA's look at this ticket: the kinds it concerns, and the third cause.)

## Expected outcome
A run whose lock record failed never ends with 0: its result is counted neither as a pass nor as done.

## Proposed change
In that branch the run returns 2 whatever the command returned, and its line says so. A test in a made-up lock
folder with the writing made to fail and a command that ends with 0. The pages that describe the lock script's
exit codes say it. This is a new refusal of a tool that people use, so it waits for the owner (the owner's rule
for follow-up tickets, Dec 30).

## Accepted when
- The new test fails on today's script and passes on the changed one.
- The orchestrator's tests pass, and a second party gives its word for the lock script at the push (guard `gate`).

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bo.md.
- 2026-12-31, orchestrator: section 'What' written.
