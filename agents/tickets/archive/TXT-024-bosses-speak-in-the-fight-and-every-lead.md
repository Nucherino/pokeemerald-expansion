---
id: TXT-024
team: text
owner_team: player-experience
title: Bosses speak in the fight, and every Leader, the rival and the villains' bosses get the VS screen
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: hard
seen: 17
found_by: the ideas pass after round 3
evidence: the three-round report, Ideas
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 197875
---

## What
Only the Elite Four and Wallace have the big VS screen, and no boss says a word once the fight has started. The engine can do both; the list of lines is empty.

## Proposed change
Ideas I1 and I2 (lines and VS screen). The VS screen for the eight Leaders, the rival's fights, Maxie at the Space Center and Archie in the Seafloor Cavern. In the fight the boss slides in with a line at the player's first super effective hit, at their last Pokémon and before their Mega; the lines speak of the player's type. About three lines a boss. No balance change.

## Log
- Dec 26, the owner's picks from the three-round report: yes to I1 and I2.
- Dec 27, built on `t/TXT-024`. VS screen: the eight Leaders and their rematches, every rival fight (Route 103 and the
  lab rematch too), Maxie at the Space Center, Archie in the Seafloor Cavern; all with the pictures the game has. Colours
  in `sVsColors` (`app/src/monotype/lines.c`); no line of `trainers.party`, `bosses.h` or `rivals.h` touched. In a fight
  against two, the second trainer's picture now stands behind the first (Tabitha's fist hid Maxie's face).
- Lines: 133, in `SLIDES` and `RIVAL_SLIDES` (`app/dev_scripts/monotype_boss_text.py`): one per matchup for each boss, one
  per fight for the rival, one per moment for a rematch. Route 103 has none. Two base rules changed in `trainer_slide.c`: the
  line for a super effective hit is no longer lost when the boss moves second (this holds for any trainer given slides), and
  it is dropped when the same turn brings out a boss's last Pokémon. Steven's hits don't set off Maxie's. The simulator's bosses say nothing.
- Checks: `make check` 5763 passed, 0 failed; smoke 55 of 55; `check_server`, `check_play`, `check_sets`, `docs_check` clean;
  a short simulator run (12 battles, Roxanne against Fire) ended. Story check, Water and Fire, all scenes: one problem in each, "rival-rematch: a VS
  screen before the battle", a fault of the new step (it did not list the lab rematch); put right, and
  the scenes with the rival (`--scenes pr`) then ran clean for both types. The other 16 types were not played.
