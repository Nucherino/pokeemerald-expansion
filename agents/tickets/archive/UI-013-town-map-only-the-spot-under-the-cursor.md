---
id: UI-013
team: ui
owner_team: art
title: Town map: only the spot under the cursor has a name
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 3
found_by: players, night 1 (18 fresh games), second half
evidence: notes of grass, fairy, psychic (PokeNav HOENN MAP)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 68722
---

## What
The full map shows unnamed dots and small icons; to find a town, or what can be flown to, the player scrolls over each.

## Proposed change
Owner picks from pictures: a short legend, clearer marks for visited towns and the player, or leave as the base game has it.

## Log

- Night 1 bugs round: filed from the notes; the screen was not looked at.
- The owner picked C (unvisited places in grey) on the town map; the Fly map stays as it is.
- Built: `CreateRegionMapUnvisitedIcons` (src/region_map.c), used by the town map (wall map and TOWN MAP item) and the
  PokéNav map's full view; hidden while it zooms and in the zoomed view. The FLY map's picture is pixel for pixel the
  same as before. Looked at before and after from the built game; no automated check of the screen.
