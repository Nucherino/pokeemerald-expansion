---
id: TLS-225
team: tools
owner_team: engineering
title: At `add`, the files a simulator job builds on are looked at
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: 2026-12-31: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: the fourth landing's guard reader (a QA agent, Dec 30, over `27f8bf6a..c21b6ed7`): in a made-up queue a simulator job with a made-up sha1 in `builds_on` and another key is accepted beside an identical job and reads "may start"; `agents/orchestrator/scheduler.py`, `builds_on_fault()` and `same_work()`; `agents/orchestrator/run_job.py` refuses it only on the machine, after a pool session would have been started; the job still needs its dated yes and the approval that covers its kind
depends_on: TLS-131
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py
assignee: coder-30
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_run_job test_sim_jobs
tokens: 0
---

## What
Since TLS-151 two simulator jobs with the same command, commit and ROM are not the same work when the files
they build on differ. `add` does not look at those files, so a sha1 that names no file gets a second identical
job past the refusal; the job's machine refuses it later, after a session was paid for.

## Expected outcome
`add` refuses a job whose `builds_on` names a file that the job's commit does not hold with that content.

## Proposed change
In `builds_on_fault()`, read each named file from the job's commit and compare its sha1 with the one the job
gives; a missing file or another content is a fault at `add`.

## Accepted when
- Tests in a made-up queue: a made-up sha1 is refused at `add`; a true one is accepted as today.
- Old script against new: nothing that was refused is accepted.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
- 2027-01-01, the orchestrator: assignee set to 'coder-30' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
