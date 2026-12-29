---
id: DOC-001
team: docs
owner_team: documentation
title: The hack's code in its own folder, tables apart from rules
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: the owner (Dec 24)
evidence: app/src/monotype.c
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 342425
---

## What
The hack's C files sit among the base game's 500, and `monotype.c` mixes 1,600 lines of tables and rules.

## Proposed change
`app/src/monotype/` for the hack's files; the big tables in their own files. Every script and document that names the old paths follows.

## Log
- Dec 24: the hack's C files are in `app/src/monotype/`, their generated headers and the big tables (starters, places,
  wild lists, bosses, legendary spots, rivals, quests) in its `data/`. Pure move: only `GetMonotypeEggSpecies` and the
  `WATER` define changed places; every symbol has the same size and region as before. Scripts, comments and documents
  follow. Not committed.
- Checks: `make -j4` clean; `make check -j4` 5,730 passed, 0 failed, 18 known failing; smoke 54/54; generators,
  showcase data, `check_sets.py`, `boss_teams.py FIRE` and a short sim give the same output. `floor.py`,
  `rival_shift.py`, `gym_level.py` run on a copy. Not run: `story_check.py`, `check_play.py`, `check_server.py`.
- Open: `docs/DESIGN.md` still names four old paths, so `tests/docs_check.py` fails. `gym_round.py`'s `SETS` matched no
  boss row before this change either (rows have a rematch id now).
