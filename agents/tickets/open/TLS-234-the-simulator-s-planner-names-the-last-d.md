---
id: TLS-234
team: tools
owner_team: engineering
title: The simulator's planner names the last day of the owner's yes, and the stored replay follows
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what TLS-131 needs beside it to be merged (its build and its review; filed Dec 30, 22:38 UTC)
evidence: the build and the review of TLS-131 (Dec 30, commit `558a5d99` of its branch, accepted inside its four files): with it, `scheduler.py add` holds a simulator job whose `owner_yes` names no last day (`until`) and no digest. `agents/orchestrator/sim_jobs.py` writes a yes from `--yes-date` and `--yes-words` only, so every plan it makes with a yes is refused, and five tests of `agents/orchestrator/tests/test_sim_jobs.py` fail on the merged state; the stored replay `agents/orchestrator/tests/lost-slot.json` holds three simulator jobs whose yes names no last day, so the documented replay refuses them (the tests add the day in memory)
depends_on: -
paths: agents/orchestrator/sim_jobs.py, agents/orchestrator/tests/test_sim_jobs.py, agents/orchestrator/tests/lost-slot.json
assignee: coder-189
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_sim_jobs test_scheduler test_run_job; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
tokens: 0
---

## What
The owner decided on Dec 30 that a yes for paid work names its last day and the exact job (TLS-131). The
planner's script for simulator jobs is the one tool that writes such a yes into a plan, and it cannot name the
day. After TLS-131 every plan it writes with a yes is held by the queue, and its tests fail. The stored replay
of a lost slot has the same gap in its three simulator jobs.

## Expected outcome
`sim_jobs.py` takes the yes's last day and writes it where the queue reads it, so a plan made with the owner's
dated yes is added and planned as before TLS-131, and one made without the day is refused by the planner with
a line that says what is missing. The stored replay runs again and shows a failed simulator job stopped at its
first failure, as the owner decided.

## Proposed change
`sim_jobs.py`: an option `--yes-until DAY` beside `--yes-date` and `--yes-words`, all three or none; it goes
into each job's `owner_yes` as `until`, and the script asks the queue's own check whether the job would be held
before it writes the plan. The tests of `test_sim_jobs.py` give their yes a current date and a last day.
`lost-slot.json`: the three simulator jobs' yeses get a last day inside the replay's own dates. No rule changes:
this carries the rule of TLS-131 into the tool that writes the yes.

## Accepted when
- `test_sim_jobs`, `test_scheduler` and `test_run_job` pass on the state that holds TLS-131 and this change; a
  test fails without the new option.
- The stored replay runs to its end with the documented command, and a failed simulator job in it is stopped
  with no second try.
- A plan with `--yes-date` and `--yes-words` but no `--yes-until` is refused by the planner in one line, and
  writes no file.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-av.md.
- 2026-12-30, orchestrator: proposed to approved. approved by the orchestrator under the owner's rule of Dec 30, 16:25 UTC (a follow-up that changes no rule): it carries the owner's decision of Dec 30, 19:47 UTC (a yes names its end day and the exact job; TLS-131) into the one tool that writes such a yes, and into a stored replay; listed for the owner in the report
- 2026-12-30, orchestrator: assignee set to 'coder-189' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: found_by set to 'The orchestrator, the audit of Dec 30: what TLS-131 needs beside it to be merged (its build and its review; filed Dec 30, 22:38 UTC)' (it was 'The orchestrator, the audit of Dec 30: what TLS-131 needs beside it to be merged (its build and its review, Dec 30, 22:40 UTC)').
- 2026-12-30, coder-189: coder-189: built at 7e2d0127: sim_jobs.py takes --yes-until (all three or none) and refuses a yes the queue would not take or would hold as over; lost-slot.json's simulator yeses have a last day and the replay runs (sim-fire stops at its first failure). test_sim_jobs 13 OK, four queue test files 231 OK, folder 775 with 1 failure (test_reference: commands.md and queue-and-locks.md to be written by reference.py at the merge); evidence_check's 6 missing are origin/dev's newer files.
- 2026-12-30, code-reviewer: verdict accept for commit 7e2d0127a1d7ce8119fbb22261bbcb35acf3b2ff: Review of 7e2d0127: accept. The three Accepted-when lines are met and the tests fail without the change; only the three files changed. For the merge: WORKFLOWS.md, the two dry-run documents and the two generated reference pages are out of date. Tried beside the builder's own tries: a last day with a trailing newline, a leading space, full-width digits, a time or no hyphens is refused and nothing is written; a yes is accepted at 23:59:59 of its last day and refused one second later; a past yes with `--where here` is refused. Not repeated: the builder's comparison of 240 made-up command lines.
- 2026-12-30, orchestrator: The two lines above are the agents' own (branch t/TLS-234, its base 81754d90 is TLS-131's code as reviewed, on the integration branch; the reviewer's second sentence is taken from its summary). No finding inside the three paths. Older expectations of test_sim_jobs.py changed and none was removed, and the builder and the review say why: a yes now needs a last day, so the tests' yes has one, and the queue entries given that yes carry its digest. The builder's whole-folder run had one failure (test_reference: two generated pages are stale until `reference.py` writes them at the merge) and its evidence check named six files that only `dev`'s two newest commits hold: neither is a fault of the change. For the documents (one writer, together with TLS-131's): the `sim_jobs.py` bullet and the replay sentence of docs/WORKFLOWS.md, the replay's output in docs/learn/tutorials/2-read-the-queue-dry-run.md and docs/ops/how-to/07-run-the-queue-dry-run.md. One note changes nothing now: the queue's refusal of a past day ends "withdraw it and add the job again", which reads oddly for a plan that was never added (scheduler.py's text; passed on to TLS-216, which changes that script next). The push gate will ask a second party's word for the test folder at the landing.
