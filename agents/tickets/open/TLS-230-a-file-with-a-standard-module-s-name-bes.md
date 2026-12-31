---
id: TLS-230
team: tools
owner_team: engineering
title: A file with a standard module's name beside a script the build runs is a fault of the settings check
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews of TLS-180 and TLS-215 (Dec 30, 21:35 UTC)
evidence: the code review of TLS-215 at `d0806baf` (Dec 30), its note: a new module such as `app/dev_scripts/struct.py` would be loaded by the build, because Python puts a script's own folder first, and is under no guard; the build's scripts import only standard modules (read by the builder and the reviewer); `agents/orchestrator/check_config.py` already faults a tracked Python file outside `app/` that has a standard module's name (TLS-196); the owner's O40: the guard names the scripts the build runs, and ordinary game work asks no second party's word
depends_on: TLS-212
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py
assignee: coder-215
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_check_config test_routing; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
A script that the build runs loads its modules from its own folder first. All of them load only standard
modules today, so the one way to make the build run other code without touching a guarded file is a new file
beside such a script that has a standard module's name. The settings check looks for such names only outside
`app/`.

## Expected outcome
The settings check faults a tracked file with a standard module's name in a folder of a script the build
runs. No guard changes and no file of the game is changed: ordinary game work asks no more than today.

## Proposed change
The check that reads the names of the tracked Python files also reads the folders of the scripts the build
runs (found from the make files as the test of TLS-215 finds them, or named in a short list that a test holds
against that finding). It reads names only.

## Accepted when
- Tests in made-up repositories: `struct.py` beside a build script is a fault; an ordinary new script there is
  none; the repository as it is: every line ends "0 faults".
- Old script against new: every older fault is still named.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-as.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-31, orchestrator: assignee set to 'coder-215' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. one builder (coder-215) in a worktree of its own; no ticket that is being built shares a path with it
