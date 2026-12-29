---
id: BAL-029
team: balance
owner_team: balance
title: Simulator: the five levers as what-if switches of a controlled fight, and named profiles
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: orchestrator
evidence: the owner's calibration brief, Dec 28 (levers, sensitivity, profiles); first controlled pass: advice moves a neutral team 5 points where the bands ask for 25
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 417363
---

## What
The first controlled pass (290,000 fights, config `d2097c391be5`, on the branches `origin/claude/ctl-<type>` as
`agents/results/sim_ctl_TYPE.csv`) says where the game stands against the owner's 27 bands
(`agents/sim/calibration/targets.json`). The owner's brief then asks for five difficulty levers to be **tested one at a
time and then together, by measured fights**, before any boss is changed: (1) what can be caught by then, (2) the
mentor's advice and the TMs, (3) how the boss's team is built, (4) how the boss plays, (5) how levels come. The simulator
can only fight the game as it is. This ticket gives a controlled fight what-if switches for levers 1 to 4, so a variant
is measured without a branch and a ROM for each idea. Lever 5 is the level step and exists (`--delta`, `--offsets`).

Nothing about the real game changes here: no boss, wild list, advice table, experience or AI setting. With no switch
set a fight must be the fight it is today.

The owner's limits bind every switch: nothing hidden. No lowered player stats, no changed accuracy, no forced critical
hits, no fight decided beforehand, no rubber-banding. A switch stands for something the game could openly do (other
Pokémon in the grass, other advice, another boss team, a boss that plays better or worse). The healing before the rival
and Wally stays as it is.

## Proposed change
In `agents/sim/sim.py`, `app/src/monotype/sim.c`, `app/include/monotype_sim.h`, `teams.c` where needed (the game's own
battle engine stays the only thing that fights).

1. **`--lever NAME=VALUE …`** (controlled mode only). Read the code first and say in the README exactly what each one
   does; where the game has no such thing for a boss (the rival has no soft pair), the fight is recorded as
   `impossible`, never invented. The set, each with the game as it is as its neutral value:
   - Lever 1, what could be caught: `catch=N`: the team's own Pokémon are drawn from what its type can have N badges
     later (+) or earlier (−) than at this boss.
   - Lever 2, advice and TMs: `advised=N` (full advice gives at most N advised Pokémon), `advised_tm=0` (the advised
     Pokémon come without their advised TM), `tms=N` (the TMs the player could have N badges later or earlier).
   - Lever 3, the boss's team: `boss_spread=N` (its other Pokémon N levels nearer to (+) or further below (−) the ace;
     the ace keeps its level, so the level step keeps its meaning), `boss_size=-N` (without its N lowest Pokémon, never
     the ace), `boss_items=0` (no held items), `boss_relief=0` (the team it fields against a type it does not ease for:
     no level relief, no swaps, no softer moves), `boss_pair=0|1|2` (which spare pair fills the first two slots).
   - Lever 4, how the boss plays: `boss_ai=NAME`, a few named sets in one table: `as_is`, one plainer, one sharper
     (list in the README which flags each boss has today and what the two sets add or take).
   If one of these turns out not to be cheap or not to mean anything in this game, say so and leave it out rather than
   bend it; if the code offers a better switch for the same lever, add it and say why.
2. **Columns.** `levers`: the switches of the fight as `name=value` sorted by name and joined by a space, empty for the
   game as it is; `profile`: the profile's name or empty. The switches are part of the settings and so of `config`. A
   variant goes to its own `--out` (a CSV holds one config).
3. **Matched to the base run.** The same `pair` and `--seed` under a switch start from the same shape, the same draws
   and the same battle seed as without it, so the difference is the switch. A switch may only change what it names.
4. **The base run must still stand.** Fight again, on the new build with no switch, 300 or more rows spread over
   bosses, types, advice and steps of the first pass (take them from `origin/claude/ctl-*`): outcome, turns and the HP
   columns must be the same row for row, although `config` differs (new ROM, new script). If they are not, find why
   before anything else: the 290,000 fights are the "before" of every lever test. Report the count that differ.
