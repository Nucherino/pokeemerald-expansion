---
id: UI-005
team: ui
owner_team: art
title: The Pokédex AREA page doesn't know the type's wild picks
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: players, fourth look
evidence: the players' reports of Dec 24 (agents/results/agent_reports.md)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 187021
---

## What
The AREA page shows Emerald's encounters, not the type's wild lists.

## Proposed change
Read the type's picks, or point to DexNav.

## Log
- The AREA page now also marks the maps where the type's picks put the species (`IsMonotypePickOfMap`, the picks
  DexNav lists); "AREA UNKNOWN" when there is no place. The maps' own tables stay marked: 60% of encounters still
  come from them, so those places are real.
- Checks: `make -j4`; `make check -j4 TESTS="test/monotype.c"` 62/62; `uv run tests/play/smoke.py` 54/54;
  before and after pictures looked at (Water: a land pick, a water pick, a legendary with no place); 72 AREA pages
  opened over six types with every species seen, none hung.
- Not covered: the evolved form that a raised pick arrives as is not marked (it depends on the team's level).
