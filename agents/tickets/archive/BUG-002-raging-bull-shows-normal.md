---
id: BUG-002
team: bugs
owner_team: engineering
title: Raging Bull shows NORMAL
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: players, fourth look
evidence: the players' reports of Dec 24 (agents/results/agent_reports.md)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 154349
---

## What
The move's type reads NORMAL in the menu for Paldean Tauros.

## Proposed change
Show the type the move will have for its user.

## Log
- Cause: the base shows a move's user-dependent type only with `P_SHOW_DYNAMIC_TYPES` (off), and its battle menu
  special-cases Ivy Cudgel but not Raging Bull. Fixed with `MonotypeShownMoveType` (the base's own
  `CheckDynamicMoveType`, for Raging Bull only; the flag stays off, so Hidden Power, Weather Ball and the rest show
  as before).
- Now show the user's type: summary screen (moves page and move-learn), battle move menu, move relearner. Still
  NORMAL: the Pokédex's move list (it lists a species, not a Pokémon).
- Headbutt's description: Zen Headbutt's fits its box in the current build (pictured); nothing changed.
- Checks: `make -j4`; `make check -j4 TESTS="test/monotype.c"` 59/59 (the new test fails without the fix);
  `uv run tests/play/smoke.py` 54/54. Before and after pictures of the summary screen and battle menu looked at;
  relearner after only. Full `make check` and the story check not run.
- Not covered: the hack's own code that reads `GetMoveType` (trials, mentor) still counts Raging Bull as Normal.
