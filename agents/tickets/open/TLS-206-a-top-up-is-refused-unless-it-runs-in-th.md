---
id: TLS-206
team: tools
owner_team: engineering
title: A top-up is refused unless it runs in the simulator's controlled mode
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the review of TLS-203
evidence: the review of TLS-203 at `afd4da06` and its second look (both in that ticket's Log, Dec 30): a top-up in played mode whose skill, seed, levels file or healed setting differs from the earlier rows' starts and mixes them; `agents/sim/sim.py`, `save_run`, stops a run under other settings only `if others and args.mode == "controlled"`; `agents/orchestrator/run_job.py`, `earlier_rows`, compares of the job's own settings only the ROM; `agents/orchestrator/sim_jobs.py` writes controlled lines only
depends_on: -
paths: agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py
assignee: coder-169
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_run_job test_scheduler test_sim_jobs; python3 tests/evidence_check.py
tokens: 0
---

## What
A queue job may name earlier result files of its round (`builds_on`), so that the simulator fights only what
they lack (TLS-151). Since TLS-203 the job runner refuses such a job when the earlier rows are of another ROM or
of settings that differ among themselves, and it writes the earlier settings file beside the job's rows, so that
the simulator's own comparison stops a job whose settings are others. That comparison is made in the controlled
mode only. In the played mode, which is the simulator's default when a command names no mode, nothing compares
the job's own skill, seed, levels file or healed setting with the rows it builds on: the job starts, fights, and
stores its fights beside rows fought under other settings. The planner writes controlled lines only, so such a
job is written by hand. The job runner's opening text also says, without its condition, that a later try of such
a job is refused; that holds only while the earlier try's settings file is still in the job's folder.

## Expected outcome
A job that builds on earlier rows and would not run in the controlled mode is refused before anything is
written, with one line that names the field and the mode. A top-up in the controlled mode runs as today. The job
runner's opening text says what holds, and no sentence promises a refusal that depends on a file an earlier try
may not have left.

## Proposed change
- `agents/orchestrator/run_job.py`: where a top-up's other faults are refused (before the start, before any
  write), a job with `builds_on` whose command does not ask for the controlled mode is refused: the command's
  last `--mode` decides, as the simulator reads it, and a command without one is the played mode. The line says
  that a top-up runs in the controlled mode only, and why.
- The opening text: the paragraph on the played mode says the new refusal in place of what a played-mode job
  does today.
- Tests in `agents/orchestrator/tests/test_run_job.py`: the made-up top-up jobs of the class `TopUp` name the
  controlled mode in their command (their fixture; each changed line is named in the report), and new tests hold
  the refusal.
- Nothing under `agents/sim/` changes and no simulator is run. `scheduler.py` and `sim_jobs.py` are not changed
  here (the planner's own text goes with TLS-194, which changes that script).

## Accepted when
- New tests, each failing without the change: a top-up whose command names no mode, and one that names
  `--mode played`, are refused by the job runner with nothing written (no job folder, no file under `--out`, no
  settings file, no record of a start; the lock is free afterwards) and exit code 3, and the line names
  `builds_on` and the mode; a command that names two modes is judged by the last one; the same job with
  `--mode controlled` runs as before.
- Every older test of the three files named under `tests` passes; the only changed lines of older tests are in
  the fixture that makes the top-up's command, and the report names them.
- A job without `builds_on` in the played mode runs as before (a test says so).
- `git diff` against the base for `agents/sim/`, `agents/config/`, `agents/orchestrator/job_auth.py`,
  `agents/orchestrator/locks.py`, `agents/orchestrator/scheduler.py` and `agents/orchestrator/pre_push.py` is
  empty; `python3 tests/evidence_check.py` ends with 0 changed or missing.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aj.md.
- 2026-12-30, orchestrator: Filed from the two reviews of TLS-203 (both left one should-fix open on purpose: closing it takes a refusal that ticket did not ask for). Approved by the orchestrator under the owner's answer of Dec 30, 16:25 UTC (the audit's ledger, O29: a follow-up is self-approved only when it changes no rule): it adds one refusal to the job runner for a job that only a hand-written command makes (the planner writes controlled lines only), changes no rule of the project, no setting, nothing under agents/sim/ and nothing of the game or its balance. Built after TLS-143, which changes the same script.
- 2026-12-30, the orchestrator: proposed to approved. a tool fix that needs no yes of the owner's (O27, O29): one more refusal before a simulator job starts, for a job the planner never writes
- 2026-12-30, the orchestrator: assignee set to 'coder-169' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, orchestrator: For its reviewer, its fixer or the next builder in run_job.py (TLS-143), from the writing of DOC-031 (Dec 30): the opening text of run_job.py says of a row that two named files hold that 'its readers count such a fight once'. That holds for the scripts of agents/sim/calibration/ only; bands.py, fit.py, floor.py, gym_level.py and rival_shift.py count both rows of a played fight they take, and read no controlled row (tried by a writer, the reviewer and the second look, each with made-up tables). Once a top-up is refused outside the controlled mode, the sentence can say so exactly.
