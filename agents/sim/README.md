# agents/sim: the balance simulator

Boss fights played inside the ROM by the game itself: no AI agent, no tokens, about 60 battles a minute on four cores
(over 100 in the controlled mode).
`app/src/monotype/sim.c` builds the player's team for a type and level and runs the battle; `sim.py` asks for fights
and writes one CSV row per battle.

**The player's team** is shaped like the teams real players brought (BAL-024). `real_teams.py TAG` measures a round's
saved games; each simulated team takes the shape of one of those games at the same boss, drawn at random over all
types (the CSV's `shape` column names it):

- how many Pokémon, in what order, and each one's level against the usual level of that game's type;
- who stands in each place: the starter's line, a trial's guardian (the second with its Mega Stone if it held one),
  a legendary, or any other catch. Which Pokémon of the type that is, is drawn from what can be caught by then;
- effort values and friendship (255: a critical hit every other attack, hang on, dodge), and what it holds if that does
  anything in a fight;
- the HP each began the fight with: 99 to 100% at most Leaders and in the League, 95% at Tate & Liza, 86% against Archie.
  Against the rival, Wally and the League after Sidney it is always 100%: the game heals the party before those fights
  (the rival and Wally on the owner's word, Dec 28). The
  measured games did not have that yet (Route 110 was met at 79%), so their rates there are lower than the simulator's.
  `--healed` gives every team full HP everywhere;
- moves: those learned by level that the players' own rule keeps (a new attack replaces the weakest one if it is
  clearly stronger; it gives 83 to 98 of 100 moves the real Pokémon had by level), then as many from TMs on sale as the
  real one had;
- an evolution by item or friendship happens as often as it had in the real games by that boss; one by level always;
- the healing items that player used in that fight. Most used none: the tool that plays their fights has no items.

At a Gym's first fight the mentor's advice (`app/src/monotype/data/gym_advice.h`) is read three ways, and the teams
differ in nothing else: `--advice played` has as many of his Pokémon as the real team of that shape had, without his TMs,
and is the reading to set beside real win rates; `on` has them all, in place of other catches, each knowing its advised
TM, and an advised starter is the starter the player picked; `off` has none unless the type has nothing else to catch.
`both` fights on and off, `all` the three, `--after-loss` adds the Gym TM the mentor hands over after a loss; the CSV's
`advice` column says which. Real players had one of his Pokémon in nine teams of ten at Roxanne and one of four at Juan,
and his TM almost never.

`--replay` fights with the real games' own teams instead: what is left between its wins and theirs is the player's
skill, not the team. `--teams sampled` builds the random teams of before (`sim_r5b_*.csv`): all at one level, with one of
four kinds of movesets, no effort values or friendship. The rival's and Wally's teams are the game's own (`AddMons` in `teams.c`) and share none of this:
one team for each seed. **The rival's and Wally's rates in `sim_r5b_*.csv` and `sim_r5t_*.csv` are against a single team a
type** (this save file's), whatever the seed: a fault of the simulator until BAL-026.

The same command builds the same teams, but **its fights do not repeat**: two runs of one ROM differed in 8 of 60 outcomes. The
game draws a random number every frame, and how many frames pass hangs on what the emulator did before: the frames before the
script takes over, who walks about on the map, the fights fought since. The controlled mode has none of this.

## The controlled mode

`--mode controlled` measures instead of imitating (BAL-026; the owner's bands are in `agents/sim/calibration/targets.json`).
For each boss, type, advice and level step it fights `-n` teams, shaped like real ones as above. It works nothing out:
every number is a fight in the game's engine.

- **Level.** `--delta 0 -1 -2 -3 -4` (any whole numbers): the median level of the team's Pokémon that can fight is the
  level of the boss's strongest Pokémon plus this. The game reads that level from the team it builds against the type.
  The spread of the shape stays, but for one level: where the two in the middle of an even team are an odd number of
  levels apart, the lower one comes up a level. Evolution and moves follow the new levels. `sim.py` checks the team that
  came back and stops the run if its median is another. Where no team can stand (Route 103: a starter is given at Lv5 and
  the rival can have Lv3) the row's `outcome` is `impossible` and nothing was fought: leave those rows out of a rate.
- **Advice**, `--advice full partial none` (all three without the option). `full`: every advised Pokémon, each with its
  advised TM, as `on` above. `none`: as `off`. `partial`, in equal thirds, `advice_way` says which: `mons` (all the
  advised Pokémon, none of their TMs), `tms` (none of the Pokémon; each advised TM goes to one of the player's own, the
  strongest that can learn it and has none yet; nobody if nobody can), `one` (one advised Pokémon with its TM). Take
  `-n` as a multiple of 3. `advised_mons` and `advised_tms` count what the team really has: a Pokémon may also know such
  a move by level or by a TM its player bought, and a type with little else to catch has the mentor's Pokémon anyway.
- **Carried advice.** The mentor speaks before Gyms only. Against anyone else the advice is that of the last Gym before
  the fight (`advice_gym` names it), so it was not meant for this boss. Before Roxanne there is none: only `none` is
  fought on Route 103.
- **Pairs.** `pair` names one shape with one seed for the team and one for the battle's dice; it is fought under every
  advice and level step. A place that no advised Pokémon takes holds the same Pokémon under each advice step. Between
  level steps a place can change hands: an evolved form is not in the grass at every level. The rival's and Wally's team
  is the same for the whole pair.
- **HP** at the start is the shape's, as above (`--healed`: full).
- **Columns:** `mode`, `ace_level` (of the team that was fought), `delta`, `median_level`, `mean_level`, `max_level`,
  `min_level`, `size`, the advice columns, `pair`, `config`. `level` and `level_offset` mean nothing here (0). The usual
  mode fills the level columns too; its `delta` is what came out (it can be a half).

**Settings and repeating.** Beside each CSV a JSON of the same name lists its runs: every option, the commit, sha1 of the
ROM, the save file, the shapes, the emulator and the scripts, and a hash of the seeds. `config` in a row is the hash of what
decides how a fight goes; which bosses, types, steps and how many are not in it, so more fights can be added to a cell
(`-n` higher, same `--out`: the first ones are the same) and machines can share the types. Never add up rows of two
configs. A CSV takes one config only. `--config FILE.json --out OTHER.csv` fights its runs again, and refuses if the ROM or
a script is another. `--seed 1` gives other teams and dice.
A controlled fight is exact. Its dice are drawn by the battle alone, not every frame (the game does the same in a recorded
battle), so it goes the same way whatever the speed. Each emulator starts the game with fixed dice, takes a snapshot on the
map and loads it before every fight; the fight starts without the field's transition and always at noon.

**Speed** (four cores): 30 fights a minute before BAL-026; now about 60 in the usual mode and 130 to 220 here, 150 over all bosses
for one type. Over half the processor had gone into painting windows on a display nobody sees: they are taken off it. A
controlled battle also runs 8 steps in a frame (the player's FAST option runs 2; `STEPS_A_FRAME` in `sim.py`) and builds no
sprites. 320 fights at 8 steps and at 1 were the same in every column but `frames`. What is left is the game's own work.

## The scripts

| Script | What |
|---|---|
| `sim.py` | run fights: `uv run agents/sim/sim.py -j 4 --bosses ROXANNE_1 --types FIRE` (add `--mode controlled` for level and advice steps) |
| `real_teams.py TAG` | the teams a round's players really brought to each boss, and how they played: what the simulator's are shaped like |
| `fit.py TAG CSV…` | the simulator against the real first tries, boss by boss and by type |
| `levels_from_games.py TAG…` | the levels the players of a round arrived with, for `sim.py --levels` |
| `bands.py CSV…` | read results against the balance bands, one table for each way the Gyms were fought |
| `boss_teams.py TYPE` | print the teams the game really builds against a type |
| `check_sets.py` | list boss moves their Pokémon cannot learn, and fail on a move or item in `trainers.party` the simulator has no name for |
| `gym_round.py ROUND.py` | apply a round of new teams and swap pairs to the Gyms |
| `gym_level.py CSV…` | move each Gym's team a level or two toward its target |
| `rival_shift.py CSV…` | rewrite the rival's, Wally's and the League's level shifts (once per simulation) |
| `floor.py CSV…` | raise the cells that are below the floor |
| `tune_loop.sh`, `overnight.sh` | simulate, shift and rebuild, unattended |

Never while the ROM is being rebuilt. The targets are in `docs/DESIGN.md`, "Win targets"; the commands in
`docs/WORKFLOWS.md`, "Balance".

## `calibration/`: the results against the owner's bands

The owner's targets of Dec 28 are a band for each of 27 cells (`targets.json`: matchup by the mentor's advice by the
party's level against the boss's ace). `baseline_r5t_grid.csv` and `baseline_r5t_bosses.csv` are the owner's own
tables: never changed, blanks stay blank. These scripts only read CSVs; no ROM and no emulator. `bands.py` above still
reads the targets from before.

| Script | What |
|---|---|
| `report.py CSV… --out DIR` | every cell (`report.csv`, `report.json`), `dashboard.csv`, the 27-cell tables for each boss (`TABLES.md`), what is out of band (`REPORT.md`), heatmaps and the difficulty curve (PNG, SVG). `uv run`; `--config HASH`, `--no-pictures` |
| `matchup.py [CSV…]` | strong, neutral or weak for each boss and type, from the owner's grid; `?` marks the unsure ones. With CSVs, what 250 or more new as-played fights a cell say |
| `plan.py [CSV…] --machines M` | the fights still needed, as `sim.py` lines for M machines. `--by pool` (default): each boss's 27 cells to a verdict, shared evenly by the types in them; `--by type`: each type's own; `--first N`: a flat first pass of N a cell; `--limit 1000`; `--out` names the CSVs, and a top-up must write where the earlier fights are. `--profile NAME` or `--lever NAME=VALUE`: the lines of a what-if run, into CSVs of its own (`lever_…_m{machine}.csv`); only that run's fights count as fought |
| `compare.py BEFORE AFTER` | two runs cell by cell: rates, intervals, the change, better or worse; `--out DIR`. AFTER may be a what-if run |
| `levers.py BASE… --variant CSV… --out DIR` | what each switch moves: every what-if run beside the game as it is (`levers.csv`, `levers.json`), how far each moves the cells and the bosses ranked by the distance to the bands each closes (`SENSITIVITY.md`, `sensitivity.csv`), each boss's cells outside the bands and what was measured against them (`ADJUSTMENTS.md`), a picture a variant (`lever_….png`, `.svg`). `uv run`; `--matchups` as `report.py`, `--few 50`, `--base-config`, `--no-pictures` |
| `pacing.py [CSV…]` | where round 5's real players stood at each boss (level step, median, the mentor's advice), beside the measured rate of each step from a controlled run, and of each `--offsets` step from a run at the levels players arrived with; `--out DIR`, else it prints |
| `real_levels.py` | how often round 5's real players stood in each level step and held the mentor's Pokémon (`real_levels.csv`, which `pacing.py` reads) |
| `check.py` | rates are wins over fights, intervals are Wilson's, a change is what its two sides give, no cell mixes configurations or lever settings, the blanks are blank |

`data.py` reads, `targets.py` holds the bands, `stats.py` the intervals and the verdicts, `cells.py` counts,
`effects.py` writes what `levers.py` found, `pictures.py` draws, `writing.py` writes. Tests:
`python3 -m unittest discover -s agents/sim/calibration/tests`.

The measured run (Dec 28 to 29): `agents/results/sim_ctl_TYPE.csv.gz`, 290,668 rows of one configuration
(`d2097c391be5`), fought on 18 machines: a first pass of 60 fights for every boss, type, advice and level step, then
two top-ups by `plan.py --by pool --limit 1000` (their lines: `agents/results/calibration_ctl/topup1/`, `topup2/`).
The JSON beside each file keeps every run's settings. Its reports: `agents/results/calibration_ctl/` (matchups from
the owner's tables), `calibration_ctl_none/` (`--matchups none --matchup-fights 150`) and `calibration_ctl_pacing/`
(`pacing.py`). One fight in them timed out the same way both times it was fought (Rock against Drake) and is not
counted.

How to read a report (the last ones: `agents/results/calibration_ctl/`, and `calibration_r5t/` for the owner's tables):

- **Source.** `historical` is the owner's tables, `measured` the files given to the run, `predicted` is kept for a
  model and nothing makes it. The files of the `r5t` run are the ones the owner's tables were made from, so there
  "now" and "then" are the same fights.
- **Level.** A band belongs to a level step (`at`, `below_1_2`, `below_3_4`), which only a controlled run sets
  (`mode`, `delta`). Other runs are "as players arrived": `on` is read as full advice, `off` as none, `played` and `-`
  as "as played", and none of them has a band. A cell nothing fought says "not measured"; a level no team can stand
  at (the simulator's row "impossible"), and advice before Roxanne, "does not exist".
- **Verdict.** `below`, `within` or `above` once the whole Wilson 95% interval is; until then "too few fights to say".
  A draw is not a win.
- **Pools.** All types of a matchup, all bosses: the same number of fights of each member (`left_out` counts the rest),
  and no verdict while a member is missing. All types together has no band: bands are by matchup.
- **Configurations.** `config` is a hash of what makes a fight (commit, ROM, shapes and levels files, mode, skill,
  healing, seed scheme, lever overrides), the same for every machine and top-up, so those rows are added. Rows of
  different `config` never are: a cell fought under two is two rows. A file without the column is one configuration
  named by its file tag (`sim_r5t_FIRE.csv`: `r5t`).
- **The same fight twice.** Rows with the same configuration, boss, type, advice, way, delta and `pair` are one fight:
  the first is kept and the report says how many were dropped.
- **Matchup.** The class from the owner's grid is preliminary and is the one the bands are read with. A boss and type
  with 250 or more as-played fights (all 18 types of that boss fought) is read again beside it (`matchups.csv`), and
  never replaces it. **Unsure** (`?`): the owner's 50-fight interval reaches across the 10-point line.
  `report.py` and `plan.py` take `--matchups none` or `--matchups all` to read the classes from the controlled fights
  instead, by the same 10-point rule: `none` from the fights without advice (the type's own standing before the mentor
  helps), `all` from every advice step; a boss whose 18 types do not all have `--matchup-fights` fights (250 unless
  said) keeps the grid's classes, and the report names it. The first pass showed why: of 376 classes read from its
  no-advice fights 192 are the grid's, and 20 swap strong and weak. A report folder keeps the choice in `report.json`,
  and `check.py` makes it again the same way.

How to read the lever reports (`levers.py`):

- **What-if runs.** A row with `levers` (the simulator's switches, `name=value` by name) or a `profile` is another
  game: every script keeps it apart from the game as it is and from other switches, like another `config`. A profile is
  one setting even where it differs by boss. The classes (strong, neutral, weak) are always read from the base.
- **Pairs.** Where the base and the run fought the same `pair` (same boss, type, advice, way, delta, seeds and shape),
  for at least half of the smaller side of every type in the cell, the row counts those pairs only (`read` is `pairs`):
  won both, lost both, won only without, won only with. The 95% interval of the change is Tango's score interval for
  paired proportions, which only the differing pairs move. Else the two sides are two samples (`two samples`), with
  Newcombe's interval. A pool keeps the same number of each type, and a type a switch cannot have ("impossible") is left
  out of both sides (`do_not_exist`).
- **Verdict.** "into the band", "toward it", "away from it", "past it" (from one side of the band to the other) or
  "moved inside the band", by the measured rate and only where the change's interval leaves out 0; else "no change that
  can be told". Under 50 fights a side (`--few`): "too few fights". A pool lacking a type: "incomplete". "In the band"
  here is the rate; `before_status` and `after_status` say whether its interval settles it.
- **Calculated numbers.** Only the mean change, the distance to the bands (the sum of how far the measured rates of a
  boss's pooled cells are outside) and the share of it closed are calculated, and are marked so. A rank by that share is
  no recommendation, and two switches fought on different cells are not like for like (the counts stand beside it).
- **Comparing.** `compare.py` reads any two runs as two samples; `levers.py` reads pairs, so its intervals are narrower
  and it can tell a change that `compare.py` cannot.
