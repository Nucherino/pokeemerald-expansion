---
id: UI-018
team: ui
owner_team: art
title: Bag: the other pockets are only tiny unlabelled icons
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 53
found_by: ui lead
evidence: agents/results/agent_reports.md 'Screens and menus' (bug-1, dragon-2, fighting-0, fire-0, ground-2, poison-2, psychic-1); screens.py bag-1.png to bag-5.png
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
7 games asked. The current pocket's name is written above, with arrows; the other four pockets are very small grey icons, so a player pages through them to find Balls or Key Items.

## Proposed change
Three options to draw: (A) a taller icon row with larger, coloured icons, the current one on a filled tab; (B) the names of the neighbouring pockets small beside the arrows, e.g. 'ITEMS < BALLS > TMs'; (C) a row of five short word tabs (ITEM, BALL, TM, BERRY, KEY) with the current one filled in the type's colour.

## Log
- Dec 26: options drawn (sheet UI-018.png). A: 13 px tab row with coloured icons; the bag's picture moves down 2 px
  (needs spare colours in the Bag's palette, not checked). B: the icon row gives way to the two neighbours' names under
  the arrows; names beside the arrows on the title line do not fit. C: five word tabs, ITEM BALL TM BERRY KEY, across
  the left column. Suggested: C, all five pockets are named at once. Drawn on the Balls pocket only; the TM pocket's
  party icons were not mocked. Guess: A normal, B small, C normal.
- Dec 26, round 2 (48 games): 8 games more. "the pocket tabs are tiny unlabeled icons across the top (only the current
  pocket's name shows)" (bug-1).
- Dec 26, round 3 (tag r3x54, 51 games, 49 finished): 8 games more. "the pocket name is never written. Only small icons across the top" (fire-1). The current pocket's name is above the icons; the ask is for the other four.
- Dec 26, the owner's picks from the three-round report: U2: the owner keeps the screen as it is now. Dropped; the option sheet stays in app/dev_scripts/monotype_ui_options.py.
- Round 4 (Dec 27, 126 games): about 30 games wrote of the unlabelled pocket icons (keyword count). The owner's choice stands.
