---
id: TLS-110
team: tools
owner_team: engineering
title: The launcher reads a draw and writes each game's facts
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/implementation-status.md, section 9, item 5; agents/orchestrator/draw.py and agents/orchestrator/aggregate.py, their first lines
depends_on: -
paths: agents/players/playthrough.py, agents/players/batch.sh, agents/players/README.md, agents/orchestrator/draw.py, agents/orchestrator/tests/test_draw.py, tests/tools_check.py
assignee: coder-10
reviewer: -
tests: python3 tests/tools_check.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/docs_check.py
tokens: 0
---

## What
`agents/orchestrator/draw.py` draws a balanced fleet (who plays which type with which temper and way of travel),
but the launcher does not read a draw: `playthrough.py` still takes temper and travel from type and starter. And no
launcher writes a game's own facts, so `aggregate.py` reports commit, ROM, model, effort, temper, slot, session,
start and end of every game as unknown.

## Expected outcome
A launcher started with a draw gives each game the temper and travel the draw names, and every game's
`status.json` holds its facts under the names `aggregate.py` reads (`commit`, `rom_sha1`, `model`, `effort`,
`temper`, `slot`, `session_title`, `started`, `ended`), so a round's manifest shows them instead of unknown.

## Proposed change
- `playthrough.py --draw FILE` (a draw as `draw.py` writes it; `batch.sh` passes `DRAW=FILE` on as that option):
  temper and travel of a game come from the draw's line for its type and starter; a game the draw does not name is
  refused; without the option everything is as today.
- When a game starts, its `status.json` gets the facts; `ended` when it ends. `slot` and `session_title` are what
  the environment gives (`SLOT`, `SESSION_TITLE`), else the word unknown. A game that is resumed keeps its `started`.
- `agents/players/fleet.sh` and `agents/orchestrator/job_auth.py` are NOT changed: how an authorized job names a
  draw is the owner's decision and gets a ticket of its own.
- No test starts a player: the tests use stand-ins and never run the `claude` program.

## Accepted when
- New tests in `tests/tools_check.py`: with a draw, the games the launcher would start have the draw's temper and
  travel; a game missing from the draw is refused; a started game's `status.json` holds the nine facts; a resumed
  game keeps its start; `aggregate.py` reads them for a made-up game (no fact unknown except what the environment
  did not give).
- Every test of `tests/tools_check.py` and `agents/orchestrator/tests` passes; `draw.py`'s first lines no longer
  say that the launcher does not read a draw.
- The builder's report gives the text for docs/WORKFLOWS.md ("Players"); the orchestrator puts it in with the merge.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: assignee set to 'coder-10' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
