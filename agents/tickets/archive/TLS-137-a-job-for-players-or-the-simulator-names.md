---
id: TLS-137
team: tools
owner_team: engineering
title: A job for players or the simulator names a commit that dev holds
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe item 7 (confirmed)
depends_on: TLS-121
paths: agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py, agents/config/resources.yaml, agents/orchestrator/tests/test_locks.py
assignee: coder-78
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
A pool machine takes the queue from `dev` as GitHub has it at that moment and runs the code of the commit a job
names, wherever that commit is. For a check of a commit that is on its way to `dev` this is meant. For a job
that plays or simulates it means results of a commit that was never reviewed.

## Expected outcome
A job of a kind that makes results for a round runs only on a commit that `dev` holds; a check job may name any
commit.

## Proposed change
A setting for each kind in `agents/config/resources.yaml` (`commit: on dev` or `any`); `run_job.py --slot`
refuses a job whose commit is not in `dev`'s history when its kind says `on dev`.

## Accepted when
- A test for each kind of setting, with a made-up repository.

## Decided
2026-12-30: complete. the reviewer accepted the code at 6ddd8e8d and the documents at 94d37a2b, the merged tree equals the reviewed one, and QA found it ready at the merged commit in a checkout of its own


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py, agents/config/resources.yaml' (it was 'agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py').
- 2026-12-30, orchestrator: The Proposed change puts a setting for each kind into `agents/config/resources.yaml`, which the paths did not name: added before the approval. That file also holds the owner's approval of what may run; this ticket changes no line of it outside the kinds, and the push that brings it needs a second party's word once TLS-140's guard `gate-inputs` is on `dev`.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: assignee set to 'coder-59' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-59: coder-59: a pool slot now runs a job only on a commit dev holds unless its kind says `commit: any` (a34e579a); test_run_job 22 OK; the folder fails 14 subtests until test_locks.py line 526 lists "commit" (outside the paths), plus 3 known load failures; land the settings before using check machines for this change.
- 2026-12-30, code-reviewer: Review of a34e579a: fix. The rule and its tests hold under mutation and odd inputs; before landing, add "commit" to the key list in test_locks.py (14 failures), mind the landing order for gate-part jobs, and update diagram 3, WORKFLOWS.md and WORKER.md.
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py, agents/config/resources.yaml, agents/orchestrator/tests/test_locks.py' (it was 'agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py, agents/config/resources.yaml').
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the review at `a34e579a`, verdict fix). The builder gave its ticket as built but not done, and the reviewer agrees: a test outside the ticket's paths (`test_locks.py`, the class Settings) pins the keys of each kind of job and fails 14 times with the new setting. That file is added to the paths for that one list (and, if the fixer wants it, one line that holds the setting's two values); another coder (coder-60) makes the change and the reviewer looks again. The reviewer's other points: the documents are the writer's at the merge (the picture of who may start what, `docs/WORKFLOWS.md`, the pool machine's brief, whose step 1 already unshallows a shallow checkout since DOC-022); the comment block of `agents/config/resources.yaml` does not explain the setting; and the order of landings, which is the orchestrator's: the 14 setting lines and the test's list must be on `dev` one landing before the rule in `run_job.py`, because a slot reads the kinds from `dev`.
- 2026-12-30, coder-60: coder-60: the shallow-checkout refusal now says so and names the fetch (9060a845, test added); test_run_job 23 OK, config/gate/sim-jobs 50 OK, config, docs and reference checks clean; folder 470 tests with 17 failures and 1 error (14 need the one-line "commit" edit in test_locks.py, outside the paths and not made; 3 known under load; 1 killed-run lock test failed once, passed 6 times alone, cause not traced).
- 2026-12-30, orchestrator: The line above is the fixer's own (`9060a845`). The point that must be fixed is still open, and the cause is the orchestrator's: the round's notes were written before `agents/orchestrator/tests/test_locks.py` was added to this ticket's paths, and the worktree's copy of the ticket still shows the paths without it, so the fixer rightly left the file alone and named the exact change. A further round is asked to make that one change (the test that pins each kind's keys also expects `commit`, and holds its value to `any` or `on dev`) and nothing else; the documents' sentences go to the documents' pass at the merge.
- 2026-12-30, code-reviewer: TLS-137 re-review at 9060a845: fix. The rule and the shallow message work and are tested (test_run_job 23 OK); test_locks Settings still fails 14 times until `commit` is added to its key list (outside the ticket's paths); the landing order and the documents are still open.
- 2026-12-30, orchestrator: The line above is the second reviewer's own (at `9060a845`, verdict fix): the rule and the shallow message are accepted as tested; the one point that must be fixed is the line of `test_locks.py` that the round before could not touch. A coder (coder-78) is asked to make exactly that change, with the file now in the ticket's paths. The landing order is decided (the ledger, Dec 30, 10:38 to 10:42). The documents come at the merge.
- 2026-12-30, orchestrator: assignee set to 'coder-78' (it was 'coder-59').
- 2026-12-30, coder-78: 2026-12-30, coder-78: the settings test (test_locks.py) now expects `commit` for every kind and holds it to `any` or `on dev`; resources.yaml explains the setting in three comment lines, no value changed (1eae3bfe). Settings, run_job (23), check_config, gate_parts, sim_jobs, reference (74), check_config.py, reference.py --check and docs_check pass; the whole folder: 470 tests, only the 3 known under-load failures, not rerun alone.
- 2026-12-30, orchestrator: The line above is the fixer's own (coder-78, `1eae3bfe`). Read by the orchestrator in the diff `9060a845..1eae3bfe`: in `test_locks.py` the expected list gains "commit" and one assertion is added, nothing is removed; in `resources.yaml` three comment lines above `job_kinds`, no value changed (the fixer's comparison: with the comment and the fourteen `commit:` lines taken out, the file is the base's). A reviewer reads it now.
- 2026-12-30, code-reviewer: TLS-137 re-review of 1eae3bfe: accept; both findings fixed, Settings test OK and fails on a missing or wrong `commit`, full folder shows only the 3 known load failures; open note: WORKFLOWS.md and WORKER.md still need the sentence about `on dev`.
- 2026-12-30, orchestrator: The line above is the third reviewer's own (at `1eae3bfe`, verdict accept): both findings of the round before are fixed, and the fix changes one expectation of `test_locks.py` (the list of a kind's keys gains `commit`, one assertion is added) and comment lines of `resources.yaml`. Its note is the documents' at the merge (docs/WORKFLOWS.md 'Jobs and locks' and step 2 of the pool machine's brief do not yet say that a slot refuses a kind `on dev` whose commit `dev` does not hold). The code goes onto an integration branch with the other three tickets of its batch; a writer adds the documents there and a reviewer reads all of it together.
- 2026-12-30, code-reviewer: verdict fix for commit a08ca6d212841c65915d84aafd8e5707a73a4595: Review of the documents of TLS-137 at a08ca6d212841c65915d84aafd8e5707a73a4595: fix. The commit rule matches run_job.py, but diagram 3, in a sentence this pass edited, calls TLS-129 proposed; it is approved and not built.
- 2026-12-30, code-reviewer: verdict accept for commit 94d37a2b8b2fc2f323e17227496a2b34c7e0d581: Second look at the documents of TLS-137 at 94d37a2b: accept; the diagram's TLS-129 and TLS-141 labels match their tickets and the commit rule matches run_job.py; one older line about TLS-141 in the trust lesson is noted.
- 2026-12-30, orchestrator: The three lines above are the documents' reviewer's own. The code (`1eae3bfe`, accepted at its third review) and its documents (doc-keeper-49, `a08ca6d2`: docs/WORKFLOWS.md, the pool machine's brief step 3, lesson 2, diagram 3; doc-keeper-50, `94d37a2b`: the diagram's labels for TLS-129 and TLS-141) are merged onto the audit's branch as one commit, `3ea38f80`; every file as reviewed. After the merge: test_run_job 23 tests OK, the build-guard test OK alone (the documents' reviewer saw it fail once in a never-built worktree while the machine's disk was full). The order to keep at the landings stands: the kinds' `commit:` lines are on `dev` one landing before a slot runs the rule.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 3ea38f80c51fbe9873e6997ee2f4f5bd5b97759f: QA of TLS-137 at 3ea38f80: ready; run at 5398c3e1, the claimed checks hold and test_run_job is 23 OK; the settings must reach dev one landing before the rule, or gate-part machines refuse; a commit cut before the rule brings its own old run_job.py and is not held to it.
- 2026-12-30, orchestrator: The line above is QA's own; its checkout was at 5398c3e1, which is 3ea38f80 and one commit of tickets. Its two points are kept: the order for the next landing stands in docs/HANDOFF.md under 'Next' (the `commit:` lines reach dev one landing before a slot runs the rule, or that landing's story check runs on this machine), and the limit it found (a commit cut before the rule runs its own older run_job.py on a slot, and the queue gives a START before the machine refuses) is filed as a ticket of its own. QA also gave sentences for the guards gate-inputs and test-folders; they are kept for the third landing's reader.
- 2026-12-30, orchestrator: review to complete. the reviewer accepted the code at 6ddd8e8d and the documents at 94d37a2b, the merged tree equals the reviewed one, and QA found it ready at the merged commit in a checkout of its own
