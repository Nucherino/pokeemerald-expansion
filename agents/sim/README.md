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
