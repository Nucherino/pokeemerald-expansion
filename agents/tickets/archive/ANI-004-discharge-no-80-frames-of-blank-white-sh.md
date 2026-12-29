---
id: ANI-004
team: animation
owner_team: art
title: Discharge: no 80 frames of blank white, show the hit on the target
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the animation lead
evidence: tests/play/results/anim/discharge.png
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 317001
---

## What
Frame numbers are those on the sheet (frame 0 is the move's announcement, at normal speed). 19 users. Longest of the fourteen looked at (453 frames, 7.6 s). Sparks and a growing white ball on the user 116-200, then the whole field is pure white from about frame 204 to 290: both Pokémon vanish and the hit is only pale blue stars on white at 252-284 (looks like a broken screen). It fades back 292-328, then nothing moves 332-384 and 396-408; two tiny sparks at 388-392 are the only thing on the target.

## Proposed change
Label `gBattleAnimMove_Discharge` (about line 2345).
1. Both `AnimTask_BlendBattleAnimPalExclude` lines: delay 2 -> 0 and peak 16 -> 9 (`5, 5, 0, 0, 9, RGB_WHITEALPHA` and `5, 5, 0, 9, 0, RGB_WHITEALPHA`), so it is a quick flash and the target stays visible. Move the second (fade back) to directly after the first's `waitforvisualfinish` and the `AnimTask_BlendParticle` pair, before the hitsplats.
2. Before the hitsplats: `createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 0, 0, 10, RGB_BLACK` (yellow-white sparks read on dark), and back `10 -> 0` as the last visual.
3. With the first hitsplats: `invert_screen_color scenery=1 | 2 | 4`, `delay 4`, `invert_screen_color scenery=1 | 2 | 4`; three `gLightningSpriteTemplate` on the target as in Thunder; `createvisualtask AnimTask_HorizontalShake, 5, (MAX_BATTLERS_COUNT + 1), 6, 30` beside the existing target shakes (raise those to `5, 30`).
4. Spread the final `gElectricitySpriteTemplate` block: `delay 2` -> `delay 5` so the target crackles while the sound ends.
Keep the doubles sprites (ANIM_DEF_PARTNER, ANIM_ATK_PARTNER) as they are.

Must not change: no new art files, no new sounds (keep every `playsewithpan`/`loopsewithpan`/`panse` line's sound), no C code, script only. Length from name to HP bar within about 20% of today unless it only cuts dead time. The script ends balanced: every `monbg` has its `clearmonbg`, every `setalpha` its `blendoff`, every `fadetobg` its `restorebg`, every blend goes back to 0. Delays below are starting values: tune them on the sheet. After the change run `uv run tests/play/anim_sheet.py Discharge` (needs the rebuilt ROM; also once with `--side foe`) and put before (today's sheet and GIF, copy them aside first) and after next to each other for the owner.

## Log

- Built on the branch, not merged: the owner says keep or drop from a before and an after. The script now runs: charge on the darkened field (yellow user, charging particles, a swelling orb), a flash of about 6 frames, six growing rings of sparks from the user, the hit (colours inverted, electric puffs, hitsplats, shake), a crackle on the target. Script only; every sound line kept.
- Not as proposed: no white-circle blend (waiting for its 120-frame sprite made the long white), no lightning sprites (too close to Thunder), a short shake of each target instead of `AnimTask_HorizontalShake` (its tail kept the screen still).
- Sheet frames, name written (about 100) to hit / hit to HP bar: before 150 / 200 (453 in all), after 100 / 170 (371). The cut is white screen and still frames.
- Checks: `make -j4` clean; smoke 54/54; "Move Animations" tests limited to Discharge 11/11 (singles and doubles). Not run: full `make check`, story check. Doubles not looked at on a sheet.
- Found in the tool: `anim_sheet.py --side foe` leaves the wild Pokémon's target as itself (it had picked Splash), so a move's hit is drawn on the user. The foe pictures for this ticket were made with the wild Pokémon knowing Discharge from the start.
- Polish after a look at the frame sheets (script only): the charge ball is translucent, so the user shows through it;
  on the target there are fewer splats, smaller and at its edges, and a lighter yellow tint, so its shake is seen; the
  still tail before the HP boxes was the game waiting for a sound, now stopped with `stopsound`. 337 frames (371
  before), foe side 373.
- Checks: `make -j4`; smoke 54/54; "Move Animations" 11/11. Sheets looked at for both sides. Not heard (the last sound
  may end sooner than before), doubles not looked at.
- Weak: after the hit some 40 frames are only thin sparks on a dark field.
- The owner keeps it (all six new animations).
- On master: the full unit run passed with it (5,740 passed, 0 failed), smoke 55 of 55.
