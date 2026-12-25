---
id: ANI-005
team: animation
title: Flamethrower: the fire ends in a burst, the screen glows
status: review
needs_owner: yes
size: normal
seen: 1
found_by: the animation lead
evidence: tests/play/results/anim/flamethrower.png
tokens: 284202
---

## What
Frame numbers are those on the sheet (frame 0 is the move's announcement, at normal speed). 28 users. The stream reads well (frames 136-244) but the background never changes, the target barely reacts, there is no burst where it lands, and after the last flame nothing happens from about 248 to 325 (75 frames, waiting for the sound) before the boxes return. ANI-001's log noted the same gap.

## Proposed change
Label `gBattleAnimMove_Flamethrower` (about line 24633).
1. At the start: `simple_palette_blend selector=F_PAL_BG, delay=2, initial_blend_y=0, target_blend_y=7, color=RGB_RED` (as `gBattleAnimMove_Eruption` does).
2. Replace `createvisualtask AnimTask_ShakeMon, 5, ANIM_TARGET, 3, 0, 43, 1` with intensity 5, and add `createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_TARGET, 2, 0, 10, RGB_RED` at the same point.
3. After the ten `call FlamethrowerCreateFlames` and `waitforvisualfinish`: a finishing burst: the seven `createsprite gFireSpreadSpriteTemplate, ANIM_TARGET, 1, 0, 10, ...` lines from about line 1137-1163 (with their pauses), `create_flashing_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0`, `createvisualtask AnimTask_HorizontalShake, 5, (MAX_BATTLERS_COUNT + 1), 5, 20`, `createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 6, 0, 12, 1`.
4. `waitforvisualfinish`, then blend F_PAL_TARGET 10 -> 0 and F_PAL_BG 7 -> 0 in RGB_RED, before `clearmonbg`/`blendoff` (check the burst sprites layer above the target; if not, `clearmonbg` before the burst).

Must not change: no new art files, no new sounds (keep every `playsewithpan`/`loopsewithpan`/`panse` line's sound), no C code, script only. Length from name to HP bar within about 20% of today unless it only cuts dead time. The script ends balanced: every `monbg` has its `clearmonbg`, every `setalpha` its `blendoff`, every `fadetobg` its `restorebg`, every blend goes back to 0. Delays below are starting values: tune them on the sheet. After the change run `uv run tests/play/anim_sheet.py Flamethrower` (needs the rebuilt ROM; also once with `--side foe`) and put before (today's sheet and GIF, copy them aside first) and after next to each other for the owner.

## Log
- The owner keeps it (all six).
