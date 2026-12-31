---
id: TLS-275
team: tools
owner_team: engineering
title: The lock script says what it cannot do where the system has no process handles
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: three notes of the last landing's second readers
evidence: The second reader of the guard `gate` at the audit's last landing (Dec 31; QA, range 531e5929..d0984785), in its own words: "Where os.pidfd_open fails (a kernel before 5.3, says the file) nothing is signalled, so a kind's time limit, a players job's too, no longer stops the command there. The lock stays held. Read from the code, not tried." The function is `signalled()` of `agents/orchestrator/locks.py` (since TLS-127); its own comment says: "Without such handles (a kernel before 5.3) nothing is signalled at all."
depends_on: -
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, docs/WORKFLOWS.md, docs/ops/reference/lock-states.md
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_run_job
tokens: 0
---

## What
Since TLS-127 the lock script stops a program only through a process handle, so that a process number given out
again is never signalled. Where a system has no such handles, nothing is signalled at all: a kind's time limit, a
players' job's too, no longer stops the command there, and the lock stays held. The cloud machines of this audit
have such handles; a machine with an older system is not known to be in use.

## Expected outcome
The limit is not met by surprise: either a job is refused at its start where the handles are missing, or the
limit is written where the lock script is described. The owner chooses.

## Proposed change
One of two, as the owner answers. A refusal: `run()` starts no job when the system gives no process handle for
the script's own process, and says why in one line; a test with that call made to fail. Or a sentence: `docs/WORKFLOWS.md`,
"Jobs and locks", says that on such a system a time limit stops nothing. The refusal is a new refusal of a tool
that people use, so the ticket waits for the owner.

## Accepted when
- With the refusal: the new test fails on today's script and passes on the changed one; the orchestrator's tests
  pass; a second party gives its word for the lock script at the push.
- With the sentence: it is in the page, and `python3 tests/docs_check.py` passes.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bo.md.
