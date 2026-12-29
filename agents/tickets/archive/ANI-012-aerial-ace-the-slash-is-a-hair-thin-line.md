---
id: ANI-012
team: animation
owner_team: art
title: Aerial Ace: the slash is a hair-thin line, then a second of nothing
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 41
found_by: animation lead
evidence: moves_all54.md: 103 uses in 14 games; sheet: uv run tests/play/anim_sheet.py "Aerial Ace"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 205 frames; `gBattleAnimMove_AerialAce`. The user sways with afterimages (120 to 132), one thin pale line crosses the target (116 to 136), the target wobbles 3 pixels. Then nothing moves from 140 to 156 while the sound ends. The line is hard to see on the light background; no splash, no mark on the target.

## Proposed change
Pick one.
A. Crossed cuts: two slashes in an X (`gSlashSliceSpriteTemplate` or a second `gCuttingSliceSpriteTemplate`), a splash where they cross, 8-pixel shake.
B. Blink strike: the background goes dark blue, the user vanishes, three fast slashes from different sides, one white flash, the user is back.
C. Wind rush: `SetSkyBg` as Air Slash, the user streaks across the target, a big splash and a platform shake.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 2 (r2x54): 68 uses in 14 games.
- Round 3 (r3x54): Aerial Ace 105 uses in 13 games. `seen` is now the games of all three rounds together.
- Proposal on branch `t/ANI-011`, **not to be merged without the owner's yes**. The sky turns blue, the user dashes
  and is gone, speed lines, one great cut down and one back up through the foe, a white flash, feathers, the user back.
- Frames: 205 before, 203 now; foe side 241 before, 239 now (about as long: the dead second is now the strike).
- Weak: fast; the cuts are thin at their start; the feathers can read as small clouds; hardly shorter.
- Not script only: sprites and tasks are in `app/src/monotype/battle_anim.c` (block "Contact and slash moves"),
  the game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: sheets before and after,
  both sides, Dragonite and Ampharos only. Not looked at: doubles by eye (only the leak tests), contests, other
  backgrounds, other back sprites. Not heard. Pictures in the session's `r2/aniA/`; side by side `ani-aerial_ace.gif`.
- Checks for the batch: "Move Animations" tests narrowed to the six moves and switched on, 11/11 (narrowing
  reverted); smoke 55/55; docs check 0 missing; full `make check -j4` exit 0, 5747 passed of 6185, none failed.
- Dec 26, the owner's picks from the three-round report: Aerial Ace keeps its current animation. Dropped; the proposal is not taken from its branch.
