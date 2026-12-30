# The audit of Dec 30: every test, as it was run

One row a test. Times are UTC on Dec 30, 2026. Labels as in the ledger: [V] run or read in this session, [E]
estimated, [U] not verified. Nothing here started a player, a simulator job, a cloud machine or a paid run.

- **Where**: M = the session's cloud machine (4 cores, Linux). "busy" = while the baseline story check ran on it
  with four emulators (03:12 to its end); "idle" = nothing else running.
- **Tokens**: weighted (input 1, cache write 1.25, cache read 0.1, output 5), counted by
  `agents/orchestrator/agent_cost.py` from the session's own records. A script costs none.
- **Failure class**: none; load (the test depends on what else runs on the machine: TLS-127); test (the test
  itself was wrong); product (the thing tested is wrong); not run.
- **Team**: the id in `../registry.md`.

## 1. The 19 checks of the gate at the commit on `master` (`d5928b57`, whose code is `239fcb8f`)

Ticket: DOC-008 (postcondition P1 of the ledger). Preconditions: a clean checkout of the commit; for the play
checks the ROM built from it (sha1 `015f9ed3…`, the same as the stored one). Run by `agents/orchestrator/pre_push.py
--only NAME`, which writes the record. Reviewer: the gate judges each run by its table; QA: the final QA of the
audit reads these records (not done yet).

| Team | Check and command | Where | Start, end | Tokens | Result | Evidence | Failure class |
|---|---|---|---|---|---|---|---|
| S-DOCS, L-DOC | `docs`: `python3 tests/docs_check.py` | M, idle (the session before this audit) | 02:30:19, 02:30:20 | 0 | passed, 0.2 s | `agents/results/checks/239fcb8f…/docs.json` (stored) | none |
| S-EVIDENCE | `evidence`: `python3 tests/evidence_check.py` | the same | 02:30:20, 02:30:23 | 0 | passed, 3.1 s | the same folder, `evidence.json` | none |
| S-TICKETS | `tickets`: `python3 agents/tickets/ticket.py check` | the same | 02:30:23, 02:30:24 | 0 | passed, 0.1 s | `tickets.json` | none |
| S-CONFIG | `config`: `python3 agents/orchestrator/check_config.py` | the same | 02:30:24, 02:30:26 | 0 | passed, 1.7 s | `config.json` | none |
| S-GATE, S-LOCKS, S-QUEUE, S-COST, S-ROUND, L-TLS | `orchestrator-tests`: `python3 -m unittest discover -s agents/orchestrator/tests` | the same | 02:30:26, 02:31:25 | 0 | passed, 58.7 s | `orchestrator-tests.json` | none there; under load 2 to 4 of its tests fail (section 4) |
| S-TOOLS, S-PLAYERS, S-APPROVAL, G-PX | `tools`: `python3 tests/tools_check.py` | the same | 02:31:25, 02:31:48 | 0 | passed, 23.2 s | `tools.json` | none |
| S-SIM, G-BAL, L-BAL | `sets`: `python3 agents/sim/check_sets.py` | the same | 02:31:49, 02:31:49 | 0 | passed, 0.3 s | `sets.json` | none |
| S-SIM | `sim-tests`: `python3 -m unittest discover -s agents/sim/tests` | the same | 02:31:49, 02:31:50 | 0 | passed, 0.7 s | `sim-tests.json` | none |
| S-CAL | `calibration-tests`: `python3 -m unittest discover -s agents/sim/calibration/tests` | the same | 02:31:50, 02:31:52 | 0 | passed, 1.9 s | `calibration-tests.json` | none |
| S-CAL, G-BAL | `calibration-check`: `python3 agents/sim/calibration/check.py` | the same | 02:31:52, 02:32:40 | 0 | passed, 47.7 s | `calibration-check.json` | none |
| S-GAME | `build`: `make -j4` | M, a worktree of its own at `d5928b57`, idle | 02:51:20, 02:51:22 | 0 | passed, 1.3 s (nothing to rebuild: the first build of the worktree was done just before, outside the record) | `checks/build.json` here | none |
| S-GEN, G-ART, L-SPR | `palettes`: `python3 app/dev_scripts/monotype_rich_palettes.py --check` | the same | 02:51:22, 02:51:27 | 0 | passed, 5.0 s ("guard rails: 0 failures") | `checks/palettes.json` | none |
| S-UNIT, S-GAME, L-BUG | `unit-tests`: `make check -j4` | the same | 02:51:27, 03:00:29 | 0 | passed, 541.4 s (6,271 tests) | `checks/unit-tests.json` | none |
| S-PLAY, L-BUG | `smoke`: `uv run tests/play/smoke.py -j 4` | the same | 03:00:29, 03:01:24 | 0 | passed, 54.5 s ("55/55 passed") | `checks/smoke.json` | none |
| S-MCP, G-PX | `server`: `uv run tests/play/check_server.py` | the same | 03:01:24, 03:02:12 | 0 | passed, 48.4 s | `checks/server.json` | none |
| S-MCP, L-TLS | `harness`: `uv run tests/play/check_harness.py` | the same | 03:02:13, 03:02:21 | 0 | passed, 8.2 s | `checks/harness.json` | none |
| S-PLAY | `double-ko`: `uv run tests/play/check_double_ko.py` | the same | 03:02:21, 03:02:39 | 0 | passed, 17.6 s (3 of 3) | `checks/double-ko.json` | none |
| S-MCP, S-PLAYERS, L-TLS | `play-tools`: `uv run tests/play/check_play.py` | the same | 03:02:39, 03:12:04 | 0 | passed, 565.1 s | `checks/play-tools.json` | none |
| S-PLAY, L-TXT, L-BUG | `story`: `uv run tests/play/story_check.py -j 4` | the same; coders' and reviewers' tests ran beside it from 03:28 | 03:12:05, 04:44:54 | 0 | passed, 5,569.2 s ("18/18 types clean in 5566s"); the record stored at that commit says "skipped" on the owner's word of Dec 30 and is left as it is | `checks/story.json` here | none |

