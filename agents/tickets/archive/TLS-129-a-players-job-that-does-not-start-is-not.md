---
id: TLS-129
team: tools
owner_team: engineering
title: A players job that does not start is not recorded as done
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings appr-2 and L-7 (confirmed) and the verifier's "missed" 1 of locks and queue
depends_on: TLS-110, TLS-115
paths: agents/players/fleet.sh, agents/players/batch.sh, tests/tools_check.py
assignee: coder-98
reviewer: code-reviewer
tests: python3 tests/tools_check.py
tokens: 0
---

## What
`fleet.sh play` ends with exit code 0 whatever `batch.sh` did: its exit status is not looked at, and the last
command is a `tail`. A batch that refuses ("already running"), or a launcher that dies at once, leaves a job
that `run_job.py` records as done, which is final: no second try and no ticket. And every tag writes the same
`batch.pid`, so the line that stops a batch stops only the last one started.

## Expected outcome
A job that started no game fails, and each batch can be stopped by its own file.

## Proposed change
`fleet.sh play` ends with the batch's failure when it fails, and with a failure of its own when the launcher is
not alive after the wait; `batch.sh` writes `batch-TAG.pid`. The rules of what may be started do not change.

## Accepted when
- Tests with stand-in scripts in `tests/tools_check.py`: a batch that refuses, a launcher that dies at once, and
  two tags each with a file of its own.
- Before the next round of players. Nothing is started by the tests.

## Decided
2026-12-30: complete. QA found it ready on the merged state (`b2cd1cca`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json). It changes the players' launchers and is tested with stand-in scripts only: no player is started, and what may be started does not change.
- 2026-12-30, the orchestrator: assignee set to 'coder-98' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-98: TLS-129: `fleet.sh play` ends with batch.sh's failure and with 4 when the launcher is gone after the wait; `batch.sh` writes batch-TAG.pid (no TAG: batch-high.pid); 4 new stand-in tests (tools_check 124 OK, orchestrator three files 121 OK, config, reference and docs checks clean); nothing started; open: agents/.gitignore line and the documents named in the report.
- 2026-12-30, code-reviewer: verdict accept for commit 5c6182cc47bc75376fa551df8c17e0de2ec64ac8: Review of TLS-129 (5c6182cc): accept; guard unchanged (no changed line decides what may start; a failed job now gets its one retry); tools_check 124 OK, new tests fail on the old scripts; at merge agents/.gitignore needs results/batch-*.pid.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-98, `5c6182cc`) and its reviewer's own (accept: no changed line takes part in deciding whether something may be started; the job's check, its refusals and the launcher's line are untouched). Allowed outside the ticket's paths, and made by the orchestrator in the same commit at the merge: line 10 of `agents/.gitignore`, `results/batch.pid` becomes `results/batch-*.pid` (the reviewer's one must-fix for the merge; without it a machine's commit of its results would take the launchers' id files along). Decided on the notes: (1) a players job that is now recorded as failed gets the one more try the queue gives the two players kinds (`retries: 1`), through the same check of the owner's approval; where a launcher died and left sessions running, that try could start a second session on a game. The queue's rule is not changed here: it is put to the owner as a question with a ticket that needs their yes, and the documents say it; no players job can start today (none is authorized, and players are closed). (2) A launcher that ended within the wait because all its games had ended is recorded as failed too: narrow, stays, and the documents say it. (3) Running the start line again while the launcher lives no longer restarts a dead keeper or interviewer: the machine's brief says what to do instead. (4) The register's line for path 14 is brought up to date by the orchestrator at the merge. With both builds on the integration branch (`92307423`): tools_check 124 tests OK, `sh -n` on both scripts, check_config 0 faults.
- 2026-12-30, code-reviewer: verdict accept for commit f2b81bdc5769c28eabee9e7a8065098d6bd6ea61: Review of the documents of TLS-129 at f2b81bdc5769c28eabee9e7a8065098d6bd6ea61: accept; the sentences of f2b81bdc match fleet.sh, batch.sh, the scheduler and the locks, tools_check.py 124 OK; unsafe-paths row 14 and HANDOFF remain for the merge.
- 2026-12-30, code-reviewer: verdict accept for commit 09b9e0b7c4417908a5a1c6d3f1c81c43c79d2aaa: Second look at the documents of TLS-129 at 09b9e0b7: accept; the warning against starting a dead launcher again is in both places and agrees with the scripts; one note on the step 2 "stop" wording.
- 2026-12-30, code-reviewer: verdict accept for commit 3755e89d8fe37bd908dd3f47fd4be3da417576ea: Second look at the documents of TLS-129 at 3755e89d: accept. Step 2 of agents/players/fleet_machine.md now covers the refusal for a launcher already running (batch.sh exits 1, fleet.sh passes it on) as the scripts have it; only the document changed; docs_check, reference --check and ticket check pass.
- 2026-12-30, orchestrator: The three lines above are the documents' reviewers' own: the first read of what a writer (doc-keeper-59) wrote (accept), the second look after a second writer (doc-keeper-60) added, by the orchestrator's decision, the warning to the machine's brief (a dead launcher is not started again: no command of the repository lists the players' sessions, so the worker reports and waits), and the look after a third writer (doc-keeper-63) made step 2 say what to do when a launcher with the tag already runs (accept). Merged as `a02ffc67` on the audit's branch: the two scripts and the tests as reviewed at `5c6182cc`, the ignore line the reviewer asked for, the documents as at `3755e89d`, and the register's line for unsafe path 14 (`agents/results/audit-dec30/risks.md`), which is the orchestrator's. On the merged state: tools_check 124 tests OK, `sh -n` of both scripts, reference pages 0 differ, the evidence check 0 changed. The page of unsafe paths shows the register's new line once TLS-166 is merged. What the queue does with a failed players job is TLS-198, the owner's.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit b2cd1ccaa0686d9e9fab9ab9f85fe9b2fb080331: QA of TLS-129 at a02ffc67: ready; 124 tests OK, the 4 new ones fail on the old scripts, stand-ins only: a refusing batch starts nothing, a dead launcher gives 4; a failed job now gets the queue's one retry (TLS-198); notes on the ps check and the ignore line.
- 2026-12-30, orchestrator: The line above is QA's own (in a checkout of its own at `b2cd1cca`, stand-ins only, nothing started): ready, no must-fix, no should-fix. Its notes: the `ps` line asks whether the process id in the file is alive, not whether it is the launcher (not reachable while batch.sh writes the file; stays); the register's sentence for path 14 said more than the code checks and is corrected by the orchestrator (the launcher is alive after the wait: that is all the line knows); the old file name `results/batch.pid` is no longer ignored (nothing to do: no script writes that name any more and a machine's checkout is new). QA's word for the guard `approvals` names the consequence the owner decides in TLS-198: a players job that fails at its start now gets the queue's one second try.
- 2026-12-30, orchestrator: review to complete. QA found it ready on the merged state (`b2cd1cca`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change
