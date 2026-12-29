---
id: BAL-034
team: balance
owner_team: balance
title: Put the second combined measurement into the game: 17 bosses, each its measured change
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: orchestrator
evidence: the owner, Dec 29: 'Go with your recommendation' (all 17 of combined_2 as measured, Drake's swapped for the others 2 levels nearer his ace)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 328428
---

## What

The owner chose one band for the rival, for Wally and for every boss from Flannery on (BAL-032, BAL-033), saw the
second combined measurement (`agents/sim/calibration/profiles/combined_2.json`, 65,880 fights,
`agents/results/lever_combined_2.csv.gz`) boss by boss and said yes to all of it, with Drake's change swapped for a
gentler one. Today these are simulator switches only (`agents/sim/README.md`, "The switches"; the code is
`app/src/monotype/sim.c`, `MonotypeSim_GetLevelSpread`, `MonotypeSim_ChangeFoes`, `MonotypeSim_ChangeAiFlags`). This
ticket makes them the game: with every switch at its default the new ROM must fight exactly what `combined_2`
fought (Drake: what `boss_spread=2` fought).

## Proposed change

Each boss's first fight gets what its switch did, **exactly as the switch code does it** (read the three functions
first; the orchestrator checks the result by fighting the same seeds on the new ROM and comparing fight by fight):

| Boss (first fight) | Switch measured | In the game |
|---|---|---|
| Roxanne, Winona, Tate and Liza | `boss_pair=0` | their own first two Pokémon against every type: no type faces a pair |
| Brawly; the rival on Route 110 (all his trainer ids) | `boss_ai=plain` | AI flags = (today's & (Ace Pokemon, Double Ace Pokemon)) + Check Bad Move |
| Wally on Victory Road (first fight), Sidney, Glacia | `boss_ai=sharp` | today's AI flags + Basic Trainer, Smart Switching, PP Stall Prevention, Weigh Ability Prediction |
| Flannery 2, Norman 1, Juan 2, Wallace 2, **Drake 2**, Winona 4, Tate and Liza 4, Phoebe 4, Glacia 4 | `boss_spread=N` | every Pokémon but the ace N levels nearer the ace, never above it |
| The rival on Route 119 (all ids) | `boss_size=-1 boss_spread=-2` | without his lowest Pokémon (of two alike the later one, never the ace); the others but the ace 2 levels down |
| The rival in Lilycove (all ids) | `boss_size=-1 boss_spread=-1` | the same, 1 level down |
| The rival at Ever Grande (all ids) | `boss_items=0` | his Pokémon hold nothing (no Mega Stone either) |

Not touched: the rival on Route 103 and in Rustboro, Wally in Mauville, Wattson, Maxie and Archie, the level shifts
by type (`sGymLevelShifts`, `sLeagueLevelShifts`, `sRivalLevelShifts`), the swaps (`sMonotypeSwaps`), Drake's and
everyone's level relief. Drake gets `boss_spread=2` and **not** `boss_relief=0` (that is what `combined_2.json` holds
for him; the owner took the gentler one).

Things to get right:

- The spread counts on the team a type really faces: the pairs and spares a boss lists after its own team in
  `trainers.party` must move with it (a Pokémon below the ace's level goes up by N, to the ace's level at most; the
  ace is the last of the highest). Order of the switch code: the spread is applied to the levels in
  `trainers.party` before the level shift by type; "one fewer" takes the lowest of the finished team.
- The rival has several trainer ids a fight (Brendan and May, three starters) and his team may be built in code
  (`app/src/monotype/teams.c`, `data/rivals.h`): find where his fight's team comes from and change it there. If
  "the lowest Pokémon" is not the same Pokémon for every type of player, do in the game what the switch does (drop
  the lowest of the finished team) and say so in the Log.
- A Gym Leader's rematch team shares its pairs with the first fight (`rematchId` in `sMonotypeBosses`). The
  rematches were not measured: keep them as they are today (their pairs, their levels, their AI). If the table
  cannot hold that without a change of its shape, give it the smallest one (a flag or a second row) and say so.
- Generated files are changed in their script (CLAUDE.md, rule 3): `agents/sim/gym_round.py` rewrites pair types,
  `floor.py` and `rival_shift.py` the shifts, `showcase/showcase_data.py` reads the bosses. Look at what writes
  `trainers.party`'s boss levels before editing by hand.
- The simulator's switches stay and now count from the new game (`boss_spread=0` is the new team). The profiles
  `combined_1` and `combined_2` are history: say so in their `about` and in `agents/sim/README.md`.

