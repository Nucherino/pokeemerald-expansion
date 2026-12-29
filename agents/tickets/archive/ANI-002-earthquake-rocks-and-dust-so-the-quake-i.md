---
id: ANI-002
team: animation
owner_team: art
title: Earthquake: rocks and dust, so the quake is seen
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the animation lead
evidence: tests/play/results/anim/earthquake.png
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 376991
---

## What
Frame numbers are those on the sheet (frame 0 is the move's announcement, at normal speed). Most used damaging move in the 53 saved games (56 of 318 final-party Pokémon know it). The script starts at about frame 110. All the sheet shows is two or three background flashes (frames 128-148, one black frame at 144) and a shake of a few pixels. From about frame 156 to 316 (some 160 frames, 2.7 s) nothing at all moves while the sound finishes; boxes return at 320, HP drains 360-382. No rock, no dust, no ground colour, no reaction from the target beyond the shake. About 40 frames pass from the end of the name to the first flash; there is no moment that reads as the hit.

## Proposed change
Label `gBattleAnimMove_Earthquake` in app/data/battle_anim_scripts.s (about line 21146). `gBattleAnimMove_Bulldoze` does `goto` here and gets the same upgrade (intended). The script is now two `AnimTask_HorizontalShake` plus two `complex_palette_blend`. Keep those and fill the sound's tail with three waves:
1. Before the first shake: `simple_palette_blend selector=F_PAL_BG, delay=2, initial_blend_y=0, target_blend_y=8, color=RGB(14, 9, 3)` (ground turns brown).
2. Shake intensity 10 -> 14 on both HorizontalShake lines; add `shake_mon_or_platform velocity=5, shake_timer=1, shake_duration=14, type=SHAKE_BG_Y` (as in Rock Slide) for a vertical jolt.
3. After `delay 10`: a routine of four `createsprite gDirtPlumeSpriteTemplate, ANIM_TARGET, 2, ANIM_TARGET, side, x, y, amplitude, 24` (args as in `FissureDirtPlumeFar`/`Close`: both sides 0 and 1), called three times with `delay 24` between: far, close, far.
4. With the second wave: `createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 0, 6, 30, 1` (target bounces vertically, as Rock Slide does) and the four `gRockScatterSpriteTemplate` lines copied from `gBattleAnimMove_HeadSmash`, plus `create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=20, relative_to=ANIM_TARGET, animation=0`. Also repeat the shake of the target for `ANIM_DEF_PARTNER` (doubles).
5. At the end `waitforvisualfinish`, then `simple_palette_blend` F_PAL_BG from 8 back to 0 in RGB(14, 9, 3).

Must not change: no new art files, no new sounds (keep every `playsewithpan`/`loopsewithpan`/`panse` line's sound), no C code, script only. Length from name to HP bar within about 20% of today unless it only cuts dead time. The script ends balanced: every `monbg` has its `clearmonbg`, every `setalpha` its `blendoff`, every `fadetobg` its `restorebg`, every blend goes back to 0. Delays below are starting values: tune them on the sheet. After the change run `uv run tests/play/anim_sheet.py Earthquake` (needs the rebuilt ROM; also once with `--side foe`) and put before (today's sheet and GIF, copy them aside first) and after next to each other for the owner.

## Log
- Built, script only (`gBattleAnimMove_Earthquake`, shared with Bulldoze): dirt at the user's feet, the two flashes,
  brown ground, then a hit (splash, big rocks, target bounces) and three more bursts; the colour fades out at the end.
  Shake 10 to 14, its time 50 to 36 so the move is as long as before: Dragonite on Ampharos, 383 frames both times.
  Hit on frame 184; before there was none. The doubles partner bounces too.
- Differs from the recipe: brown comes after the flashes (they unblend the background), hit splash at y=8 (at 20 the
  text box cuts it on the player's side), more rock waves and a stomp, no `waitforvisualfinish` before the fade.
- The "nothing moves" stretch above was mostly the sheet: the shake repeats every 4 frames, the sheet's step, so it
  did run on; there was still nothing but the shake.
- Checks: `make -j4`; smoke 54/54; the animation leak tests for Earthquake 10/10 and Bulldoze 10/10 (switched on
  for the run, then off). Pictures looked at: Earthquake both sides, Bulldoze. Doubles not looked at.
- Tool fault found: `anim_sheet.py --side foe` with a move that hits both sides leaves the foe aimed at itself (no
  damage, effects on the user). The foe pictures were taken with the target set by a one-off wrapper.
- Polish after a look at the frame sheets (script only): on the player's side the rocks and splats start 24 px higher
  (the text box cut them); the two black-and-white flashes are gone, the ground fades to brown; the three like bursts
  are now tremors that grow (pebbles, rocks, then boulders with three splats). Still 383 frames (foe side 417).
- `AnimTask_ShakeBattlePlatforms` together with a `SHAKE_BG_Y` shake uncovers a black strip under the field, so the
  last jolt is two shake sprites (x and y).
- Checks: `make -j4`; smoke 54/54; "Move Animations" 11/11 for Earthquake and 11/11 for Bulldoze. Sheets looked at for
  both sides and Bulldoze. Not heard, doubles not looked at. The dirt dots are as small as before.
- Second polish (script only): the move waited for two things after the last tremor. The two
  `AnimTask_HorizontalShake` tasks were still dying down (a few pixels every other frame, so a sheet of every
  fourth frame showed a still picture), and `end` waited for the rumble to finish playing. The shake's full-strength
  time is 36 -> 8 and `stopsound` follows the fade. Player's side 383 -> 327 frames, foe's 417 -> 361, Bulldoze
  375 -> 319.
- Checks: `make -j4`; smoke 54/54; "Move Animations" 11/11 for Earthquake and 11/11 for Bulldoze (narrowing
  reverted). Step 1 sheets looked at: Earthquake both sides, Bulldoze on the player's.
- For the owner's eye and ear (not heard): the rumble is cut about a second early, before its own fade-out. The
  shake under the last tremor is weaker than before; that tremor's own jolts are unchanged.
- The owner keeps it (all six new animations).
- On master: the full unit run passed with it (5,740 passed, 0 failed), smoke 55 of 55.
