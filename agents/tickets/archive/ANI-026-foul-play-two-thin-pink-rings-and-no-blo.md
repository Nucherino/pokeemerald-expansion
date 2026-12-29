---
id: ANI-026
team: animation
owner_team: art
title: Foul Play: two thin pink rings and no blow
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 15
found_by: animation-lead
evidence: uv run tests/play/anim_sheet.py "Foul Play" (pictures kept outside the repository)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
A 95-power Dark move (181 uses in three rounds) shows a small star (frames 120-128) and thin magenta rings that widen over a dimmed field (132-160). The target barely moves (a few pixels once) and nothing says Dark.

## Proposed change
A heavy dark blow: the target's own shadow or a black claw swinging back into it, a dark flash, a real knock-back.

## Log
- Round 3 (r3x54): filed from the sheet; not yet drawn.
- Proposal on branch `t/ANI-025`, **not to be merged without the owner's yes**. A dark hand closes on the foe, its
  shadow (its own picture, drowned in violet) is pulled out towards the user, rears and is swung back into it: a
  violet flash, dark smoke, splats and sparks, the foe thrown back.
- Frames, announcement to the end of the HP bar: 223 before, 219 now; foe side 261 before, 255 now.
- Weak: the shadow is a flat silhouette and hangs for about a quarter of a second before it swings; on your own
  side it is dark against a dark field.
- Tasks and sprites are in `app/src/monotype/battle_anim.c` (block "Fairy, Dark, Bug and Electric moves"), the
  game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: frame sheets, both sides,
  Dragonite and Ampharos only. Sprite cycles per line counted from OAM each frame, both sides: none over the GBA's
  1210. Not looked at: doubles by eye (only the leak tests), contests, other backgrounds, other back sprites, the
  GIFs in motion, real hardware. Not heard. Side by side (player's side): the session's `r2/report/site/img/`.
- Checks for the batch of five: "Move Animations" tests narrowed to the five moves and switched on, 11/11 (narrowing
  reverted); full `make check -j4` exit 0, 5749 passed of 6187, none failed; smoke 55/55; docs check 0 missing paths.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Foul Play). It comes from its proposal branch into dev.
