---
id: ANI-022
team: animation
owner_team: art
title: Mud Shot: pale see-through dots that barely show
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 33
found_by: animation-lead
evidence: moves_all54.md: Mud Shot 68 in 12 games; moves_r2x54.md: 50 in 12; sheet: uv run tests/play/anim_sheet.py "Mud Shot"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 25135
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 118 uses in both rounds. 293 frames; `gBattleAnimMove_MudShot`. A stream of small pale, half-transparent beige circles (116 to 224) on a light background. They read as bubbles, not mud; the target only trembles, and nothing sticks or splashes when they land.

## Proposed change
Pick one.
A. Opaque, darker mud (drop the `setalpha`), with a mud splash on the target and a shake at the end.
B. Fewer, bigger clods in three bursts, a brown flash and a splash for each.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Mud Shot 64 uses in 9 games. `seen` is now the games of all three rounds together.
- Proposal on branch `t/ANI-013`, **not to be merged without the owner's yes**. Three gobs of mud, the third larger,
  each breaking on the foe with a splat; the mud stays and runs down, the foe turns browner with each, and is pressed
  flat under the last while the platforms jolt.
- Frames, announcement to the end of the HP bar: 293 before, 251 now (foe side 329, 287).
- Weak: the game's mud pictures are small, so a gob is a ragged clump rather than one heavy ball, and the mud left
  on the foe reads as streaks; a pale olive field.
- Not script only: tasks and sprites are in `app/src/monotype/battle_anim.c` (block "Beam, pulse and mind moves"),
  the game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: sheets before and after,
  both sides, Dragonite and Ampharos only. Sprite cycles per line counted from OAM each frame, both sides: none over
  the GBA's 1210. Not looked at: doubles by eye (only the leak tests), contests, other backgrounds, other back
  sprites, real hardware. Not heard. Side by side (player's side): the session's `r2/report/site/img/ani-mud_shot.gif`.
- Checks for the batch of seven: "Move Animations" tests narrowed to the seven moves and switched on, 11/11
  (narrowing reverted); full `make check -j4` exit 0, 5747 passed of 6185, none failed; smoke 55/55; docs check 0
  missing paths.
- Dec 26, the owner's picks from the three-round report: Mud Shot keeps its current animation. Dropped; the proposal is not taken from its branch.
