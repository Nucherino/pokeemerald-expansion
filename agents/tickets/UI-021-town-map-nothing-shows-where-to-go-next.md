---
id: UI-021
team: ui
title: Town map: nothing shows where to go next, and your own spot is easy to miss
status: open
needs_owner: yes
size: normal
seen: 6
found_by: ui lead
evidence: agents/results/agent_reports.md 'Screens and menus' (bug-1, dark-2, fairy-1, fighting-2, ice-1, normal-2); screens.py navmap (PokeNav full view)
tokens: 0
---

## What
6 games asked. The player's head icon is small among red and blue marks, and nothing marks the next goal (players remember the Gym town themselves). UI-013 already greys unvisited places; the owner did not pick a legend then.

## Proposed change
Three options to draw: (A) a blinking mark on the next Gym or goal town; (B) a blinking ring around the player's icon; (C) both, with one line at the bottom naming the next goal, as the quest log's Next Step does.

## Log
