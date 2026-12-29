---
id: UI-003
team: ui
owner_team: art
title: DexNav shows empty areas
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 10
found_by: players, fourth look
evidence: the players' reports of Dec 24 (agents/results/agent_reports.md)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 146669
---

## What
10 runs were confused by DexNav boxes with nothing in them.

## Proposed change
Hide a box with no species, or say why it is empty.

## Log
- The crosses were already gone from a box with nothing in it; it was left blank. It now says "No wild Pokémon here."
  in the box, without the "all caught" ball in its header, and the cursor passes over it (on a water-only map it
  starts on the water). Which species are listed is unchanged. Partly filled boxes can't happen (every place has 18
  land and 5 surf species, unit test), so there are no crosses left to show. Change in app/src/dexnav.c.
- Checks: make -j4; tests/play/smoke.py 54/54; DexNav opened on Route 101, Route 102, Granite Cave and Mossdeep City,
  pictures looked at; cursor walked over every row, search started from an empty-water and an empty-land map, screen
  left with B. make check and story_check were left to the batch run.
- Not done: the unmarked own-type icons and the "?" slots the players also named are not part of this ticket.
