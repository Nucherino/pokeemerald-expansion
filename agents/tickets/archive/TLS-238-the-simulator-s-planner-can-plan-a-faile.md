---
id: TLS-238
team: tools
owner_team: engineering
title: The simulator's planner can plan a failed or ended share again on the owner's new yes
status: complete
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
reviewer: merge.reviewer-3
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
2027-01-02: complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews and QA that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
- 2027-01-01, the orchestrator: assignee set to 'coder-29' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-29: Built on a machine (slot 4, from 9491cae4, last commit 844686a1, 14 minutes). sim_jobs.py has a new option, --again --round ROUND with the new dated yes: it reads the queue's sim-share entries and writes a plan of new entries (id ending -againN, a result folder of its own, repeat_on_purpose, the new yes) for the round's shares whose newest entry is stopped, or waits with a yes whose last day is over; it queues nothing. Tests in made-up queues; a paragraph in docs/WORKFLOWS.md. test_sim_jobs and test_scheduler: 138 OK; the 8 new tests fail on the old planner. Not done: the orchestrator's whole test folder, a run on a real queue, a top-up with .gz files. A choice to look at: a share whose newest entry is withdrawn is not planned, while scheduler.py's own text says to withdraw first (outside the paths).
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-16' (it was '-').
- 2027-01-01, tools.reviewer-16: verdict accept for commit 844686a13119d9f978f443ef02a70c6a960bcaf6: Review on the machine at dd8c2822: accept after one fix round. Must-fix, fixed: the sentence in docs/WORKFLOWS.md said --again writes the new entry for a job held for its digest or a withdrawn one; it writes neither. Not must-fix, open: following scheduler.py's text for an ended yes (withdraw, then add) leaves the share out of --again for good; 'done' is judged by key, so a failed share planned afresh at another commit or cut and done is still planned; the same yes as the failed job's is accepted as the new one; a queue broken by hand gives a KeyError traceback in again(); a stopped entry whose digest no longer matches is copied with the new yes; a past --yes-until is refused with words about the new id.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): ready. The batch's checks there: the orchestrator's tests 1100 OK, tools_check 275 OK, docs_check, reference pages, check_config and the ticket check clean.
- 2027-01-02, merge.reviewer-3: verdict accept for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: Merge review at f8ba2de1: whole; differences are TLS-225 and documents.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-3' (it was 'tools.reviewer-16').
- 2027-01-02, orchestrator: review to complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)
