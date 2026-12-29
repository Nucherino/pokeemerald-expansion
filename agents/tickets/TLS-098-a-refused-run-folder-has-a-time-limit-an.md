---
id: TLS-098
team: tools
title: A refused run folder has a time limit and a failure state; no job retries without end
status: review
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
- Dec 29, orchestrator (built it): the limit is in `agents/mcp/mcp_server.py`, which is not part of the experiment hash: a start waits 10 s and is refused; the third refusal in a row, or one 60 s after the first, raises `RunFolderGivenUp`, writes one line to `agents/runs/refused.jsonl` and refuses every later start of that name at once while the folder is in use. It is not a `ToolError` on purpose: the simulator's worker starts again on every `ToolError` and `OSError`, so only another kind of error ends it; the simulator then ends with its fights reported missing and a failure. The start tool turns it into a `ToolError` so that a player's server goes on. A start that succeeds clears the count. Five tests in `tests/tools_check.py`, one of them the simulator's own loop: all fail on the old server. `tests/play/check_server.py` passes. Checked in place of the ticket's line on recomputing a stored hash (a stored round's hash holds the emulator binary of its machine, which cannot be had here): `sim.py`, `real_teams.py` and everything under `app/` are unchanged since the audit's commit, and the evidence check passes. Not tried: a real second simulator on this machine. Waits for the reviewer of the batch.
