---
id: TLS-150
team: tools
owner_team: balance
title: A planned simulation can be queued: the planner's lines become jobs the queue accepts
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F1, BAL-F3 and BAL-O1 (confirmed by the verifier)
depends_on: -
paths: agents/orchestrator/sim_jobs.py, agents/orchestrator/tests/test_sim_jobs.py
assignee: coder-47
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_sim_jobs.py
tokens: 0
---

## What
`agents/sim/calibration/plan.py` prints one `sim.py` line for each machine. The queue refuses those lines: the
kind `sim-share` wants `--out` and `--summary` right after `-j`, and the planner puts them last. A type's share of
a lever run is also longer than one job's 120 minutes. So far 2,713 planned lines were placed on machines by hand,
and no stored run says how long it took or on how many emulators.

## Expected outcome
A planned simulation goes through the queue without a hand in its lines, and each share's record holds its
minutes and its command.

## Proposed change
A new script that reads the planner's printed lines and writes a plan file for `scheduler.py add`: the words in
the order the kind's pattern wants, the two result files in the job's own folder of its round, shares cut so that
each fits the kind's minutes, the planner's key carried over. It starts nothing and changes nothing under
`agents/sim/`. A simulator job still needs the owner's dated yes: the queue holds it as before.

## Accepted when
- A test: every line of the stored top-up files and lever files becomes a job that `scheduler.py add` accepts
  into a made-up queue, and none is given a slot without a yes.
- A share longer than the kind's minutes is cut, and the parts add up to the fights the planner asked for.
- No file under `agents/sim/` or the stored results changes.

## Decided
2026-12-30: complete. built by coder-47 (`4553de9f`), put right by coder-50 (`98aff206`), read by two reviewers that built none of it; its documents and one sentence of the script's opening text by doc-keeper-37, accepted by another reviewer; merged on the audit's branch as `9493a316`; QA in a checkout of its own: READY, all 2,713 stored lines queue into made-up queues and none gets a slot without a yes. No simulation was queued or run. Not yet on `dev`. A clean run of the whole test folder is owed with the second landing (TLS-127). Follow-ups in TLS-151 (one sentence of the script's text; `--rate` without bound) and TLS-148 (one sentence of the queue's text).


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: assignee set to 'coder-47' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-47: TLS-150: agents/orchestrator/sim_jobs.py turns plan.py's lines into sim-share jobs (one line a job, long ones cut, yes given by the caller, --rate required); 7 new tests pass, all 2,713 stored lines are accepted into made-up queues; docs/ops/reference/commands.md still has to be regenerated (reference.py).
- 2026-12-30, code-reviewer: Review of TLS-150 at 4553de9f: fix. The code meets the three acceptance lines; regenerate docs/ops/reference/commands.md before merging, and a test should compare every word of a line with its job.
- 2026-12-30, coder-50: TLS-150 review fix (98aff206): the tests now compare every word of a planner line with its job (dropping --mode or --lever fails them); 62 tests with 2 known test_scheduler failures (TLS-127); docs/ops/reference/commands.md still has to be regenerated at the merge (outside the ticket's paths).
- 2026-12-30, code-reviewer: TLS-150 re-review at 98aff206: the word-for-word test fix holds under mutation; accepted on condition that docs/ops/reference/commands.md is regenerated and committed with the merge; one note on the "same fights once" sentence for re-cut lines.
- 2026-12-30, orchestrator: The four lines above are the builder's, the first reviewer's, the fixer's and the second reviewer's own (the second look at `98aff206`, verdict accept on the condition that the generated page of commands is written again with the merge: that page is outside the ticket's paths, and the paths could not be widened while TLS-140 held the same page). The second reviewer's note on one sentence of the script's opening text ("so the queue takes the same fights once" holds only for the same cut) is put right at the merge by the writer of the documents and read by another reviewer. What the builder says is not known: how long a share takes (no stored run says; `--rate` has no default), and that the first lever run would be 1,620 jobs, on which the queue's check for the same work took 24 seconds. Nobody started a simulation.
- 2026-12-30, doc-keeper-37: doc-keeper-37: documents of TLS-150 written on the integration branch (commit bf3e1954): a bullet under 'Balance' and a pointer under 'Jobs and locks' in docs/WORKFLOWS.md, a row in the orchestrator's guide, a sentence in the simulator's guide, step 3 of the balance brief, one sentence of sim_jobs.py's opening text, and the script's section in commands.md (written by reference.py). The command is shown with `--rate N`, since there is no default.
- 2026-12-30, code-reviewer: Review of the documents of TLS-150 at bf3e1954: accept; should-fix: sim_jobs.py's "the same fights once" is still too wide (overlapping lines are both queued) and scheduler.py's opening text still says experiment hash; sim_jobs 7 OK, reference 24 OK.
- 2026-12-30, orchestrator: The two lines above are the documents' writer's own report in short (from its hand-back; the orchestrator's wording of it) and the documents' reviewer's own line. Merged on the audit's branch as `9493a316`: the code as the second reviewer accepted it (`98aff206`), one sentence of the script's opening text, the documents and the generated page of commands, in one commit; that page was the second reviewer's condition. The documents' reviewer's two points are not put right here: the sentence in `sim_jobs.py` still promises too much (two lines that overlap are both queued, and their shared fights fought twice), and `scheduler.py`'s opening text still calls a simulator job's key an experiment hash. The first goes to TLS-151 and the second to TLS-148, the next tickets on those files. No simulation was queued or run.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: A correction of this Log: the line above that is marked doc-keeper-37 is not that writer's own wording. The orchestrator wrote it from the writer's report and should have put it under its own name. The writer's own words for this ticket, from its report, are: "TLS-150: bullet under 'Balance', pointer under 'Jobs and locks', README row, sim README sentence, brief step 3, sim_jobs.py opening sentence, commands.md section. Also fixed an unnamed stale sentence: the queue key was described as the simulator's experiment hash, but sim_jobs.py builds it from the line, commit and ROM." The reviewer's line and the facts are as they stand.
- 2026-12-30, qa-release: QA of TLS-150 at 9493a316: READY; all 2,713 stored lines queue into made-up queues and none gets a slot without a yes, the script writes only its plan file; note on an absurd --rate.
- 2026-12-30, orchestrator: The line above is QA's own. QA read the three in a checkout of its own at `7909f130` (the audit's branch after the three merges) and ran the whole folder of the orchestrator's tests once there: 462 tests, `FAILED (failures=2, errors=1)`, the three tests known to fail while another run's four emulators play (TLS-127). With a process list of their own the lock test and the simulator job's test passed; the players' test still failed, 18 ms over its limit of 20 seconds at a load of 13. A clean run of the whole folder is still owed: it comes with the checks of the second landing, which must pass before `dev` takes any of this. QA's note (`--rate 1e308` ends in a traceback) goes to TLS-151's Log, the next ticket on this script. No simulation was queued or run: QA ran the planner only inside the tests and the queue only on made-up files.
- 2026-12-30, orchestrator: review to complete. built by coder-47 (`4553de9f`), put right by coder-50 (`98aff206`), read by two reviewers that built none of it; its documents and one sentence of the script's opening text by doc-keeper-37, accepted by another reviewer; merged on the audit's branch as `9493a316`; QA in a checkout of its own: READY, all 2,713 stored lines queue into made-up queues and none gets a slot without a yes. No simulation was queued or run. Not yet on `dev`. A clean run of the whole test folder is owed with the second landing (TLS-127). Follow-ups in TLS-151 (one sentence of the script's text; `--rate` without bound) and TLS-148 (one sentence of the queue's text).
