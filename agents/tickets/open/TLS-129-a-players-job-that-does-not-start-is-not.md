---
id: TLS-129
team: tools
owner_team: engineering
title: A players job that does not start is not recorded as done
status: implementing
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
reviewer: -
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


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json). It changes the players' launchers and is tested with stand-in scripts only: no player is started, and what may be started does not change.
- 2026-12-30, the orchestrator: assignee set to 'coder-98' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-98: TLS-129: `fleet.sh play` ends with batch.sh's failure and with 4 when the launcher is gone after the wait; `batch.sh` writes batch-TAG.pid (no TAG: batch-high.pid); 4 new stand-in tests (tools_check 124 OK, orchestrator three files 121 OK, config, reference and docs checks clean); nothing started; open: agents/.gitignore line and the documents named in the report.
- 2026-12-30, code-reviewer: verdict accept for commit 5c6182cc47bc75376fa551df8c17e0de2ec64ac8: Review of TLS-129 (5c6182cc): accept; guard unchanged (no changed line decides what may start; a failed job now gets its one retry); tools_check 124 OK, new tests fail on the old scripts; at merge agents/.gitignore needs results/batch-*.pid.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-98, `5c6182cc`) and its reviewer's own (accept: no changed line takes part in deciding whether something may be started; the job's check, its refusals and the launcher's line are untouched). Allowed outside the ticket's paths, and made by the orchestrator in the same commit at the merge: line 10 of `agents/.gitignore`, `results/batch.pid` becomes `results/batch-*.pid` (the reviewer's one must-fix for the merge; without it a machine's commit of its results would take the launchers' id files along). Decided on the notes: (1) a players job that is now recorded as failed gets the one more try the queue gives the two players kinds (`retries: 1`), through the same check of the owner's approval; where a launcher died and left sessions running, that try could start a second session on a game. The queue's rule is not changed here: it is put to the owner as a question with a ticket that needs their yes, and the documents say it; no players job can start today (none is authorized, and players are closed). (2) A launcher that ended within the wait because all its games had ended is recorded as failed too: narrow, stays, and the documents say it. (3) Running the start line again while the launcher lives no longer restarts a dead keeper or interviewer: the machine's brief says what to do instead. (4) The register's line for path 14 is brought up to date by the orchestrator at the merge. With both builds on the integration branch (`92307423`): tools_check 124 tests OK, `sh -n` on both scripts, check_config 0 faults.
