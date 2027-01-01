---
id: TLS-223
team: tools
owner_team: engineering
title: Tests that make a queue leave no lock file in the machine's real lock folder
status: complete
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
reviewer: merge.reviewer-2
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
2027-01-01: complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578); a merge reviewer accepted the files as landed.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-30, orchestrator: From QA of TLS-127 (Dec 30): QA's own run of the queue's tests probably added empty queue-*.lock files to the machine's real lock folder, as this ticket says every such run does.
- 2027-01-01, the orchestrator: assignee set to 'coder-27' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-27: Built on a machine of its own (branch claude/build-slot-4, 0fc21f93, 45 minutes): four tests of test_scheduler.py took the queue's lock in the machine's lock folder and the file stayed; a helper gives a test a lock folder of its own; a new test runs those four with a made-up HOME and fails when any file is left (before the fix: 4 queue files). The reviewer ran the whole folder on the change: 1023 tests, OK, no queue file left. Not fixed: test_locks.BuildGuard still makes one fixed file in the default lock folder (outside the paths); the proposed line in docs/WORKFLOWS.md on removing old queue lock files is not written (outside the paths).
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-14' (it was '-').
- 2027-01-01, tools.reviewer-14: verdict accept for commit 0fc21f9369e1ffb6d49b9fb2df3a27b76926e91d: The machine's reviewer: accept after 0 fix rounds.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit c4a0bdafc6187481db99e85b4256476ae548e1f9: QA of the tools batch at c4a0bdaf: ready. A full run with a lock folder of its own left only guard.lock, no queue files; the orchestrator's tests 1028 OK. Paper: agents/work/ideas-1/reviews/qa-tools14.md.
- 2027-01-01, the orchestrator: reviewer set to 'merge.reviewer-2' (it was 'tools.reviewer-14').
- 2027-01-01, merge.reviewer-2: verdict accept for commit 43d8257825d906d256441af4d8f8cdb5a25e0c16: Merge review at 43d82578: accept. Only test_scheduler.py differs: TLS-194's authorize test. The other three files are identical; own_locks and the new lock-folder test are present.
- 2027-01-01, the orchestrator: review to complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578); a merge reviewer accepted the files as landed.
