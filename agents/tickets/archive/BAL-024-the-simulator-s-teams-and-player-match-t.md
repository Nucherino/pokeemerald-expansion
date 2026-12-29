---
id: BAL-024
team: balance
owner_team: balance
title: The simulator's teams and player match the real games, early and late
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: owner
evidence: agents/results/sim_r5b.md against agents/results/bosses_r5b.md: Gyms 1-3 read 82-93% (real 66-74%), Juan 28% (real 75%), the League 43-63% (real 83-96%)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 1102000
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

- **Dec 28, measured** (`agents/sim/real_teams.py`, `agents/results/real_teams_r5b.md`). The sessions hold the movesets, held items
  and bags, and git holds about ten saves a game, so nothing had to be guessed from battle counts. What the old simulator had wrong:
  movesets twice as strong early (sampled from all TMs on sale; the real ones are level-up moves plus 0.1 TM a Pokémon at Roxanne,
  0.6 in the League); no effort values (real: 455 to 465 of 510 in the League) and no friendship (255 on 57% of the Pokémon at Juan,
  40 to 44% in the League); every evolution by item done (real: none to 7% before Juan, a third after); legendaries 1.75 a League team
  (real 0.2); six held items on half the teams (real: the Mega Stone from Juan on, next to nothing before); three healing items
  (72% of the real fights were left to the tool's `auto`, which uses none).
- **Replay** (`sim.py --replay`, `agents/results/sim_replay_r5b.csv`): the simulator's average hands with the real games' own teams,
  one fight each, simulator / real: Roxanne 58/65, Brawly 58/66, Wattson 72/75, Flannery 69/54, Norman 72/61, Winona 73/76, Tate and
  Liza 85/74, Juan 67/76, Sidney 87/83, Phoebe 90/94, Glacia 87/96, Drake 88/88, Wallace 88/90. The player's skill is left as it was.
- **HP at the start** (measured after the first simulated fights won 61% on Route 110, real 31%): the rival there was met on the road at
  79% HP, 49 of 54 teams worn; Wally on Victory Road at 93% (27 of 53), Archie at 86%, Tate and Liza 95%, Route 103 94%, everyone else
  97 to 100%. Route 119 was first reported at 72%: wrong, that is the HP before the game heals the party by script there
  (`Route119_EventScript_RivalHealsParty`); on the battle's own screen it is full. The script now checks every fight against that
  screen. No Gym has such a heal. The owner had the game heal the party before every fight with the rival and Wally, so the simulator
  fights those, and the League after Sidney, at full HP (`HEALED` in `sim.py`); a gap to the measured games on Route 110 is expected.
- **The replays done** (`sim_replay_r5b.csv`, 1,043 fights, 15 to 54 a boss; the rival, Wally and the League after Sidney at full HP). Simulator / real in the
  same games: Roxanne 63/65, Brawly 60/66, Wattson 72/75, Flannery 67/54, Norman 72/61, Winona 73/76, Tate and Liza 81/74, Juan 67/76, Sidney 87/83,
  Phoebe 90/94, Glacia 87/96, Drake 90/88, Wallace 90/90, Route 103 89/78, Rustboro 76/64, Mauville 49/55, Route 119 94/98, Lilycove 67/60,
  Victory Road 98/92, Ever Grande 90/92. Route 110: 37% at the HP those teams really had and 55% at full HP (real 29%), so the healing the owner
  asked for is worth about 18 points there.
- **Checks**: `make check -j4 TESTS=Monotype` 137 of 137; `boss_teams.py` the same before and after for three types and eleven fights;
  `check_sets.py`, `tests/docs_check.py`.
- **The fit** (`agents/results/sim_fit_r5b.md`; all 18 types, 33,300 fights, `sim_r5t_*.csv`; Rock's and Steel's files joined from their machine and
  two helpers each). Mean gap to the real first tries, as played: early 6 points, middle 8, late 5, before 10, 7 and 37. Made by
  `python3 agents/sim/fit.py r5b agents/results/sim_r5t_*.csv --before agents/results/sim_r5b_*.csv --replay agents/results/sim_replay_r5b.csv`.
- **Brawly** reads 12 points low (54 as played, real 67; when 15 types were in: 50 and 64 over their 45 games, the figures below). The simulated and the real teams there are alike in
  size (4.0 and 4.0), level (15.4 both), base stats (322 and 324), stages, best attack (54 and 53) and Pokémon with an attack that hurts Fighting (30 and
  29%), so no part of the team explains it; the real teams replayed win 60. Likeliest chance: 45 games are good to 7 points, and one boss in twenty is
  two of those off. Not tuned.
- **Not settled**: the order of the types. The real rates differ by no more than chance (5 points, chance gives 6), so round 5 cannot say
  whether the simulator ranks the types well.
- **Known small error in the machines' files**: 0.9% of their fights were shaped on 7 Gym and Sidney games whose HP was corrected afterwards; without them no
  rate moves by more than a point, so they are left in.
