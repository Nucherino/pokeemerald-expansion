---
id: TLS-148
team: tools
owner_team: engineering
title: The queue's words name both ways a slot comes free, and a record names its slot
status: approved
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: the Log of TLS-113, the reviewer's notes (Dec 30)
depends_on: -
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/WORKER.md
assignee: -
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
tokens: 0
---

## What
Since TLS-113 a job's own record frees its slot. The refusal for an event without a record and the STOP order of a
plan still name only `--session-ended`. The record's slot is not compared with the entry's, and `WORKER.md` does
not say how a kept session pushes after its second job.

## Expected outcome
The queue's own lines tell the orchestrator both ways, a record made on another slot does not count, and the
worker's brief covers the second job.

## Proposed change
The two lines name `--record FILE` for `done` and `failed`; `record_fault` compares the record's slot with the
entry's; `WORKER.md` gains the step for a kept session's next push. The replay's output changes in those two
lines only, and the report shows the difference.

## Accepted when
- New tests: a record that names another slot is refused; the refusal and the STOP order name both ways.
- The replay of `lost-slot.json` differs from today's output only in the lines that name the ways.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: also, from QA and review of the lessons (Dec 30): the refusal that event prints for a pool job ('a slot is free only when its session has been ended') and the 'about' text of agents/orchestrator/tests/lost-slot.json still say that only an ended session frees a slot; since TLS-113 a done or failed job's own record frees it too. Make both say so (the replay's expected lines change with it; the student's lesson 2 shows those lines and is run again then).
- 2026-12-30, orchestrator: From the review of the documents of TLS-150 (Dec 30, at `bf3e1954`): this script's opening text, in its rule on the same work, still says that a simulator share's key is "its experiment hash and its lines, which sim.py prints". Since TLS-150 the key is made by `agents/orchestrator/sim_jobs.py` from the planner's line (without `-j` and the result files), the commit and the ROM's hash, as `docs/WORKFLOWS.md` says. This ticket changes the queue's words: put that sentence right with them.
