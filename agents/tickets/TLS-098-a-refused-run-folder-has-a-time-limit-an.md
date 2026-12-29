---
id: TLS-098
team: tools
title: A refused run folder has a time limit and a failure state; no job retries without end
status: open
needs_owner: no
size: normal
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
tokens: 0
---

## What
After TLS-090 a start on a folder in use is refused at once, but a job that is refused may ask again for ever: the simulator's worker catches the refusal and starts again (the file is part of the experiment hash and must not change). The owner asked for a defined time limit and a failure state.

## Proposed change
The refusal itself gets the limit, in `agents/mcp/mcp_server.py`, which is not hashed: each refused start of a name is counted in a small file beside the lock; after the limit (a number of refusals or a span of time, both named in the file) the server writes a failure record for the run and ends the asking process with its own exit code, so a loop around it cannot go on. A start that succeeds clears the count.

## Accepted when
- A second job on a folder in use is refused; when it keeps asking, it ends with the named exit code within the limit, and a failure record says which run, who held it and since when.
- The holder is never touched. A start that succeeds clears the count.
- `agents/sim/sim.py` and `agents/sim/real_teams.py` are byte for byte unchanged; the experiment hash of a stored round is recomputed and equal.
- Tests without an emulator in `tests/tools_check.py`; `tests/play/check_server.py` still passes.

## Paths
`agents/mcp/mcp_server.py`, `tests/tools_check.py`, `tests/play/check_server.py`, `docs/WORKFLOWS.md`, `agents/README.md`

## Log
