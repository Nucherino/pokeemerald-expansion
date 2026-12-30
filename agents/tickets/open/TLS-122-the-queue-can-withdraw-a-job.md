---
id: TLS-122
team: tools
owner_team: engineering
title: The queue can withdraw a job
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, finding queue-3 (partly: `started` is allowed for a waiting job that runs here)
depends_on: TLS-113
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py
assignee: coder-46
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
tokens: 0
---

## What
No command takes a job out of the queue. A waiting or assigned job that is no longer wanted (a check of a commit
that has been replaced), or an assigned entry that a change of settings made invalid, stays until `queue.json` is
edited by hand, and an invalid entry blocks every start.

## Expected outcome
The orchestrator withdraws a job with one command, and the queue's history says who and why.

## Proposed change
`scheduler.py event withdrawn --job ID --reason TEXT [--session-ended]`: for a job that is waiting, assigned,
failed or invalid; refused for a running job (that is `slot-lost` or `failed`) and for a done one. An assigned
pool job's slot is freed as the queue's rule for sessions says. The entry stays in the file as `withdrawn` with
its reason and is never planned again.

## Accepted when
- Tests: each state above; the refusals; an invalid assigned entry no longer blocks the others once withdrawn;
  `status` shows withdrawn jobs apart; a replay of a file with the event gives the same queue.
- Every test of `agents/orchestrator/tests` passes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, orchestrator: From the review of TLS-113 (Dec 30): a job's record is not compared with the entry's slot; with today's commands a try number is not reused on another slot. Withdrawing a job must keep it so, or TLS-148 (the record names its slot) is built first.
- 2026-12-30, orchestrator: assignee set to 'coder-46' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-46: coder-46: `scheduler.py event withdrawn` added (commit 9be46eec, two files, 9 new tests); replay unchanged, check_config, docs_check and reference --check pass; full folder 432 of 433, the one failure is test_locks seeing the concurrent gate's emulators; docs text and commands.md regeneration left to the orchestrator.
- 2026-12-30, code-reviewer: Review of TLS-122 (9be46eec): accept. The new tests fail without the change; scope is the two ticket paths. To do with the merge: update WORKFLOWS.md and lock-states.md. Should fix: `add` still fails after withdrawing an entry whose command is not a list. Full folder: 431 of 433 passed, with one known load timeout and one test_locks failure caused by the gate's emulators.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the review at `9be46eec`, verdict accept with two points to fix). The first point is the documents, written at the merge by a writer and read by another reviewer; with it the usage line of `event withdrawn` moves into the first block of the script's opening text, so that the generated page of commands shows it. The second point is a fault of the code that was there before: after a withdrawal of an entry whose `command` is not a list, `add` still fails. It is filed as a ticket of its own with the reviewer's four notes. The reviewer's run of the whole folder: 431 of 433, with one known timeout under load and the lock status test (TLS-127).
