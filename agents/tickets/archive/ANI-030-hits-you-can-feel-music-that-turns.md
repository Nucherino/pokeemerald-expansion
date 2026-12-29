---
id: ANI-030
team: animation
owner_team: art
title: Hits you can feel, music that turns
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the ideas pass after round 3
evidence: the three-round report, Ideas
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 332125
---

## What
A super effective hit looks like any other hit, a boss's last Pokémon comes out to the same music, and the top of a Mega Evolution has no beat.

## Proposed change
Idea I12, three separate pieces: the player's super effective hit jolts the screen for a blink and flashes in the type's colour; the music changes when a boss sends out the last Pokémon; one loud beat at the top of the player's Mega Evolution. It must not slow fights and is off when animations are off. A clip goes to the owner before it reaches dev.

## Log
- Dec 26, the owner's picks from the three-round report: yes to I12, clip first.
- Built (branch `t/ANI-030`, on top of `t/UI-027`): `app/src/monotype/feel.c` holds all three pieces; none with BATTLE
  SCENE off. (1) The player's super effective hit: the field and Pokemon jolt 6, 4, 2 pixels and the field is tinted
  the move's type's colour (at most 9 of 16) for 10 frames, during the foe's blink; first strike only of a multi-hit
  move; not for a partner trainer. (2) A boss down to one Pokemon, and it out: Gym Leader to Frontier Brain, rival,
  Wally and Steven to Elite Four, Maxie and Archie to Groudon and Kyogre, Elite Four to Champion, Champion to FireRed's
  Champion. It goes by who is left, not by messages; waits for a fanfare; not over victory music. (3) The player's Mega
  Evolution: `SE_WALL_HIT` at the burst, louder and three semitones down, under the explosion.
- Tests: `tests/unit/battle/monotype_feel.c` and a line in `monotype_mega_anim.c`; with the counters taken out, four
  fail. `make -j4` ok; `make check -j4` 5767 passed of 6205, none failed (18 known failing, 393 to do, 9 expected
  failing). `anim_sheet.py` frames as before: Earthquake 327, Flamethrower 321, Dragon Claw 319, Bullet Seed 439,
  Tackle 181, Ice Beam 357. `smoke.py` 55/55, `check_server.py` ok, `docs_check.py` 0 missing. `check_play.py`: one
  whole run stopped at `check_long_text` (the known walking wild Pokemon); the parts were then run in pieces and all
  passed, `check_routes` only once the machine was less loaded (its `go` calls have a time budget).
- Clips for the owner made (neutral and super effective hit, Roxanne's last Pokemon, the Mega burst); only the Gym
  Leader's track change was seen in the built game. Not checked: how any of it sounds (nobody has listened), the other
  bosses' changes in play, a double battle in play.
- Dec 27, the owner saw the clips and the list of tracks: yes.