The eighteen other checks add up to 1,379 s (23 minutes) one after another on four cores, and the story check
alone took 5,569 s (93 minutes): 6,948 s, 116 minutes, for all nineteen [V, summed from the records]. The story
check ran beside the tests of up to four coders and reviewers; on an idle machine it may be faster [U: not
measured idle]. Its four batches of types ended at 03:29, 03:52, 04:13 and 04:33, and the last two types at 04:44
[V, from the times of its sheets]: about 20 minutes for four types at once.

## 2. The audit's inspections (no file changed)

| Team | Ticket | Test | Preconditions | Where | Start, end | Tokens | Result | Evidence | Failure class | Reviewer | QA |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S-GATE, S-EVIDENCE, S-LOCKS, S-QUEUE, S-APPROVAL, S-PLAYERS, S-TICKETS, S-COST | DOC-008 | eight auditors read one subsystem each at `d5928b57` and ran its read-only commands; four verifiers tried to refute their findings | a detached checkout; no emulator, no `make` | M, busy | 03:31:48, 03:36:19 | 3,157,848 (12 agents) | 61 verdicts: 45 confirmed, 15 partly, 1 refuted; 9 faults the auditors had missed | `../audit/engineering.json` | none | the four verifiers (`qa-release`), none of which wrote a finding | read by the orchestrator; the final QA to come |
| S-LOCKS | TLS-102 | the lock test's correction of Dec 29: the one test at the parent commit and at `2c0fabee`, each plainly, with a job's mark in the environment, and through `locks.py run`; four broken variants | a detached checkout | M, busy | review 03:29:13 to 03:44:31; QA 03:44:31 to 03:59:31 | 365,751 and 322,772 | the old test was wrong (it fails inside a job, as the gate runs it); the edit hides no fault: eight breakages fail as they should | the ticket's Log; the ledger, section 6 | test (the original); none (the edit) | `code-reviewer` | accept |
| G-BAL, L-BAL, S-SIM, S-CAL | DOC-008 | the balance lead's audit of its own team from stored evidence; a QA verifier after it | a detached checkout of the audit's branch; no emulator, no simulator | M, busy | 04:32:52, running at 04:40 | to come | to come | `../audit/` (to come) | to come | a `qa-release` verifier | to come |

