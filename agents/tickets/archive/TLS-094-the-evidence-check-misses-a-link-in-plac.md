---
id: TLS-094
team: tools
owner_team: engineering
title: The evidence check misses a link in place of a file, changed line endings, a changed mode and a change that is committed
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: QA pass, Dec 29 (an agent that built and reviewed none of the batch)
evidence: tests/evidence_check.py; each case tried on a scratch clone: 0 changed, exit 0
depends_on: unknown
paths: `tests/evidence_check.py`, `tests/tools_check.py`, `tests/README.md`. A file outside these paths that your change makes untrue is not edited: name the file and the sentence in your report. Never touch `agents/sim/sim.py`, `agents/sim/real_teams.py`, `agents/sim/calibration/`, `agents/saved_runs/`, `agents/results/`, `agents/mcp/`, `app/`, `CLAUDE.md`, `docs/HANDOFF.md`, the tickets or the board.
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 483085
---

## What
`tests/evidence_check.py` (TLS-091) is the check that stored evidence and the simulator's hashed files are unchanged.
The QA pass tried to get changes past it on a scratch clone, and these passed with "0 changed", exit 0:
1. `agents/sim/sim.py` replaced by a link to an identical copy outside the repository; the whole of
   `agents/saved_runs` replaced by a link to a moved folder. The check follows links and reads the bytes behind them.
2. In a file that may grow (`agents/results/rounds.md`, `playthrough_runs.csv`, `gym_attempts.csv`): every line
   ending changed, or the last newline cut. The "grows" rule compares lines without their endings.
3. A changed mode (a file made executable).
4. A change that is committed while the working file is put back: the check reads the disk only.
Also: the comment in its `ALLOWED` table says that `playthrough.py --report` writes the four tables again. In fact
every run of `playthrough.py` ends in its `report()`, not only `--report`, and `agent_reports.md` is written again
even with no game on the machine.


## Proposed change
- A protected path, or a folder above it inside the repository, that is a link is a fault ("a link where a file
  was"), whatever is behind it.
- "grows" compares the bytes of each line, endings included: every old line is still there, in its order, byte for
  byte, and a file that ended with a newline still ends its old last line with one.
- The mode git recorded at the audit's commit (100644, 100755) is compared with the file's mode now.
- The committed state is checked beside the disk: what `HEAD` holds for each protected path is held to the same
  rules (same bytes, or allowed to grow, or allowed to differ), so a commit that changes evidence fails even when
  the working file is as before. The same for `PINNED` and for the closed tickets' text. Say in the output which
  of the two differs ("in the working tree", "in the last commit").
- The comment in `ALLOWED` says what really writes the four tables and when (read `agents/players/playthrough.py`
  and `agents/players/keep.sh` first).
- Keep the rule for closed tickets as it is (lines may be added anywhere): a ticket's Log grows, and a reopened one
  moves. Say so in the script's own text as a known limit.
- Exit codes stay: 0, 1, 3. The script stays plain `python3` with git only.

## Accepted when
- Tests in `tests/tools_check.py` (class `Evidence`), on its made-up repository: a file replaced by a link to an
  identical copy, a folder replaced by a link, line endings changed in a file that may grow, its last newline cut,
  a mode change, and a change that is committed with the working file put back are each reported with exit code 1;
  rows added properly still pass. Each test fails without the change.
- On the real repository: `python3 tests/evidence_check.py` ends with 0, `python3 tests/tools_check.py` and
  `python3 tests/docs_check.py` pass.
- `tests/README.md` says what the check catches now, in one or two sentences more at most.

## Paths
`tests/evidence_check.py`, `tests/tools_check.py`, `tests/README.md`.

A file outside these paths that your change makes untrue is not edited: name the file and the sentence in your
report. Never touch `agents/sim/sim.py`, `agents/sim/real_teams.py`, `agents/sim/calibration/`, `agents/saved_runs/`,
`agents/results/`, `agents/mcp/`, `app/`, `CLAUDE.md`, `docs/HANDOFF.md`, the tickets or the board.


## Log
- Dec 29, coder: cause: the check read only the disk, followed links, compared growing files without their line endings and ignored modes. Now the same rules run on the working tree and on the last commit, and the output says which differs; a link on the way to a protected path is a fault; grown files keep old lines byte for byte; modes are compared (on disk only where git keeps them). The comment on what writes the tables of games is corrected. `evidence_check.py` 0 changed, `tools_check.py` 41 tests pass, `docs_check.py` clean; seven of the tests fail on the old script.
- Dec 29, reviewer (an agent that did not build it): accept; nothing to fix, 4 notes. Tried on scratch clones: links inside and outside the repository, a link for a folder above, changed endings, a cut newline, a mode change, a committed change with the file put back, a file turned into a folder, reordered lines, odd characters in a path: all found. No false alarm with other umasks, an untracked link, changed file times; a shallow clone ends with 3; as fast as before. Notes, left as known limits: a mode change of a pinned record is not found; a file name that is not UTF-8 anywhere in the last commit ends the script with a traceback and 1; a change that is only staged is found when it is committed; a checkout with `core.autocrlf` on reports 218 files, as the old script did.
- Dec 29, orchestrator: read the diff; on the merged tree `evidence_check.py` 0 changed, `tools_check.py` 41 of 41, `docs_check.py` clean. Merged.
