---
id: TXT-012
team: text
owner_team: player-experience
title: Lost boss fights give no hint what to bring
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 61
found_by: text lead
evidence: 24 games; Gyms and rival; the 54 games' reviews ('repeated losses... no hint')
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 79000
---

## What
Reviews: after several losses to the same Leader nothing says what to bring. The game has help: the mentor waits in each Gym town's Pokémon Center with a TM against that Leader, and people's type lines comment before a fight. But the quest log never says the mentor is there for a Gym (its mentor entry names only the six scenes), and nothing reacts to a loss. Telling a matchup before the first loss is the owner's choice.

## Proposed change
Three options (owner picks one):
A) No matchup told. Quest log, added under each Gym goal while the mentor holds that Gym's TM:
   'Your mentor waits in the POKéMON CENTER there with a TM for this GYM.'
B) Name the Leader's type in the Gym goal, e.g. 'Earn your second BADGE. BRAWLY in DEWFORD TOWN uses FIGHTING types.'
C) Only after a loss to a Leader, one line from the nurse, e.g.
   'BRAWLY uses FIGHTING types. Your mentor may know what to do. Look in the DEWFORD POKéMON CENTER.'
Recommended: A now (cheap, gives nothing away), C if losses still hurt. The rival's and League's hints are not covered.

## Log
- text lead, round 2 (r2x54, 48 games): 22 games more. 13 asked how to beat a boss or what to bring (13 in round 1's
  same 48 runs); 12 reviews ask for a warning or a hint around a boss (some name Flannery, Norman, May or a Rock Gym).
  No change to the options.
- text lead, round 3 (r3x54, 51 games): 15 games more. 6 asked how to beat a boss or what to bring; 12 games' reviews ask for a warning or a hint around a boss (union 15). New in them: which level to reach, which moves a boss is immune to or resists, and that the mentor's TM is only found by walking into the Center. One game says the mentor's TM turned three losses into a win. No change to the options.
- Dec 26, the owner's picks from the three-round report: T1 option D, and yes to idea I4: after a lost boss fight the mentor is in the Center, names the boss's type, a level to aim for and his TM, names the Pokémon that did the damage and one answer in the team, and offers to take the player back to the Gym door. One sentence about levels at the Gym door before the first try.
- Dec 26, built on branch t/TXT-012 (D and I4, Gyms only). The mentor speaks in the Center after a lost Gym fight
  (type, level, the Pokémon that felled the most, one answer, "Straight back to the LEADER?"), the Gym guide says the
  strongest level, and the species that felled the most is kept in vars 0x40F7 to 0x40FE (one per Gym) until the Leader
  is beaten. Code: `app/src/monotype/loss.c`, `app/data/scripts/monotype_mentor.inc`. Unsure: the wording of the new
  lines; the Pokémon of equal knock-outs is the one of the higher level; a TM still to give is handed over in this
  scene; a whiteout that wakes at home says nothing. The PC, teach-the-TM and train answers are tested in unit tests
  only, not seen in the game. Not built: the same for the rival, villains and League.
- Dec 26: merged into dev with BAL-017. The orchestrator's review: the six pictures looked at; the Gym types now come from the shared table `gMonotypeGymTypes` (dev had made it public for the Trainer Card). Checks on the merged build: `make check` 5759 passed of 6197, none failed; smoke 55/55; story check WATER and FIRE 2/2 clean; check_server passed; check_play: every part passed except `check_long_text`, which fails on dev too (a walking wild Pokémon on Route 119; TLS-073, BUG-012).
