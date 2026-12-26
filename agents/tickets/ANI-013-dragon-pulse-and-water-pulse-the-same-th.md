---
id: ANI-013
team: animation
title: Dragon Pulse and Water Pulse: the same thin rings, no hit at the end
status: approved
needs_owner: yes
size: normal
seen: 40
found_by: animation lead
evidence: moves_all54.md: Dragon Pulse 94 uses in 9 games, Water Pulse 95 in 12; sheet: uv run tests/play/anim_sheet.py "Dragon Pulse" "Water Pulse"
tokens: 362470
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. Two scripts (`gBattleAnimMove_DragonPulse`, `gBattleAnimMove_WaterPulse`) that look alike: small thin ovals travel from user to target. Dragon Pulse (305 frames): dim field, small blue rings one after another (144 to 216), the target turns red; no burst, no shake, for an 85-power move. Water Pulse (313 frames): turquoise field, tiny bubbles for a second (132 to 184), three white rings (188 to 232), a wobble; no splash on the target. Both about 5 s and soft.

## Proposed change
Each move gets its own shape; pick one per move.
Dragon Pulse A: a stream of large rings and `gShadowBall`-sized orbs tinted violet, ending in a burst, screen shake and purple flash. B: dark background, the user glows, one big fast ball with trailing copies, inverted colours for 4 frames at the hit.
Water Pulse A: shorter bubble start, bigger rings, then a water splash burst (the particles of Liquidation or Hydro Pump), blue flash, target shakes. B: one large ring that grows on the target three times, the screen rippling sideways, splash at the last.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 2 (r2x54): Dragon Pulse 89 uses in 7 games, Water Pulse 118 in 12.
- Round 3 (r3x54): Water Pulse 132 uses in 16 games, Dragon Pulse 69 in 5. `seen` is now the games of all three rounds together.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Dragon Pulse and Water Pulse). It comes from its proposal branch into dev.
