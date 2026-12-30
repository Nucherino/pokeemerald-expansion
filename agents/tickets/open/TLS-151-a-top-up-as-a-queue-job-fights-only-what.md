---
id: TLS-151
team: tools
owner_team: balance
title: A top-up as a queue job fights only what is new
status: implementing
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
reviewer: -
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
