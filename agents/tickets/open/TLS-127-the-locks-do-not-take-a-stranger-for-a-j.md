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
- 2026-12-30, senior-coder-2: TLS-127 built (1a137568): a holder's record names the boot and the start of its session; a stop reaches every program of a session shown to be the job's, whatever its process group, and no other session, and says what is still alive; `run` no longer loses a program whose launcher returns at once; a damaged file or a full disk after the start is said in one line, with the command's fate; the named tests no longer depend on the machine's emulators. test_locks 49 OK, test_scheduler with test_run_job 144 OK, the whole folder OK three times in a row (691 tests); no emulator played during the three, so that run is owed at the next landing. For the reviewer: unmarked programs in a session shown to be the job's are stopped too.
- 2026-12-30, code-reviewer: verdict accept for commit 1a137568d14aaea420b9208f5259d2b780fd5b1a: Review of TLS-127 at 1a137568: accept. Folder 691 tests OK once with no emulator playing; other checks pass. Should-fix: the launcher test passes without the on-the-way wait (sleep 0.1 is too short), and starting() matches shells by job id alone, whatever their checkout. Still owed: a run while emulators play.
- 2026-12-30, senior-coder-3: TLS-127, after the review (4b06b6ca): the launcher test's slowed shell now sleeps 0.6 s, so the test fails without the wait for programs that are being started (2 of 2 on a broken copy, 3 of 3 passes on the real script); the texts of locks.py say that a shell, setsid or nohup is known by the job's id alone, whatever its checkout. No code line of locks.py changed. test_locks 49 OK, test_scheduler and test_run_job 144 OK, the whole folder 691 OK three times in a row; no emulator played during them, so the run beside playing emulators is still owed at the next landing.
- 2026-12-30, code-reviewer: verdict accept for commit 4b06b6caa40bc0b9cb59926c0e113d7d2a03c9ff: Review of TLS-127's fixes (4b06b6ca): accept. The launcher test now fails 3 of 3 without the wait and passes 3 of 3 with it; the mark-only gap is named in locks.py; no code line changed. Folder run once, 691 OK, with no emulator playing, so the run beside a playing check is still owed at the next landing.
- 2026-12-30, orchestrator: The four lines above are the agents' own: a senior coder, its reviewer (accept, two should-fix), a second senior coder that put both right without changing a code line of the lock script, and the second look: accept at 4b06b6ca (4 agents, 492,100 tokens). The orchestrator's decisions. (1) The builder's open question: the ticket says a program is stopped 'only when it carries the job's mark'; as built, an unmarked program is also stopped when its session is SHOWN to be the job's (`run` still holds the command's process, or a live program in the session carries the mark). Kept as built: the old script stopped such programs too, a session that is not shown to be the job's is never reached, and both reviewers read it so. (2) Known limits, named in the script's own text and kept for follow-ups: a shell, `setsid` or `nohup` is known by the job's id alone, whatever its checkout (a stranger is reached only under the same id from another lock folder or a mark set by hand); when writing the session into the record failed and the command then cannot be stopped, the kept record has no session and the holder reads as gone while the command runs (two rare faults at once; the old script freed the lock here too). (3) Still owed, and said so by every agent: the three machine-dependent tests beside real, playing emulators; the orchestrator runs them at the fourth landing's play checks, from this ticket's worktree, before the ticket is merged. (4) The builder found about a thousand `queue-*.lock` files in the machine's lock folder: the queue makes one for each checkout's path, and tests that make a queue in a made-up repository without their own lock folder leave one each; nothing holds them; a follow-up. The documents (the commands document's 'Jobs and locks', the page of lock states, guide 11) are written by one writer on the integration branch; then the merge as one commit.
