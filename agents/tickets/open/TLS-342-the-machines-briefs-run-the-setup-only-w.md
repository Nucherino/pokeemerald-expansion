---
id: TLS-342
team: tools
owner_team: engineering
title: The machines' briefs run the setup only when the emulator's folder is missing, so an old build stays
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: coder-77
evidence: agents/orchestrator/CHECKER.md, agents/orchestrator/WORKER.md, agents/players/fleet_machine.md and agents/sim/calibration/MACHINE.md each say to run agents/mcp/setup.sh 'if agents/mcp/mgba/ is missing'. After TLS-336 the setup is safe to run every time and replaces a build that is not the pinned one; the briefs should say 'run it' without the condition. MACHINE.md is watched by the evidence check (an ALLOWED line exists for it). fleet_machine.md also says tool fixes come from master, which is older than the two-branch rule; master still holds the dead download link until dev goes to master.
depends_on: -
paths: -
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What


## Expected outcome


## Proposed change


## Accepted when


## Decided


## Log
