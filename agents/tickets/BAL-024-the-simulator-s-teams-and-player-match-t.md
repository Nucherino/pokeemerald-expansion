---
id: BAL-024
team: balance
title: The simulator's teams and player match the real games, early and late
status: approved
needs_owner: no
size: hard
seen: 1
found_by: owner
evidence: agents/results/sim_r5b.md against agents/results/bosses_r5b.md: Gyms 1-3 read 82-93% (real 66-74%), Juan 28% (real 75%), the League 43-63% (real 83-96%)
tokens: 0
---

## What

The owner (Dec 28): "Make the sim more closely aligned with the actual player runs both early and late game, maintain
columns for both with and without the advice."

The simulator at round 5's levels (`agents/results/sim_r5b.md`, 26,100 fights) against the 54 real games of round 5
(`agents/results/bosses_r5b.md`, first try): too high early (Roxanne 93% with advice and 84% without, real 66%; Brawly
87/76, real 66), close in the middle (Flannery 61/47, real 53; Tate and Liza 69/55, real 74), far too low late (Juan
28/16, real 75; Sidney 63, real 83; Phoebe 60, real 94; Glacia 56, real 96; Drake 60, real 88; Wallace 43, real 90;
rival at Ever Grande 49, real 92; Wally on Victory Road 71, real 92). Mean levels are not the cause: the simulator's
level and the real teams' average agree within half a level at every boss.

Seen so far (orchestrator, from `bosses_r5b.csv` and `sim_r5b_*.csv`):
- the real team has an ace: its top Pokémon is 1.9 levels over its average at Roxanne, 3.6 at Juan, 4.8 at Wallace; the
  simulator's six are level (`shape` even);
- a quarter of the sampled teams have `random` movesets and win 40% late (56 to 59% the other styles); half hold no
  items and win 44% late (59% with);
- the simulator fields item evolutions from level 10 (a Ninetales against Roxanne); the real teams there were Vulpix,
  Growlithe, Metapod; 32% of the real picks at Roxanne and 24% at Juan are species the simulator never sampled for that
  type and boss (many middle stages late: Roselia, Gloom, Dusclops, Nuzleaf; and Megas at Juan);
- friendship (`docs/DESIGN.md`: at 255 a critical hit every other attack, hang on, dodge; nearly every game reaches it
  before the League): the simulator's teams have none;
- effort values: unknown in the simulator's teams (look); the real teams earned theirs over some 600 battles;
- the simulator's player has two to four healing items and no Revive; the real players use their whole bag;
- how often the real players followed the mentor (his Pokémon in the party at the Gym) is not measured yet: it says where
  between the two advice columns the real rate should sit.


## Proposed change

No fudge factor: every change makes the simulator's team or player like what was measured in the real games.

1. **Measure the real teams.** A script `agents/sim/real_teams.py TAG` that reads the round's saved games from the
   machines' branches (`origin/claude/TAG-*`: `agents/saved_runs/RUN/battles.csv`, `journal.md`, `game.sav`, the way
   `agents/players/bosses.py` finds them) and writes `agents/results/real_teams_TAG.md` and a CSV the simulator can
   read. For each boss (first try): the party's size, its levels by slot against its average, the share of unevolved,
   middle and final stages, of Megas, trial guardians and legendaries, and the share of teams that hold at least one of
   the mentor's Pokémon for that Gym (`app/src/monotype/data/gym_advice.h`). From the final save of each finished game
   (the party at the Hall of Fame): effort values, friendship, held items, the kinds of moves (same type, coverage,
   status), and the healing items left in the bag. Effort values and friendship earlier in the game: estimate from the
   number of battles before each boss (`battles.csv`) and say it is an estimate.
2. **Make the simulator's teams like them**, in `app/src/monotype/sim.c`, the player-team builder in
   `app/src/monotype/teams.c` and `agents/sim/sim.py`: the level shape, effort values, friendship, held items, the mix
   of moveset styles, stages of evolution no earlier than the real players had them, Megas, guardians and legendaries
   from where the real teams have them, the healing a real player brings. The numbers come from the file of step 1
   (or a table generated from it by a script in `app/dev_scripts/`), not typed by hand. The rival's and Wally's own
   teams in the game are built by the same builder: they must not change (a unit test in `tests/unit/monotype.c`, or
   `agents/sim/boss_teams.py` unchanged for three types, says so). Keep `--advice on|off|both` and the `advice` column.
   The player's skill (`MONOTYPE_SIM_SKILL_*`) is the one setting that may be chosen by fit, once, and said.
3. **Validate.** Run the simulator on this machine (`-j 4`, `--advice both`, `--levels agents/results/levels_r5b.csv`,
   the 21 bosses of `sim_r5b.md`, all 18 types, a small `-n`; it resumes; never rebuild while it runs) and write
   `agents/results/sim_fit_r5b.md`: boss, real first try, simulator with and without advice now, and before
   (`sim_r5b_*.csv`); the mean gap early (Gyms 1-3), middle and late; and how the types rank in the simulator against
   the real games. Wanted: at every boss the real rate lies between the two columns or within about 10 points of the
   nearer one (a boss without advice: within about 10 points), early and late. At most two rounds of change and
   validation; what still does not fit is reported with the likeliest cause, not forced.
4. Documents in the same commit: `agents/sim/README.md` ("The player's team"), `docs/DESIGN.md` (the friendship
   sentence and the testing section's line on the simulator), `docs/WORKFLOWS.md` if a command changes.

Checks: `make -j4`, `make check -j4 TESTS=Monotype`, `python3 agents/sim/check_sets.py`, `python3 tests/docs_check.py`.
Not this ticket: any level, team or move of a boss (the owner gives new bands first); the 18-machine run (the
orchestrator starts it after review).


## Log
