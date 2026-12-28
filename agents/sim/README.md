# agents/sim: the balance simulator

Boss fights played inside the ROM by the game itself: no AI agent, no tokens, about 3 battles a second.
`app/src/monotype/sim.c` builds the player's team for a type and level and runs the battle; `sim.py` asks for fights
and writes one CSV row per battle.

**The player's team.** A random team the type could have by then, at the fight's level. At a Gym's first fight it holds
the Pokémon the mentor advises for that type and Gym (`app/src/monotype/data/gym_advice.h`), each in the form of that
level and knowing its advised TM: in a free slot, else in place of its weakest move (a status move first), so the best
attacks stay. An advised starter is the starter the player picked. The rest is sampled, with no second Pokémon of an
advised one's line. Every other boss, the rematches too, has the sampled team (the League's with two or three
guardians and legendaries). `--advice off` ignores the mentor, `both` fights each sampled team both ways,
`--after-loss` adds the Gym TM the mentor hands over after a loss; the `advice` column of the CSV says which.

| Script | What |
|---|---|
| `sim.py` | run fights: `uv run agents/sim/sim.py -j 4 --bosses ROXANNE_1 --types FIRE` |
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
