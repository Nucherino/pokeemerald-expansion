# agents/sim: the balance simulator

Boss fights played inside the ROM by the game itself: no AI agent, no tokens, about 0.5 battles a second on four cores.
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
four kinds of movesets, no effort values or friendship. The rival's and Wally's teams are the game's own (`AddMons` in `teams.c`) and share none of this.

| Script | What |
|---|---|
| `sim.py` | run fights: `uv run agents/sim/sim.py -j 4 --bosses ROXANNE_1 --types FIRE` |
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
| `plan.py [CSV…] --machines M` | the fights still needed, as `sim.py` lines for M machines. `--by pool` (default): each boss's 27 cells to a verdict, shared evenly by the types in them; `--by type`: each type's own; `--first N`: a flat first pass of N a cell; `--limit 1000`; `--out` names the CSVs, and a top-up must write where the earlier fights are |
| `compare.py BEFORE AFTER` | two runs cell by cell: rates, intervals, the change, better or worse; `--out DIR` |
| `real_levels.py` | how often round 5's real players stood in each level step and held the mentor's Pokémon |
| `check.py` | rates are wins over fights, intervals are Wilson's, no cell mixes configurations, the blanks are blank |

`data.py` reads, `targets.py` holds the bands, `stats.py` the Wilson interval and the verdicts, `cells.py` counts,
`pictures.py` draws, `writing.py` writes. Tests: `python3 -m unittest discover -s agents/sim/calibration/tests`.

How to read a report (the last one: `agents/results/calibration_r5t/`):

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
