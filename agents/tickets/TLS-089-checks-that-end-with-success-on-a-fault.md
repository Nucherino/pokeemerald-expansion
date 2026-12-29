---
id: TLS-089
team: tools
title: Checks that end with success on a fault; --bosses swallows type names; worktree.sh copies a stale build
status: approved
needs_owner: no
size: normal
seen: 1
found_by: orchestrator, Dec 29 (audit T9, K11, K23, T11)
evidence: agents/results/architecture-audit.md, T9, K11, K23, T11
tokens: 0
---

## What
Four faults in tools, all found by the audit of Dec 29.
1. Exit codes that say success on a fault, so a script that reads the exit code would report a pass:
   `agents/sim/check_sets.py` prints a boss's move that its Pokémon cannot learn and ends with 0 (lines 54-57);
   `agents/players/fleet.sh check` (lines 21-26) writes the story check's output to a file and ends with `tail` and
   `wc`, so it ends with 0 when a type failed or the simulator failed; `tests/play/screens.py` prints its problems
   to stderr and ends with 0 (line 398); `tests/play/lag_survey.py` has no exit code (lines 44-45).
2. `.github/workflows/ci.yml` calls the step "every boss's moves", but `check_sets.py` covers 13 trainers by
   default (8 Leaders, the Elite Four, the Champion).
3. `tests/play/story_check.py --bosses` takes any number of words (line 1998), so type names written after it are
   read as bosses and all 18 types play: `--bosses FLANNERY_1 FIRE` gives bosses FLANNERY_1 and FIRE and no type.
4. `agents/teams/worktree.sh` copies this folder's build into a coder's worktree without checking that the build
   is of the commit it copies: a stale ROM gives false test results.


## Proposed change
1. `check_sets.py` ends with 1 when it printed a fault (ci.yml's own test for output keeps working).
   `fleet.sh check` ends with a failure when the story check or the simulator ended with one, and still prints its
   last lines. `screens.py` ends with 1 when it reported a problem. `lag_survey.py` ends with 1 when a map could
   not be measured (a slow map is its result, not a fault). Change nothing else about what they print or write.
2. The step's name in `ci.yml` says what is checked (the Leaders, the Elite Four and the Champion). Only the name.
3. `--bosses`: a word that names one of the 18 types is taken as a type, not as a boss, and a word that is neither
   a known boss nor a type is an error that names it. Keep every command that works today working.
4. `worktree.sh` refuses, with one line that says what to do, when this folder's build is not of the commit being
   copied: tracked files under `app/` differ from HEAD, or the build is older than the checkout's sources (ask
   `make` whether anything would be rebuilt, if that is quick and safe; otherwise compare times).
- Tests without an emulator where it can be done: `check_sets.py` on a made-up party file with a wrong move (exit
  code 1) and on the real one (0); the `--bosses` reading through the script's own parser; `worktree.sh` against a
  made-up stale build if that can be done without a ten-minute build, otherwise say how it was tried. Do not start
  an emulator: other jobs use this machine's four cores; the orchestrator runs `screens.py`, the smoke test and
  one type of the story check after the merge.
- Documents in the same commit where a command's behaviour changed (`tests/README.md`, `docs/WORKFLOWS.md`,
  `agents/teams/README.md` for the worktree).


## Log
