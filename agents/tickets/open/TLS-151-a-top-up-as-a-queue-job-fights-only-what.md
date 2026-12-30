---
id: TLS-151
team: tools
owner_team: balance
title: A top-up as a queue job fights only what is new
status: review
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F2 and BAL-O2 (partly: the verifier's corrections), and the verifier's missed point on packed result files
depends_on: TLS-150, TLS-121
paths: agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/sim_jobs.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_sim_jobs.py
assignee: coder-124
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
A top-up adds fights to an earlier run and skips what the earlier result file holds. A queue job may write only
into its own folder, so the earlier file is not there unless a hand puts it there; and the stored result files are
packed (`.csv.gz`) while the stored top-up lines name a plain `.csv`, so a rerun finds nothing to skip. One stored
line asks for 63 fights to add 3.

## Expected outcome
A top-up job names the earlier results it builds on, and fights only what they lack.

## Proposed change
A job may name earlier result files of its own round with their sha1. `run_job.py` copies each into the job's
folder before the start (unpacked where it is packed), and only when its sha1 is the one named; the queue checks
the names as it checks every other word. A job without the field runs as today.

## Accepted when
- A test with a made-up round: the second job's file holds the first job's rows, and its command is asked only
  for the new ones; a wrong sha1 refuses the job before anything is written.
- No stored result changes; `python3 tests/evidence_check.py` passes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-150, TLS-121' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: From QA of DOC-019 (Dec 30, code read only): a top-up line moved into a new job's folder fights that cell again from zero (`agents/sim/calibration/plan.py`, line 24, counts what the folder already holds); `data.py` counts each fight once, so only time is lost, no fight is counted twice. The builder of TLS-150 says the same of its script: a top-up job fights all of `-n`.
- 2026-12-30, orchestrator: From the review of the documents of TLS-150 (Dec 30, at `bf3e1954`): the opening text of `agents/orchestrator/sim_jobs.py` says "the queue takes the same fights once as long as they are cut the same way". That is still too wide: the key is made from a line's words, so two lines that overlap (the reviewer tried `--types FIRE WATER` and `--types FIRE`, otherwise equal) are both queued and the shared fights are fought twice, and a higher `-n` does the same. The reviewer's wording: "the queue takes the same line, cut the same way, once". This ticket is about a top-up that fights only what is new: the script and its test are added to this ticket's paths when TLS-150 is closed, and the sentence is put right here.
- 2026-12-30, orchestrator: From QA of TLS-150 (Dec 30, at `9493a316`): `sim_jobs.py --rate 1e308` ends in an OverflowError traceback (`--rate 0` and a rate that is no number are refused in one line). Give `--rate` a bound, or refuse what overflows in one line, with a test.
- 2026-12-30, orchestrator: To the line above, from the orchestrator's own run at `24198783` (the script starts nothing and wrote no file): `--rate 0` answers `refused: --rate is a number of fights a second above 0`; `--rate abc` is refused by the option parser, with its usage lines and one error line, not in one line as the line above says. QA reported `--rate 0` and the overflow; the words about a rate that is no number were the orchestrator's.
- 2026-12-30, orchestrator: From the review of TLS-149 (Dec 30, at `7ad20e9a`), decided for this ticket's builder: on a slot, `run_job.py` compares a kind's `detached` list with `dev`'s as it compares `minutes`, `emulators`, the groups and `retries` (the tuple `LIMITS`): a job whose kind has another `detached` there than on `dev` is refused, with both values. Why: the list says which programs a job leaves running, so a commit without it could record a players job as done while its games run. A test that fails without it.
- 2026-12-30, the orchestrator: paths set to 'agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/sim_jobs.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_sim_jobs.py' (it was 'agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_scheduler.py').
- 2026-12-30, orchestrator: The paths gain `agents/orchestrator/sim_jobs.py` and its test, as the line from the review of the documents of TLS-150 said they would when TLS-150 was closed (it is; the script is no fingerprinted file of the simulator: those are `agents/sim/sim.py` and `agents/sim/real_teams.py`). For the builder (coder-124, a worktree of its own): four parts in one commit: the top-up (an entry names earlier result files of its own round with their sha1; the queue checks the field; the runner copies each, unpacked, into the job's folder before the start and refuses a wrong sha1 before anything is written); whether the earlier files are part of a job's key; `sim_jobs.py` (an option for the earlier files, the sentence on the same fights, a bound for `--rate`); and the comparison of a kind's `detached` list on a slot. Not to be changed: `agents/config/resources.yaml`, anything under `agents/sim/`, `job_auth.py`, `locks.py`. No simulator is run: every try is a made-up round with a stand-in command.
- 2026-12-30, the orchestrator: assignee set to 'coder-124' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-124: TLS-151 built (00f542df): a simulator job's `builds_on` names earlier result files of its round with their sha1, `run_job.py` puts their rows under `--out` before the start, `sim_jobs.py` gains `--builds-on` and a `--rate` bound, and `detached` is compared on a slot; 144 tests of the three files and test_locks.Settings with test_check_config pass, evidence 0 changed, reference page commands.md to be regenerated; unsure: the extra "as the commit has it" check, and rows of another configuration are fought again.
- 2026-12-30, code-reviewer: verdict accept for commit 00f542df2aa09016c8f4fe9f1e07a04379863d56: Review of TLS-151 at 00f542df: accept; 144 tests OK, evidence 0 changed or missing, new tests fail when the code is broken; for the merge: WORKFLOWS lines on top-ups and on the compared limits, and the commands page; notes: earlier .json not copied, packed and plain count as different work, uncommitted file refused only on the slot.
- 2026-12-30, doc-keeper-72: Documents of TLS-151 (d1a6f53a): docs/WORKFLOWS.md, 'Balance' (how `--builds-on` works, in place of 'a top-up fights its earlier fights again') and 'Jobs and locks' (the same-work and key rules, the queue's check of `builds_on`, what `run_job.py` writes and refuses, `detached` among the compared limits); agents/orchestrator/WORKER.md, step 3 (the `detached` list); docs/ops/reference/commands.md written by its script. Differs from the builder's text: 'fights only what they lack of the same game, simulator and switches' holds in controlled mode only; in played mode the row key has no `config`, and the document says so. Now untrue or too wide and not changed here: agents/sim/README.md, 'A CSV takes one config only' (a topped-up job's file can hold two, because the earlier .json is not copied); the opening text of run_job.py on what is not fought again. Not checked: no simulator, no make, no push gate; only the 6 tests of TopUp were run.
- 2026-12-30, code-reviewer: verdict accept for commit d1a6f53a76ca818541592d6e4fed6103e9e3f249: Review of the documents of TLS-151 at d1a6f53a: accept; the changed sentences agree with the code, reference.py --check, docs_check.py and ticket.py check show no fault, and the three test files pass (52, 82, 10); should-fix: the "Written" table of docs/ops/reference/lock-states.md does not list the earlier rows run_job.py now writes under --out.
- 2026-12-30, doc-keeper-73: Documents of TLS-151, the review's one point (f86a78ca): the 'Written' table of run_job.py in docs/ops/reference/lock-states.md gains a row for the earlier rows of a job with `builds_on` (the named files' rows, the header once, in the file `--out` names, written before the command starts and before its locks are taken; a file there that begins with these rows is kept). Checked by reading put_earlier, earlier_rows, run and main; no test was run. docs_check, reference.py --check and the ticket check show no fault.
- 2026-12-30, code-reviewer: verdict accept for commit f86a78ca5028af06314db1e1f7f47d8119eceff8: Second look at the documents of TLS-151 at f86a78ca: accept. The one finding (the run_job.py "Written" table in lock-states.md) is fixed and true of the code; only .md files changed since 00f542df; docs_check, reference.py --check and ticket.py check pass.
- 2026-12-30, orchestrator: Of the six lines above, the builder's and the three reviewers' are their own; the two writers' lines are put together by the orchestrator from their reports (neither gave a line of its own; every clause is the report's). What the reviewers found and what is done with it. (1) For the guard `approvals`: one thing is wider. `add` takes a job that differs from a queued one only in the contents of the files it builds on; the field was dropped before and the job refused as the same work. The owner's yes, the spending approval, the one-run lock, the hold for dev's commit and the compared limits are as they were; QA and the landing's reader get this sentence. (2) The earlier rows travel without the settings file beside them, so the simulator's own stop for other settings does not fire for them: in controlled mode rows of another ROM or of other switches are fought again and stored beside the old ones; in played mode a job written by hand would take another ROM's fights as its own (the planner writes controlled lines only). The documents say this as it is. DECIDED: merged as accepted, and put right in a ticket of its own before any top-up can run (TLS-203, filed with this line): no simulator job runs without the owner's dated yes, none has run, and the request for the first one (the audit's page on paid validation) names no top-up. (3) The same rows stored packed and plain count as two works; rows that two earlier files both hold are stored twice and counted once: both go to TLS-203. (4) A file the job's commit does not hold is taken at planning time and refused on the machine before anything is written: left, the opening text says the commit must hold the files. (5) `agents/sim/README.md`, 'A CSV takes one config only', stays true once TLS-203 is built; no file under agents/sim/ is changed by either ticket. Merged after the third landing's cut.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: The orchestrator's checks on the merged state of the four tickets of this batch (TLS-174, TLS-201, TLS-162, TLS-151; the side checkout at b7f1a298, whose code and documents are those of the audit's branch at 16cb8d68): the reference pages 0 differ, the documents' check and the settings check without a fault, the stored-evidence check 0 changed or missing; the whole folder of the orchestrator's tests once, 15:38:44 to 15:50:24 UTC, while the third landing's checks ran beside it on the same four cores: Ran 645 tests in 699.708s, FAILED (failures=2, errors=1). The three are three of the tests TLS-127 names as dependent on what else the machine does: test_scheduler RunJob test_a_players_job_is_not_over_while_its_players_run (a 20 s bound passed by 0.006 s), test_locks Run test_the_commands_exit_code_and_the_lock_while_it_runs (its expected text was followed by 'an emulator outside the locks': the landing's unit tests ran their emulators then), and test_scheduler RunJob test_what_a_simulator_job_reads_is_its_commits_and_what_it_writes_is_its_own (its made-up simulator job waits for a free emulator of the machine; the 120 s limit ran out). Each passed alone straight after (111.1 s, 3.3 s, 0.2 s); the third was timed again with each call of the runner measured: 0.6 s on this state and 15.6 s on the state before the batch within the same minute, 66 s on the state before the batch two minutes earlier. Its time follows the landing's emulators, not this batch.
- 2026-12-30, the orchestrator: testing to review.
