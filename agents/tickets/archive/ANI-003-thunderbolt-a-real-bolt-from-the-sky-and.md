---
id: ANI-003
team: animation
owner_team: art
title: Thunderbolt: a real bolt from the sky and less waiting
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the animation lead
evidence: tests/play/results/anim/thunderbolt.png
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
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
Built (script only, `gBattleAnimMove_Thunderbolt`; not merged, the owner says keep or drop from before and after).
The screen dims a little more, the three thin bolts come closer together, then one column of lightning falls on the
target with two short inverted flashes, the platforms and the target shake, a hit splat, the target chars; the orb and
sparks follow with a second hit and no long pauses. From the announcement (frame 0) the move and HP bar now take 341
frames (387 before); foe side 377.
Differences from the proposal: the second hit splat is the plain one, not the flashing one (it flickers every frame and
never showed in the GIF or sheet); `ElectricityEffect` is called once, not twice (twice added some 40 frames of thin
sparks); the platforms shake with `AnimTask_ShakeBattlePlatforms` (`AnimTask_HorizontalShake` ran about 100 frames and
held the script); no `delay 4` after the target blend-back. The strike has its own `SE_M_THUNDERBOLT2` line, a sound the
move already used.
Checks: `make -j4` clean; `uv run tests/play/smoke.py` 54/54; the "Move Animations" tests 11/11, narrowed to
Thunderbolt and switched on in the test file for that run only; sheets looked at for both sides.
Unsure: against a target on the far side there is little sky, so the column is short there (it is tall when the foe
uses it). The orb and last sparks are still the old, calmer part. Not heard: sound timing. Not checked: doubles by eye,
PikaPapow (jumps to this script), the story check and the full `make check` (left out on purpose).
- Polish after a look at the frame sheets (script only): the orb (flat discs) and the sparse second half are gone. Now
  three thin bolts, one column of lightning, the sky darkens while the target crackles, and a strike three columns
  wide ends the move on a charred target. The columns reach below the target. 319 frames (341 before), foe side 355
  (377). `CreateThunderboltOrb` is no longer called here; other moves still use it. Every sound kept.
- Checks: `make -j4`; smoke 54/54; "Move Animations" 11/11. Sheets looked at for both sides; the two flashes last 4
  and 6 frames. Not heard, doubles and PikaPapow not looked at.
- Weak: on the far side the column can only start at the top of the screen, so it is still shorter than the foe's.
- The owner keeps it (all six new animations).
- On master: the full unit run passed with it (5,740 passed, 0 failed), smoke 55 of 55.
