---
id: TLS-090
team: tools
title: Starting an emulator deletes a run folder that another emulator is still using
status: approved
needs_owner: no
size: normal
seen: 1
found_by: orchestrator, Dec 29 (audit T1)
evidence: agents/results/architecture-audit.md, T1; agents/mcp/mcp_server.py launch()
tokens: 0
---

## What
`launch()` in `agents/mcp/mcp_server.py` (about lines 264 to 275) deletes `agents/runs/NAME` before it starts an
emulator there, "to start fresh". The names are fixed (`sim-N`, `story-TYPE`, `smoke-TYPE-N`, `check-play`,
`screens`, `anim-SIDE`, `boss-teams`), and every server process has its own list of emulators. So a second job of
the same kind in the same checkout deletes the folder of a game that is still being played by another process: its
ROM, its save and its snapshots (the audit's T1). Nothing warns either job.


## Proposed change
- Before `launch()` deletes or overwrites a run folder, it finds out whether an emulator that was started on that
  folder is still alive, whichever process started it (for example: a living process whose command line names
  that folder's `game.gba`). If one is alive it deletes nothing and raises a `ToolError` that names the run, the
  process and what to do.
- An emulator of the same name that this very process has just closed must not cause a refusal: `sim.py` opens a
  fresh emulator under the same name every 150 fights, the story check and the players' launcher close and start
  again. Wait a short, bounded time for a dying process before refusing. With `keep=True` on an existing folder
  nothing is deleted today; a second living emulator on the same kept folder is refused too.
- Nothing else about `launch()` changes: same folders, same files, same order.

## Accepted when
- A new case in `tests/play/check_server.py` starts a run, starts the same name again from a second process while
  the first lives, and sees the refusal and the first game's files untouched; then closes the first and sees the
  same name start. It fails without the change.
- On your worktree's build, all pass: `uv run tests/play/check_server.py`, `uv run tests/play/check_harness.py`,
  `uv run tests/play/smoke.py -j 2`, `uv run tests/play/check_double_ko.py`, `uv run tests/play/check_play.py`,
  `uv run tests/play/story_check.py -j 1 FIRE`, and one simulator run in which a single emulator fights more than
  150 fights (so that it is closed and started again under its name), written to a scratch folder outside the
  repository, for example the line in `agents/players/fleet.sh` under `check)` with `-j 1` and `--out` and
  `--summary` under `/tmp`. Run them one after another, never two at once, and never build while one runs.

## Paths
`agents/mcp/mcp_server.py`, `tests/play/check_server.py`.

If your change makes a sentence untrue in a file outside these paths, do not edit that file: name the file and the
sentence in your report, and the orchestrator puts it right after the merge. Never touch `agents/sim/sim.py`,
`agents/sim/real_teams.py`, anything under `agents/sim/calibration/` but the one move TLS-091 names,
`agents/saved_runs/`, `agents/results/`, `agents/mcp/harness.lua`, `agents/mcp/saves/`, `app/`, `CLAUDE.md`,
`docs/HANDOFF.md`, the tickets or the board.


## Log
