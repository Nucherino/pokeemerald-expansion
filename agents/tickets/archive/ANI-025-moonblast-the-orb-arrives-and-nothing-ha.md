---
id: ANI-025
team: animation
owner_team: art
title: Moonblast: the orb arrives and nothing happens
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 30
found_by: animation-lead
evidence: uv run tests/play/anim_sheet.py "Moonblast" (pictures kept outside the repository)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 349884
---

## What
369 uses in three rounds, the most used move with no hit that had only been looked at for its blank field. The moon grows on black (frames 140-180), one small pale orb crosses and reaches the target (204-212), and the screen just fades back: no burst, no shake, the target does not move or blink. Then about 50 frames of a still field (224-272) before the boxes return.

## Proposed change
When the orb lands: a big burst of white and pink light on the target, a flash and a shake, and use part of the still second for it. ANI-016 (blank field) is fixed; this is what is left.

## Log
- Round 3 (r3x54): filed from the sheet; not yet drawn.
- Proposal on branch `t/ANI-025`, **not to be merged without the owner's yes**. Night falls violet instead of black,
  the moon comes, light runs from it into a great pink-white ball at the user, the ball flies into the foe and
  bursts: pink flash, rings, petals and sparks, two smaller pops, shaking platforms, the foe thrown back.
  ANI-016's fix is kept (no `AnimTask_MoonlightEndFade`, the field is never blank).
- Frames, announcement to the end of the HP bar: 329 before, 259 now; foe side 367 before, 297 now.
- Weak: the burst hides the foe for about a sixth of a second; the two pops are plain discs; the moon keeps its own
  olive colours.
- Tasks and sprites are in `app/src/monotype/battle_anim.c` (block "Fairy, Dark, Bug and Electric moves"), the
  game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: frame sheets, both sides,
  Dragonite and Ampharos only. Sprite cycles per line counted from OAM each frame, both sides: none over the GBA's
  1210. Not looked at: doubles by eye (only the leak tests), contests, other backgrounds, other back sprites, the
  GIFs in motion, real hardware. Not heard. Side by side (player's side): the session's `r2/report/site/img/`.
- Checks for the batch of five: "Move Animations" tests narrowed to the five moves and switched on, 11/11 (narrowing
  reverted); full `make check -j4` exit 0, 5749 passed of 6187, none failed; smoke 55/55; docs check 0 missing paths.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Moonblast). It comes from its proposal branch into dev.
