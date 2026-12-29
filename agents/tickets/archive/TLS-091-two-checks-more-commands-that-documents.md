---
id: TLS-091
team: tools
owner_team: engineering
title: Two checks more: commands that documents name exist; stored evidence and the simulator's hashed files are unchanged
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: orchestrator, Dec 29 (the owner's directive, immediate fixes 8 to 10)
evidence: agents/results/architecture-audit.md, sections 11 and 12
depends_on: unknown
paths: `tests/docs_check.py`, `tests/evidence_check.py`, `tests/tools_check.py`, `tests/README.md`, `docs/WORKFLOWS.md`, `docs/README.md`, `docs/DESIGN.md`, `docs/STORY.md`, `agents/sim/README.md`, `agents/sim/tests/`, `agents/sim/calibration/tests/test_tuning_guard.py` (the move only), `agents/players/README.md`, `app/README.md`. If your change makes a sentence untrue in a file outside these paths, do not edit that file: name the file and the sentence in your report, and the orchestrator puts it right after the merge. Never touch `agents/sim/sim.py`, `agents/sim/real_teams.py`, anything under `agents/sim/calibration/` but the one move TLS-091 names, `agents/saved_runs/`, `agents/results/`, `agents/mcp/harness.lua`, `agents/mcp/saves/`, `app/`, `CLAUDE.md`, `docs/HANDOFF.md`, the tickets or the board.
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 1077554
---

## What
Three gaps in the checks that need no emulator (the owner's directive of Dec 29, immediate fixes 8 to 10):
1. `tests/docs_check.py` checks that every file a document names exists. It does not check the commands: an option
   a script no longer has, a `make` target that does not exist. Stale commands were found by hand (the audit's K21).
2. Nothing fails when stored evidence is changed or deleted: the games in `agents/saved_runs/`, the results in
   `agents/results/`, the closed tickets' text, the calibration method's files and baseline tables. Nothing fails
   either when a file that is part of the simulator's hash changes (`agents/sim/sim.py`, `agents/sim/real_teams.py`,
   `agents/mcp/saves/route101-bag.sav`), which silently ends the adding-up of old results.
3. TLS-088 put its test into `agents/sim/calibration/tests/`. The calibration folder is the owner's preserved
   method: it should hold only its own files, as at the audit's commit.


## Proposed change
1. `tests/docs_check.py` also checks commands, in the documents it already reads: after `python3 PATH`,
   `uv run PATH`, `sh PATH` or `bash PATH`, every `--option` written on that line must be in that script's source;
   every `make TARGET` must be a target of the root `Makefile` or `app/Makefile`. Placeholders in capitals (`OUT`,
   `TYPE`, `CSV…`) are not checked. Each finding prints as `FILE:LINE: what`, and the script ends with 1. Put right
   what it finds in documents inside your paths; report the rest.
2. New `tests/evidence_check.py` (plain `python3`, git only). Against the audit's commit
   `68370714b716c6b235dfa4ff12cc7248724be942`: every file that was under `agents/saved_runs/`, `agents/results/`,
   `agents/sim/calibration/` or `agents/mcp/saves/` then, and `agents/sim/sim.py`, `agents/sim/real_teams.py`,
   `agents/mcp/harness.lua`, `app/src/monotype/sim.c` and `app/include/monotype_sim.h`, is still there with the same
   bytes; every closed ticket in `agents/tickets/archive/` still has its text after the header, with lines only
   added. An `ALLOWED` table in the script names each path that may differ, with the reason and the date
   (`agents/results/rounds.md` may grow by rows; `agents/results/architecture-audit.md` is new). New files are
   fine. Exit codes: 0 nothing changed, 1 with each changed or missing path printed, 3 with the words "not run"
   when the audit's commit is not in this clone (a shallow clone): not run is not a pass.
3. Move `agents/sim/calibration/tests/test_tuning_guard.py` to `agents/sim/tests/test_tuning_guard.py` with `git mv`,
   and make its command right in `agents/sim/README.md` and `docs/WORKFLOWS.md`. After the move
   `python3 -m unittest discover -s agents/sim/calibration/tests` runs the method's own 42 tests again.

## Accepted when
- Tests in `tests/tools_check.py`: for the commands check, a made-up document with a stale option and one with a
  missing `make` target fail, a correct one passes; for the evidence check, in a made-up repository a changed
  file, a deleted file and a shortened ticket are each reported with exit code 1, an allowed path is not, and a
  clone without the base commit gives exit code 3. The tests fail without the change.
- On the real repository: `python3 tests/docs_check.py` and `python3 tests/evidence_check.py` end with 0 (after
  the move in 3), `python3 tests/tools_check.py` passes, the moved guard test passes at its new place.
- `tests/README.md` and `docs/WORKFLOWS.md` ("Which checks for which change") name the two checks and when to run
  them.

## Paths
`tests/docs_check.py`, `tests/evidence_check.py`, `tests/tools_check.py`, `tests/README.md`, `docs/WORKFLOWS.md`,
`docs/README.md`, `docs/DESIGN.md`, `docs/STORY.md`, `agents/sim/README.md`, `agents/sim/tests/`,
`agents/sim/calibration/tests/test_tuning_guard.py` (the move only), `agents/players/README.md`, `app/README.md`.

If your change makes a sentence untrue in a file outside these paths, do not edit that file: name the file and the
sentence in your report, and the orchestrator puts it right after the merge. Never touch `agents/sim/sim.py`,
`agents/sim/real_teams.py`, anything under `agents/sim/calibration/` but the one move TLS-091 names,
`agents/saved_runs/`, `agents/results/`, `agents/mcp/harness.lua`, `agents/mcp/saves/`, `app/`, `CLAUDE.md`,
`docs/HANDOFF.md`, the tickets or the board.


## Log
- Dec 29, coder: cause: nothing checked the commands documents name, or that stored evidence and the simulator's hashed files are unchanged, and TLS-088's test sat in the owner's calibration folder. Changed: docs_check.py also checks script options and make targets; new tests/evidence_check.py (against 68370714b7, ALLOWED table, exit 3 = not run); guard test moved to agents/sim/tests/; tools_check.py tests both, and its screens.py stand-in gets a saved game (that test failed since DOC-003). Checks: docs_check 0, evidence_check 0, tools_check 29 of 29, guard 4 of 4, calibration 42 of 42.
- Dec 29, reviewer (an agent that did not build it): accept; 3 to fix, 3 notes. (1) The next players' round would turn `evidence_check.py` red: every `playthrough.py` report writes the four round tables in `agents/results/` again, and they were tracked at the audit's commit. (2) Ordinary text read as commands: every line of a fenced block, comments included, so `# make sure the ROM is built` reported four missing targets. (3) More false alarms: `--help` on a script that uses ArgumentParser, and the options of another tool behind a pipe or `&&` blamed on the script.
- Dec 29, coder (the findings): (1) put right: the four tables listed in `ALLOWED` (a deleted one still fails), with a test; asked the orchestrator to confirm what those tables may do. (2) put right: comments in fenced blocks are not read, with a test; a `make sure` in backticks is still reported, on purpose. (3) put right: `--help` passes with ArgumentParser; a command ends at a pipe, `||`, `&&` or `;`; with tests.
- Dec 29, reviewer, second look: accept. Minor, not blocking (tests/docs_check.py): COMMENT ignores quotes, so in a fenced block `python3 x.py --name "a # b" --gone` drops everything after the #, and --gone is not checked. A missed finding only, never a false red. Minor, not blocking (tests/docs_check.py): COMMAND_END also matches a spaced | or ; inside quotes, so `python3 x.py --x 'a | b' --gone` does not check --gone. It also ends at a Markdown table's cell separator, so an option alone in the next cell is no longer checked. Missed findings only.
- Dec 29, orchestrator: read the diff. Changed after the review: the four tables of rounds 1 to 4 are not free to be written again (`playthrough.py --report` writes them from one machine's games alone, which on `dev` is the loss this check is for): rows may be added to the two tables of games, the two digests may not change, and a round that means to change them adds its line to `ALLOWED`. New `PINNED` table for records written after the audit's commit; first entry, the audit itself. `ci.yml`: the step's name. Run on the merged tree: `docs_check.py` (33 documents, 0 missing, 0 stale commands), `tools_check.py` 35 of 35, `evidence_check.py` 0 changed, the calibration folder's 42 tests, `agents/sim/tests` 4. Merged.
