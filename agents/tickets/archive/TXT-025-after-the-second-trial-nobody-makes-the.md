---
id: TXT-025
team: text
owner_team: player-experience
title: After the second trial nobody makes the player try their Mega: 17 of 50 players never Mega Evolved
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 17
found_by: the ideas pass after round 3
evidence: the three-round report, Ideas
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 202030
---

## What
Round 3: 33 of 50 players Mega Evolved; 17 never did, mostly because the Pokémon their stone is for was not in the team.

## Proposed change
Idea I8, the practice fight: after the second trial the mentor says 'Try it now', and a short fight follows in which the player Mega Evolves at once. (The other three parts of I8 are UI-025, ANI-024 and TXT-021.)

## Log
- Dec 26, the owner's picks from the three-round report: yes to I8.
- Dec 27, built (branch `t/TXT-025`). After the second trial the mentor appears beside the player, says to try it and
  how (START, "START MEGA"), and a fight follows: the guardian alone with its stone, one foe 5 levels under it that only
  knows Tackle. No experience, money, EVs, catching, Bag or Pokédex entry; the foe holds on at 1 HP through a first turn
  without the Mega and the mentor calls out; a loss or running away ends in "No harm done". Party and money are
  restored byte for byte. Flag `FLAG_MONOTYPE_MEGA_PRACTICE`; code in `app/src/monotype/practice.c`.
  Choices: a save already past the second trial is asked once (yes or no) at the next mentor talk (Center, Gym tip,
  Totem Den). All 18 types' second guardians have a Mega, so none is skipped. The real guardian does not join holding
  the stone (it goes to the Bag, as before); the closing line says to have the guardian hold it. The mentors' 36 new
  lines are in `dev_scripts/monotype_mentor_text.py` (wording not reviewed by the owner).
  Checks: `make -j4`; `make check -j4` 6205 tests, 5767 passed, 0 failed (18 known failing, 18 assumptions, 393 to
  do, 9 expected fail); smoke 55/55; story check WATER and FIRE clean; check_server and check_play passed; docs check
  0 missing. A one-off run on GRASS: no Mega (reminder shown), run away and lost, each back with party, money and place
  unchanged. Not checked: the offer at a Center or Gym tip in a played game (only at the den), a save with the party
  full, the other 15 types on screen.
  Note for the merge: the build copied into the worktree had a stale `src/data/trainers.h` (Juan's Kingdra at 59
  failed one test); the generated headers were deleted and rebuilt before the checks above.
