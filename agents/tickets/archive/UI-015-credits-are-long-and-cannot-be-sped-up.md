---
id: UI-015
team: ui
owner_team: art
title: Credits are long and cannot be sped up
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 23
found_by: players, night 1 (18 fresh games), second half
evidence: notes of ghost and ground (Hall of Fame)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 209207
---

## What
Two players found the staff screens very long and pressed through them for a while.

## Proposed change
Let B or START skip or speed them, or leave as the base game has it.

## Log

- Night 1 bugs round: filed from the notes; not checked in the game.
- The owner's answer: START skips to the end of the credits (after the Hall of Fame is saved).
- Built: START pressed once after the credits' first second goes to THE END, also through fades and scene changes and
  while the riders leave after the last page; B held and A as before; page one reads "START or hold B to skip". The
  save is made before the credits start (the Hall of Fame screen's `TrySavingData(SAVE_HALL_OF_FAME)` writes the whole
  save and the Hall of Fame); the credits write nothing.
- Checks: story check's Wallace step now plays the credits watched and skipped from one snapshot and compares the save
  blocks and the PC at THE END (play time left out), place, flags, variables and party after CONTINUE, and the save
  file: equal, FIRE, WATER, GHOST, GROUND, DRAGON; with the old `credits.c` it fails (no THE END after START). 168 s
  to THE END watched, 5.7 s with START. A START at 55 moments of one run all reached THE END with no task or sprite
  left over. Unit tests 67/67, smoke 55/55, docs check clean, build without warnings.
- Weak: about 4 of the 5.7 s are the base game's black pause before THE END, left as it is. A second press once
  THE END is up goes to the title, as any button does there. Not tried with a female player or on hardware.
- Dec 26, round 3 (tag r3x54, 51 games, 49 finished): 21 games called the Hall of Fame and credits long or button-heavy, though START or B skips the credits (built here); the players' tool presses through, and the Hall of Fame before the credits is the base game's. "the credits take many presses to skip" (bug-2).
