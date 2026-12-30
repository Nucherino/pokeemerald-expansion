---
id: TLS-203
team: tools
owner_team: engineering
title: A top-up's earlier rows come with their settings, and the same rows are one work
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: found by the reviewers of TLS-151
evidence: the review of TLS-151 (`00f542df`) and the review of its documents (`d1a6f53a`), each by reading the code and by runs in made-up rounds: `run_job.py` (`put_earlier`) copies the rows of the earlier result files and not the `.json` that lies beside each (the settings the simulator wrote for them: the ROM, the simulator's version, the switches), so the simulator's own stop for 'had other settings' does not fire for the copied rows; in played mode a fight's key holds no `config`, so a hand-written played-mode job with `builds_on` counts rows of another ROM as fought and does not fight them (the planner `sim_jobs.py` writes controlled lines only, where such rows are fought again); the same rows stored packed and plain have two sha1 and count as two works (a made-up queue printed 'same rows packed and plain: both queued'); rows of two earlier files that both hold a fight are stored twice (counted once by the readers)
depends_on: -
paths: agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_scheduler.py
assignee: coder-134
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_run_job test_scheduler test_sim_jobs; python3 tests/evidence_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
Since TLS-151 a simulator job in the queue can name earlier result files of its round, and the job runner writes
their rows where the job writes, so that the simulator fights only what is missing. The rows travel without the
settings they were fought under. A job that tops up results of another ROM or of other switches is therefore not
stopped by the simulator's own check: in controlled mode it fights those cells again and stores both in one file,
which `agents/sim/README.md` says a file never holds ("A CSV takes one config only"); in played mode it takes the
other ROM's fights as its own. Nothing of this can happen without the owner's yes for a simulator job, and no such
job has run. It is a fault in how balance numbers would be put together, found before the first one.

## Expected outcome
A top-up whose earlier rows were fought under other settings than the job's does not start: one line says which
file and which setting differ, before anything is written. The same rows are the same work whether they are stored
packed or plain. The simulator's files are not changed.

## Proposed change
- `run_job.py`: each named earlier file must have its settings file beside it (the `.json` the simulator writes),
  held by the job's commit like the result itself; the settings of all named files must agree with each other in
  what the simulator compares (the builder reads `agents/sim/sim.py` for which keys those are and changes nothing
  there); the first one is written beside the job's `--out`, so that the simulator's own stop fires when the job's
  settings differ. A missing or differing settings file refuses the job before anything is written.
- `scheduler.py`, `same_work`: the sha1 of a named file is taken of its rows as unpacked, so that packed and
  plain are one work (or the builder shows why the stored bytes must stay, and the document says that two jobs
  can then fight the same new fights).
- Rows that two earlier files both hold: written once, or left and said: the builder says which and why.
- The opening text of `run_job.py` says what is true of controlled and of played mode.
- No file under `agents/sim/` and no stored result changes. No simulator is run: every try is a made-up round.

## Accepted when
- New tests, each failing without the change: earlier rows whose settings name another ROM refuse the job with
  nothing written; earlier files whose settings differ from each other refuse it; a job whose earlier files agree
  runs and its folder holds the settings beside the rows; the same rows packed and plain are refused as the same
  work (or the documented alternative).
- The tests of TLS-151 pass unchanged; `python3 tests/evidence_check.py`: 0 changed or missing.
- `git diff` over `agents/sim/`, `agents/config/` and `agents/orchestrator/job_auth.py` is empty.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ag.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix that two reviews of TLS-151 found, of the kind the owner's answer O27 names (it only adds refusals to the job runner and changes no rule of the gate); filed after that answer and approved under CLAUDE.md (tool fixes are built without asking), and reported to the owner as outside the set that was put before them (page 3 of the questions); its paths name no frozen surface of the audit: no file under agents/sim/ (the simulator is read, not changed), no calibration data, no saved game, no stored result, not .claude/settings.json; no simulator is run. It is built before the queue's other open tickets, because it concerns how balance numbers would be put together.
- 2026-12-30, the orchestrator: assignee set to 'coder-134' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
