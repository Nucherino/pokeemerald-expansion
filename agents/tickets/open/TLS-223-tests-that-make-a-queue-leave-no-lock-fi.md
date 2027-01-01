---
id: TLS-223
team: tools
owner_team: engineering
title: Tests that make a queue leave no lock file in the machine's real lock folder
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: the builder of TLS-127 (Dec 30): about 1,159 leftover `queue-*.lock` files in `~/.cache/monotype-locks`; counted by the orchestrator on Dec 30 at 21:30 UTC: 1,192; `agents/orchestrator/scheduler.py`, the queue's lock file is `queue-` and twelve hex digits of the checkout's path, in the machine's lock folder; tests of `agents/orchestrator/tests/` that make a queue in a made-up repository do not set a lock folder of their own
depends_on: -
paths: agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_sim_jobs.py, agents/orchestrator/tests/test_gate_parts.py
assignee: coder-27
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
Every test that makes a queue in a made-up repository takes the queue's lock in the machine's real lock
folder, under a name made from the made-up path, and the file stays. A run of the folder leaves a few dozen;
the machine held 1,192 on Dec 30. They are empty and hold nothing, but they are files outside the test's own
folder, which the tests' own rule forbids, and they bury the two files a person looks for there.

## Expected outcome
A run of the orchestrator's tests leaves the machine's lock folder as it found it.

## Proposed change
The tests' helpers that build a made-up repository set `MONOTYPE_LOCKS` to a folder inside it for everything
they start. One test counts the real folder's files before and after a queue is made. The files that are there
are left alone by the tests: removing them is a line in the commands document for a person to run when no job
holds a lock.

## Accepted when
- The new test fails before the change and passes after it.
- `ls ~/.cache/monotype-locks | wc -l` is the same before and after a run of the whole folder.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-30, orchestrator: From QA of TLS-127 (Dec 30): QA's own run of the queue's tests probably added empty queue-*.lock files to the machine's real lock folder, as this ticket says every such run does.
- 2027-01-01, the orchestrator: assignee set to 'coder-27' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
