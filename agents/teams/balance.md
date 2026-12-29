# Balance team (tickets `BAL`)

**Goal.** Every type can win, the game is hard but fair, and little grinding is needed. The targets are in
`docs/DESIGN.md`, "Win targets": a band for each of 27 cells (the matchup, the mentor's advice, the team's level
against the boss's strongest).

**Read, cheapest first**
1. `agents/results/gym_attempts.md` and `gym_attempts.csv`: each real game's team and level at every boss, win or loss.
2. The measured fights against the bands. The report on the game as it is now is `agents/results/calibration_bal034/`.
   The other `calibration_*` folders there measured the game before BAL-034: propose no ticket from them (which is which:
   `agents/sim/README.md`). `uv run agents/sim/calibration/report.py CSV… --out DIR` makes a report from a simulation's
   CSVs (those of past runs are in `agents/results`; `sim.csv` and `summary.csv` are not in git).
3. A new simulation of the fights in question (no tokens, 130 to 220 battles a minute on four cores):
   `uv run agents/sim/sim.py -j 4 --mode controlled --bosses NAME --types TYPE --out CSV`. The levels, the advice and
   the number of fights: `docs/WORKFLOWS.md`, "Balance". Never while a build runs.
4. Real first tries (tokens: ask the orchestrator): one Haiku player per type, from the beginning of the game.

**Propose a ticket when** a fight is outside its band for a type in real games, or in the simulator by more than 10
points; a team has a move it cannot learn (`python3 agents/sim/check_sets.py`); a stretch needs grinding (levels
gained on wild Pokémon before a boss, in `gym_attempts.csv`).

**Every balance change needs the owner's yes.** Propose the smallest change, inside one of the five lever families
(availability; mentor guidance; move and TM progression; boss construction and progression; boss AI strategy:
`agents/sim/README.md`, "The switches", states them): one Pokémon, one move, one boss's level. A family is tested
alone before two are combined. The player's levels are measured, not a lever, and the dice are never touched. Say
what the simulator gives for the proposal. You recommend; the owner decides.

**Tools.** The calibration method, `agents/sim/calibration/` (its part of `agents/sim/README.md` says how to read it):
`targets.json` holds the bands, `plan.py` says which fights are still needed, `report.py` what is in and out of the
bands, `levers.py` what a what-if run (`sim.py --lever` or `--profile`) moves. `agents/sim/boss_teams.py` prints the
teams the game builds. History, from before the 27 bands: `bands.py`, `gym_round.py`, `gym_level.py`, `rival_shift.py`,
`floor.py`, `tune_loop.sh` and `overnight.sh`; those that change bosses write only with the owner's yes.
