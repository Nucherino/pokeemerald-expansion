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
