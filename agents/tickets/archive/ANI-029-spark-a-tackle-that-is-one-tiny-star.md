---
id: ANI-029
team: animation
owner_team: art
title: Spark: a tackle that is one tiny star
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 18
found_by: animation-lead
evidence: uv run tests/play/anim_sheet.py "Spark" (pictures kept outside the repository)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
145 uses in three rounds, the early Electric attack. About 60 frames of thin sparks on the user (100-152), then one small pale star on the target (164-172) and two faint sparks (188-192). The user does not charge across and the target does not move.

## Proposed change
The user rushes across wrapped in lightning, a yellow flash on contact, the target knocked back and crackling.

## Log
- Round 3 (r3x54): filed from the sheet; not yet drawn.
- Proposal on branch `t/ANI-025`, **not to be merged without the owner's yes**. A dusk-blue field, current
  crackles about the user, it hurls itself across with an after-image, a yellow flash, splats and bolts, and the
  foe is thrown back and left twitching with current.
- Frames, announcement to the end of the HP bar: 253 before, 203 now; foe side 289 before, 239 now.
- Weak: your own back sprite can only rush sideways and its after-image reads as a second Pokémon; the ball of
  current at the hit is lost among the splats.
- Tasks and sprites are in `app/src/monotype/battle_anim.c` (block "Fairy, Dark, Bug and Electric moves"), the
  game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: frame sheets, both sides,
  Dragonite and Ampharos only. Sprite cycles per line counted from OAM each frame, both sides: none over the GBA's
  1210. Not looked at: doubles by eye (only the leak tests), contests, other backgrounds, other back sprites, the
  GIFs in motion, real hardware. Not heard. Side by side (player's side): the session's `r2/report/site/img/`.
- Checks for the batch of five: "Move Animations" tests narrowed to the five moves and switched on, 11/11 (narrowing
  reverted); full `make check -j4` exit 0, 5749 passed of 6187, none failed; smoke 55/55; docs check 0 missing paths.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Spark). It comes from its proposal branch into dev.
