---
id: TLS-137
team: tools
owner_team: engineering
title: A job for players or the simulator names a commit that dev holds
status: implementing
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
assignee: coder-59
reviewer: -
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
