---
id: TLS-132
team: tools
owner_team: engineering
title: One game has a bound, and a second launcher does not pay for the same games
status: proposed
resume: -
priority: high
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings L-1 (partly, medium), L-4 (partly), L-5 (confirmed)
depends_on: TLS-110
paths: agents/players/playthrough.py, agents/players/batch.sh, agents/orchestrator/job_auth.py, agents/players/README.md, tests/tools_check.py
assignee: -
reviewer: -
tests: python3 tests/tools_check.py
tokens: 0
---

## What
Nothing bounds what one game may cost in tokens: the launcher stops a game without progress (two fruitless
sessions, six without progress, 120 minutes of play without progress) and after 400 sessions of 40 turns, and an
authorized job need not name where the games end (`STOP_AT`). A second launcher started by hand on the same
games is refused the run folder but goes on paying for sessions, and its logs take the first one's numbers. And
the bare command the guide gives starts nine Sonnet games to the Hall of Fame, where a round plays one Haiku
game a type.

## Expected outcome
A game cannot cost more than its job says, one game has one launcher, and a command typed by hand must say
which model and which starters.

## Proposed change
A job must name `STOP_AT` and a bound for one game (sessions or tokens); `play()` takes a lock for each run and
skips a run that is held; without `--report`, `playthrough.py` asks for `--model` and `--starters`. How players
are started and bounded is the owner's.

## Accepted when
- Tests with stand-ins for each; the launcher's default in `agents/config/models.yaml` changes with it.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
