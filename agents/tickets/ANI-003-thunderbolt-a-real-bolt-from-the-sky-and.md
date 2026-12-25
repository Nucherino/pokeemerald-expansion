---
id: ANI-003
team: animation
title: Thunderbolt: a real bolt from the sky and less waiting
status: review
needs_owner: yes
size: normal
seen: 1
found_by: the animation lead
evidence: tests/play/results/anim/thunderbolt.png
tokens: 266816
---

## What
Frame numbers are those on the sheet (frame 0 is the move's announcement, at normal speed). Second most used (38). Screen dims from frame 120. Three thin yellow zigzags at 136-164, target goes black at 176 (reads), then nothing 188-216; an orb and sparks at 216-256, nothing 260-288, a few sparks 292-312, nothing 316-336, light returns 340, HP bar only drains after 384. About 70 frames from the name to the first bolt. No shake of screen or target, no flash at the strike, and three idle gaps of 25-30 frames each make it feel weak.

## Proposed change
Label `gBattleAnimMove_Thunderbolt` (about line 19695; `gBattleAnimMove_PikaPapow` jumps here and gets the change too).
1. `delay 10` after the first BG blend -> `delay 2`.
2. After the third `AnimTask_ElectricBolt`: a main strike as in `gBattleAnimMove_Thunder`: `invert_screen_color scenery=1 | 2 | 4`, then `createsprite gLightningSpriteTemplate, ANIM_TARGET, 2, 0, -32` / `0, -16` / `0, 16` with `delay 1` between, `createvisualtask AnimTask_HorizontalShake, 5, ANIM_TARGET, 6, 20`, both platforms `createvisualtask AnimTask_HorizontalShake, 5, (MAX_BATTLERS_COUNT + 1), 6, 20`, `delay 4`, `invert_screen_color` again (it must be called an even number of times).
3. The `delay 20` after the target blend-back and the `delay 20` after the orb's four BG blends -> `delay 4`. The `delay 20` after `ElectricityEffect` -> `delay 0`.
4. Before the second `ElectricityEffect` sound, add `create_flashing_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0` and `createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 4, 0, 16, 1`; then `call ElectricityEffect` twice, `delay 6` apart.
`CreateThunderboltOrb` and `ElectricityEffect` are shared routines: call them, do not edit them.

Must not change: no new art files, no new sounds (keep every `playsewithpan`/`loopsewithpan`/`panse` line's sound), no C code, script only. Length from name to HP bar within about 20% of today unless it only cuts dead time. The script ends balanced: every `monbg` has its `clearmonbg`, every `setalpha` its `blendoff`, every `fadetobg` its `restorebg`, every blend goes back to 0. Delays below are starting values: tune them on the sheet. After the change run `uv run tests/play/anim_sheet.py Thunderbolt` (needs the rebuilt ROM; also once with `--side foe`) and put before (today's sheet and GIF, copy them aside first) and after next to each other for the owner.

## Log
- The owner keeps it (all six).
