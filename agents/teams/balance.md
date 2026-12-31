# Balance team (tickets `BAL`)

**Goal.** Every type can win, the game is hard but fair, and little grinding is needed. The targets are in
`docs/DESIGN.md`, "Win targets": a band for each of 27 cells (the matchup, the mentor's advice, the team's level
against the boss's strongest).

**Read, cheapest first**
1. `agents/results/gym_attempts.md` and `gym_attempts.csv`: each real game's team and level at every boss, win or loss,
   for the rounds up to round 4. Round 5's tries are in `bosses_r5b.csv` beside them (every try, with both teams), summed
   up in `bosses_r5b.md`, `teams_r5b.md` and `levels_r5b.csv`. **All these games were played before BAL-034 changed the
   bosses (Dec 29)**: they show how players fought and at what levels, not how hard the game is now. No stored game was
   played on the game as it is, so the next play test's games are the first. Old tickets cite two reports,
   `balance_r2x54.md` and `balance_r3x54.md`, that DOC-002 took out on Dec 27; they are in the history on GitHub
   (commits `1554ddc5` and `3292e009`).
2. The measured fights against the bands. The report on the game as it is now is `agents/results/calibration_bal034/`.
   The other `calibration_*` folders there measured the game before BAL-034: propose no ticket from them (which is which:
   `agents/sim/README.md`). `uv run agents/sim/calibration/report.py CSV… --out DIR` makes a report from a simulation's
   CSVs (those of past runs are in `agents/results`; `sim.csv` and `summary.csv` are not in git).
3. A new simulation of the fights in question (no tokens). The lead does not start it. It names the fights in its
   report, with the `plan.py` call that prints their lines (`python3 agents/sim/calibration/plan.py CSV… --machines 18`,
   or `--lever` or `--profile` for a what-if run). The orchestrator turns the printed lines into jobs for the queue
   with `agents/orchestrator/sim_jobs.py`: each line is written in the form `agents/config/resources.yaml` gives
   the kind `sim-share`, its result files go to the job's own folder, and the queue refuses a line given in any other
   form. A simulator job starts on the owner's dated yes. How a simulation is queued, locked and held:
   `docs/WORKFLOWS.md`, "Balance" and "Jobs and locks", which also give the levels, the advice and the number of
   fights. Never while a build runs.
4. Real first tries (tokens: ask the orchestrator): one Haiku player per type, from the beginning of the game.

**From a play round** ([the teams' guide](README.md), "The cycle"):
`python3 agents/orchestrator/team_digest.py ROUND --team balance`. Its lines: the answers on the fight, the team,
training and the pace, and the reports that hold a balance word, each as game, file and line with its first words.
The battles are in each game's `battles.csv` (under `agents/saved_runs/`), which this command does not read. Round 4's
are short (TLS-083 put it right for later rounds): a battle over in one turn got no row, and of two battles in one
call only one did. So 8,788 of its 37,735 trainer battles have none (8,248 of them over in one turn), and four boss
wins are missing. Its first tries at a boss stand within that; its counts of
trainers and wild Pokémon fought before a boss, and those of `teams_r4.md`, read low. Play cannot show a boss fight no
game had: the simulator does (item 3 above).

**Propose a ticket when** a fight is outside its band for a type in real games, or in the simulator by more than 10
points; a team has a move it cannot learn (`python3 agents/sim/check_sets.py`); a stretch needs grinding (levels
gained on wild Pokémon before a boss, in `gym_attempts.csv`).

**Every balance change needs the owner's yes.** Propose the smallest change, inside one of the five lever families
(availability; mentor guidance; move and TM progression; boss construction and progression; boss AI strategy:
`agents/sim/README.md`, "The switches", states them): one Pokémon, one move, one boss's level. A family is tested
alone before two are combined. The player's levels are measured, not a lever, and the dice are never touched. Say
what the simulator gives for the proposal. You recommend; the owner decides.

**Tools.** The calibration method, `agents/sim/calibration/` (its part of `agents/sim/README.md` says how to read it):
`targets.json` holds the bands, `plan.py` says which fights are still needed (its lines go to the queue as step 3 says,
never started by hand), `report.py` what is in and out of the bands, `levers.py` what a what-if run (its lines from
`plan.py --lever` or `--profile`, given to the queue the same way) moves. `agents/sim/boss_teams.py` prints the
teams the game builds. History, from before the 27 bands: `bands.py`, `gym_round.py`, `gym_level.py`, `rival_shift.py`,
`floor.py`, `agents/sim/tune_loop.sh` and `agents/sim/overnight.sh`. The last two are history too: each starts
`sim.py` with 11 emulators outside the queue and without its locks, and each rebuilds the ROM; each is guarded only by
`OWNER_YES=1`. Neither the lead nor an analyst runs them; a simulation starts through the queue (step 3). The scripts
that change bosses write only with the owner's yes.
