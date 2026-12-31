# agents/sim: the balance simulator

Boss fights played inside the ROM by the game itself: no AI agent, no tokens, about 60 battles a minute on four cores
(over 100 in the controlled mode).
`app/src/monotype/sim.c` builds the player's team for a type and level and runs the battle; `sim.py` asks for fights
and writes one CSV row per battle. By the owner's rule fights are started as jobs of the queue, not by a line typed
by hand: who may start them, and how, is in `docs/WORKFLOWS.md`, "Balance".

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
  `min_level`, `size`, the advice columns, `pair`, `levers`, `profile` (both below), `config`. `level` and `level_offset` mean nothing here (0). The usual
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

### The switches: what if the game were another

`--lever NAME=VALUE …` fights the same pairs with one or more things of the game changed (BAL-029), without a branch or
a ROM for the idea; `--profile NAME` takes them from `calibration/profiles/NAME.json` (`name`, `about`, `levers`, and
`per_boss`, which overrides them for a boss). They stand for things the game could openly do. None touches a stat, an
accuracy, a critical hit or a result. Nothing in the real game reads them.

**The switches count from the game as it is.** `combined_2` went into the game on Dec 29 (BAL-034; `docs/DESIGN.md` says
boss by boss): `boss_spread=0` is now the nearer team, `boss_size=0` the rival's smaller one, `boss_ai=as_is` the boss's
new play, and `boss_pair=as_is` no pair for Roxanne, Winona, and Tate & Liza. So `combined_1` and `combined_2` are history:
they were read against the game before, and `--profile` with either on this build changes those bosses a second time.

**The five lever families** (the owner, Dec 29). This is the one place that states them; other documents point here.

| Family | Its switches |
|---|---|
| 1. Availability: what a type can catch, and when | `catch` |
| 2. Mentor guidance: what the mentor advises | `advised`, `advised_tm` |
| 3. Move and TM progression: which moves a team has, and when | `tms`, `tm_moves` |
| 4. Boss construction and progression: the boss's team, its levels, items and pair | `boss_spread`, `boss_size`, `boss_items`, `boss_relief`, `boss_pair` |
| 5. Boss AI strategy: how the boss plays | `boss_ai` |

A family is tested alone before families are combined, and the whole spread of outcomes is judged, not one cell.
**Levels are not a sixth lever.** How the player's levels stand against the boss's is a dimension every fight is
measured along (the level step of the controlled mode; `calibration/pacing.py` shows where real players stood). No
switch touches the dice: accuracy, critical hits, damage rolls and results are never changed to reach a target.

