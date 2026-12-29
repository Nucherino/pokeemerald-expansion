---
id: BAL-030
team: balance
owner_team: balance
title: Calibration reports: what each lever moves (sensitivity), and the levels players would arrive with
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator
evidence: the owner's calibration brief, Dec 28 (phases 5 to 7, outputs D and E)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 301588
---

## What
The owner's brief asks, after the first measured pass, for each lever's effect to be measured alone and then together
(phases 5 to 7), for a sensitivity analysis, for an adjustment report for each boss and a before-and-after comparison
(outputs D and E). BAL-029 gives the simulator what-if switches: a variant run is a CSV whose rows carry `levers` (the
switches as `name=value` sorted by name, joined by a space; empty: the game as it is) and `profile` (a name or empty)
and a `config` of its own. A CSV without these columns is the game as it is. The reports in
`agents/sim/calibration/` read one configuration at a time and can compare two (`compare.py`); nothing reads a lever.

Only measured fights count: no rate is worked out from other rates, a cell without fights is blank, a cell with too few
says so. The reports recommend nothing by themselves and change nothing in the game.

## Proposed change
All in `agents/sim/calibration/` (python only; no ROM, no game code).

1. **`data.py`** reads `levers` and `profile` (absent: empty). Fights of two lever settings are never added together,
   as fights of two configs are not.
2. **`levers.py BASE… --variant CSV… --out DIR`**: for every variant (a profile or a set of switches) against the base
   run, for every pooled cell (boss or all bosses × matchup class × advice × level step) and every boss × type cell:
   fights, rate and Wilson interval on both sides, the difference in points with a 95% interval, the distance to the
   band before and after, and a verdict (into the band, toward it, away from it, past it, no change that can be told,
   too few fights). Where both sides fought the same `pair` (same boss, type, advice, way, delta), use the matched
   pairs: count won-both, lost-both, won only before, won only after, and take the interval from the pairs that
   differ; say in each row which way the row was read. Use `--matchups` as `report.py` does.
3. **Sensitivity** (`SENSITIVITY.md`, `sensitivity.csv`): for each switch value, how many points it moves a cell on
   average and at most, by boss, by advice step, by level step and by matchup class; which out-of-band cells it brings
   in and which in-band cells it throws out; switches ranked by how much of the distance to the bands they close for
   each boss. A picture for each variant: bosses down, the nine cells across for each matchup class, the change in
   points (two colours around a neutral middle, the number in the cell, grey where too few fights), PNG and SVG, drawn
   with `pictures.py` as the other pictures are.
4. **For each boss** (`ADJUSTMENTS.md`): its cells outside the bands as measured, and for each switch tested on it what
   was measured, best first. No sentence that recommends: the proposals are written by the orchestrator for the owner.
   `compare.py` stays the before-and-after of two whole runs; make it read a variant as its "after".
5. **Where players stand** (`pacing.py`, lever 5): from `agents/results/calibration_r5t/real_levels.csv` (round 5's
   54 games), for each boss the share of first tries that began above the ace, at it, 1 to 2 below, 3 to 4 below and
   further, the median step, and the advice they had; beside it the measured rate of each of those steps where the
   controlled run has it (blank where not; say which steps were not fought). With CSVs fought at the levels players
   arrived with and `--offsets`, the measured rate at each offset. No rate is made by weighting other rates unless the
   line says "calculated" and names what it was calculated from.
6. **`plan.py`** takes types in small letters too (the simulator machines tripped on `--types normal`), and
   `--profile NAME` / `--lever` to write the lines of a variant run (its own `--out` pattern).
7. `check.py` checks the new tables as it checks the others (differences are what the two sides give; nothing mixes
   lever settings). Tests in `tests/test_calibration.py` with made-up fights for each new reading (matched pairs, a
   variant kept apart from the base, the verdicts, lower-case types).
8. `agents/sim/README.md` (the table of tools and "How to read it"), `docs/WORKFLOWS.md` ("Balance").

Real lever CSVs come when BAL-029 is built; until then make them up in the tests in the form above.

## Log

**Built (coder, Dec 29), branch `claude/BAL-030`.** New in `agents/sim/calibration/`: `levers.py`, `effects.py`,
`pacing.py`; `levers` and `profile` are read by `data.py` and kept apart everywhere; `plan.py` takes small letters and
`--profile`/`--lever`; `check.py` checks the lever and pacing folders. How to read them: `agents/sim/README.md`,
"`calibration/`". No ROM, game code, `sim.py`, target or baseline touched.

- Checks: `python3 -m unittest discover -s tests` 40 passed (26 before); `check.py` 2 folders, 1 fault (the known one:
  `calibration_ctl` has no `report.csv` and `report.json` yet); `tests/docs_check.py` 33 documents, 0 missing paths;
  two lever pictures looked at. No ROM build (Python only).
- Tried on the first pass's real base fights with two **made-up** variants (copies of base rows with outcomes flipped):
  all 6,264 rows were read by pairs, `levers.py` takes about 10 s, `check.py` found no fault in its folder. No real
  what-if CSV has been read, and no `plan.py --lever` line has been run.
- Matched pairs: Tango's score interval. Two samples: Newcombe's.
- Choices to confirm: under 50 fights a side is "too few" for a change (`--few`); a row is read by pairs when at least
  half of the smaller side of every type is the same pairs, and then counts those only; a told change that stays inside
  the band is "moved inside the band" (a verdict the ticket did not list); "into the band" and "thrown out" go by the
  measured rate, not by the interval settling it.
