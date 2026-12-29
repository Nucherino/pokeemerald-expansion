---
id: ANI-009
team: animation
owner_team: art
title: Rock Slide: small pebbles hover round the target and nothing lands
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 53
found_by: animation lead
evidence: moves_all54.md: 160 uses in 16 games; sheet: uv run tests/play/anim_sheet.py "Rock Slide"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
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
- Proposal on branch `t/ANI-009`, **not to be merged without the owner's yes**. One version, a mix of B and A: the
  field turns brown, three waves of big tumbling rocks come down the slope with hit flashes, then one great boulder
  lands on each foe (screen colours invert for a moment, platforms jolt, the target is flattened) and breaks apart.
- Not script only: rocks, boulder and shards are sprites and a task in `app/src/monotype/battle_anim.c`. No new art or
  sounds: the game's small rocks, its big rock (recoloured in code from olive to the small rocks' browns), its hit splat.
- Frames, announcement to the end of the HP bar: 295 before, 267 now; foe side 331 before, 303 now. The HP boxes come
  back at frame 218 (245 before). `stopsound` at the end cuts the tail of the crash (not heard).
- Looked at: sheets before and after, both sides, and a double battle from both sides (both foes are hit, nothing
  stays on screen). Not looked at: contests, other battle backgrounds.
- Checks: `make -j2`; "Move Animations" tests narrowed to this move and switched on for the run, 11/11 (singles and
  doubles, both sides), then reverted; `uv run tests/play/smoke.py` 55/55. Full `make check -j2`: exit 0, 5746 passed of 6184, no failures
  (18 known failing, 18 assumptions failed, 393 to do).
- Pictures kept outside the repository: `rock_slide-compare.png`, `rock_slide-before|after[-foe].png|gif`,
  `rock_slide-doubles-after[-foe].png|gif`.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Rock Slide). It comes from its proposal branch into dev.