Older words, kept as they were written: the owner's brief of Dec 28 and ticket BAL-029 count four levers by number
(catches, advice with the TMs, the boss's team, how it plays) and call "how levels come" lever 5; the first line of
`calibration/pacing.py` says "lever 5, how levels come" too. The calibration folder and its results are not rewritten for the new names;
read "lever 5" there as the level dimension, and the TM switches as family 3.

| Switch | As it is | What it does |
|---|---|---|
| `catch=N` | 0 | Family 1. The player's own catches come from what the type can have N Badges later (+) or earlier (−). A place keeps its Pokémon unless that one is not to be had, or a newcomer is drawn before it. Starter, guardians and legendaries stay |
| `advised=N` | 3 | Family 2. The mentor names only the first N Pokémon of his list (it has two or three). So `full` and the partial ways `mons` and `tms` hold N at most; `one` is one already and keeps its pick |
| `advised_tm=0` | 1 | Family 2. The mentor names no TM: the advised Pokémon come without theirs. So the partial way `tms` has nothing to take and is the team of `none` |
| `tms=N` | 0 | Family 3. The TMs the player taught are picked from those on sale N Badges later or earlier. How many moves are from TMs stays as in the real games |
| `tm_moves=N` | 0 | Family 3. The player taught each Pokémon N TMs more (or fewer) than the real one had. Added because real teams had under 0.6 TM moves a Pokémon, so `tms` alone can hardly show. A TM still goes only where it is clearly better than a move |
| `boss_spread=N` | 0 | Family 4 (as are the four below). The boss's other Pokémon stand N levels nearer to its ace (never above it) or, below zero, further down. The ace, the last of its highest, keeps its level, so the level step keeps its meaning |
| `boss_size=-N` | 0 | The boss comes without its N lowest Pokémon (of two alike the later one), never without the ace or (since BAL-034) the holder of its Mega Stone |
| `boss_items=0` | 1 | Its Pokémon hold nothing, no Mega Stone either. The Potions it uses are not held and stay |
| `boss_relief=0` | 1 | It eases for no type: no level below its own, no `sMonotypeSwaps` (`bosses.h`), and on Route 103 the rival keeps his super effective attacks. A level above its own stays. The pairs are `boss_pair`'s: this leaves them alone |
| `boss_pair=N` | `as_is` | 0: the boss's own first two Pokémon; 1 to 4: its 1st, 2nd … pair in `trainers.party` (by convention 1 is the harder, 2 the softer), against every type |
| `boss_ai=NAME` | `as_is` | Family 5. `plain`: as most trainers on the routes (`Check Bad Move`: no useless move, else any). `sharp`: today's flags and Basic Trainer, Smart Switching, PP Stall Prevention (notices when you switch into an immunity) and Weigh Ability Prediction (counts on the likeliest ability) |

- **How the bosses play today:** Basic Trainer (`Check Bad Move`, `Try To Faint`, `Check Viability`) all of them, but the
  rival in Rustboro with `Check Bad Move` alone. On top, Winona is Risky; Tate & Liza and Wallace have Smart Switching;
  Sidney sets up on the first turn; the League, the rival at Ever Grande and most Magma and Aqua heads keep an ace for
  last. `plain` keeps the ace for last and drops the rest. `sharp` reads nothing it could not see: none of the flags
  that know the player's moves, items, abilities or party. Tate & Liza and Wallace switch already and gain least.
- **`impossible`** is the row's outcome, and nothing is fought, where the game has no such thing: `catch` and `tms`
  outside of 0 to 8 Badges (so nothing later for the League), `boss_spread` with one Pokémon, `boss_size` that would take
  the ace or leave one in a double battle, a `boss_pair` the boss does not list (the rival has none; `0` he has). Where a switch
  takes away what is not there (`boss_items=0` on Route 103), the fight is simply the same.
- **Matched.** A pair has the same shape, seeds and dice under a switch. The level step is still counted from the ace:
  `boss_relief=0` can raise the ace, and the player's team goes up with it.
- **Columns.** `levers`: the switches of the fight, `name=value` by name, empty for the game as it is; `profile`: its
  name or empty. The switches are in `config`, the profile's name is not. A variant needs its own `--out`, and
  `calibration/report.py` its own call: given a base and a variant together it counts them as one (or name one with `--config`). The JSON
  keeps the switches themselves, so `--config` fights the run again even if the profile has changed since.
- **The base is fought on the same build. Always.** Read a lever against the same line without switches (or `--profile
  baseline`) on the **same ROM and emulator**, never against an older pass. Every build of the ROM moves a few fights: the
  first pass's rows, fought again on `dev` with only aura pictures changed, had another result in 7 of 378 (one another winner), and in 8
  of 378 on the build with the switches. The teams, levels and seeds were the same in all. The cause: the game seeds a
  trainer's Pokémon with a checksum of `struct Trainer` (`GeneratePartySeed`, `app/src/trainer_util.c`), which holds
  the team's address in the ROM. Any change that moves data gives the Leaders', admins' and League's Pokémon another personality,
  that is another gender (Attract, Rivalry); not the rival's or Wally's. With the first pass's seeds put into the build with the
  switches, all 378 rows were the first pass's in every column but `frames`. Within one build the same run twice is the same.
  **Since BUG-018 the checksum leaves the address out**: a build that changes nothing a fight uses should fight as the
  one before it (not yet shown on two builds; the first pass, fought before it, is not comparable row for row with any
  later build). The rule stays: a lever against its own base on the same build.

**A run has every row or says so.** A fight whose emulator dies is fought again by the next one, twice at most. If rows are
still missing (or the memory ran short) the run ends with `MISSING: N fights` and an exit code; the same line fights them.

**Speed** (four cores): 30 fights a minute before BAL-026; now about 60 in the usual mode and 130 to 220 here, 150 over all bosses
for one type. Over half the processor had gone into painting windows on a display nobody sees: they are taken off it. A
controlled battle also runs 8 steps in a frame (the player's FAST option runs 2; `STEPS_A_FRAME` in `sim.py`) and builds no
sprites. 320 fights at 8 steps and at 1 were the same in every column but `frames`. What is left is the game's own work.

## The scripts

`sim.py` runs when it is imported (its last line is a bare `main()`), so it is started as a command and never imported.
What another script needs from it, it copies with a comment that says so, as `agents/orchestrator/run_job.py` does with
the settings' names. `python3 tests/tools_check.py` faults a tracked Python file outside `app/` that imports it or loads
it by its path (the check's own text says what it cannot see).

| Script | What |
|---|---|
| `sim.py` | run fights, as a job of the queue: `uv run agents/sim/sim.py -j 4 --bosses ROXANNE_1 --types FIRE` (add `--mode controlled` for level and advice steps) |
| `real_teams.py TAG` | the teams a round's players really brought to each boss, and how they played: what the simulator's are shaped like |
| `fit.py TAG CSV…` | the simulator against the real first tries, boss by boss and by type |
| `levels_from_games.py TAG…` | the levels the players of a round arrived with, for `sim.py --levels` |
| `bands.py CSV…` | read results against the balance bands, one table for each way the Gyms were fought |
| `boss_teams.py TYPE` | print the teams the game really builds against a type |
| `check_sets.py` | list boss moves their Pokémon cannot learn, and fail on a move or item in `trainers.party` the simulator has no name for (ends with 1 on either) |
| `gym_round.py ROUND.py` | before the 27 bands: apply a round of new teams and swap pairs to the Gyms |
| `gym_level.py CSV…` | before the 27 bands: move each Gym's team a level or two toward its target |
| `rival_shift.py CSV…` | before the 27 bands: rewrite the League's level shifts, not the rival's or Wally's (once per simulation) |
| `floor.py CSV…` | before the 27 bands: raise the cells that are below the floor |
| `tune_loop.sh`, `overnight.sh` | before the 27 bands: simulate, shift and rebuild, unattended |

The last five rows are the tuning scripts from before the 27 bands: the method in use is `calibration/` (below). They
change bosses, so they write only with a switch, **after the owner's yes**: `--owner-yes` for the four Python scripts,
`OWNER_YES=1` for the two shell scripts. Without it a Python script says what it would write, writes nothing and ends
with exit code 2, and a shell script starts nothing. The test of this, without a ROM or an emulator:
`python3 -m unittest discover -s agents/sim/tests -p test_tuning_guard.py`. `tune_loop.sh` and `overnight.sh` also
start the simulator outside the queue: they are history, not a way to start a simulation.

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
| `plan.py [CSV…] --machines M` | the fights still needed, as `sim.py` lines for M machines. `--by pool` (default): each boss's 27 cells to a verdict, shared evenly by the types in them; `--by type`: each type's own; `--first N`: a flat first pass of N a cell; `--limit 1000`; `--out` names the CSVs, and a top-up must write where the earlier fights are. `--profile NAME` or `--lever NAME=VALUE`: the lines of a what-if run, into CSVs of its own (`lever_…_m{machine}.csv`); only that run's fights count as fought. `agents/orchestrator/sim_jobs.py` turns the lines into jobs of the queue |
| `compare.py BEFORE AFTER` | two runs cell by cell: rates, intervals, the change, better or worse; `--out DIR`. AFTER may be a what-if run |
| `levers.py BASE… --variant CSV… --out DIR` | what each switch moves: every what-if run beside the game as it is (`levers.csv`, `levers.json`), how far each moves the cells and the bosses ranked by the distance to the bands each closes (`SENSITIVITY.md`, `sensitivity.csv`), each boss's cells outside the bands and what was measured against them (`ADJUSTMENTS.md`), a picture a variant (`lever_….png`, `.svg`). `uv run`; `--matchups` as `report.py`, `--few 50`, `--base-config`, `--no-pictures` |
| `pacing.py [CSV…]` | where round 5's real players stood at each boss (level step, median, the mentor's advice), beside the measured rate of each step from a controlled run, and of each `--offsets` step from a run at the levels players arrived with; `--out DIR`, else it prints |
| `real_levels.py` | how often round 5's real players stood in each level step and held the mentor's Pokémon (`real_levels.csv`, which `pacing.py` reads) |
| `check.py` | rates are wins over fights, intervals are Wilson's, a change is what its two sides give, no cell mixes configurations or lever settings, the blanks are blank |

`data.py` reads, `targets.py` holds the bands, `stats.py` the intervals and the verdicts, `cells.py` counts,
`effects.py` writes what `levers.py` found, `pictures.py` draws, `writing.py` writes. Tests:
`python3 -m unittest discover -s agents/sim/calibration/tests`.

The measured run (Dec 28 to 29): `agents/results/sim_ctl_TYPE.csv.gz`, 329,304 rows of one configuration
(`d2097c391be5`), fought on 18 machines: a first pass of 60 fights for every boss, type, advice and level step, then
three top-ups by `plan.py --by pool --limit 1000` (their lines: `agents/results/calibration_ctl/topup1/`, `topup2/`, `topup3/`;
the third after the owner chose how the matchups are read, which regrouped the pooled cells).
The JSON beside each file keeps every run's settings. Its reports: `agents/results/calibration_ctl/` (matchups from
the owner's tables), `calibration_ctl_measured/` (the classes the owner chose, Dec 29: read from the run's fights
without advice and kept in `calibration/matchups_measured.csv`; the default) and `calibration_ctl_pacing/`
(`pacing.py`). One fight in them timed out the same way both times it was fought (Rock against Drake) and is not
counted.

The first lever run (Dec 29): `agents/results/lever_NAME.csv.gz` (NAME: a profile's name), 1,008,720 rows, the 16 profiles of
`calibration/profiles/` on every type, boss, advice and level step (20 fights each, the same pairs under every
profile; the lines: `agents/results/lever_lines/first/`), fought on 18 machines on one build
(`26d8f2c7d8`, base configuration `12abda0099dc`). `lever_NAME.json` holds the runs' settings of all 18 machines.
Its report, every switch against the base by matched pairs: `agents/results/calibration_lev/`
(`levers.py agents/results/lever_baseline.csv.gz --variant` the other sixteen).

`calibration/profiles/combined_1.json` (Dec 29) is the first profile with `per_boss`: for every boss the switches the
first lever run found to move it toward the bands, together (the hard fights eased, the easy ones made harder). It is
a measurement for the owner's decision, and it was not taken as it is. Fought on all 18 machines
(65,880 rows, `agents/results/lever_combined_1.csv.gz`) and read as a variant of `agents/results/calibration_lev/`:
the pooled cells in their band went from 127 to 193 of 542.

A rival or Wally fight has one band for every advice, the partial advice's (the owner, Dec 29; `one_band` in
`calibration/targets.json`): the mentor advises for no such fight, so its three advice rows win alike. Every boss from
Flannery on has the same one band (the owner, Dec 29): there the advice is worth 0 to 9 points, where three bands ask 24.
`calibration/profiles/combined_2.json` is the second combined measurement, tuned to those bands. Fought on all 18
machines (65,880 rows, `agents/results/lever_combined_2.csv.gz`): the pooled cells in their band go from 127 on the
game of that day to 264 of 542. The owner took it, with `boss_spread=2` for Drake in place of his `boss_relief=0`: it is
the game since BAL-034, and the file is history (it says what was measured, against the game before).

The confirmation run (Dec 29): `agents/results/sim_bal034.csv.gz`, 65,880 rows of one configuration
(`af438588a9c8`), the game with BAL-034 and every switch at its default, fought on all 18 machines with the first
lever run's baseline lines (the same pairs and seeds). Its report: `agents/results/calibration_bal034/`. 20 of the 21
bosses are fight for fight what was measured with the switches; the rival at Ever Grande is not, as meant: the game
never leaves his Mega Stone's holder at home, the switch of that day did (69.1 wins of 100 for 70.9).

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
- **Configurations.** `config` is a hash of what makes a fight (ROM, save file, team shapes, emulator, `sim.py` and
  `real_teams.py`, mode, seed, skill, healing; lever overrides in a controlled run, else the levels file and the team
  options). The git commit is not in it: the JSON beside the CSV only notes it. The hash is the same for every machine
  and top-up, so those rows are added. Rows of
  different `config` never are: a cell fought under two is two rows. A file without the column is one configuration
  named by its file tag (`sim_r5t_FIRE.csv`: `r5t`). The 38 such tables of played fights in `agents/results/`
  (`sim_r5b_*.csv`, `sim_r5t_*.csv`, `sim_replay_r5b.csv`, `sim_shaped_r5b.csv`; 60,526 fights) have no settings file
  beside them either. A stored page names the commit of the 18 tables `sim_r5b_TYPE.csv`
  (`agents/results/sim_r5b.md`), and one commit for the `r5t` run, which had two passes (the handoff's old blocks,
  `agents/results/handoff-dec27-30.md`); for the replay and the shaped table no commit was found. No hash of the ROM
  or the save file is stored for any of them, so no later fight can be matched with them. Not in the hash: the program
  that steers the emulator (`agents/mcp/mcp_server.py` and `harness.lua`), so a change of it leaves `config` as it was
  (TLS-279).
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
