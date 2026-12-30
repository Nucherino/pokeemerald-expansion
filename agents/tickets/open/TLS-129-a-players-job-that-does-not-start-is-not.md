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
