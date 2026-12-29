---
id: BAL-023
team: balance
owner_team: balance
title: The simulator's player team is what the mentor advises: the Pokemon named for that Gym, with an advised TM, at the levels the 54 explorer games arrive with
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: the owner, Dec 28
evidence: Owner: 'I would do the 54 explorer games first to gather the level data, then do the simulators using that information (the sims should assume the user caught the suggested pokemon and is using a suggested TM), then finally adjust the levels give me the winrates of that sim and I will give you new bands to go by.' Today sim.c teaches the mentor's Gym TM to everyone who can learn it and samples levels around the boss's ace.
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 243353
---

## What


## Proposed change


## Log
- Dec 28, coder: the simulated team holds the mentor's Pokémon with their TMs at a Gym's first fight (`--advice on|off|both`,
  `--after-loss` for the Gym TM), `--levels` with `agents/sim/levels_from_games.py`, `bands.py` a table per advice value,
  `gym_level.py` and `floor.py` skip the rows that ignored the advice. Checks: `make check TESTS=Monotype` 131 of 131 (the new
  two-type test fails with the old team rule), `check_sets.py` and `docs_check.py` clean, smoke run of 80 battles at round 4's
  levels, resumed from its CSV. Not checked: a full type's run, the speed on a free machine, `gym_level.py` and `floor.py` run.
  Unsure: the level is the team's average, bench included; `gym_level.py` still bounds a Gym by `sLeagueLevels`, not by the file.
