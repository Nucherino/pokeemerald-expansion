---
id: TLS-098
team: tools
owner_team: engineering
title: A refused run folder has a time limit and a failure state; no job retries without end
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: 2026-12-29: Make sure the run-folder lock system has a defined timeout and failure state. A conflicting job must not retry indefinitely.
size: normal
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
depends_on: -
paths: `agents/mcp/mcp_server.py`, `tests/tools_check.py`, `tests/play/check_server.py`, `docs/WORKFLOWS.md`, `agents/README.md`
assignee: orchestrator
reviewer: code-reviewer
tests: tests/tools_check.py (RefusedStart); tests/play/check_server.py with a real emulator
tokens: 275789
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

## Decided
2026-12-30: complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.

## Log
- Dec 29, orchestrator (built it): the limit is in `agents/mcp/mcp_server.py`, which is not part of the experiment hash: a start waits 10 s and is refused; the third refusal in a row, or one 60 s after the first, raises `RunFolderGivenUp`, writes one line to `agents/runs/refused.jsonl` and refuses every later start of that name at once while the folder is in use. It is not a `ToolError` on purpose: the simulator's worker starts again on every `ToolError` and `OSError`, so only another kind of error ends it; the simulator then ends with its fights reported missing and a failure. The start tool turns it into a `ToolError` so that a player's server goes on. A start that succeeds clears the count. Five tests in `tests/tools_check.py`, one of them the simulator's own loop: all fail on the old server. `tests/play/check_server.py` passes. Checked in place of the ticket's line on recomputing a stored hash (a stored round's hash holds the emulator binary of its machine, which cannot be had here): `sim.py`, `real_teams.py` and everything under `app/` are unchanged since the audit's commit, and the evidence check passes. Not tried: a real second simulator on this machine. Waits for the reviewer of the batch.
- Dec 29, reviewer: accept with fixes. Must fix: the sentence that the simulator then ends with its fights missing is false in general (tried with the simulator's own worker and a stand-in fight: one refused worker ended, the other three fought everything); the ticket's lines on an exit code, on since when the holder held the folder and on a count kept in a file were not met, and a job that is started again got three new tries. Should fix: an old refusal never aged, so a second one much later gave up at once. Note: a second simulator run that is wholly refused now reaches its end and writes its summary.
- Dec 29, orchestrator: fixed: the count is kept beside the folder (a job started again goes on counting; a name that is given up is refused at once to every process while the folder is in use); the lock file names its holder and since when, and the failure line carries both; `RunFolderGivenUp` is a `SystemExit` with code 75, so a script ends with it and a worker's thread ends with the reason on stderr; a refusal older than ten minutes is forgotten; the holder's own next start does not end the others' count. The documents now say what the simulator does (one refused worker ends, the others fight its share; MISSING only when all are refused; the summary is still written). Nine tests in `tests/tools_check.py`, one with four threads; `tests/play/check_server.py` has a new case with a real emulator and two servers (the third refusal gives up, the fourth is at once, one failure line, the server goes on) and passes. Not limited, and said so: how often someone starts a process that asks once. The commit message of the first version says more than is true about the simulator; this log corrects it.
- Dec 29, reviewer (second look): accept with fixes. Closed: the false sentence, the exit code, the holder and since when, the count on disk, forgetting. Should fix: eight jobs refused at the same moment lost count (the record was read and written without a lock, tried four times: it ended at one try each time); the documents said a script ends with code 75 where that holds only once the name is given up; a count that cannot be written raised an error the simulator's loop would catch without end; when the only job refused was the holder itself its count outlived its own next start; a damaged record raised an error.
- Dec 29, orchestrator: fixed: the count is read and written under a lock of its own and replaced whole; a damaged or missing record is a new count; a count that cannot be written is given up at the first refusal; the count ends on a successful start unless the starter is the holder that other jobs were refused by; the document says when code 75 comes. Four more tests (eleven in all; eight threads refused at once count to eight with one failure line). `tests/play/check_server.py` passes with a real emulator.
- 2026-12-29, the orchestrator: the owner's yes of 2026-12-29 recorded: "Make sure the run-folder lock system has a defined timeout and failure state. A conflicting job must not retry indefinitely."
- 2026-12-29, the orchestrator: priority set to 'high' (it was 'unknown').
- 2026-12-29, the orchestrator: assignee set to 'orchestrator' (it was 'unknown').
- 2026-12-29, the orchestrator: reviewer set to 'code-reviewer' (it was 'unknown').
- 2026-12-29, the orchestrator: tests set to 'tests/tools_check.py (RefusedStart); tests/play/check_server.py with a real emulator' (it was 'unknown').
- 2026-12-29, the orchestrator: depends_on set to '-' (it was 'unknown').
- 2026-12-29, orchestrator: Second review of the batch: the test of eight refusals at once caught a missing guard only 3 times in 5. It now holds each job up between its read and its write of the count, and fails every time without the guard (5 of 5, tried with the guard taken away in memory).
- 2026-12-30, orchestrator: Fourth look (the reviewer of the queue's batch, Dec 30, on the ticket as it stands): accept. With the lock on the count taken out the eight-refusals test failed 10 of 10 runs, with it 0 of 10. Kept on purpose and said: a refusal older than 600 seconds is forgotten, so a job that asks less often than that is never given up.
- 2026-12-30, orchestrator: review to complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
