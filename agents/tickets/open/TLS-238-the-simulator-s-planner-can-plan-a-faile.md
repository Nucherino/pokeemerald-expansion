---
id: TLS-238
team: tools
owner_team: engineering
title: The simulator's planner can plan a failed or ended share again on the owner's new yes
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-31: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035
evidence: QA of TLS-131 and TLS-234 (Dec 31, at 3674d175, their Logs): after a simulator job failed, or its yes ended, `scheduler.py add` refuses the same id ("the queue already has a job"), and `sim_jobs.py` writes the same ids, folders and key for the same plan, so a new entry is refused as the same work unless the plan's file is edited by hand (a new folder, `repeat_on_purpose`); `docs/WORKFLOWS.md` describes the hand edit
depends_on: -
paths: agents/orchestrator/sim_jobs.py, agents/orchestrator/tests/test_sim_jobs.py, docs/WORKFLOWS.md
assignee: coder-29
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_sim_jobs test_scheduler
tokens: 0
---

## What
Since TLS-131 a failed job of a kind that needs the owner's own yes waits for the owner, with no second try.
When the owner then says yes again, the planner cannot write the new entries: it writes the plan that the
queue already holds. The orchestrator must edit the plan's file by hand, which is where mistakes are made.

## Expected outcome
With the owner's new dated yes, one command of the planner writes entries for exactly the shares that failed
or whose yes ended: new ids, result folders of their own, `repeat_on_purpose`, the new yes with its last day.
Shares that are done are never planned again. Nothing is queued by the planner, as now.

## Proposed change
`sim_jobs.py`: an option that names the round and reads the queue for its shares that failed, were stopped or
whose yes ended; for those it writes a plan as described. Without a new yes it writes nothing. Tests in
made-up queues. `docs/WORKFLOWS.md`, "Simulator jobs": the hand edit is replaced by the command. The queue
script is not changed here (its texts are TLS-216's).

## Accepted when
- Made-up queue with one failed and one done share: the plan holds one entry, with a new id and folder, and
  `scheduler.py add` takes it; the done share is not in it.
- Without a yes, or with a yes whose last day is over: nothing is written, one line says why.
- A plan for a round with nothing failed: nothing is written.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews and QA that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
- 2027-01-01, the orchestrator: assignee set to 'coder-29' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
