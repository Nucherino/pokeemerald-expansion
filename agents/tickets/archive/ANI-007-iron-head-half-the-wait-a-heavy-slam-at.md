---
id: ANI-007
team: animation
owner_team: art
title: Iron Head: half the wait, a heavy slam at the end
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the animation lead
evidence: tests/play/results/anim/iron_head.png
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 395655
---

## What
Frame numbers are those on the sheet (frame 0 is the move's announcement, at normal speed). 16 users. The user turns grey and two white sheens cross it for about 100 frames (112-212) while nothing else happens; the head bow takes 216-240 and the hit is one small star on the target at 232-244. No shake of the screen, the user never reaches the target. About 120 frames from the end of the name to the hit, 10 after it.

## Proposed change
Label `gBattleAnimMove_IronHead` (about line 2698). This one cuts dead time, so it may end shorter.
1. Replace `metallic_shine permanent=1` + `waitforvisualfinish` with `simple_palette_blend selector=F_PAL_ATTACKER, delay=1, initial_blend_y=0, target_blend_y=12, color=RGB(18, 20, 24)` + `waitforvisualfinish`; replace `set_original_pal battler=ANIM_ATTACKER` at the end with the same blend 12 -> 0. Keep the `loopsewithpan SE_M_HARDEN` line.
2. After the first two `gBowMonSpriteTemplate` steps, replace the third step with the lunge from `gBattleAnimMove_HeavySlam`: `createsprite gSlideMonToOffsetSpriteTemplate, ANIM_ATTACKER, 2, ANIM_TARGET, -28, 0, 0, 3` (copy its `monbg`/`setalpha`/`clearmonbg`/`blendoff` and its two `gSlideMonToOriginalPosSpriteTemplate` lines); if the bow leaves the sprite tilted, do step `..., 2, 2` (bow back) before sliding.
3. At contact: `invert_screen_color scenery=1 | 2 | 4`; `create_flashing_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=0`; `createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 8, 0, 14, 1`; `createvisualtask AnimTask_HorizontalShake, 5, (MAX_BATTLERS_COUNT + 1), 8, 24`; `delay 4`; `invert_screen_color` again; then `create_basic_hitsplat_sprite ANIM_TARGET, 3, x=12, y=-12, relative_to=ANIM_TARGET, animation=1`.

Must not change: no new art files, no new sounds (keep every `playsewithpan`/`loopsewithpan`/`panse` line's sound), no C code, script only. Length from name to HP bar within about 20% of today unless it only cuts dead time. The script ends balanced: every `monbg` has its `clearmonbg`, every `setalpha` its `blendoff`, every `fadetobg` its `restorebg`, every blend goes back to 0. Delays below are starting values: tune them on the sheet. After the change run `uv run tests/play/anim_sheet.py "Iron Head"` (needs the rebuilt ROM; also once with `--side foe`) and put before (today's sheet and GIF, copy them aside first) and after next to each other for the owner.

## Log

- Built (script only, `gBattleAnimMove_IronHead`): steel-blue flash on the user, head lowered, a lunge onto the
  target, screen inverted with two hit splats, platforms shake, target knocked back, both return, tint fades.
- Frames (player side, name written at about 108): to the hit 124 before, 42 after; hit to HP bar 62 before, 86
  after; whole sheet 295 before, 237 after. Foe side: 275 whole.
- Differs from the proposal: its `..., ANIM_TARGET, -28, ...` line moves the target (it is the knockback), so the
  user's lunge is a second slide on `ANIM_ATTACKER`; bow step 1 and `monbg`/`setalpha` are left out; the first
  splat does not flash (a flashing one falls between the GIF's frames).
- Checks: `make -j4` clean, smoke 54/54, the "Move Animations" tests narrowed to Iron Head 11/11 (narrowing
  reverted). Full `make check` and the story check not run.
- For the owner's eye: the lunging back sprite shows its cut lower edge; in doubles the lunge is a fixed offset
  (not looked at, also when the target is the partner). Not merged: waits for keep or drop.
- Polish after an inspection of the sheets (script only). On the player's side the back sprite only thrusts sideways
  (`gHorizontalLungeSpriteTemplate`), so its cut edge stays behind the text box; the foe's front sprite still lunges
  down onto its target. The tint is a short flash that settles to half strength. The target is knocked back 32 pixels,
  shakes there and returns; the platforms shake harder and for less time.
- Frames: player's side 237 before this pass, 233 after; foe's side 275 before, 269 after.
- Checks: `make -j4`; smoke 54/54; "Move Animations" narrowed to Iron Head 11/11 (narrowing reverted). Sheets looked
  at for both sides.
- Weak: the player's lunge stops short of the target (the knock-back carries the contact); only Dragonite and
  Ampharos were looked at, so other back sprites are unchecked; doubles not looked at.
- Second polish (script only): on the player's side the lunge is 72 pixels (from 48), sideways only, and the user
  stays there while the star appears on its horns; the star sits lower than on the foe's side. The tint starts after
  the head is lowered and fades at the hit (about 60 frames -> 36). Player's side 231 frames, foe's 267.
- Checks: `make -j4`; smoke 54/54; "Move Animations" narrowed to Iron Head 11/11 (narrowing reverted). Sheets looked
  at: both sides with Dragonite and Ampharos; the contact with Aggron, Metagross and Beldum as the user.
- Weak: a low back sprite (Beldum) still passes under the star; other back sprites and doubles not looked at.
- The owner keeps it (all six new animations).
- On master: the full unit run passed with it (5,740 passed, 0 failed), smoke 55 of 55.
