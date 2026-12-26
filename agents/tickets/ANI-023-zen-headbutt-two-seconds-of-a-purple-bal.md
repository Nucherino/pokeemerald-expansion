---
id: ANI-023
team: animation
title: Zen Headbutt: two seconds of a purple ball sitting on the user
status: open
needs_owner: yes
size: normal
seen: 19
found_by: animation-lead
evidence: moves_all54.md: Zen Headbutt 49 in 6 games; moves_r2x54.md: 57 in 7; sheet: uv run tests/play/anim_sheet.py "Zen Headbutt"
tokens: 25135
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 106 uses in both rounds. 367 frames, 6.1 s; `gBattleAnimMove_ZenHeadbutt`. A half-hidden purple ball sits on the user and does nothing from about 144 to 256, then a small lunge and one small lilac star (284 to 292). The hit is a few frames of a long move and there is no screen shake.

## Proposed change
Pick one.
A. Cut the charge to under half a second; at the hit a purple flash, a large splash, the target knocked back and the platforms shaking.
B. The user streaks across with afterimages, `invert_screen_color` at contact, a burst.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Zen Headbutt 62 uses in 6 games. `seen` is now the games of all three rounds together.
- Proposal on branch `t/ANI-013`, **not to be merged without the owner's yes**. The field turns deep blue, two rings
  close on the user's head where a light gathers (a third of a second), the user rushes in with afterimages, white
  flash, a large splat and two, upright shock rings, the foe squeezed and thrown back.
- Frames, announcement to the end of the HP bar: 367 before, 241 now (foe side 403, 277).
- Weak: the light on the forehead is a plain pale disc; your own back sprite can only thrust sideways, so the splats
  carry the contact.
- Not script only: tasks and sprites are in `app/src/monotype/battle_anim.c` (block "Beam, pulse and mind moves"),
  the game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: sheets before and after,
  both sides, Dragonite and Ampharos only. Sprite cycles per line counted from OAM each frame, both sides: none over
  the GBA's 1210. Not looked at: doubles by eye (only the leak tests), contests, other backgrounds, other back
  sprites, real hardware. Not heard. Side by side (player's side): the session's `r2/report/site/img/ani-zen_headbutt.gif`.
- Checks for the batch of seven: "Move Animations" tests narrowed to the seven moves and switched on, 11/11
  (narrowing reverted); full `make check -j4` exit 0, 5747 passed of 6185, none failed; smoke 55/55; docs check 0
  missing paths.
