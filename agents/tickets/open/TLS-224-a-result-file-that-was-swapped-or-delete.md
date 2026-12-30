---
id: TLS-224
team: tools
owner_team: engineering
title: A result file that was swapped or deleted is named in the round's faults, and a branch given twice is read once
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: the code reviews of TLS-143 (accepted at `c3786953`, Dec 30): `agents/orchestrator/aggregate.py`, `results_of()` and `own_file()` (a result file swapped for a link to other bytes, or deleted, fails the job but is not listed in `faults`), `main()` and `from_branches()` (the same branch given twice writes its fault twice), `results_from_branch()` (a differing file is no fault when the record here has the branch's name but other content), the opening text ("what --check says" where the exit code is meant); `agents/orchestrator/run_job.py`, `record_can_be_kept()` (a run killed between making and removing its `.part` file leaves an untracked file)
depends_on: TLS-143
paths: agents/orchestrator/aggregate.py, agents/orchestrator/run_job.py, agents/orchestrator/tests/test_aggregate.py, agents/orchestrator/tests/test_run_job.py
assignee: coder-185
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_aggregate test_run_job test_scheduler test_sim_jobs
tokens: 0
---

## What
Five small points left by the reviews of TLS-143. None lets a round read complete that is not. A swapped or
deleted result file fails its job without a line in `faults`. The same branch named twice doubles its fault. A
differing file passes when the record here was edited by hand under the branch's name. The collector's opening
text says "what --check says" where it means the exit code. A killed run can leave a `.part` file that makes
the next run of a kind that reads everything refuse.

## Expected outcome
Each fault is named once, where a reader looks for it, and a leftover `.part` file of the job's own is removed
before the whole-checkout test.

## Proposed change
List the swapped or missing file in `faults` with its job. Read each branch once. Compare the record's content
with the branch's, not only its name. Reword the opening text. Remove the job's own stale `.part` file first.

## Accepted when
- A test for each point in made-up rounds that fails before.
- The stored round `audit-dec30-sim` still reads with `--check` as it does today.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-30, orchestrator: For this ticket's builder, from QA of TLS-143 (Dec 30, at 56ca01e6): (1) should-fix: a token file whose whole content is valid JSON but no object (`[]`, `[1]`, `5`, `null`, a string) ends the collector in an uncaught AttributeError (agents/orchestrator/aggregate.py, tokens_of: `data.get(...)` runs before anything that raises a caught error), where the script before said 'tokens/NAME.json cannot be read: its rows are in no total' and went on; no manifest is written and `--check` ends with 1 on a round that is otherwise complete. It cannot give a false pass; the gap line is wanted back, with a test. (2) note: where the settings file is not the one the record names it is no longer read; if it names another ROM, `comparable` reads 'yes' where the script before said 'unknown', and the gap 'names another ROM' is gone (the round is still not complete, faulted, `--check` 1): decide in the build whether the word should read 'unknown' again, and say so in the report.
- 2026-12-30, the orchestrator: assignee set to 'coder-185' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. TLS-143, which it builds on, is complete; its paths (the collector, the runner and their two test files) share no file with the two builders that run (TLS-131: the queue's script, job_auth.py, resources.yaml, test_scheduler.py; TLS-217: the ticket tool)
