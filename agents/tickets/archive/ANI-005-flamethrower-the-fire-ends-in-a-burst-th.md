---
id: ANI-005
team: animation
owner_team: art
title: Flamethrower: the fire ends in a burst, the screen glows
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the animation lead
evidence: tests/play/results/anim/flamethrower.png
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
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

- Built for a before/after verdict: not to be merged until the owner says keep. Script only
  (`gBattleAnimMove_Flamethrower` and two new routines, `FlamethrowerBurst` and `FlamethrowerBurstUpright`).
- Now: the field glows red (BG blend 9 in RGB(26, 0, 0); pure RGB_RED at 7 washed out to salmon, a darker red to
  brown), the target glows (8, not 10, so it keeps some shape) and shakes harder, and as the last flames arrive
  there is a hit flash and three rings of flames (18 `gFireSpreadSpriteTemplate`), with the platforms shaking.
  A basic hitsplat instead of the flashing one, which the GIF's every-second-frame sampling never showed.
- `stopsound` after the fade: without it `end` waits for the roar and the screen stays still. The sound's tail is
  cut by some 30 frames. No sound line was added, so the burst has no sound of its own.
- Frames on the player's side (name complete at 112, stream reaches the target at about 156): hit to the end of the
  HP bar 214 before, 182 after; flames gone to boxes back about 80 before, about 20 after (mostly the fade).
- Checks: `make -j4`; `uv run tests/play/smoke.py` 54/54; "Move Animations" unit tests narrowed to Flamethrower
  (and switched on for the run), 11/11, then reverted. Sheets looked at for both sides.
- Not checked: doubles by eye (only the leak tests), how it sounds, other battle backgrounds. The full `make check`
  and the story check were not run. BOARD.md was not updated.

- Polish after an inspection of the sheets (script only). The field no longer glows under the stream, only from the
  blast on; the target's tint under the stream is half as strong. The burst is one blast: a flash of about 6 frames,
  an explosion at the centre, big flames (`gLargeFlameScatterSpriteTemplate`) pushed out, then a ring of sparks,
  with the explosion's sound (`SE_M_SELF_DESTRUCT`). On the player's side it is placed higher, above the text box.
- Frames: player's side 339 before this pass, 321 after; foe's side 375 before, 357 after.
- Checks: `make -j4`; `uv run tests/play/smoke.py` 54/54; "Move Animations" narrowed to Flamethrower 11/11
  (narrowing reverted). Sheets looked at for both sides.
- Weak: the topmost flames leave the screen's top edge when the target is the foe. Doubles not looked at by eye, sound
  not heard.
- The owner keeps it (all six new animations).
- On master: the full unit run passed with it (5,740 passed, 0 failed), smoke 55 of 55.
