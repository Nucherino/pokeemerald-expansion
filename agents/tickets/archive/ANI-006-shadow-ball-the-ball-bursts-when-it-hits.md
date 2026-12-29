---
id: ANI-006
team: animation
owner_team: art
title: Shadow Ball: the ball bursts when it hits
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the animation lead
evidence: tests/play/results/anim/shadow_ball.png
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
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
- Built for the owner's keep or drop, not merged. The script only: the ghost background now fades in under the ball; three balls 2 frames apart; at the hit a lavender flash (about 6 frames), the background goes dark violet, five tinted explosions, eight shards fly out, the target turns purple and shakes harder.
- Not as proposed: no inverted colours (they turned the background cyan) and no hit splats (the explosions cover them); the shards are Sludge Bomb's, tinted.
- Frames, player's side: name written to hit 106 to 214 before, 106 to 178 after; hit to HP bar 100 before, 124 after; whole 315 to 303.
- Checks: `make -j4` clean; smoke 54/54; "Move Animations" limited to Shadow Ball 8 passed, 1 assumption failed (Gen1), 0 failed; sheets for both sides looked at. Not run: full `make check`, story check, a double battle, Max Phantasm (it plays this script).
- Weak spots: the shards are flat star shapes; the plain ghost background shows again for a moment before it fades out; no "before" was taken for the foe's side.
- Polish after an inspection of the sheets (script only). The balls are paler over a dimmed field. A hit splat shows
  in the flash. When the target is the player's, the burst and its shards are placed higher, above the text box. The
  battle's background comes back under the last of the burst, so the bright ghost field no longer shows again.
- Frames: player's side 303 before this pass, 289 after; foe's side 339 before, 325 after.
- Checks: `make -j4`; smoke 54/54; "Move Animations" narrowed to Shadow Ball 11/11 (narrowing reverted). Sheets
  looked at for both sides.
- Weak: the paler ball is a fairly flat violet; the shards are still flat stars; some 30 frames of the background's
  own fade remain before the HP boxes. Max Phantasm (it plays this script) and doubles not looked at.
- The owner keeps it (all six new animations).
- On master: the full unit run passed with it (5,740 passed, 0 failed), smoke 55 of 55.
