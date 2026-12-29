---
id: TLS-096
team: tools
title: Left by the last check: a start that fails leaves its emulator running, and DOC-003's script changes have no tests
status: building
needs_owner: no
size: normal
seen: 1
found_by: the checker of the phase's report, Dec 29 (an agent that built and reviewed none of it)
evidence: agents/mcp/mcp_server.py open_emulator(); tests/tools_check.py has no case for bosses.py, moves.py, grind.py without a tag or screens.py without its saved game
tokens: 0
---

## What
Two things the last independent check found.

(a) After TLS-090, a start that fails once mGBA is up leaves that mGBA running. In `open_emulator()`
(`agents/mcp/mcp_server.py`) the process is started, then the harness is connected, `ping` is sent and the layout is
checked; when one of these raises, `launch()` gives the folder's lock up but nobody ends the process. If that mGBA
hangs (it does not notice the dropped connection), the next start of the same name is refused after 10 s ("process N
is still playing"), where before TLS-090 it started fresh; the simulator would then ask again without end. Shown with
a stand-in for mGBA, not with a real one. Also, the text of `claim_folder()` says the lock is held "in the moments
of a restart too": true only inside `launch()`. A caller that closes and then starts again (the simulator every 150
fights, the story check's retry) gives the folder up in between.

(b) The directive asks for a regression test for each fix. DOC-003 changed what four scripts do and added no test:
`agents/players/bosses.py` and `agents/players/moves.py` without a tag, and `agents/players/grind.py` without `TAG`,
now end with their usage text in place of reading an old round; `tests/play/screens.py` stops with a message when
the saved game it is given is not there.


## Proposed change
(a) A start that fails after the process exists ends that process (kill, then wait) before the error goes on, and
only then gives the lock up, so the name is free at once. Nothing else about a start changes: not the order, not the
messages, not what a good start returns. `claim_folder()`'s text says what the lock really covers.
(b) Tests only; none of the four scripts is changed.

## Accepted when
- (a) A test with a stand-in program in place of mGBA, no real emulator: a start whose emulator comes up but never
  answers (or answers wrongly) raises, leaves no process that names the folder's `game.gba`, and the next start of
  the same name is not refused for a folder in use. It fails without the change. Put it where it can run without the
  emulator's packages if you can (`tests/tools_check.py`); if `mcp_server` cannot be loaded there, say why and put it
  in `tests/play/check_server.py`.
- (b) Tests in `tests/tools_check.py`: `bosses.py` and `moves.py` without a tag, `grind.py` without `TAG` and with an
  option, each end with a failure and their usage text, and read nothing; `screens.py` with a run that is not in
  `agents/saved_runs` ends with 2 and names the run, before it starts anything. Say for each whether it would have
  failed before DOC-003 (commit `3d6597943d`; its parent is `9dfc06423c`).
- `python3 tests/tools_check.py`, `python3 tests/docs_check.py`, `python3 tests/evidence_check.py` pass;
  `uv run tests/play/check_server.py` passes (you may run this one emulator check, alone, once at the end).
- `tests/README.md` agrees with what `tools_check.py` now covers, in a sentence at most.

## Paths
`agents/mcp/mcp_server.py` (`launch()`, `open_emulator()`, `claim_folder()` only), `tests/tools_check.py`,
`tests/play/check_server.py` (only if the test of (a) must live there), `tests/README.md`.

Never touch `agents/players/`, `tests/play/screens.py`, `agents/sim/`, `agents/mcp/harness.lua`, `agents/mcp/saves/`,
`agents/saved_runs/`, `agents/results/`, `app/`, `.claude/`, `CLAUDE.md`, `docs/HANDOFF.md`, the tickets or the board.


## Log
