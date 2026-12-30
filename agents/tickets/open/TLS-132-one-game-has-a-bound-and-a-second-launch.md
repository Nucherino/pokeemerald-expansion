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
assignee: senior-coder-5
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
- 2026-12-30, senior-coder-4: senior-coder-4: a job must name STOP_AT (0 written out: to the end) and GAME_KTOKENS (1 to 20000 thousand weighted tokens for one game); a game at its bound gets no further session and is `spent`, saves and notes kept; one launcher a game (flock on NAME.sessions/lock); a start by hand names --model and --starters. tools_check 151 tests OK (3 skipped), check_config 0 faults, test_run_job/test_routing/test_gate_parts OK; test_scheduler has 1 error until its Authorize.SETTINGS names the two settings (outside the paths). No player, emulator, make or tests/play was run.
- 2026-12-30, code-reviewer: verdict accept for commit 27df93eb466df5745e5569f5b530909137106a82: Review of TLS-132 (27df93eb): accept. All four points are proven by tests that fail without them; merge together with STOP_AT and GAME_KTOKENS in test_scheduler.py's Authorize settings (one test is red without them); notes on a misleading 'run again' line, sessions that outlive a killed launcher, and bare batch.sh.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (2 agents, 311,597 tokens). The orchestrator's decisions on the reviewer's notes: a second builder builds six points on the first builder's commits before anything is merged. (1) `batch.sh` typed by hand names the model and the starters too: the owner's words are about every command typed by hand, and a bare `batch.sh` still started games with defaults. (2) The untrue 'run the command again' line. (3) No second paid session of a game while a session that a killed launcher started still plays. (4) What a game has used is kept in the game's own state, so the bound holds across a prune and a restore on another machine. (5) Two sentences that say more than the code. (6) A session-file line that is JSON but no object is passed over. The line for test_scheduler.py (outside the paths; another builder holds the file) is put in by the orchestrator at the merge. Left open for the owner: whether a start by hand must also name a bound.
- 2026-12-30, orchestrator: assignee set to 'senior-coder-5' (it was 'senior-coder-4').
