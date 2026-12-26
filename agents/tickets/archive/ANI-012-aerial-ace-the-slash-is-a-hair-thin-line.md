---
id: ANI-012
team: animation
title: Aerial Ace: the slash is a hair-thin line, then a second of nothing
status: dropped
needs_owner: yes
size: normal
seen: 41
found_by: animation lead
evidence: moves_all54.md: 103 uses in 14 games; sheet: uv run tests/play/anim_sheet.py "Aerial Ace"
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
- Dec 26, the owner's picks from the three-round report: Aerial Ace keeps its current animation. Dropped; the proposal is not taken from its branch.
