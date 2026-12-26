---
id: ANI-015
team: animation
title: Rock Tomb: a flat red X covers the target for most of a second
status: approved
needs_owner: yes
size: normal
seen: 69
found_by: animation lead
evidence: moves_all54.md: 103 uses in 22 games; sheet: uv run tests/play/anim_sheet.py "Rock Tomb"
tokens: 0
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 323 frames, 5.4 s; `gBattleAnimMove_RockTomb`. Four rocks pile up round the target (132 to 200), then from 224 to 272 a large solid red X sits over it and hides both the rocks and the Pokémon. It is meant as 'trapped', but reads as an error or 'it failed', and the last thing seen is not an impact.

## Proposed change
Pick one.
A. The last rock is the hit: no X; a fifth, larger rock falls from above, splash, hard platform shake, dust, rocks crumble.
B. The tomb snaps shut: rocks close in from both sides at once, white flash, target squeezed (`AnimTask_ShakeMon2`), shorter by about 1 s.
C. Keep the X but small and brief (a third of the time) after a splash and a shake, so it is a note and not the finish.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Rock Tomb 145 uses in 25 games. `seen` is now the games of all three rounds together.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Rock Tomb). It comes from its proposal branch into dev.
