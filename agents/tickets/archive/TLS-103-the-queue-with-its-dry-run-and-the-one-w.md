---
id: TLS-103
team: tools
owner_team: engineering
title: The queue with its dry run, and the one way a machine runs a job
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-29: Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation.
size: hard
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
depends_on: TLS-102
paths: `agents/orchestrator/scheduler.py`, `agents/orchestrator/run_job.py`, `agents/orchestrator/WORKER.md`, `agents/orchestrator/tests/`, `docs/WORKFLOWS.md`, `docs/ARCHITECTURE.md`, `agents/README.md`
assignee: orchestrator
reviewer: code-reviewer
tests: agents/orchestrator/tests/test_scheduler.py (40 tests: made-up jobs, clock and checkout); scheduler.py replay agents/orchestrator/tests/lost-slot.json; tests/docs_check.py
tokens: 739711
---

## What
The audit's steps 3.3 and 3.5 (the part that needs no machine): there is no queue; machines are started by hand from briefs.

## Proposed change
`agents/orchestrator/scheduler.py`: a queue in one file; priorities in the owner's order; the filler class of approved idle simulator work on at most two slots, and only with a recorded spending approval; heartbeats, time limits, retries, a lost slot; no fight twice; a retired profile refused; a dry run with a made-up clock that starts nothing. `agents/orchestrator/run_job.py`: checks that the job is the queue's, authorized, of this commit and this ROM, takes the locks, starts the existing tool unchanged, writes the job's record. `agents/orchestrator/WORKER.md`: the one brief for a pool machine.

## Accepted when
- The dry run's tests: priorities, tests never starve, the filler class and its two slots, no simulator job without approval, a lost slot, a timeout, a retry and the second failure, no fight twice, a retired profile refused.
- `run_job.py` refuses a job that is not in the queue, not authorized, of another commit or another ROM, and runs a made-up job to its record.
- The scheduler starts nothing by itself, and the documents say so.

## Paths
`agents/orchestrator/scheduler.py`, `agents/orchestrator/run_job.py`, `agents/orchestrator/WORKER.md`, `agents/orchestrator/tests/`, `docs/WORKFLOWS.md`, `docs/ARCHITECTURE.md`, `agents/README.md`

## Decided
2026-12-30: complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.

## Log
- 2026-12-29, the orchestrator: the owner's yes of 2026-12-29 recorded: "Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation."
- 2026-12-29, the orchestrator: depends_on set to 'TLS-102' (it was 'unknown').
- 2026-12-29, the orchestrator: priority set to 'normal' (it was 'unknown').
- 2026-12-29, the orchestrator: discovered to analyzed.
- 2026-12-29, the orchestrator: analyzed to proposed.
- 2026-12-29, the orchestrator: proposed to approved.
- 2026-12-29, the orchestrator: assignee set to 'orchestrator' (it was 'unknown').
- 2026-12-29, the orchestrator: tests set to 'agents/orchestrator/tests/test_scheduler.py (25 tests: made-up jobs, clock and checkout); scheduler.py replay agents/orchestrator/tests/lost-slot.json; tests/docs_check.py' (it was 'unknown').
- 2026-12-29, orchestrator: built on the session's branch ahead of its state: TLS-102, which it depends on, waits for the batch's independent review, so this ticket stays approved until that is complete. scheduler.py (queue, plan, dry run, events, replay with a made-up clock, authorize), run_job.py (checks the job, the commit and the ROM, runs through the locks, writes the record and the still-running file), WORKER.md. With the settings as they are every job for the pool, with model sessions, or of idle simulator work is held; nothing is started by any of it. No pool machine has run a job: that is the validation round.
- 2026-12-29, the orchestrator: reviewer set to 'code-reviewer' (it was 'unknown').
- 2026-12-29, the orchestrator: Second review (rejected as it stood), fixes: every entry is checked again at every plan and start, so a hand-written queue cannot start what add refuses (INVALID); a command must match its kind's pattern to the last word; a pool slot is free only once its session is ended; one queued job at a time on this machine; the same work is refused by key or by kind, command, commit and ROM; the queue has one writer at a time; run_job checks the entry, more of its sources, and holds the queue's lock. What it still does not do is in docs/WORKFLOWS.md: no job has run on a real slot, and a players job on a slot is unproven.
- 2026-12-29, orchestrator: Second review: accept with fixes, now made: an entry damaged by hand that says it is assigned or running (or whose state cannot be read) holds every start until it is put right; an id two entries have and a slot two entries hold are INVALID; settings that cannot be read are refused in one line; a simulator job names its two result files in its own folder of its round and nowhere else, reads only CSV and JSON under agents/results and agents/sim, and run_job.py refuses one that is not as the job's commit has it; two jobs that differ only in where they write are the same work; a test now fails without the command line's lock on the queue.
- 2026-12-30, orchestrator: Third look (the same reviewer, on the fixes): accept. One gap closed after it: a start typed by hand (the started event, which run_job.py --here uses) is now held by an unreadable entry that may be running, as the plan is. One note closed: run_job.py checks every file of the stored results the command reads against the job's commit, also one in the job's own folder; only the two files it writes are exempt.
- 2026-12-30, the orchestrator: tests set to 'agents/orchestrator/tests/test_scheduler.py (40 tests: made-up jobs, clock and checkout); scheduler.py replay agents/orchestrator/tests/lost-slot.json; tests/docs_check.py' (it was 'agents/orchestrator/tests/test_scheduler.py (25 tests: made-up jobs, clock and checkout); scheduler.py replay agents/orchestrator/tests/lost-slot.json; tests/docs_check.py').
- 2026-12-30, orchestrator: QA (a qa-release seat, its own checkout, Dec 30): the fixes after the third look had been read by no reviewer. Read then by the same reviewer: accept; the rule on an unreadable entry holds for a start on this machine. Its note taken up: a pool job that had its slot before is still recorded as started (the rule held it too, so its machine's heartbeat was refused).
- 2026-12-30, orchestrator: The reviewer's confirm of the last change (commit 223e065c3b): holds, accept. A damaged entry still holds a start on this machine; an assigned pool job's started, heartbeat and done go through beside it; the plan gives out no slot meanwhile.
- 2026-12-30, orchestrator: approved to implementing. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
- 2026-12-30, orchestrator: implementing to testing. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
- 2026-12-30, orchestrator: testing to review. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
- 2026-12-30, orchestrator: review to complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
