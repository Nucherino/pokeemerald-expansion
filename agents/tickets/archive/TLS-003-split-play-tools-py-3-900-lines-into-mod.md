---
id: TLS-003
team: tools
owner_team: engineering
title: Split play_tools.py (3,900 lines) into modules by job
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: the owner (Dec 24)
evidence: agents/mcp/play_tools.py
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 307359
---

## What
One file holds the map reader and route planner, walking, battles, catching, shops, healing, the quest hints, the run's books and the reports. A reader cannot find anything in it.

## Proposed change
A package of modules by job next to `mcp_server.py`, each with a header saying what it holds. No change to what any tool does, says or is called. The same tools with the same descriptions must be registered before and after.

## Log
- Dec 24, coder: `play_tools.py` is now 125 lines (registers the tools); the code is in `agents/mcp/play/`, 18 modules
  by job (table in `agents/mcp/README.md`). Bodies were cut over by script; syntax trees match but for a local import in
  `heal`, two `__file__` depths and `server.open_run`. The three reads of the files DOC-001 moved follow the new paths.
- Checked: tool dump (name, description, schema) identical in 4 modes; py_compile; imports; `check_planner`; pyflakes
  shows only what the original showed. Parsed quest steps and trials equal to HEAD's.
- Not run after the change: `check_play.py`, `check_server.py`, emulator or `make`. (By accident `check_play.py` ran once
  in full on the untouched code, and passed: importing it runs `main()`.)
- Left: the path in `CLAUDE.md` line 45, `docs/DESIGN.md` 153, `docs/STORY.md` 119, the comment in
  `app/src/monotype/monotype.c` 729. `go` is one 490-line function, so `travel.py` is 690 lines.