## 3. The tickets' tests

Each ticket was built in a worktree of its own. "Builder's checks" are the commands of the ticket's `tests` field.
The reviewer and QA ran them again, each in a checkout of its own, and tried breakages of their own.

| Team | Ticket | Test commands | Where | Builder: start, end, tokens | Reviewer: start, end, tokens, verdict | QA: start, end, verdict | Result on the merged commit | Evidence | Failure class |
|---|---|---|---|---|---|---|---|---|---|
| S-GATE | TLS-107 | `python3 -m unittest agents/orchestrator/tests/test_pre_push.py`; `python3 agents/orchestrator/pre_push.py --list --base origin/dev`; `python3 tests/docs_check.py` | M, busy | 03:29:13, 03:46:39, 555,489 | 03:46:39, 04:01:50, 230,022: accept | 04:05:21, 04:16:19: ready (one run of 351,062 for three tickets) | 36 tests OK; "19 of 19 checks"; a guarded file's change is refused without a second party's word, in a scratch clone and through the hook | the ticket's Log | none |
| S-CI (settings on GitHub) | TLS-118 | `gh api repos/OWNER/REPO/rulesets` and the rules of each branch, read back after the owner made the ruleset | GitHub | the owner, by hand, 03:49 | the orchestrator read it back, 03:52 | the same QA run: equal to the stored file in 9 keys | active; `master`, `dev` and the default branch; deletion and non-fast-forward refused; no bypass | `../evidence/branch-ruleset.json` | none |
| S-DOCS | DOC-007 | `python3 tests/docs_check.py`; the four changed sentences against the code | M, busy | the orchestrator (the owner saw the diff first) | 04:05:21, 04:05:59, 130,377: accept | the same QA run: ready | 4 hunks, each word for word as shown to the owner | the ticket's Log | none |
| S-CONFIG | TLS-109 | `python3 agents/orchestrator/check_config.py`; `python3 -m unittest agents/orchestrator/tests/test_check_config.py`; `python3 tests/tools_check.py`; `python3 tests/docs_check.py` | M, busy | 03:29:14, 03:50:11, 703,232; fix 03:55:57 to 04:01:00, 125,378 | 03:50:11, 03:55:57, 180,093: fix; 04:01:00 to 04:08:11, 70,376: fix again (two documents outside the ticket's paths); the merged commit 04:11:19 to 04:12:53, 188,477: accept | 04:26:04, 04:33:02: ready (one run of 564,883 for five tickets) | 0 faults; 20 tests OK; eight breakages of QA's own each fail | the ticket's Log | none |
| S-TICKETS | TLS-139 | `python3 -m unittest agents/orchestrator/tests/test_tickets.py` | M, busy | 04:05:21, 04:06:20, 124,940 | 04:06:20, 04:07:05, 67,891: accept | the same run: ready | 30 tests OK (29 with 1 failure before); a yes dated tomorrow is still refused | `../evidence/test-tickets-pinned-day.txt`; the ticket's Log | test (the original fixed its day at Dec 29) |
| S-COST | TLS-117 | `python3 -m unittest agents/orchestrator/tests/test_agent_cost.py`; the script on the session's own records | M, busy | 04:10:58, 04:16:03, 297,872; fix 04:18:07 to 04:19:43, 199,924 | 04:16:06, 04:18:07, 138,331: fix (a transcript counted twice); 04:19:43 to 04:21:51, 89,188: accept | the same run: ready | 48 tests OK; QA's hand sums match | the ticket's Log | none |
| S-ROUND | TLS-111 | `python3 -m unittest agents/orchestrator/tests/test_aggregate.py`; `python3 agents/orchestrator/aggregate.py r4 --check`; `python3 tests/evidence_check.py` | M, busy | 04:10:57, 04:17:06, 322,596; fix 04:19:43 to 04:22:29, 198,838 | 04:17:06, 04:18:26, 138,306: fix (an older try's files under a later done job); 04:22:29 to 04:23:23, 118,887: accept | the same run: ready, one follow-up (TLS-143) | 18 tests OK; `r4 --check` prints the same nine lines as before (exit 1 both times: the round is not shown comparable); 0 stored files changed | the ticket's Log | none |
| S-TICKETS | TLS-123 | `python3 -m unittest agents/orchestrator/tests/test_tickets.py`; `python3 agents/tickets/ticket.py check`; a count of every ticket in the two files | M, busy | 04:16:06, 04:20:56, 318,305 | 04:20:56, 04:22:01, 114,020: accept | the same run: ready | 31 tests OK; 312 tickets, each in exactly one file; the board is 7,827 bytes (55,075 before) | the ticket's Log | none |
| S-QUEUE, S-APPROVAL | TLS-108 | `python3 -m unittest discover -s agents/orchestrator/tests`; `python3 tests/tools_check.py` | M, busy | 03:29:14, 04:01:26, 947,537; fixes 04:14:15 to 04:18:14 (109,999, stopped: two files were outside the ticket's paths) and 04:23:49 to 04:29:58 (283,584) | 04:01:26, 04:14:15, 191,702: fix; 04:29:58 to 04:34:00, 140,867: to come | not yet | not merged yet | the ticket's Log (to come) | none in the change |
| S-CONFIG | TLS-142 | `python3 -m unittest agents/orchestrator/tests/test_seat_probe.py`; `python3 agents/orchestrator/seat_probe.py plan` | M, busy | 04:26:37, 04:33:51, 455,822 | from 04:33:51, running | not yet | not merged yet | to come | to come |
| S-GATE, S-PLAY | TLS-112 | to come | M, busy | from 04:29:58, running | | | | | |

## 4. Tests that depend on the machine (found, not fixed here: TLS-127)

| Team | Test | Seen | Where | Result | Failure class | What follows |
|---|---|---|---|---|---|---|
| S-LOCKS | `test_locks.py`: the status test (`test_the_commands_exit_code_and_the_lock_while_it_runs`) | by reviewers and builders, 03:40 to 04:30 | M, busy | fails when the machine's real emulators are visible; passes under `unshare --pid --fork --mount-proc` and on an idle machine | load | TLS-127 |
| S-LOCKS | `test_locks.py`: `test_a_job_whose_run_was_killed_holds_on_while_its_command_runs` and `test_what_a_killed_run_left_behind_is_stopped_after_its_limit_by_the_next_job` | each once or twice; QA's run of 04:26 had the second | M, busy | fail under load, pass alone (3 of 3) | load | TLS-127 |
| S-QUEUE | `test_scheduler.py`: `test_a_players_job_is_not_over_while_its_players_run` and the `run_job.py` call that times out after 120 s | in every run of the folder while the story check ran | M, busy | fail; the first also failed alone on the base commit under load | load | TLS-127; the folder is run again on an idle machine before the landing |

## 5. Not run, and why

| Team | Test | Why not | What it needs |
|---|---|---|---|
| G-CARE, S-CLOUD | one check machine with one part of the story check | the split check is not built and on `dev` yet (the owner's condition, O19) | TLS-112, TLS-113, TLS-114 merged and landed |
| S-CONFIG (every seat) | the seat probe: every seat started once in a fresh session | its script is in review | TLS-142 merged; then one cloud session (the owner's yes O18) |
| S-SIM | one simulator job on a machine | not asked of the owner yet (O12: each step on its own yes, in order) | the first two steps passed; then the owner's exact yes |
| G-PX, S-PLAYERS | a player | closed (O12, O16) | all three steps before it; the owner's word for a round |
| S-CI | the workflow on GitHub | GitHub's checks are off since Dec 25; turning them on is the owner's | the owner |
| S-REL, L-REL | `make release` | it builds another ROM while the story check runs (rule 2), and a release is the owner's | an idle machine; no release is planned in this audit |
| S-SHOW | the showcase | no check of the gate reads it [V: the routing table names it only as a document] | a proposal in the report |
