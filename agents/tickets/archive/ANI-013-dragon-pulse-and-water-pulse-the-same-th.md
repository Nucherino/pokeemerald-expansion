---
id: ANI-013
team: animation
owner_team: art
title: Dragon Pulse and Water Pulse: the same thin rings, no hit at the end
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 40
found_by: animation lead
evidence: moves_all54.md: Dragon Pulse 94 uses in 9 games, Water Pulse 95 in 12; sheet: uv run tests/play/anim_sheet.py "Dragon Pulse" "Water Pulse"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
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
- Proposals on branch `t/ANI-013`, **not to be merged without the owner's yes**, move by move. Dragon Pulse: a dark
  violet field, the user glows, a great pale dragon (the game's drake picture) grows before it and flies into the foe
  leaving rings, a violet flash and three explosions, rings spread, platforms jolt, the foe is thrown back. Water
  Pulse: a ball of water swells and is lobbed, a column of water and flying drops on the foe, then three ripples run
  out along the ground while the foe flashes blue and rocks.
- Frames, announcement to the end of the HP bar: Dragon Pulse 305 before, 275 now (foe side 339, 309); Water Pulse
  313 before, 245 now (foe side 349, 281).
- Weak: the drake is a large flat shape that hides much of the middle for a third of a second, and it is the picture
  Devastating Drake and Dragon Ascent use; the explosions overlap into a busy violet knot. Water Pulse's ripples are
  thin lines, and on your own side the splash sits low, partly behind your Pokémon's back.
- Not script only: tasks and sprites are in `app/src/monotype/battle_anim.c` (block "Beam, pulse and mind moves"),
  the game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: sheets before and after,
  both sides, Dragonite and Ampharos only. Sprite cycles per line counted from OAM each frame, both sides: none over
  the GBA's 1210. Not looked at: doubles by eye (only the leak tests), contests, other backgrounds, other back
  sprites, real hardware. Not heard. Side by side (player's side): the session's `r2/report/site/img/ani-dragon_pulse.gif` and `ani-water_pulse.gif`.
- Checks for the batch of seven: "Move Animations" tests narrowed to the seven moves and switched on, 11/11
  (narrowing reverted); full `make check -j4` exit 0, 5747 passed of 6185, none failed; smoke 55/55; docs check 0
  missing paths.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Dragon Pulse and Water Pulse). It comes from its proposal branch into dev.
