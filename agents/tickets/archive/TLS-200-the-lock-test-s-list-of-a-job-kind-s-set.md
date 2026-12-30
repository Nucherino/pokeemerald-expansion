---
id: TLS-200
team: tools
owner_team: engineering
title: The lock test's list of a job kind's settings knows `reads`
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: found by the push gate's own run for the third landing
evidence: the gate's run of the check `orchestrator-tests` at the third landing's candidate `6cb9ff45` (Dec 30, 14:42 to 14:48 UTC, in a checkout of its own): "Ran 595 tests in 319.533s", "FAILED (failures=1)"; `test_locks.py`, `test_what_the_owner_set_and_what_must_agree`: "AssertionError: Lists differ", "First differing element 8: 'reads' 'retries'". The orchestrator ran that one test alone in the main checkout: it fails the same way in 0.004 s, so it is no fault of load. The setting came with TLS-186's merge `7ed9a17e`
depends_on: -
paths: agents/orchestrator/tests/test_locks.py
assignee: coder-122
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks; cd agents/orchestrator/tests && python3 -m unittest test_run_job test_scheduler test_check_config
tokens: 0
---

## What
TLS-186 gave the kind of job `script-check` a new setting in `agents/config/resources.yaml`, `reads: everything`.
A test of the locks, `test_what_the_owner_set_and_what_must_agree`, holds the names of every kind's settings
in one list, and that file was not among TLS-186's paths. Its builder, its reviewer and QA each ran the test
files of the change, and none ran the whole folder on the merged state (the agents were told not to, for the
machine's load). So the check `orchestrator-tests` has failed since that merge, and the gate's own run for the
third landing was the first to say so. The setting is wanted and stays; the test's list is what is out of date,
as it was for `commit` until TLS-137 added that name to it.

## Expected outcome
The test knows the setting the way it knows the others: a kind may have `reads` or not, the one word defined
for it is `everything`, and the kinds that have it are named in the test. A kind with a setting the test does
not know, another word under `reads`, or `reads` on a kind the test does not name still fails it. Nothing
else of the test, and no other file, changes.

## Proposed change
- `agents/orchestrator/tests/test_locks.py`, the one test: `reads` is left out of the compared names as
  `detached` is; where a kind has it, the value is `everything` (the only word `run_job.py` defines); the list
  of kinds that have it is `script-check` alone.
- No change of `agents/config/resources.yaml`, of `run_job.py` or of another test.

## Accepted when
- The test fails at `6cb9ff45` as recorded and passes after the change; the builder shows that it still
  fails for each of: a made-up extra setting on a kind, another word under `reads`, `reads` on a second kind.
- A reviewer that did not build it confirms that no other expectation of the file changed.
- On the merged state the whole folder passes (`python3 -m unittest discover -s agents/orchestrator/tests`);
  a test that fails only under load is named and shown to pass alone.

## Decided
2026-12-30: complete. QA of batch G: ready, no must-fix (the reviewer's accept and QA's word both count for the merged commit)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ad.md.
- 2026-12-30, orchestrator: proposed to approved. a red check is put right before anything else (CLAUDE.md, rule 1; the owner's O14): the gate's own run for the third landing failed on this test. A correction of one test whose list a reviewed and accepted change (TLS-186) made out of date; it changes no rule of a push, no setting and no script; built by a coder, read by a reviewer, checked by QA on the merged state, and named for the second party of the guard `test-folders`
- 2026-12-30, orchestrator: assignee set to 'coder-122' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-122: coder-122: test_what_the_owner_set_and_what_must_agree now knows `reads` (value `everything`, on `script-check` alone); commit 5bf9c50e. test_locks 32 OK, test_run_job + test_scheduler + test_check_config 155 OK, check_config 0 faults; the base test fails on the list difference, and the new one fails for an extra setting, `reads: some` and a second kind with `reads`. Whole folder not run (merged state).
- 2026-12-30, code-reviewer: verdict accept for commit 5bf9c50e34fc060b1b45784c60c6998d2b6b6a04: TLS-200 review of 5bf9c50e: accept. One test changed, nothing else weakened; the builder's five cases and nine more inputs behave as they should; test_locks 32 OK, the three other files 155 OK, check_config 0 faults. Open: the whole folder on the merged state. Note: reference.py's job-kind table does not show `reads`.
- 2026-12-30, orchestrator: The two lines above are their agents' own: the builder's (coder-122, `5bf9c50e` in a worktree of its own) and a reviewer's that did not build it (accept: one test changed, four lines; on an in-memory copy it took out each of the two new assertions in turn and the test then let through `reads: some` and `reads` on a second kind, so both carry weight; nine more inputs of its own fail as they should; it found no other test that lists a kind's settings). Merged as `2fdafba3` on the audit's branch, the file the same as reviewed; the test's class passes there. Open and not the builder's: the whole folder of the orchestrator's tests on the merged state, which the orchestrator runs (its result follows in a line of its own) and QA runs again in a checkout of its own. The reviewer's note (the generated page of the queue shows neither a kind's `reads` nor its `commit`) is true and older than this ticket: it goes into a ticket of its own.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: The whole folder of the orchestrator's tests on the merged state, run by the orchestrator in a checkout of its own (the landing's worktree at `08cf4d21`, Dec 30, 14:59:36 to 15:05:29 UTC, `python3 -m unittest discover -s agents/orchestrator/tests`): 'Ran 626 tests in 352.341s', 'OK', exit 0. That is this ticket's third point of 'Accepted when'; no test failed, so none had to be shown to pass alone. For comparison, the same command on the integration branch of TLS-149, TLS-146 and TLS-188 WITHOUT this correction (`1687a255`, 14:53 to 14:59 UTC): 'Ran 617 tests in 360.410s', 'FAILED (failures=1)', the one failure this test. From now on the orchestrator runs the whole folder once on the merged state after each batch's merges, before QA: a builder, a reviewer and QA each run a change's own test files, and a test in a file outside a ticket's paths is otherwise seen first by the gate.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit e496477dc445aba5fa49cad9ea069f320ff6315a: QA of TLS-200 at 2fdafba3: ready; the old test fails on the reads list difference, the new one passes and still fails on an extra setting, another word, a second or missing reads kind; no other expectation changed; whole folder 626 OK.
- 2026-12-30, orchestrator: The line above is QA's own (batch G, a checkout of its own at `e496477d`). It ran the old test and the new one on copies of today's settings and of altered ones, and the whole folder once: 626 tests pass. This ticket put right the one red check of the audit's landings (`orchestrator-tests` at the third landing's first candidate, `6cb9ff45`); the failed record is kept beside the others.
- 2026-12-30, the orchestrator: review to complete. QA of batch G: ready, no must-fix (the reviewer's accept and QA's word both count for the merged commit)
