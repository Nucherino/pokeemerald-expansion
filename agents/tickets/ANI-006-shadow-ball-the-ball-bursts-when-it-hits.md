---
id: ANI-006
team: animation
title: Shadow Ball: the ball bursts when it hits
status: review
needs_owner: yes
size: normal
seen: 1
found_by: the animation lead
evidence: tests/play/results/anim/shadow_ball.png
tokens: 300666
---

## What
Frame numbers are those on the sheet (frame 0 is the move's announcement, at normal speed). 31 users. The ghost background is strong, but about 60 frames pass (116-172) before the ball appears, the ball itself is small and alone (176-212), and at 212 it simply vanishes: a shake of a few pixels, no burst, no flash, no colour on the target. Then background only 216-260; boxes 268, HP 308-314.

## Proposed change
Label `gBattleAnimMove_ShadowBall` (about line 25615; `gBattleAnimMove_MaxPhantasm` does `goto` here).
1. `delay 15` after `waitbgfadein` -> `delay 2`.
2. Two trailing balls: after the existing `createsprite gShadowBallSpriteTemplate, ANIM_TARGET, 2, 16, 16, 8`, `delay 5` and the same line, `delay 5` and the same line again.
3. After `waitforvisualfinish` (the hit): `invert_screen_color scenery=1 | 2 | 4`; `create_flashing_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0`; `createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 8, 0, 18, 1` (was 4, 0, 8); `createvisualtask AnimTask_HorizontalShake, 5, (MAX_BATTLERS_COUNT + 1), 6, 18`; `createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 0, 13, 0, RGB(14, 0, 18)`; `delay 4`; `invert_screen_color scenery=1 | 2 | 4`.
4. Three `create_random_pos_hitsplat_sprite ANIM_TARGET, 3, relative_to=ANIM_TARGET, animation=2` with `delay 5` between, then `waitforvisualfinish`, `restorebg`, `waitbgfadein` as today.

Must not change: no new art files, no new sounds (keep every `playsewithpan`/`loopsewithpan`/`panse` line's sound), no C code, script only. Length from name to HP bar within about 20% of today unless it only cuts dead time. The script ends balanced: every `monbg` has its `clearmonbg`, every `setalpha` its `blendoff`, every `fadetobg` its `restorebg`, every blend goes back to 0. Delays below are starting values: tune them on the sheet. After the change run `uv run tests/play/anim_sheet.py "Shadow Ball"` (needs the rebuilt ROM; also once with `--side foe`) and put before (today's sheet and GIF, copy them aside first) and after next to each other for the owner.

## Log
- The owner keeps it (all six).
