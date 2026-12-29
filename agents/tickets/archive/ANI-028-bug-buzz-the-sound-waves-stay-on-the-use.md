---
id: ANI-028
team: animation
owner_team: art
title: Bug Buzz: the sound waves stay on the user and never reach the target
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 24
found_by: animation-lead
evidence: uv run tests/play/anim_sheet.py "Bug Buzz" (pictures kept outside the repository)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
The Bug type's big special move (134 uses in three rounds). Red rings grow and vanish around the user only (frames 148-196) while notes drift off; the rings never reach the target, which does not shake, blink or flash before its HP bar drops.

## Proposed change
Rings that travel to the target, the target shaking while they hit, and a flash on arrival.

## Log
- Round 3 (r3x54): filed from the sheet; not yet drawn.
- Proposal on branch `t/ANI-025`, **not to be merged without the owner's yes**. A dark leaf-green field, the user
  buzzes, nine jagged green rings (Metal Sound's picture, recoloured) run into the foe, which shakes harder and
  harder under crackling noise, then a last burst with rings, flash and shaking platforms.
- Frames, announcement to the end of the HP bar: 287 before, 241 now; foe side 323 before, 277 now.
- Weak: where the rings arrive they pile into a busy green knot that hides much of the foe.
- Tasks and sprites are in `app/src/monotype/battle_anim.c` (block "Fairy, Dark, Bug and Electric moves"), the
  game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: frame sheets, both sides,
  Dragonite and Ampharos only. Sprite cycles per line counted from OAM each frame, both sides: none over the GBA's
  1210. Not looked at: doubles by eye (only the leak tests), contests, other backgrounds, other back sprites, the
  GIFs in motion, real hardware. Not heard. Side by side (player's side): the session's `r2/report/site/img/`.
- Checks for the batch of five: "Move Animations" tests narrowed to the five moves and switched on, 11/11 (narrowing
  reverted); full `make check -j4` exit 0, 5749 passed of 6187, none failed; smoke 55/55; docs check 0 missing paths.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Bug Buzz). It comes from its proposal branch into dev.
