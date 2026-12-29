---
id: UI-031
team: ui
owner_team: art
title: Totem Den: its own small map, entered through a gap in the trees on Route 118
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: the orchestrator
evidence: none
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 343178
---

## What
The owner (Dec 27, after BUG-015): the day's totem should neither block the storm's cave on Route 118 nor stand in the
middle of the route. Give it a small entrance in the trees to its own small map, so it is not out of place and the
fight has more ambiance.

## Proposed change
A new small map, the Totem Den: a clearing in the woods. On Route 118's west bank a gap in the tree line with a short
path is its entrance, the den's sign beside it. Inside: the totem at the far end on a spot that sets it apart, the
mentor (Hyper Training) near the entrance. The rock wall where the hack drew the den's cave mouth (9,5-6) goes back to
what the base game has, so the storm's Terra Cave mouth is the base's again. Two moods as pictures for the owner
(plain, and shade or fog). Story check's den step, the players' map notes and the documents follow.

## Log
- Dec 27: the owner saw the first pictures and picked the mood: shade ("Shade for the den").
- Built: map `TotemDen` (18 by 20, tree pieces and tilesets of Petalburg Woods, own map name TOTEM DEN, shade as the
  owner picked). Entrance: a two-tile gap in the trees at Route 118 (2-3,3), sign at (4,5). Rock wall and the storm's
  end are the base game's again. Three unused duplicate metatiles of Mauville's tileset now hold the gap's shadow tiles
  (copies of Rustboro's, which Route 104's gaps use).
- The win's fade uses `fadescreenswapbuffers`: a plain `fadescreen` left the shaded den twice as dark until the next map.
  The trial guardian's script (and the practice fight after a trial) still has the plain one, so shaded trial places
  such as Petalburg Woods probably darken the same way: not changed here.
- Checks: `make`; `make check` (whole); smoke 54 of 54, in six batches (disk space); story check NORMAL whole (before the
  fade fix), scene x for NORMAL, WATER and GRASS after it; `check_play.py`; `docs_check.py`. A rebuild with every changed
  source touched gave the same ROM, byte for byte.
