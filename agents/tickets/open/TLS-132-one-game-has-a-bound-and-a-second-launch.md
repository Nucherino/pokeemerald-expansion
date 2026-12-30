---
id: TLS-132
team: tools
owner_team: engineering
title: One game has a bound, and a second launcher does not pay for the same games
status: implementing
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Heavily recommended: full bound. A job names where its games end and a token bound for one game; one launcher a game; a command typed by hand must name the model and the starters. [The option chosen, as it was put to the owner on Dec 30; answered at 19:47 UTC.]
size: hard
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings L-1 (partly, medium), L-4 (partly), L-5 (confirmed)
depends_on: TLS-110
paths: agents/players/playthrough.py, agents/players/batch.sh, agents/players/fleet.sh, agents/orchestrator/job_auth.py, agents/config/models.yaml, tests/tools_check.py
assignee: senior-coder-4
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
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Heavily recommended: full bound. A job names where its games end and a token bound for one game; one launcher a game; a command typed by hand must name the model and the starters. [The option chosen, as it was put to the owner on Dec 30; answered at 19:47 UTC.]"
- 2026-12-30, orchestrator: paths set to 'agents/players/playthrough.py, agents/players/batch.sh, agents/players/fleet.sh, agents/orchestrator/job_auth.py, agents/config/models.yaml, tests/tools_check.py' (it was 'agents/players/playthrough.py, agents/players/batch.sh, agents/orchestrator/job_auth.py, agents/players/README.md, tests/tools_check.py').
- 2026-12-30, orchestrator: size set to 'hard' (it was 'normal').
- 2026-12-30, orchestrator: Before approval: the paths now name agents/players/fleet.sh (it lists the names a job's line may set: a new setting must be one of them) and agents/config/models.yaml (the ticket's 'Accepted when' says the launcher's default there changes with it); agents/players/README.md leaves the list (documents are written afterwards by one writer). Size hard: three mechanisms (a bound checked from the sessions' own usage, a lock for each run, settings a job must name) across the launcher, two shell scripts and the check that lets paid players start; a senior coder builds it.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: assignee set to 'senior-coder-4' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
