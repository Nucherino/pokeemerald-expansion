---
id: UI-022
team: ui
owner_team: art
title: Trainer Card: empty badge slots look like stray numbers, progress is not stated
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 14
found_by: ui lead
evidence: agents/results/agent_reports.md 'Screens and menus' (fire-1, flying-1, ground-1, ice-1, ice-2); screens.py card with Badges 3 to 8 cleared
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
5 games asked. Unearned badges are pale boxes with tiny faint numbers, which players read as leftover text. The team, which the owner wants shown off, is not on the card.

## Proposed change
Three options to draw: (A) plain dim badge shapes in the empty slots and 'BADGES 2/8'; (B) the Gym's type colour as a dim chip in each empty slot, filled by the badge when won; (C) as A, plus the six party icons on the card.

## Log
- Dec 26: options drawn (sheet UI-022.png, a card with 2 Badges). A: dim badge shapes and 'BADGES 2/8'. B: a dim chip
  with the Gym's type and three letters in each empty slot, and the count. C: A plus the six party icons; there is no
  free room, so the icons take the trainer picture's place (the owner should know that). Suggested: C, this ticket says
  the owner wants the team shown off; B if the trainer picture stays. Guess: A normal, B normal, C hard.
- Dec 26, round 2 (48 games): 6 games more. "the empty badge slots show the numbers 6, 7, 8 in faint grey which look like
  unfinished text" (electric-0).
- Dec 26, round 3 (tag r3x54, 51 games, 49 finished): 3 games more (dark-1, electric-2, rock-1). "the eight badge slots are tiny and show only numbers" (electric-2).
- Dec 26, the owner's picks from the three-round report: U6 option B: each empty Badge slot shows its Gym's type.
- Dec 26: built (option B): each empty slot shows its Gym's type on a chip of the type's colour, and the label counts
  'BADGES 2/8' as panel B draws it (app/src/monotype/trainer_card.c; the chips and figures are drawn by
  app/dev_scripts/monotype_card_gfx.py into graphics/trainer_card/badge_slots.png). Won Badges as before. A card seen
  over a link shows no Badges, as before. Checks as in UI-009. Pictures looked at with 0, 2 and 8 Badges, with Badges
  1, 3, 6 and 8, after turning the card over and back, and on a Grass run. Not looked at: the card opened from the
  Frontier Pass.
