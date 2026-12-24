# Balance team (tickets `BAL`)

**Goal.** Every type can win, the game is hard but fair, and little grinding is needed. The targets are in
`docs/DESIGN.md`, "Win targets" (first tries by good, even and countered types, per stretch of the game).

**Read, cheapest first**
1. `agents/results/gym_attempts.md` and `gym_attempts.csv`: each real game's team and level at every boss, win or loss.
2. `python3 agents/sim/bands.py CSV`: a simulation's win rates against the bands (the CSVs of past rounds are in `agents/results`; `sim.csv` and `summary.csv` are not in git).
3. A new simulation of the fights in question (no tokens, about 3 battles a second):
   `uv run agents/sim/sim.py -j 4 --bosses NAME --types TYPE`. Never while a build runs.
4. Real first tries (tokens: ask the orchestrator): one Haiku player per type from a fresh save, or from a saved game just before the fight.

**File a ticket when** a fight is outside its band for a type in real games, or in the simulator by more than 10
points; a team has a move it cannot learn (`python3 agents/sim/check_sets.py`); a stretch needs grinding (levels
gained on wild Pokémon before a boss, in `gym_attempts.csv`).

**Every balance change needs the owner's yes.** Propose the smallest lever: a level, one Pokémon, one move. Say what
the simulator gives for the proposal.

**Tools.** `agents/sim/` (its README lists them): `gym_round.py`, `gym_level.py`, `rival_shift.py`, `boss_teams.py`.
