---
id: TLS-279
team: tools
owner_team: engineering
title: The simulator's fingerprint of a fight leaves out the program that steers the emulator
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: what the tracing of the audits' findings left over
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F6 (confirmed in part); the tracing of Dec 31; `agents/sim/sim.py`, `settings_of()`: the hash is of the mode, seed, skill, switches, the ROM, the save file, the team shapes, the emulator program and the two scripts `sim.py` and `real_teams.py`. It imports `agents/mcp/mcp_server.py`, which starts the emulator with `agents/mcp/harness.lua`; neither is in it. Neither file was changed during the audit (`git log d5928b57..a5f4a654`: no commit)
depends_on: -
paths: agents/sim/sim.py, agents/sim/README.md
assignee: -
reviewer: -
tests: python3 -m unittest discover -s agents/sim/tests
tokens: 0
---

## What
Rows of fights are added up when their fingerprint (`config`) is the same, and kept apart when it is another. Two
files through which the simulator starts and steers the emulator are not in it. The players' tools change the same
two files. After such a change the fingerprint stays as it was, so fights made before and after it would be added
up as equal, whether or not the change alters a fight.

## Expected outcome
A change of the program that steers the emulator gives the fights made with it another fingerprint.

## Proposed change
`settings_of()` takes the two files' hashes beside those of the two scripts. The file `sim.py` changes with it, and
its own hash is part of every fingerprint, so this waits for the owner and belongs into the same change as TLS-136.

## Accepted when
- With one byte changed in either file, the settings file of a run names another configuration; with nothing
  changed, the same one.
- The simulator's guide says what the fingerprint covers.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-br.md.
