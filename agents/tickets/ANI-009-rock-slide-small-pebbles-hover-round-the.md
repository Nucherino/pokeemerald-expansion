---
id: ANI-009
team: animation
title: Rock Slide: small pebbles hover round the target and nothing lands
status: approved
needs_owner: yes
size: normal
seen: 53
found_by: animation lead
evidence: moves_all54.md: 160 uses in 16 games; sheet: uv run tests/play/anim_sheet.py "Rock Slide"
tokens: 133754
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. Second most used move, 75 power. 295 frames; `gBattleAnimMove_RockSlide`. From about 124 to 244 (2 s) small brown rocks drop and collect round the target like a swarm. The only screen jolt is 11 frames at the start, before a rock has arrived. No hit splash, no flash, no dust, no last heavy blow; the rocks thin out and are gone.

## Proposed change
Pick one.
A. Boulder finish: keep a shorter shower, then one `gRockTombRockSpriteTemplate`-sized boulder on the target, hit splash, platforms shake hard, target bounces.
B. Avalanche: brown background tint (as in the new Earthquake), rocks faster and denser with `gRockScatterSpriteTemplate` bursts and a splash for each of three waves, screen shaking under each.
C. Short and hard: half the rocks, about 1 s, one white flash and one big shake at the last rock.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Rock Slide 128 uses in 16 games. `seen` is now the games of all three rounds together.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Rock Slide). It comes from its proposal branch into dev.
