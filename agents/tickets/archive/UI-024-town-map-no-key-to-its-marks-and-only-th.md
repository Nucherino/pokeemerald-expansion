---
id: UI-024
team: ui
owner_team: art
title: Town map: no key to its marks, and only the place under the cursor is named
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 11
found_by: ui-lead
evidence: reports of r2x54, 'Screens and menus' (dragon-2, electric-0, fairy-1, flying-2, ghost-1, grass-0, grass-1, ground-0)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 168518
---

## What
8 games of round 2 (round 1: about 1). On the PokeNav's Hoenn map the red, grey and blue marks have no key, and a town
is named only when the cursor is on it, so finding a Gym or a town means stepping through them. "the small map icons
(red, grey, blue dots) have no legend, so you cannot tell gyms, Pokémon Centers or dungeons apart" (grass-1).

## Proposed change
Three options to draw: (A) a small key of the marks in a corner of the full map; (B) the name box also says what the
place under the cursor has (GYM, CENTER, not yet visited); (C) short town names printed on the map itself.

## Log
- Dec 26: filed (round 2). The owner did not pick a legend in UI-013; next goal and own spot are UI-021.
- Dec 26: options drawn (sheet UI-024.png), on the PokeNav's full map as a player with 5 Badges has it (six places
  grey). The marks mean: red city, blue town, grey not visited yet. None of them marks a Gym, a Center or a dungeon.
  A: a key on the sea above the name box; it can say only city, town, not visited; UI-021's arrow and ring stay clear of
  it. B: the name box gets a second line (GYM, POKeMON CENTER; a legend's place, which only counts after Badge 8);
  UI-021 C's Next line is in the bar below, so both fit. C: all 16 names on the map, unvisited ones grey; fits, but
  leaves little room for UI-021's marks. Zoomed view, Town Map item and Fly map not mocked. Suggested: B, it is what
  the players could not tell apart (Gyms and Centers). Guess of the build: A app/src/region_map.c and
  pokenav_region_map.c (about 50 lines); B pokenav_region_map.c, field_region_map.c and a table in
  app/src/monotype/data/ (about 100 lines); C region_map.c and name graphics (new art, about 100 lines).
- Dec 26, round 3 (tag r3x54, 51 games, 49 finished): 3 games more (dragon-1, ice-2, steel-0). "the markers have no legend ... you cannot tell which" (dragon-1).
- Dec 26, the owner's picks from the three-round report: U8: the owner keeps the screen as it is now. Dropped; the option sheet stays in app/dev_scripts/monotype_ui_options.py.