5. **Named profiles.** `agents/sim/calibration/profiles/NAME.json`: `{"name", "about", "levers": {…}, "per_boss":
   {"BOSS": {…}}}` (`per_boss` overrides for that boss). `sim.py --profile NAME`; `baseline.json` has no switch. One
   profile for each single switch value worth a first look (about a dozen), so a lever run is one short command. The
   saved JSON beside a CSV keeps the profile and the switches; `--config` fights it again.
6. Tests in `tests/unit/monotype.c`: each switch changes what it names and nothing else (each fails without its
   change); a fight with every switch neutral builds the same two teams as before. A short real run of every profile
   (one Gym, one rival, one League fight, a few types) read by `agents/sim/calibration/report.py` without a fault.
7. `agents/sim/README.md` ("The controlled mode": the switches, the profiles), `docs/WORKFLOWS.md` ("Balance").

Not in this ticket: the lever reports (BAL-030 reads the `levers` and `profile` columns as written in point 2), any
recommendation, any change to the game. Speed: the first pass ran 140 to 160 fights a minute on four cores; a switch
must not cost a rebuild or a restart for each fight.

## Log
- Dec 29: stopped at point 4, before any build with the switches. On plain `dev` (ee808a88cd, ROM `5ddf70e38102`) 378
  rows of the first pass were fought again, one for each of 21 bosses and 18 types (364 fights, 14 `impossible`), advice
  and step at random: the teams, levels and seeds are the same in all; outcome, turns or HP differ in 7. Example:
  ELECTRIC-WINONA_1-2, `none`, step 0: won in 21 turns with 9% left, now lost in 16 with 85% of the foe's left. The other
  six won both times with other turns or HP. The new ROM gives the same 7 results in three runs, and the rows fought
  again at 1 step a frame agree too: not chance, not frame timing. Not separated: the ROM or the emulator, whose
  sha1 is another here (`8e9de1f3`, first pass `531515e2`). To tell: build bb14ed4e6a and fight the 7 rows on this emulator.
- The switches' game code is on `claude/BAL-029` as a draft: never compiled, no test, nothing of it in `sim.py` yet.
- Dec 29, later: the cause is the ROM, not the emulator. The old ROM (bb14ed4e6a), built here, has the first pass's sha1 and fights 8 of 8 rows
  as it did, on this emulator. The game seeds a trainer's Pokémon with a checksum of `struct Trainer` (`GeneratePartySeed`,
  `app/src/trainer_util.c`), which holds the team's address: any build that moves data gives the Leaders, admins and the League
  other personalities, so other genders. Proof: the switch build with the old build's checksums put in (never committed) fights all
  378 rows as the first pass did, every column but `frames`. Base code, so not changed; the real game has it too (a boss's genders can change
  from release to release). A fix would be a checksum without the pointer; it re-rolls every such trainer once.
- Point 4 as the orchestrator changed it: a lever is read against its own base on the same build and emulator. Switch build
  (ROM `855c0001fbd9`) without a switch, 378 rows: teams, levels and seeds the same in all; results moved in 8 against the first pass
  (one other winner), in 6 against plain `dev` (none). The same run twice: the same rows. All 16 profiles twice, 108 fights each: the same.
- Built: 11 switches (`tm_moves` is an extra: real teams have few TM moves, so `tms` moves little), 16 profiles, the two
  columns, 7 tests. 19 breaks of the code, one at a time, each failed a test. The call in `battle_ai_main.c` is covered only by real fights.
- Also: a fight whose emulator died was missing from the CSV with no loud word. It is fought again now, and a run short of rows ends with an error
  (tried by killing one emulator: 720 of 720, the same rows as undisturbed).
- Checks: Monotype tests 151 of 151; `make check` 5827 passed, none failed (18 known failing, 18 assumptions, 393 to do, 9 expected);
  smoke 55 of 55; docs_check, check_sets and the calibration tests (26) clean. Speed 134 to 178 fights a minute with a
  switch, base 145 to 149. Not run: the story check.
- For BAL-030: `report.py` counts a base and a variant given together as one set of fights; it does not look at `levers`.
