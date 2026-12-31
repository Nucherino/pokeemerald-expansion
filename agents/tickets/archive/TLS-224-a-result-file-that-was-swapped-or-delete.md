---
id: TLS-224
team: tools
owner_team: engineering
title: A result file that was swapped or deleted is named in the round's faults, and a branch given twice is read once
status: complete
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
reviewer: code-reviewer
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
2026-12-31: complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as e582b43d; not yet on dev (it lands with the next landing)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-30, orchestrator: For this ticket's builder, from QA of TLS-143 (Dec 30, at 56ca01e6): (1) should-fix: a token file whose whole content is valid JSON but no object (`[]`, `[1]`, `5`, `null`, a string) ends the collector in an uncaught AttributeError (agents/orchestrator/aggregate.py, tokens_of: `data.get(...)` runs before anything that raises a caught error), where the script before said 'tokens/NAME.json cannot be read: its rows are in no total' and went on; no manifest is written and `--check` ends with 1 on a round that is otherwise complete. It cannot give a false pass; the gap line is wanted back, with a test. (2) note: where the settings file is not the one the record names it is no longer read; if it names another ROM, `comparable` reads 'yes' where the script before said 'unknown', and the gap 'names another ROM' is gone (the round is still not complete, faulted, `--check` 1): decide in the build whether the word should read 'unknown' again, and say so in the report.
- 2026-12-30, the orchestrator: assignee set to 'coder-185' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. TLS-143, which it builds on, is complete; its paths (the collector, the runner and their two test files) share no file with the two builders that run (TLS-131: the queue's script, job_auth.py, resources.yaml, test_scheduler.py; TLS-217: the ticket tool)
- 2026-12-30, coder-185: coder-185: a swapped or deleted result file is named in the faults; a branch given twice is read once; the files the branch's record names are compared too; a token file with no object is a gap again; a swapped or deleted settings file leaves a round not shown comparable; the opening text says the exit code; the runner takes away this try's own untracked record .part file and refuses a tracked one. Tests: test_aggregate, test_run_job, test_sim_jobs 145 OK; test_scheduler, test_gate_parts 99 OK; both stored rounds --check as before. Open: a leftover of an earlier, already counted try still refuses.
- 2026-12-30, code-reviewer: verdict accept for commit 6c49251512cad6d4f6eabc935fa9d0aeed3ba8ad: Review of 6c492515: accept. All seven points hold, new tests fail on BASE, 145 tests OK, both stored rounds read as before; one should-fix (a self-pointing link gives no fault on a record without `results`); documents for the writer; evidence check to be rerun after the merge with dev's newer records.
- 2026-12-30, coder-186: Review finding fixed (d5ab93e9): a result file linked to itself is now reported as a link, and --from-branch no longer ends in OSError on it; test_aggregate/test_run_job/test_sim_jobs 145 OK; both stored rounds read as before; evidence_check reports 37 records missing only because the branch lacks the newer origin/dev.
- 2026-12-30, code-reviewer: verdict accept for commit d5ab93e95a84879e71fc2e4e7e3dab70908653a4: Re-review of TLS-224 at d5ab93e9: accept. The self-link fix holds and its test fails without it; the diff stays in the four paths; 145 tests OK; both stored rounds read as on d38ef33b; 432 made-up states, none judged less strictly. The evidence check's 37 missing records are on origin/dev and not on this branch. Guard words needed: approvals, test-folders.
- 2026-12-30, orchestrator: The four lines above are the agents' own (builder, reviewer, a second coder for the one should-fix, the reviewer's second look; branch t/TLS-224, base d38ef33b). One older test's expectation changed, and the builder and both reviews say why: a deleted result file that the record's `results` names is now a fault (point a of the ticket). The reviewer's notes for the writer (the commands document's passages on a round's evidence and on `reads: everything`, the pages evidence-manifest.md and lock-states.md) go into the documents pass. Not merged yet: its documents are written first, on an integration branch, by one writer.
- 2026-12-30, doc-keeper-143: doc-keeper-143, TLS-224: TLS-224 documents are committed as a062a830 on t/docs-j13; nothing pushed. Changed: WORKFLOWS.md (runner: when a record cannot be kept, and the leftover `.part` with `reads: everything`; round evidence: deleted or linked result and settings files, files named by the branch's record, a branch named twice, "exit code of `--check`"); guide 13's FAULT row; WORKER.md (one sentence); evidence-manifest.md (`comparable`, `faults`); lock-states.md (the `.part` row). Branch records and twice-named branches are told only in WORKFLOWS.md. Left as they were: docs/learn/, ARCHITECTURE.md, agents READMEs, CHECKER.md, HANDOFF.md, generated pages. Checked: 17 targeted tests OK; stored rounds `--check`: audit-dec30-sim 0, r4 1. One command was blocked by auto mode (Destructive or Unwanted Actions). It ended with `pre_push.py --help`, outside my `--list`-only limit: my mistake. Nothing from it ran and I dropped that call; the reflow and the named checks were run separately.
- 2026-12-30, code-reviewer: verdict accept for commit a062a830d090eaaefebd6ff8ca6ce2e7e3deaf81: Review of the documents of TLS-224 at a062a830d090eaaefebd6ff8ca6ce2e7e3deaf81: accept. The changed sentences match the code, tried in made-up rounds and repositories; reference, docs, ticket and config checks clean; test_aggregate and test_run_job 135 OK; stored rounds --check exit 0 (audit-dec30-sim) and 1 (r4); only the five document files differ from 423e30ec.
- 2026-12-30, orchestrator: The two lines above are the agents' own: one writer on the integration branch t/docs-j13 (its base 423e30ec is this ticket's code as reviewed at d5ab93e9, compared file by file), and a reviewer that wrote none of it. The writer departed from the builder's proposed wording in four places where the proposal said more than the code does (a leftover `.part` file is seen only where git shows it; a swapped settings file is a fault only where the newest record's `results` shows it); the reviewer tried each in made-up rounds and they hold. The reviewer's one note (the runner also refuses where git itself cannot list the files; the sentence promises nothing extra) stays a note. One command of the writer's was refused by the machine's own check before it ran, and the writer says so itself. r4 reads with exit 1 as it did before this ticket (its known gaps).
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged onto the audit branch as one commit (e582b43d): the code as reviewed at d5ab93e9, compared file by file, and its documents as accepted at a062a830
- 2026-12-30, orchestrator: Tests on the merged state (e582b43d, in the orchestrator's own test checkout, Dec 30, started 22:48:50, ended 22:51:31 UTC): `cd agents/orchestrator/tests && python3 -m unittest test_aggregate test_run_job test_scheduler test_sim_jobs`: "Ran 229 tests in 161.274s", OK, exit code 0. The two stored rounds read as before this ticket: `aggregate.py audit-dec30-sim --check` exit code 0, `aggregate.py r4 --check` exit code 1 (its known gaps); nothing in the checkout changed. The four code files are the same as at the reviewed commit d5ab93e9 (compared blob by blob). Machine-dependent: the tests of test_scheduler and test_run_job that wait on a clock ran beside two builders and one other test run on four cores, and passed. Reference pages 0 differ, documents check clean, settings check five lines of 0 faults, 433 tickets with 0 faults.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-31, qa-release: verdict ready for commit 3674d17555d6b513e86a224884418413754e06c1: QA of TLS-224 at e582b43d: ready; old and new collector compared on made-up rounds, the new one never says less; stored rounds read as before. Note: a link at a file only the branch's record names, with a hand-edited record here, is not faulted (as before). WHY: each claimed point holds against old and new on made-up rounds, and stored rounds read as before FINDINGS: [note] agents/orchestrator/aggregate.py, link check near line 275 and results_from_branch (714); docs/WORKFLOWS.md:946: A link at a result file that only the branch's record names, where the record here was changed by hand, is not a fault: the round reads complete. The old collector did the same, so no regression, but the sentence 'A link where a result file belongs ... is a fault' does not hold there.
- 2026-12-31, orchestrator: The line above is QA's, in its own words (an agent of the QA seat that built and reviewed none of this, in a checkout of its own at 3674d175; the run from Dec 30, 23:54:31 UTC). Ready. Its one note (a link where a result file belongs is not faulted when only the branch's record names the file and the record here was changed by hand; the collector before did the same) makes one sentence of the commands document say more than the script does: logged on DOC-037.
- 2026-12-31, orchestrator: review to complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as e582b43d; not yet on dev (it lands with the next landing)
