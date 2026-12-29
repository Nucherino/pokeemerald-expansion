---
id: ANI-011
team: animation
owner_team: art
title: Take Down: a 90-power tackle that is one small star
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 34
found_by: animation lead
evidence: moves_all54.md: 94 uses in 13 games; sheet: uv run tests/play/anim_sheet.py "Take Down"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 315971
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 251 frames; `gBattleAnimMove_TakeDown`. The user draws back (116 to 148), one small white star shows at 152 to 156, the target slides a few pixels and both go home (to 200). No shake of the screen, no flash that can be seen, no dust. About 2 s of movement for one 8-frame hit; it reads like Tackle.

## Proposed change
Pick one.
A. Heavy impact: at contact `invert_screen_color` for 4 frames, a flashing hit splash, platforms shake, target thrown back and shaking (the parts of the new Iron Head).
B. Charge: speed afterimages on the user (`AnimTask_TraceMonBlended`, as Aerial Ace), longer lunge, two splashes, screen shake, then a small splash on the user for the recoil.
C. Faster only: half the wind-up, a big splash and a 10-pixel shake at contact.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 2 (r2x54): 27 uses in 9 games.
- Round 3 (r3x54): Take Down 68 uses in 12 games. `seen` is now the games of all three rounds together.
- Proposal on branch `t/ANI-011`, **not to be merged without the owner's yes**. The user draws back and trembles,
  charges with afterimages and dust, hits with a colour inversion, three splats and jolting platforms; the foe is
  squeezed and thrown back; the user bounces off, flashes red with a splat (the recoil) and goes home.
- Frames, announcement to the end of the HP bar: 251 before, 219 now; foe side 289 before, 257 now.
- Weak: your own back sprite can only thrust sideways, so the contact is carried by the splats; a pale dim field;
  on the foe's side the attacker covers most of your Pokémon for a few frames.
- Not script only: sprites and tasks are in `app/src/monotype/battle_anim.c` (block "Contact and slash moves"),
  the game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: sheets before and after,
  both sides, Dragonite and Ampharos only. Not looked at: doubles by eye (only the leak tests), contests, other
  backgrounds, other back sprites. Not heard. Pictures in the session's `r2/aniA/`; side by side `ani-take_down.gif`.
- Checks for the batch: "Move Animations" tests narrowed to the six moves and switched on, 11/11 (narrowing
  reverted); smoke 55/55; docs check 0 missing; full `make check -j4` exit 0, 5747 passed of 6185, none failed.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Take Down). It comes from its proposal branch into dev.
