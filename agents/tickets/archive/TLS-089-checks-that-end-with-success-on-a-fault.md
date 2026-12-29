---
id: TLS-089
team: tools
owner_team: engineering
title: Checks that end with success on a fault; --bosses swallows type names; worktree.sh copies a stale build
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator, Dec 29 (audit T9, K11, K23, T11)
evidence: agents/results/architecture-audit.md, T9, K11, K23, T11
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 1018651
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
- coder, Dec 29: cause: `check_sets.py`, `fleet.sh check`, `screens.py` and `lag_survey.py` ended with 0 on a fault; `story_check.py --bosses` read type names as bosses; `worktree.sh` copied the build without checking it. Changed: each ends with a failure on a fault (a slow map is a result, not a fault); the step in `ci.yml` is named for what it checks; `--bosses` takes a type's name as a type and refuses a word that is neither; `worktree.sh` refuses with no ROM, with changes under `app/` that are not committed, or with a tracked file there newer than the ROM; new `tests/tools_check.py` (no emulator); documents updated.
- reviewer (an agent that did not build it), Dec 29: accepted. The new tests fail without the change (10 failures, 2 errors). One gap found: a new source file under `app/` that is not committed got through `worktree.sh`. A second coder closed it (`git status` in place of `git diff`) with two tests.
- orchestrator, Dec 29: read the change; on the built checkout `tests/tools_check.py` 16 of 16, `check_sets.py` ends with 0 and prints nothing, `worktree.sh` refused a new file under `app/` and then made a real worktree in 6 seconds with the same ROM. The emulator checks (smoke, screens, one type of the story check with `--bosses`) are in the log of DOC-003, run on both changes together. Not done: `tests/tools_check.py` is not a step of `ci.yml` (the plan's step 4.2, after the owner's word on GitHub's checks); `lag_survey.py` was not run over all maps, so whether one is always skipped is not known. Tokens: a third of the batch's 1,039,308 (see TLS-088).
- Dec 29, orchestrator: `tokens` corrected. The first number was a third of the batch's total as the workflow tool gave it, which is not what the allowance counts. Now: this ticket's own agents (builder, reviewer, fixer), weighted input 1, cache write 1.25, cache read 0.1, output 5, by `agents/orchestrator/agent_cost.py` (TLS-093).
- Dec 29, orchestrator: one of this ticket's tests (`Screens.test_exit_code` in `tests/tools_check.py`) failed on `dev` from the merge of DOC-003 on: DOC-003 made `screens.py` stop when the saved game is missing, and the test's stand-in had none. I had reported 16 of 16 from a run before that merge. Found by two coders and a reviewer on Dec 29; put right in TLS-091.
