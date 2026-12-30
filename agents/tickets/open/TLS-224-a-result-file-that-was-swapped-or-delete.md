---
id: TLS-224
team: tools
owner_team: engineering
title: A result file that was swapped or deleted is named in the round's faults, and a branch given twice is read once
status: approved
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
assignee: -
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
