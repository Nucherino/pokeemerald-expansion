---
id: TLS-239
team: tools
owner_team: engineering
title: A yes copied to another entry of the same work is held: the digest of a yes names the entry's id
status: review
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-31: Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035
evidence: QA of TLS-131 (Dec 31, at 3674d175, its Log): `agents/orchestrator/scheduler.py`, NAMED and `digest_of`: the digest covers kind, place, command, commit, ROM, round, what it builds on and the last day, not the entry's id; QA showed a failed `targeted-play` entry p1 and a new entry p2 with p1's yes and digest and the same play line: p2 was handed out; the same for two research entries without a command
depends_on: TLS-216
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/lost-slot.json
assignee: coder-31
reviewer: tools.reviewer-18
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_sim_jobs test_run_job test_gate_parts
tokens: 0
---

## What
A yes is tied to "the exact job" by a digest (TLS-131). The digest does not hold the entry's id, so the yes
of one entry stands for a second entry that names the same work. For a failed job that is the second try the
owner ruled out: "a failed paid job waits for you".

## Expected outcome
A yes stands for the one entry it was given for. An entry that carries another entry's yes and digest is
held with a reason that says so. Every yes the planners write still fits its own entry.

## Proposed change
`scheduler.py`: the id joins what `digest_of` covers; `add` writes it so; `yes_fault` names the case. The
stored example `lost-slot.json` and the made-up queues of the tests are written again with the new digest by
the script's own function, never by hand. A queue written before the change: the script says in one line
that its yes must be given again (the real queue holds no waiting job with a yes).

## Accepted when
- Two entries of the same work, the second with the first's yes: the second is held; each with its own: both
  fit.
- The planners' output (`gate_parts.py plan`, `sim_jobs.py`) is taken by `add` and planned as before.
- The replay of the stored example passes.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews and QA that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, orchestrator: Not built before the owner's answer to point 70 of agents/results/audit-dec30/owner-questions-4.md. The orchestrator approved this follow-up itself; on Dec 31 two reviewers that had approved none of the audit's follow-ups found that it brings a new fault of a check, a change of the push gate or a new refusal, or could not rule it out, and the owner's rule of Dec 30 (the ledger, O29) says such a follow-up is asked first. The ticket tool has no way back from approved to proposed, so this line and the handoff hold it. On the owner's yes: `set needs_owner yes`, then `yes` with the owner's words.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: approved, parked. They stay approved with your yes, and one is built only when it blocks work on the game. [The option the owner chose, as it was put to them on Dec 31 for this ticket and eight others; answered at 12:26 UTC.]"
- 2027-01-01, the orchestrator: assignee set to 'coder-31' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-31: Built on a machine (slot 4, from 62c5bd18, 20 minutes; work on claude/build-slot-4 at 3f537734, NOT merged into the session branch yet). The entry's id joins what digest_of covers, so a yes with its digest stands for the one entry it was written for; a copy is held and refused by add; a digest of the old form is held with a line that says the yes must be given again. test_scheduler, test_sim_jobs, test_run_job 235 OK; 6 of the new tests fail on the old script; the replay of lost-slot.json prints the same 35 lines. Outside its paths and now wrong: docs/ops/diagrams/3-who-may-start-what.md, docs/WORKFLOWS.md (what the digest covers), docs/ops/reference/unsafe-paths.md row 8.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-18' (it was '-').
- 2027-01-01, tools.reviewer-18: verdict accept for commit 3f537734d8cc70edd1d0d839138fc48642cedcb5: Review on the machine at 4aca59fa: accept after one fix round (must-fix, fixed: holder_of could name the wrong entry in the refusal line). FOR THE LANDING, not must-fix for the code: every waiting or assigned entry of the queue has a digest of the old form, and with this change 'event started' refuses them; a job queued by the new script and pinned to a commit without the change is held on its machine as given for another job. So this lands alone, at a moment when the queue has no waiting or assigned entry, the story parts of its own landing are queued with the candidate's script, and no machine started before it is still to report 'started'. Until then its work stays off the session branch, and slot 4 stays parked.
- 2027-01-01, the orchestrator: testing to review.
