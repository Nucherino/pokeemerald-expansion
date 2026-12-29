---
id: ANI-019
team: animation
owner_team: art
title: Brick Break: three little taps and a small grey fist in a long dim
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 33
found_by: animation-lead
evidence: moves_all54.md: Brick Break 62 in 11 games; moves_r2x54.md: 78 in 11; sheet: uv run tests/play/anim_sheet.py "Brick Break"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 25135
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 140 uses in both rounds. 303 frames; `gBattleAnimMove_BrickBreak` (the plain version, no screen to break). Two small sparks (132, 164) with dead time round them (140 to 156), the screen dims (184 to 216), a small grey fist shows for a moment (220 to 228), the screen comes back. No shake, nothing breaks, the fist is easy to miss.

## Proposed change
Pick one.
A. A large chop from above, a white flash, hit splash and platform shake; rock or shard fragments fly off.
B. Faster: two hits with splashes and shakes, no long dim, about 2 s shorter in all.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Brick Break 63 uses in 11 games. `seen` is now the games of all three rounds together.
- Proposal on branch `t/ANI-011`, **not to be merged without the owner's yes**. Two quick jabs, then a great red hand
  rises over the foe, trembles and comes down: inversion, platforms jolt, the foe is flattened, brick bursts out.
- Screens still break: with Reflect the wall stands until the hand lands, then shatters (checked by writing Reflect
  into memory; player's side). Psychic Fangs and Raging Bull share `BreakScreens`, which is unchanged.
- Frames: 303 before, 245 now; foe side 339 before, 281 now; with Reflect 381 before, 307 now.
- Weak: the hand (the game's chop picture at twice the size, blocky) hides the foe while it is raised and lands;
  the dim field is a muddy brown.
- Not script only: sprites and tasks are in `app/src/monotype/battle_anim.c` (block "Contact and slash moves"),
  the game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: sheets before and after,
  both sides, Dragonite and Ampharos only. Not looked at: doubles by eye (only the leak tests), contests, other
  backgrounds, other back sprites. Not heard. Pictures in the session's `r2/aniA/`; side by side `ani-brick_break.gif`.
- Checks for the batch: "Move Animations" tests narrowed to the six moves and switched on, 11/11 (narrowing
  reverted); smoke 55/55; docs check 0 missing; full `make check -j4` exit 0, 5747 passed of 6185, none failed.
- Dec 26, the owner's picks from the three-round report: Brick Break keeps its current animation. Dropped; the proposal is not taken from its branch.
