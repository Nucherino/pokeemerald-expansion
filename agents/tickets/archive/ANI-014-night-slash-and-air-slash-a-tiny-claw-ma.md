---
id: ANI-014
team: animation
owner_team: art
title: Night Slash and Air Slash: a tiny claw mark in a long fade
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 42
found_by: animation lead
evidence: moves_all54.md: Night Slash 86 uses in 4 games, Air Slash 81 in 16; sheet: uv run tests/play/anim_sheet.py "Night Slash" "Air Slash"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. Both end in the same small orange claw mark on the target, so the two moves differ only in the background. Night Slash (323 frames, `gBattleAnimMove_NightSlash`): 40 frames of dimming, a small mark at 156 to 196, another at 204 to 220, then nothing from 224 to 240 and a slow fade back to 268. Air Slash (271 frames, `gBattleAnimMove_AirSlash`): 40 frames of fading to a sky, the mark at 152 to 184, 40 frames of fading back. About a third of each is the hit.

## Proposed change
Pick one per move.
Night Slash A: fast black-out, two full-screen-wide diagonal slashes in an X (`gCuttingSliceSpriteTemplate`, `invert_screen_color` at each), splash, shake, quick fade back. B: the target goes black as a silhouette, one long white-violet cut, a delayed burst.
Air Slash A: half the fade time, three crescent blades (`gAirWaveCrescentSpriteTemplate`) flying from the user into the target, splash and shake at each. B: the sky background scrolling fast, one large double slash with a white flash and the target knocked back.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 2 (r2x54): Night Slash 26 uses in 3 games, Air Slash 84 in 15.
- Round 3 (r3x54): Air Slash 113 uses in 11 games, Night Slash 107 in 9. `seen` is now the games of all three rounds together.
- Proposals on branch `t/ANI-011`, **not to be merged without the owner's yes**. Night Slash: night falls (violet
  black), three black claws with a violet edge rake one way and then the other, the foe stands as a black shadow for
  a moment, then the cuts open (white-violet flash, splats, platforms). Air Slash: the field turns deep blue, two
  white blades of wind and then a great one fly from the user into the foe, which is thrown back in a white flash.
- Frames: Night Slash 323 before, 253 now (foe side 359, 289); Air Slash 271 before, 227 now (foe side 309, 265).
- Weak: the burst uses the game's yellow hit splats in both; Night Slash's field is quite dark for your own
  Pokémon too; Air Slash lost the scrolling sky (it cost 80 frames of fading).
- Not script only: sprites and tasks are in `app/src/monotype/battle_anim.c` (block "Contact and slash moves"),
  the game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: sheets before and after,
  both sides, Dragonite and Ampharos only. Not looked at: doubles by eye (only the leak tests), contests, other
  backgrounds, other back sprites. Not heard. Pictures in the session's `r2/aniA/`; side by side `ani-night_slash` and `ani-air_slash.gif`.
- Checks for the batch: "Move Animations" tests narrowed to the six moves and switched on, 11/11 (narrowing
  reverted); smoke 55/55; docs check 0 missing; full `make check -j4` exit 0, 5747 passed of 6185, none failed.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Night Slash and Air Slash). It comes from its proposal branch into dev.
