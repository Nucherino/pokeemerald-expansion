---
id: TLS-127
team: tools
owner_team: engineering
title: The locks do not take a stranger for a job's program, and end every program of a job
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings lk-1 and lk-6 (confirmed by a probe each); the review of the lock test of Dec 30 (a launcher that puts its program in the background and returns at once)
depends_on: -
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py
assignee: senior-coder-2
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
A holder's record names its command's session by a bare number. After a restart of the machine, or when the
number is given out again, a program that has nothing to do with the job counts as the job's: it holds the lock
and, once the job's time is over, it is stopped (a probe stopped an unrelated `sleep`). `stop()` signals one
process group, so a program of the session that made a group of its own (`timeout` does) lives on while the lock
is freed. And when a launcher puts `setsid nohup PROGRAM` in the background and returns at once, `run` can look
while the child is still the shell, `setsid` or `nohup`: it misses the program, ends the job and frees the locks
(9 of 20 tries in the reviewer's script).

## Expected outcome
A lock is held by, and a stop reaches, the programs of the job and no other; a job's detached program is seen
however fast its launcher returns.

## Proposed change
- A holder's record carries the machine's boot id and the start time of the session's first program; a record
  of another boot, or of a number that now belongs to a program started later, is a holder that is gone. A
  program is stopped for a job only when it carries the job's mark.
- `stop()` signals every program the session holds, and says how many were left.
- `run` looks for the job's detached programs until none is in the middle of being started (a program of the job
  whose command is a shell, `setsid` or `nohup` counts as not yet started), within a short limit.

## Accepted when
- One test for each line that fails on today's `locks.py`, with stand-in programs, started without the caller's
  mark as the tests do since `2c0fabee`.
- No test reads the machine's real emulators: the two that do today (the status test and one of the queue's)
  get a stand-in, so the folder passes while a story check runs on the machine.
- Every test of `agents/orchestrator/tests` passes three times in a row.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, orchestrator: from the review and the QA of the lock test's correction (Dec 30): three tests, not two, depend on the machine having no live emulator or on the launcher's race: the status test in test_locks.py, and in test_scheduler.py test_a_players_job_is_not_over_while_its_players_run and the one whose run_job.py call times out after 120 s. The builder's paths are widened to agents/orchestrator/tests/test_scheduler.py for these tests only
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py' (it was 'agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py').
- 2026-12-30, orchestrator: seen on Dec 30 by QA and by a coder, each while a story check ran on the machine: a fourth test that depends on the machine's load, test_locks.py test_a_job_whose_run_was_killed_holds_on_while_its_command_runs ('LockTimeout not raised'); it passed 3 of 3 alone. It belongs to this ticket's third part
- 2026-12-30, orchestrator: Seen by QA on Dec 30 (the batch of TLS-112 and TLS-142, at 69fd24e5): test_scheduler.py's test_a_players_job_is_not_over_while_its_players_run failed alone under 'unshare --pid --fork --mount-proc' every time, also at a load of 0.4 and on a copy of 2e7cc913, and passed alone without unshare. Other whole-folder runs under unshare on the same day passed (257 tests at d32675cf, 312 at 55f1ed44). So the test is not only load-dependent: the builder looks at what the new process namespace hides from it.
- 2026-12-30, orchestrator: From QA of TLS-121 (Dec 30): test_a_players_job_is_not_over_while_its_players_run is not a matter of load: run alone it failed every time under unshare --pid --fork --mount-proc and passed 3 of 3 without it, and it fails the same way with the run_job.py of before TLS-121. (QA of TLS-125 and TLS-142 saw the whole folder pass under unshare once, 320 OK, on the same machine an hour earlier: so it is not every time either.) The builder finds what in the test depends on the process namespace.
- 2026-12-30, orchestrator: One more test that depends on what else runs on the machine, seen three times on Dec 30 while a run of the push gate's checks played the game in another worktree: `test_locks.py`, `test_the_commands_exit_code_and_the_lock_while_it_runs`. `locks.py status` printed a line for each emulator "outside the locks" (the gate's own), and the test's expected text did not allow for it. Seen by the builders of TLS-122 and TLS-150 and by the reviewer of TLS-140, each in a run of the whole test folder; none of their branches changes the locks.
- 2026-12-30, orchestrator: From QA of the second wave (Dec 30, at `7f283828`), on the three tests that failed while another run's four emulators played: the simulator job's test (the 120-second timeout) and the lock status test pass when run with a process list of their own (`unshare`); `test_a_players_job_is_not_over_while_its_players_run` still fails so, and passes in 3.4 seconds in a temporary copy with the count of emulators raised to 24, at a load of 12. So that test fails because the machine's count of four is full, not because the machine is slow.
- 2026-12-30, orchestrator: From the builders and reviewers of TLS-171 and TLS-137 (Dec 30): a fourth test fails under this machine's load and is not caused by their changes (`locks.py` untouched): `test_locks.py`, `Taking.test_what_a_killed_run_left_behind_is_stopped_after_its_limit_by_the_next_job`, with `LockTimeout not raised`. One reviewer saw it fail once when run alone (0.074 s) and pass on the next run alone (0.432 s); a fixer saw it pass six times alone. It belongs to this ticket.
- 2026-12-30, orchestrator: From the second look at TLS-173 (Dec 30, at `0be16297`), for this ticket's builder, the next on `agents/orchestrator/locks.py`: if the holders file is damaged before `bind` reads it, `run` ends in a traceback after its `finally` block stops the command, because the `try` around `bind` catches subprocess.TimeoutExpired, Stopped and OSError only, not LocksDamaged (read from the code, not reproduced). Say whether this ticket's change covers it: one line that says what happened and the command's own exit code, with a test; or name it as left.
- 2026-12-30, orchestrator: From the build and the review of TLS-149 (Dec 30, at `7ad20e9a`; read from the code, not tried), for this ticket's builder: in `agents/orchestrator/locks.py`, `run()`, an OSError while the locks are freed (a full disk) escapes after the command ran, and `run_job.py` then prints 'does not run' for a job that did run. Only `LocksDamaged` is caught around the release. The line a caller gets must say that the command ran. A test that fails without it.
- 2026-12-30, orchestrator: assignee set to 'senior-coder-2' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
