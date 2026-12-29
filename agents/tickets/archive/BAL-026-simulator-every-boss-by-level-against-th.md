---
id: BAL-026
team: balance
owner_team: balance
title: Simulator: every boss by level against the ace and by full, partial or no advice
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: orchestrator
evidence: the owner's calibration brief, Dec 28; agents/sim/calibration/targets.json
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 417473
---

## What
The owner gave new win targets (Dec 28): a first-try win rate band for each of 27 cells, matchup (strong, neutral, weak)
by mentor's advice (full, partial, none) by the party's level against the boss's ace (at it, 1 to 2 below, 3 to 4
below). They are in `agents/sim/calibration/targets.json`. The simulator can fight at the levels real players arrived
with and reads the advice as on, off or as played; it cannot yet place a team at a chosen level against the ace, has no
partial advice, and has advice at the eight Gyms only. The owner asks for measured fights in the game's own battle
engine, never rates worked out from other rates, and for every run to be repeatable from its saved settings.

## Proposed change
All in `agents/sim/sim.py`, `app/src/monotype/sim.c` and `teams.c` (the game's own engine stays the only one that fights).
Nothing about a boss, a wild list, the advice table or experience changes in this ticket: it only measures.

1. **A controlled way of fighting** (`--mode controlled`, the present way stays the default and unchanged, its old
   CSVs still load). For each boss, type, advice and level step it fights N teams.
2. **Level against the ace.** `--delta 0 -1 -2 -3 -4` (any whole numbers; +1, +2, -5 and lower work too): the team keeps
   its shape's spread but is moved so that the median level of its Pokémon that can fight is the ace's level plus the
   delta. The ace is the highest level in the team the game really builds against that type (level relief and swaps
   differ by type: read it, do not assume one ace a boss). Evolution by level follows the new levels. Where a step
   cannot exist (Route 103: one starter at Lv5) say so in a row or a note, do not invent it.
3. **Advice in three steps, with what was followed written down.** `full`: every advised Pokémon the team has room
   for, each with its advised TM (today's `on`). `none`: today's `off`; a Pokémon that is on the mentor's list may
   still be there by chance if it is what the shape's place draws. `partial`: three named ways in equal thirds, the
   CSV says which: `mons` (the advised Pokémon, no advised TM), `tms` (no advised Pokémon; the advised TMs taught to
   the team's own Pokémon that can learn them, none if nobody can, and that is recorded), `one` (one advised Pokémon
   with its TM, the rest the player's own). Columns: `advice`, `advice_way`, `advised_mons` (how many are in the
   team), `advised_tms` (how many advised TM moves are known).
4. **The same team under each advice step.** For one `pair` id the three advice steps and the level steps start from
   the same shape, the same draws and the same battle seed, so that the difference is the advice or the level. The
   team as it fought is in `team` as now.
5. **Advice away from the Gyms.** The mentor lists catches and TMs before Gyms only. For the rival, Wally and the
   League the advice step means "followed the advice at the last Gym before this fight" (column `advice_gym` names
   it; empty before Roxanne, where only `none` exists). Say in the README that this is carried advice.
6. **Columns for the level:** `ace_level`, `delta`, `median_level`, `mean_level`, `max_level`, `min_level`, `size`,
   and `mode`. Keep the existing columns and the key that lets a stopped run go on where it stopped.
7. **A saved configuration for each run:** beside the CSV a JSON with every option, the seeds, the commit, the ROM's
   sha1, the shapes file's sha1 and a hash of all of it (also a `config` column in each row); `--config FILE` fights
   the same run again and gives the same rows. Two runs with the same hash must give the same outcomes: test it.
8. **Speed.** Measure fights a minute on four cores and say where the time goes. Take what is cheap (the owner asks
   for 1,000 fights a cell: several hundred thousand fights). Do not change what a fight is to gain speed.
9. Tests in `tests/unit/monotype.c` for the level placing and the three partial ways (each fails without the change);
   a short real run of each new option; `agents/sim/README.md`, `docs/WORKFLOWS.md` ("Balance") updated.

Not in this ticket: the reports (BAL-027), changing any lever. Size: hard.

## Log
- Dec 28: built on `claude/BAL-026` (senior coder), `dev` merged in. `sim.py --mode controlled` with `--delta` and
  `--advice full partial none`, the columns asked for, a JSON of the settings beside the CSV, `--config` to fight it again.
  How it works and what the columns mean: `agents/sim/README.md`, "The controlled mode".
- Settled with the orchestrator: an even team with no whole-level median has its lower middle Pokémon come up a level; way
  `tms` gives each advised TM to one own Pokémon; `config` hashes what a fight is, not which cells or how many.
- Exact: 216 fights (one Gym, one rival, one League fight; the second half added as a top-up), fought again from the JSON
  on 3 emulators for 4 and with the emulator's clock 11 hours on: 0 differences. 8 steps a frame against 1: 320 fights, 0
  differences but `frames`. Before that 19 of 113 outcomes differed: the game drew a random number every frame (in `main.c`
  and in the battle's own interrupt); a controlled fight is now treated as a recorded battle is.
- The usual mode, same command before and after: 60 of 60 teams, levels and seeds the same; outcomes differ in 6 to 8 of
  60, as two runs of the old build do (8). Its rival and Wally had one team a type whatever the seed; put right in a commit
  of its own, so their rows are not comparable with `sim_r5b_*` and `sim_r5t_*`.
- Speed on four cores: 30 fights a minute before; usual mode about 60, controlled 130 to 220 (150 over the planner's bosses).
- `plan.py --first 40 --machines 18`: its first two lines fought with `-n 3` (183 fights), read by `report.py` without a fault.
- Checks: `make check TESTS=Monotype` 141 of 141 (4 new, each fails with its change taken out), `docs_check.py` 0 missing,
  `check_sets.py` clean, `smoke.py` 55 of 55, the calibration tests 24 of 24.
- Not checked: the same run on a second machine (the ROM built there must have the same sha1; `--config` refuses otherwise).
