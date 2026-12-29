---
id: UI-014
team: ui
owner_team: art
title: Pokedex list: the type counter does not say what it counts
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 3
found_by: players, night 1 (18 fresh games), second half
evidence: notes of water, ghost, flying ('Water 12/155', 'Ghost 14/67' in the header)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 68722
---

## What
The list's header shows the type's name and two numbers. Players could not tell whether it counts species seen or caught, or why other types are listed below it.

## Proposed change
Label it, e.g. 'GHOST caught 14/67' (owner picks from a picture).

## Log

- Night 1 bugs round: filed from the notes; the screen was not looked at.
- The owner picked B (the type's name, then 'caught', then the count).
- Built: "<type> caught N/M". Where the line would run into the title it uses the narrower font; on SEARCH RESULTS with
  large counts that is not enough and only the type's count is shown (the old line ran into the title there too).
  Looked at with 1024 seen and owned, Fighting 79/79 (all the game has); "Fighting caught 100/100" fits by the fonts'
  widths.
