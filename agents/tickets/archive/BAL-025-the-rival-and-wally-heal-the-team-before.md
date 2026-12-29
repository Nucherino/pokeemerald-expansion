---
id: BAL-025
team: balance
owner_team: balance
title: The rival and Wally heal the team before every fight
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: owner
evidence: The owner, Dec 28 18:35 UTC, after round 5's players met the Route 110 rival at 79% HP (6% fainted) and won 31% of first tries
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What

The owner: "Every rival and Wally fight in game to have them heal the players party like we did for the one rival
fight, change the simulation to assume those battles start the user at 100% party health since the game will reflect
that now". Until now only Route 119's rival and Ever Grande's healed. Round 5's players met the others on the road
after other trainers: Route 110's rival at 79% HP on average (`agents/results/real_teams_r5b.md`).


## Proposed change

- One shared script, `EventScript_RivalHealsParty` (`app/data/scripts/monotype_story.inc`): the heal jingle, the team
  healed. Called after the rival's or Wally's words and before the battle on Route 103, in Rustboro (and on Route 104,
  where that fight can be had again), on Route 110, in Mauville (Wally), on Route 119, in Lilycove, on Victory Road
  (Wally at the entrance; at the exit after the League, his first fight and each rematch), at Ever Grande, and before
  the rival's rematch in the lab. No new words.
- `tests/play/story_check.py`: walks into every rival and Wally fight with each Pokémon at 1 HP and fails if the
  battle begins with a hurt team (it did so for Route 119 only).
- The simulator (BAL-024): those fights begin at full HP; the measured HP stays for the Gyms, Sidney and the villains.
- `docs/DESIGN.md`, `docs/STORY.md`.


## Log
- Dec 28: built by the orchestrator. `make -j4` ok; story check FIRE GRASS PSYCHIC, 3 of 3 clean in 1038s (every rival and Wally fight entered at 1 HP and begun healed); smoke run after it. Not run against the build without the change: the same step has guarded Route 119's heal since BAL-021. Whole check set before `master`.
