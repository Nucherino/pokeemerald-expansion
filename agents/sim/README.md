# agents/sim: the balance simulator

Boss fights played inside the ROM by the game itself: no AI agent, no tokens, about 3 battles a second.
`app/src/monotype/sim.c` builds the player's team for a type and level and runs the battle; `sim.py` asks for fights
and writes one CSV row per battle.

| Script | What |
|---|---|
| `sim.py` | run fights: `uv run agents/sim/sim.py -j 4 --bosses ROXANNE_1 --types FIRE` |
| `bands.py CSV…` | read results against the balance bands |
| `boss_teams.py TYPE` | print the teams the game really builds against a type |
| `check_sets.py` | list boss moves their Pokémon cannot learn, and fail on a move or item in `trainers.party` the simulator has no name for |
| `gym_round.py ROUND.py` | apply a round of new teams and swap pairs to the Gyms |
| `gym_level.py CSV…` | move each Gym's team a level or two toward its target |
| `rival_shift.py CSV…` | rewrite the rival's, Wally's and the League's level shifts (once per simulation) |
| `floor.py CSV…` | raise the cells that are below the floor |
| `tune_loop.sh`, `overnight.sh` | simulate, shift and rebuild, unattended |

Never while the ROM is being rebuilt. The targets are in `docs/DESIGN.md`, "Win targets"; the commands in
`docs/WORKFLOWS.md`, "Balance".
