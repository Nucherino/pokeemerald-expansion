---
id: UI-020
team: ui
owner_team: art
title: Battle: how well a move works shows only as a small arrow for the chosen move
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 47
found_by: ui lead
evidence: agents/results/agent_reports.md 'Screens and menus' (dark-2, fairy-0, ice-0, steel-2, water-1); screens.py battle-2.png; app/include/config/battle.h:450
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
5 games asked to see type, PP and effectiveness while choosing. The game shows all this for the selected move only, and effectiveness is a small arrow beside PP; players did not notice it.

## Proposed change
Three options to draw: (A) each of the four moves in its type's colour; (B) a small up, down or cross mark beside all four move names; (C) the selected move's box says 'SUPER', 'WEAK' or 'NO EFFECT' in a coloured chip where the arrow is.

## Log
- Dec 26: options drawn (sheet UI-020.png, a wild Golduck against four chosen moves). A: each move on a chip of its
  type's colour, the chosen one framed with a cursor. B: an up or down mark left of each name, a cross for no effect,
  nothing for normal. C: a word chip in place of 'PP' and the arrow (the PP count stays): SUPER, WEAK, and IMMUNE,
  because 'NO EFFECT' does not fit there. Suggested: B, all four moves can be compared without moving the cursor. Not
  looked at: double battles, where the mark depends on the target. Guess: A normal, B normal, C small.
- Dec 26, round 2 (48 games): 10 games more, mostly asking for every move's type or effect before picking. "it is hard
  to tell at a glance which move is which type or how strong it is" (ground-2).
- Dec 26, round 3 (tag r3x54, 51 games, 49 finished): 12 games more asked for type, power or effectiveness of all four moves. "the move list shows only the name and PP, with no type or power, so a monotype player has to remember which of the four moves hits the foe" (bug-2). L MOVE INFO already shows power and accuracy of the chosen move; no player named it.
- Dec 26, the owner's picks from the three-round report: U4: the owner keeps the screen as it is now. Dropped; the option sheet stays in app/dev_scripts/monotype_ui_options.py.
- Round 4 (Dec 27, 126 games): about 20 games asked for type or effectiveness on the move menu (keyword count). The owner's choice stands.
