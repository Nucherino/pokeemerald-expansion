---
id: TLS-088
team: tools
owner_team: engineering
title: The old tuning scripts change bosses with no question asked: they write only with an explicit yes
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator, Dec 29 (audit K2)
evidence: agents/results/architecture-audit.md, K2
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 891145
---

## What
Six scripts in `agents/sim/` rewrite boss teams or levels in the game's data as soon as they are run, and two of
them then rebuild the ROM: `gym_round.py`, `gym_level.py`, `rival_shift.py`, `floor.py`, `tune_loop.sh`,
`overnight.sh`. `agents/sim/README.md` (the table near line 158) and `docs/WORKFLOWS.md` (near line 165) list them
as ordinary commands. Five of the six aim at targets older than the owner's 27 bands. The standing rule
(`docs/HANDOFF.md`): nothing about a boss changes without the owner's yes. A session or a team lead that follows the
documents could change the game by running one line.


## Proposed change
- Each of the four Python scripts writes nothing unless it is given `--owner-yes`. Without it, it does all its
  reading and working out, prints what it would write (the files, and a short summary of the changes), says in one
  line that nothing was written and why, and ends with exit code 2. With it, it behaves exactly as today.
- The two shell scripts refuse at their first line unless `OWNER_YES=1` is set (they loop unattended and rebuild);
  with it, they pass `--owner-yes` on to the Python scripts. Nothing else about them changes.
- A test that needs no emulator and no build: for each Python script, run it without the switch on real inputs the
  repository holds, and assert that no tracked file changed and the exit code is 2. For the two shell scripts,
  assert that they refuse without the variable and start nothing. Put it where the simulator's other plain tests
  can find it and name its command in `agents/sim/README.md`.
- Documents in the same commit: `agents/sim/README.md` and `docs/WORKFLOWS.md` say that these are the tuning
  scripts from before the 27 bands, that the method in use is `agents/sim/calibration/`, and that they write only
  with the switch after the owner's yes. `agents/teams/balance.md` is left alone (it is rewritten in a later step).
- Do not touch `agents/sim/sim.py` or `agents/sim/real_teams.py`: their bytes are part of the simulator's hash.


## Log
- coder, Dec 29: cause: the six tuning scripts from before the 27 bands wrote boss data as soon as they were run. Changed: the four Python scripts write only with `--owner-yes` (the shared part is `agents/sim/owner_yes.py`; without it they say what they would write, write nothing and end with 2); `tune_loop.sh` and `overnight.sh` start nothing without `OWNER_YES=1` and pass the switch on; new test `agents/sim/calibration/tests/test_tuning_guard.py`; `agents/sim/README.md` and `docs/WORKFLOWS.md` say so. With the switch each script gave the same output and files as before (old against new on scratch copies).
- reviewer (an agent that did not build it), Dec 29: accepted. The new test fails without the change (12 failures). One weakness found: the test's with-the-switch half read the live boss data and would fail after an approved balance change. A second coder made it read made-up data; it fails when the guard is broken on purpose.
- orchestrator, Dec 29: read the change; on the built checkout the folder's 46 tests pass, each Python script without the switch ends with 2 and leaves `git status` clean, both shell scripts refuse. Not run: the two shell loops with `OWNER_YES=1` (they simulate and rebuild; the reviewer ran them against stand-ins). `agents/teams/balance.md` still names the scripts without the switch: it is rewritten in the plan's step 2.3. Tokens: a third of the 1,039,308 that the three tickets of this batch used together (eight agents; not recorded per agent).
- Dec 29, orchestrator: `tokens` corrected. The first number was a third of the batch's total as the workflow tool gave it, which is not what the allowance counts. Now: this ticket's own agents (builder, reviewer, fixer), weighted input 1, cache write 1.25, cache read 0.1, output 5, by `agents/orchestrator/agent_cost.py` (TLS-093).
