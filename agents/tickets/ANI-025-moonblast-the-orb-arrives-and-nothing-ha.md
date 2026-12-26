---
id: ANI-025
team: animation
title: Moonblast: the orb arrives and nothing happens
status: approved
needs_owner: yes
size: normal
seen: 30
found_by: animation-lead
evidence: uv run tests/play/anim_sheet.py "Moonblast" (this round: /tmp/claude-0/s/907139168822/scratchpad/r3/leads/anim/sheets/moonblast.png)
tokens: 349884
---

## What
369 uses in three rounds, the most used move with no hit that had only been looked at for its blank field. The moon grows on black (frames 140-180), one small pale orb crosses and reaches the target (204-212), and the screen just fades back: no burst, no shake, the target does not move or blink. Then about 50 frames of a still field (224-272) before the boxes return.

## Proposed change
When the orb lands: a big burst of white and pink light on the target, a flash and a shake, and use part of the still second for it. ANI-016 (blank field) is fixed; this is what is left.

## Log
- Round 3 (r3x54): filed from the sheet; not yet drawn.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Moonblast). It comes from its proposal branch into dev.
