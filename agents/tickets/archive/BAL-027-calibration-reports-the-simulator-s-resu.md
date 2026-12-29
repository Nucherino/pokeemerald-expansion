---
id: BAL-027
team: balance
owner_team: balance
title: Calibration reports: the simulator's results against the owner's bands
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator
evidence: the owner's calibration brief, Dec 28; agents/sim/calibration/targets.json
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 467748
---

## What
The owner's new win targets (`agents/sim/calibration/targets.json`) need reports that set the simulator's measured
rates beside the bands, with how sure each number is, and that keep three things apart: what was measured before
(`baseline_r5t_grid.csv` and `baseline_r5t_bosses.csv` in the same folder: the owner's own tables, 50 fights a cell,
blanks stay blank), what is measured now, and what is only predicted. `bands.py` reads the old targets and has none of this.

## Proposed change
Python only, in `agents/sim/calibration/` (one small module each; data, targets, statistics and pictures apart). No
change to the game or to `sim.py` (BAL-026 adds the columns `mode, advice (full|partial|none), advice_way,
advised_mons, advised_tms, advice_gym, ace_level, delta, median_level, mean_level, max_level, min_level, size, pair,
config`; until it lands work with `agents/results/sim_r5t_*.csv`, read `on/off/played` as they are, and treat a
missing column as "not measured", never as a value).

1. `stats.py`: wins, losses, rate and the Wilson 95% interval; a status against a band: below, within, above, or
   "too few fights to say" when the interval crosses a band edge. Tests with known values.
2. `matchup.py`: strong, neutral or weak for each boss and type by the rule in `targets.json` from the baseline grid;
   a cell whose 50-fight interval crosses the 10-point line is flagged unsure. Later rows may be re-read from new fights.
3. `report.py CSV… --out DIR`: (a) one long CSV and JSON, a row a cell (boss, type or "all", matchup, advice, level
   step, fights, wins, losses, rate, interval, band, status, config hash, source: historical, measured or predicted);
   (b) for each boss the 9 by 3 table of the brief (matchup and advice down, level steps across) and one for all
   bosses; (c) the dashboard table: Real, As Played then, As Played now, full, partial, none, fights, interval,
   distance from the band, status; (d) heatmaps as PNG and SVG, bosses down and types across like the picture the
   owner has (one blue ramp, darker is fewer wins, the number in each cell, cells under 250 fights marked): as
   played, each advice step, each level step; (e) the bosses in story order as a difficulty curve; (f) a short
   `REPORT.md` naming what is out of band, worst first, and the cells that are intended extremes.
4. `plan.py CSV…`: adaptive sampling: which cells still need fights to reach a verdict (interval inside or wholly
   outside the band) up to a limit, written as the `sim.py` commands to run, split evenly for M machines.
5. `compare.py BEFORE AFTER`: before and after by cell: both rates and intervals, the difference in points, the
   band, better or worse, and the cells that got worse elsewhere. Rows of two configurations are never added together.
6. `real_levels.py`: from `agents/results/real_teams_r5b.csv`, how often round 5's real teams stood in each level
   step and how many advised Pokémon they held: how often real players meet each cell.
7. A check (`check.py`, run by the documents' check list in `docs/WORKFLOWS.md`): rates equal wins over fights,
   intervals are Wilson's, no cell mixes configurations, blanks of the baseline are still blank.
8. `agents/sim/README.md` and `docs/WORKFLOWS.md` ("Balance") say how to use them.

Pictures are looked at before the report. Size: normal.

## Log

**Built (coder, Dec 28), branch `claude/BAL-027`.** Scripts in `agents/sim/calibration/` (`agents/sim/README.md`, "`calibration/`");
the report on the 18 `r5t` files in `agents/results/calibration_r5t/`. No game file, `sim.py`, target or baseline touched.

- Checks: `python3 -m unittest discover -s agents/sim/calibration/tests` 24 passed; `check.py` 1 folder, 0 faults;
  `tests/docs_check.py` 32 documents, 0 missing paths; pictures looked at. No ROM build (Python only).
- Matchups from the grid: 94 strong (67 unsure), 199 neutral (143 unsure), 85 weak (54 unsure).
- The `r5t` files are the run the owner's tables were made from (all 378 as-played cells equal), and none of their fights
  is at a level against the ace: **no cell has a verdict yet**; all 27-cell tables say "not measured".
- Read against BAL-026's `sim.py` at `9b91815d` (controlled rows have `phase` `controlled`; "impossible" rows mark
  levels no team can stand at, and `plan.py` does not ask for them again). Not done: no real controlled CSV has been
  read, only made-up rows with those columns, and no `plan.py` line has been run.
- Settled by the orchestrator and built: `config` hashes only what makes a fight, so machines and top-ups are added;
  files without it are one configuration named by their tag (`r5t`); the same (config, boss, type, advice, way, delta,
  pair) twice is one fight, and the report says how many were dropped; all types together gets no verdict; the matchup
  from the grid is preliminary, and `matchup.py` and `matchups.csv` show beside it what 250 or more new as-played fights
  a cell say (none today: 50 a cell).
- Choices to confirm: a pool counts the same number of fights
  of each type; "full" for a real player means the advised Pokémon with their TMs (no real team had that; 9% had all
  the Pokémon).
- Follow-up (orchestrator): `plan.py` plans pooled cells by default (`--by type` as before) and `--first N` a flat pass;
  `REPORT.md` lists pooled cells first under "Out of band". With nothing fought, on 18 machines at 0.5 fights a second:
  `--first 40` is 131,760 fights, `--by pool` 522 pooled cells and 132,411 fights, each about 4.1 hours.
