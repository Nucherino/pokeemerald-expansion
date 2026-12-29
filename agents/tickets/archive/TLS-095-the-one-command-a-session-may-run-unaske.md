---
id: TLS-095
team: tools
owner_team: engineering
title: The one command a session may run unasked takes any NAME=value and exports it, PATH included
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: the reader of DOC-005, Dec 29 (read in the code, not tried)
evidence: agents/players/fleet.sh lines 13 to 17; .claude/settings.json
depends_on: unknown
paths: `agents/players/fleet.sh`, `tests/tools_check.py`, `docs/WORKFLOWS.md` (only where it lists the fleet's settings). Never run `fleet.sh play` for real: it starts paid players. Never touch `agents/players/playthrough.py`, `keep.sh`, `interview.py`, `agents/sim/`, `agents/mcp/`, `agents/saved_runs/`, `agents/results/`, `app/`, `.claude/`, `CLAUDE.md`, `docs/HANDOFF.md`, the tickets or the board.
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 510766
---

## What
The project's settings (`.claude/settings.json`) let every session of this project run
`agents/players/fleet.sh play ...` without a question (the owner's rule of Dec 28, for the fleet's machines).
`fleet.sh` takes each word after the mode that looks like `NAME=value` and exports it, whatever the name. So the one
command that needs no question can set `PATH`, `BASH_ENV`, `LD_PRELOAD`, `PYTHONPATH` and the like for everything the
script then runs (git, uv, python, the players' launcher): a way to run any program unasked. Nobody is known to have
used it. It is a hole in the one rule that is meant to be narrow.


## Proposed change
`fleet.sh` takes only the settings it knows. Read the script and what it starts (`agents/players/playthrough.py`,
`keep.sh`, `interview.py`, `tests/play/story_check.py`, `agents/sim/sim.py` as called there) for every name they
read from the environment that a fleet line has ever set (the script's own header, `docs/WORKFLOWS.md`, the handoff's
fleet lines and `agents/results/rounds.md` show the lines that were used: `TYPES`, `TAG`, `STOP_AT`, `TRAVEL`,
`INTERVIEW`, `BOSSES` and whatever else you find). Any other name ends the script before anything is exported or
started: it says which name it does not know and lists the ones it does, exit code 2. A value is taken as it is
(no `eval`). The same names still work when they come from the environment, as before. Nothing else in the script
changes: not what it starts, not its order, not its messages.

## Accepted when
- Tests in `tests/tools_check.py`, with stand-ins as its `Fleet` tests have (no emulator, no player, no network):
  `fleet.sh check PATH=/nowhere TYPES=FIRE` and `fleet.sh play LD_PRELOAD=x TYPES=FIRE` end with 2, start nothing and
  name the word; every known name is accepted; a line as the header gives it (`play TYPES="FIRE" TAG=r5`) gets as far
  as before. The tests fail without the change.
- `sh -n agents/players/fleet.sh`; `python3 tests/tools_check.py`, `python3 tests/docs_check.py` pass.
- The script's header says which names it takes. A document that lists the settings (`docs/WORKFLOWS.md`) agrees.

## Paths
`agents/players/fleet.sh`, `tests/tools_check.py`, `docs/WORKFLOWS.md` (only where it lists the fleet's settings).

Never run `fleet.sh play` for real: it starts paid players. Never touch `agents/players/playthrough.py`, `keep.sh`,
`interview.py`, `agents/sim/`, `agents/mcp/`, `agents/saved_runs/`, `agents/results/`, `app/`, `.claude/`, `CLAUDE.md`,
`docs/HANDOFF.md`, the tickets or the board.


## Log
- Dec 29, coder: cause: `fleet.sh` exported any NAME=value word, and its play line runs without a question. It now takes only TYPES, TAG, MODEL, EFFORT, LEVELS, STARTERS, J, STOP_AT, HOLD_FIVE, HOLD_WEEK, TRAVEL, INTERVIEW and BOSSES; any other name ends it with 2 before anything starts. The environment works as before; `docs/WORKFLOWS.md` lists the names. `tools_check.py` 44 tests (the refusal test fails on the old script), `docs_check.py`, `evidence_check.py` and `sh -n` pass. No real run of `fleet.sh`; no build, no emulator.
- Dec 29, reviewer (an agent that did not build it): accept; nothing to fix, 3 notes. Refused with 2 and nothing started, on stand-ins: PATH, LD_PRELOAD, BASH_ENV, ENV, IFS, PYTHONPATH, lower-case names, names with a space or a newline, `NAME+=value`, an empty name. A value with `$(...)`, backticks or a semicolon is exported as it is and never run. Every name a fleet line has used is in the list. Notes: values are not checked, and `batch.sh` passes TYPES, LEVELS, STARTERS, MODEL, EFFORT and TAG on unquoted, so a value with spaces can add an option to `playthrough.py` (read in the code, not run; no option of it runs another program); EVERY (`interview.py`) works from the environment only; two of the three new tests guard what must stay and pass on the old script too.
- Dec 29, orchestrator: read the diff: the header and the word loop only. On the merged tree `tools_check.py` 44 of 44, `docs_check.py` and `evidence_check.py` clean. Merged. The note on unchecked values goes to the owner with the question of what a pool machine may run unasked (D6).