Tests (rule 5): in `tests/unit/monotype.c`, tests that fail without the change, at least: a Leader's others stand
N nearer (one Gym, one League), Roxanne leads with her own first two against a type that faced a pair, Brawly's AI
flags are the plain set and Sidney's hold the four sharp ones, the rival on Route 119 has one Pokémon fewer and at
Ever Grande holds nothing. Then `make -j4`, `make check -j4`, `uv run tests/play/smoke.py`,
`python3 agents/sim/check_sets.py`, `python3 tests/docs_check.py`, the showcase data
(`uv run showcase/showcase_data.py > showcase/data.js` if the bosses' levels are in it).

Documents in the same commit: `docs/DESIGN.md` (the bosses' levels, pairs and AI where it names them, and that the
changes are the owner's of Dec 29 with the measurement's name), `agents/sim/README.md`.

Do not run the story check (the orchestrator does) and do not run simulations beyond a few fights to see a switch's
default. Stop and report if a boss cannot be given exactly what its switch did.

## Log

2026-12-29, built on `claude/BAL-034`.
- Changed: levels in `trainers.party` (nine bosses, pairs and spares too); `.rematchPairsOnly` for Roxanne, Winona, Tate
  and Liza (`bosses.h`; `PickMonotypeBossParty` takes a `rematch` argument); `sMonotypeBossAis` applied in `GetAiFlags`
  (not in `trainers.party`: AI flags are in the checksum that draws a trainer's genders); `spread`, `fewer`, `bare` in
  `TeamStage` (`rivals.h`). The switches and the game share `MonotypeApplyBossAi` and `MonotypeDropLowestMon`.
- The rival's dropped Pokémon is the same place for every type of player (the others are all one level, so the later
  one): on Route 119 it is one he had on Route 110, and it is back in Lilycove, where the Route 119 catch is out.
- The same seeds: 102 fights (the 17 bosses; Fighting, Electric, Dark; full advice; delta -1; 2 each) on `45a7651c55`
  with the switches (Drake `boss_spread=2`) and on this build with none: every column alike but `levers`, `profile`,
  `config`, and `frames` in 5 rows. The rival was fought as Brendan with Mudkip only.
- Checks: `make -j4`; `make check -j4` 6270 total, 5832 passed, none failed (then a blank line removed, and the Monotype
  tests again: 156 of 156); `smoke.py` 55/55; `check_sets.py` silent; `docs_check.py` 0 missing; calibration `check.py`
  0 faults and its 42 tests; showcase data made again and equal. Story check not run. Showcase page not looked at.
- Not done, for the owner: 18 mentor lines and the rival's words at the League's door still say he has a MEGA STONE
  (`monotype_mentor_text.py`, `monotype_boss_text.py`; his Mega line in battle can no longer play). `showcase/index.html`
  still says the last fight has a Mega, and that the rival's lead is two levels above the rest (its level numbers are
  right). `gym_advice.h` was not made again: a rerun now changes 35 of its 144 rows (Roxanne, Flannery, Winona, Tate and
  Liza, Juan), and the measured teams followed the old ones.

2026-12-29, the orchestrator, after the owner's "Option B" (the rival at Ever Grande: one Pokémon fewer, he keeps his Mega).
- `rivals.h`: the Ever Grande row is `{8, 64, 6, 63, TRUE, .fewer = 1}`; `bare` is gone. `MonotypeDropLowestMon`
  never takes the Mega Stone's holder (nor the ace), for the game and for the simulator's `boss_size`.
- Text, from the scripts: the 18 mentor lines before the League and the rival's words at the door say five POKéMON
  (`monotype_mentor_text.py`, `monotype_boss_text.py`); `showcase/index.html` and its data say five.
- Tests: the rival's last team is five with at most one Mega Stone, and more than six types' rivals keep one; a team's
  dropped Pokémon is never the ace nor the stone's holder.
- Review: every C, script and document change read. Water's 3,660 fights on the coder's build were the measurement's
  fight for fight before Option B.
- The whole check set on the result: see `docs/HANDOFF.md`. The confirmation run on all 18 machines (65,880 rows,
  `agents/results/sim_bal034.csv.gz`, report `agents/results/calibration_bal034/`): 20 of 21 bosses fight for fight
  what was measured; the rival at Ever Grande 69.1 wins of 100 (the switch 70.9, before 54.4), a neutral type at his
  level 76 (the band 78 to 88).
- Not done, the owner's: `gym_advice.h` made again (35 of 144 rows would change); Phoebe's team.

- Dec 29, 15:15 UTC: story check 18 of 18 types clean on the build (Dark on its second run: the first reported the
  den "left in other colours", a fault of the check, which read the time of day's tint stepping between its two
  looks; the check now waits for the step, `back_in_same_colours`). Into `dev` and `master`. Done.
