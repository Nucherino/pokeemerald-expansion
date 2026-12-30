---
id: TLS-131
team: tools
owner_team: engineering
title: A paid job is not started a second time by itself, and its yes has an end
status: implementing
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Heavily recommended: all three. A yes names its end day and the exact job; a failed paid job waits for you; no players job on a cloud machine before one such run was measured. [The option the owner chose, as it was put to them on Dec 30; answered at 19:47 UTC.] With it the owner's answer of 19:31 UTC on a second try on a cloud machine: Best for us: checks keep it. The second try stays for the script-only checks your spending approval covers (a dropped machine should not stop a landing). None for the simulator's kind, whose every job needs your dated yes.
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe items 8 and 14 and finding queue-4 (all confirmed)
depends_on: -
paths: agents/orchestrator/scheduler.py, agents/orchestrator/job_auth.py, agents/config/resources.yaml, agents/orchestrator/tests/test_scheduler.py
assignee: coder-179
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
The owner's yes on a queued job has no end and is not tied to the job: a probe changed a job's command and
commit under a yes a year old and the queue did not hold it. The two kinds that start players have one retry,
so a paid job that failed or ran out of time goes back to waiting and is planned again under the same yes. And
the queue would plan a players job onto a pool machine once a yes and the approval are there, though none has
ever run that way and the kinds' minutes (120, 300) are placeholders.

## Expected outcome
A yes covers the job it was given for, until a day; a paid job that failed waits for the owner; a players job
goes to a pool machine only after one has been measured.

## Proposed change
`owner_yes` carries an end day and a digest of the job's kind, command, commit and ROM, both checked by `held()`; the players kinds get no retry (they have none since TLS-198), and the simulator's kind `sim-share` gets none either (the owner, Dec 30: no second try for the simulator's kind, whose every job needs a dated yes; the script-only checks keep theirs); `held()` refuses a players kind on a pool slot while the settings say that no such run has been measured. Each is a rule about paid work: the owner decided them on Dec 30.

## Accepted when
- A test for each rule; the probe of the audit is one of them.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: section 'Proposed change' written.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Heavily recommended: all three. A yes names its end day and the exact job; a failed paid job waits for you; no players job on a cloud machine before one such run was measured. [The option the owner chose, as it was put to them on Dec 30; answered at 19:47 UTC.] With it the owner's answer of 19:31 UTC on a second try on a cloud machine: Best for us: checks keep it. The second try stays for the script-only checks your spending approval covers (a dropped machine should not stop a landing). None for the simulator's kind, whose every job needs your dated yes."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-179' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. built by coder-179 in a worktree of its own, read by a reviewer that did not build it; a fixer (coder-180) only if the review asks
- 2026-12-30, coder-179: TLS-131 built (558a5d99): yes carries a job digest and an end day, sim-share has no retry, pool players jobs held until measured; test_scheduler 94 OK; folder run 759 with 6 failures that need sim_jobs.py, test_sim_jobs.py and the regenerated queue-and-locks.md; lost-slot.json also needs `until`; landing: dev's old `retries: 1` is refused by the new script on pool machines.
- 2026-12-30, code-reviewer: verdict accept for commit 558a5d99231ddb8b19795b3d560a308e0e6bb59d: Review of TLS-131 at 558a5d99: accept inside its four paths; before the merge, sim_jobs.py needs --yes-until, the reference page and lost-slot.json need updating, and dev needs sim-share retries 0 first (or that landing's checks run here).
- 2026-12-30, orchestrator: The two lines above are the agents' own (builder and reviewer; branch t/TLS-131, base 56ca01e6). The builder changed older expectations of test_scheduler.py where the owner's rule changes the outcome (a failed players' or simulator job is now stopped and a ticket is asked for; the helpers give a yes its last day), and the reviewer compared old against new over made-up cases: none that was held or refused before is open now. Decisions (orchestrator): (1) it is NOT merged alone: the planner's script and the stored replay follow in a ticket of their own, TLS-234 (filed and approved now; it changes no rule), built on top of this ticket's reviewed commit, and the two reach the audit branch one after the other with their documents; the generated page queue-and-locks.md is written by its script at the merge. (2) THE LANDING: a check machine's job runner reads the kinds' settings from dev, and the new script refuses dev's present `sim-share retries: 1`; so at the next landing the push that puts the landing's jobs into dev's queue also carries the settings' lines of this ticket (the old script accepts them), with the second party's word for that file, before any check machine starts. (3) The reviewer's three notes inside the paths (a simulator kind named in an unusual way is not recognised by needs_own_yes; `build` and `fleet-check` count as script-only checks; a local name used twice in Queue.held) go to TLS-216, which holds these files next.
