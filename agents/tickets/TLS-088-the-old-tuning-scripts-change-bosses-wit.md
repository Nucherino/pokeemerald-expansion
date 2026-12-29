---
id: TLS-088
team: tools
title: The old tuning scripts change bosses with no question asked: they write only with an explicit yes
status: approved
needs_owner: no
size: normal
seen: 1
found_by: orchestrator, Dec 29 (audit K2)
evidence: agents/results/architecture-audit.md, K2
tokens: 0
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
