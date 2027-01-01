# QA of the tools part of the fifteenth landing

By the QA seat (`qa-release`), Jan 1, 2027, on the session branch at f8ba2de1, in a checkout of its own. It built and
reviewed none of this. Written down by the orchestrator from the seat's report, which it gave as a reply (the seat has
no tool to write a file since TLS-181).

**Word: the tools part is ready to land once `dev` is taken in.** TLS-181, TLS-264 and TLS-307 are not ready to close.

## Before the landing

1. `origin/dev` (c5061853) is 18 commits ahead of the branch: queue commits and check records. `evidence_check.py`
   ends with 1 on the branch alone ("34 changed or missing", all of them check records that only `dev` holds). A trial
   merge is clean.
2. The session branch moved to 19ae2670 (the seat probe's stored result) after the batch checks; they do not cover it.

## The tickets

| Ticket | Word | What was run, and what differs from the claim |
|---|---|---|
| TLS-161 | ready | In a full clone: 85 files, 0 differ; two altered pixels are both named; 9 tests pass. In a shallow checkout `gfx_check.py` ends with 3, so screens go unchecked there. The builder's report gives the count, not a list of files. |
| TLS-181 | not ready | `seat_probe.py check` on the stored result ends with 1: 23 of 25 (the inspector, the routine doc-keeper). The settings check: 0 faults; a removed `tools` line is faulted; 100 and 55 tests pass; the old script fails 22 (claimed 23). The QA seat itself could read, search and run a test; the review half was not checked. |
| TLS-225 | ready | 222 tests pass; the 4 new ones fail on the old script. |
| TLS-231 | ready | 8 tests fail on the old table (of 32, not 31 as claimed); no path asks fewer checks. |
| TLS-238 | ready | The new tests fail on the old planner; with no yes, an expired yes or nothing failed, nothing is written. |
| TLS-253 | ready | 160 tests pass; the 5 new ones fail on the old gate. The guard's word is given at the push. |
| TLS-254 | ready | 2 tests fail on the old script; `--since` prints the same with old and new over 60 commits. The guard's word is given at the push. |
| TLS-264 | not ready | 38 tests pass, but `questions.csv` has no recorded yes of the owner. |
| TLS-306 | ready | The same 162 test names at the split; the README's diff read. `make check` not run again. |
| TLS-307 | not ready | Tests pass and builders have run, but `agents/results/rounds.md` has no minutes or weighted tokens for them. The pool is now ten, not five. |
| TLS-311 | ready | The harness passes; the old driver fails the trainer and the wild case; without the added A the wild case ends as ran away. No assertion changed. DRAGON three times and the ten-fight probe not run again. |
| TLS-312 | ready | Each of the two scripts gets 6 of 20 checks plus the guard; only those two paths ask fewer than at bc33982c. |
| TLS-314 | ready | 10 tests pass; `--write` changes only 52 Level lines in a scratch copy; a second run and a level above 100 are refused. |
| TLS-315 | ready | 34 tests pass; the lines of "Accepted when" reproduced; both sheets looked at. |
| DOC-068 | ready | Checks clean; the diff spot-checked, not every sentence. |

## The batch's checks, at f8ba2de1

- The orchestrator's tests: "Ran 1100 tests in 932.226s / OK" (the lock test of TLS-318 passed).
- `tests/tools_check.py`: "Ran 275 tests / OK (skipped=5)".
- `tests/docs_check.py`: "241 documents checked, 0 missing paths, 0 stale commands".
- `reference.py --check`: "6 reference pages checked, 0 differ".
- `check_config.py`: 0 faults on every line.
- `ticket.py check`: "595 tickets, 0 faults".
- `style_kit.py measure --check`: "art-measures.csv fits the pictures".

## How the check with the game was run

From a scratch copy of the test and emulator files, linked to the `app/` folder of the checkout that holds the built
game, so nothing was written there (the game's sha1 unchanged, its status clean). To know: the emulator waits on a
dialog for a game under `/tmp` ("harness.lua never answered"); `TMPDIR` set elsewhere put it right.

## Not run

`make`, `make check`, the smoke test, the story check, the seat probe, a push.
