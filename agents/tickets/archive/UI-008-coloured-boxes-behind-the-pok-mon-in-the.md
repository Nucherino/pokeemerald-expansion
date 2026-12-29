---
id: UI-008
team: ui
owner_team: art
title: Coloured boxes behind the Pokémon in the credits
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 5
found_by: players, third look
evidence: the players' reports of Dec 24 (agents/results/agent_reports.md)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 107838
---

## What
5 games saw coloured squares behind the Pokémon in the credits. Emerald's own.

## Proposed change
Clear the background tiles behind the sprite.

## Log
- Cause: not a palette fault. Emerald draws these on purpose: `Task_LoadShowMons` fills a second 64x64 sprite behind
  each Pokémon with solid yellow (left), red (middle) or blue (right). The fill is the same in the base as released,
  for every species of every generation. The squares are now filled with the clear colour 0 (`app/src/credits.c`).
  Reverting that one hunk brings Emerald's look back, if the owner wants it.
- Checks: `make -j4` with no warning in the code, `uv run tests/play/smoke.py` 54/54, `python3 tests/docs_check.py`
  0 missing. Credits pictures before and after looked at (debug menu, one saved run). Full `make check` and story
  check left to the batch.
