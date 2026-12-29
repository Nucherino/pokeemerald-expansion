---
id: UI-021
team: ui
owner_team: art
title: Town map: nothing shows where to go next, and your own spot is easy to miss
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 15
found_by: ui lead
evidence: agents/results/agent_reports.md 'Screens and menus' (bug-1, dark-2, fairy-1, fighting-2, ice-1, normal-2); screens.py navmap (PokeNav full view)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
6 games asked. The player's head icon is small among red and blue marks, and nothing marks the next goal (players remember the Gym town themselves). UI-013 already greys unvisited places; the owner did not pick a legend then.

## Proposed change
Three options to draw: (A) a blinking mark on the next Gym or goal town; (B) a blinking ring around the player's icon; (C) both, with one line at the bottom naming the next goal, as the quest log's Next Step does.

## Log
- Dec 26: options drawn (sheet UI-021.png, on the PokeNav's full map). A: a yellow arrow over the next Gym town.
  B: a gold ring around your head icon. C: both, and 'Next: MAUVILLE GYM' where the bottom bar says POKeMON NAVIGATOR.
  Both marks are meant to blink. The goal shown is an example for 2 Badges, taken from the Badge count as the quest
  log's Next Step is. Zoomed view and Fly map not mocked. Suggested: C, it answers both complaints. Guess: A normal,
  B small, C normal.
- Dec 26, round 2 (48 games): 6 games more asked for the next goal or their own spot. "nothing on the map says where the
  next goal is" (dragon-2). The wish for a key to the marks is UI-024.
- Dec 26, round 3 (tag r3x54, 51 games, 49 finished): 3 games more (psychic-0, steel-0, fighting-1). "nothing shows whether the map has marked places or where to go next" (psychic-0).
- Dec 26, the owner's picks from the three-round report: U5: the owner keeps the screen as it is now. Dropped; the option sheet stays in app/dev_scripts/monotype_ui_options.py.
