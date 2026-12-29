---
id: UI-023
team: ui
owner_team: art
title: Quest log: the header reads 'Done 0' after Badges and the Hall of Fame
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 15
found_by: ui-lead
evidence: reports of r2x54, 'Screens and menus' (electric-2, fairy-1, fighting-1, fighting-2, fire-1, ghost-2, ice-0, poison-2, psychic-1, psychic-2, rock-2); app/src/monotype/quest_log.c DrawHeader; screens.py quests-1.png from water-average-2-r2x54
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 168518
---

## What
11 games of round 2. The QUESTS page's header says 'Open 7 / Done 0' (or 'Open 9 / Done 0') after several Badges, and
even for the CHAMPION: 'Done' counts only finished log entries, and Badges and story steps are not entries. Players read
it as their progress being lost or not counted. "header says "Open 7 / Done 0" even after five badges and several
finished errands" (fighting-1). Seen on the real screen from a finished game (water-average-2-r2x54): 'Open 9 / Done 0'
above 'You are the CHAMPION!'.

## Proposed change
Three options to draw: (A) the header shows 'Done' only once something is done ('9 open'); (B) the header shows the
story's progress instead ('Badges 5/8'); (C) won Badges and passed steps are listed at the bottom as DONE rows, so the
count rises with the game.

## Log
- Dec 26: filed (round 2). The header 'Open / Done' was the owner's pick in UI-012, built after round 1.
- Dec 26: options drawn (sheet UI-023.png from app/dev_scripts/monotype_ui_options.py), on the real page with 5 Badges
  set in memory: it reads 'Open 8 / Done 0'. A: '8 open' until something is done, then '7 open / Done 1'. B: 'Badges
  5/8' instead. C: each Badge and passed step a DONE row at the end of the list ('Done 7'; the row names and texts are
  examples). Suggested: B, it answers 'my progress is lost' with one line changed; it drops the open count. C makes
  the list longer by up to about 15 rows, and its texts would need writing. Guess of the build: A and B in
  app/src/monotype/quest_log.c DrawHeader (under 10 lines); C quest_log.c and mentor.c, new entries and texts (about 80
  lines).
- Dec 26, round 3 (tag r3x54, 51 games, 49 finished): 4 games more (dragon-0, fairy-1, fairy-2, fire-2). "the header says \"Open 7 / Done 0\" even though we have 5 badges" (fairy-1).
- Dec 26, the owner's picks from the three-round report: U7 option B: the header shows story progress, Badges won.
- Dec 26: built (option B): the header reads 'Badges 5/8' (app/src/monotype/quest_log.c DrawHeader); the open and done
  counts are gone. Checks as in UI-009. Pictures looked at with 0, 5 and 8 Badges.
