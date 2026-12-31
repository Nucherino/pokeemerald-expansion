# Triage a failed lock

A job did not get its locks (`lock-timeout`, exit code 74), ran past its limit (`timed-out`, 76), or a build was
refused (`no build now`). Find what held it and what is safe to do. Every step here only reads. How the locks
work: [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks".

**Who runs it:** anyone with a checkout. Another's job is not yours to stop, and the locks are not yours to edit.

## Preconditions

- You have the printed line, or the record that holds it. Keep it.
- You are at the root of the checkout where it failed. The locks are one folder for the whole machine, all
  checkouts together: `~/.cache/monotype-locks`, or the folder that `MONOTYPE_LOCKS` names.
- Do not run the job again yet. A job that asks for locks can stop what a killed job left behind.

## Command or action

### 1. Name the failure

| You see | From | Exit code |
|---|---|---|
| `lock-timeout: the job ID waited N s for its locks ... and gives up: ...` | `locks.py run` | 74 |
| `lock-timeout: the job ID is run from inside the job P, ...`: refused at once, without a wait. Start the job after P has ended, not from inside it | `locks.py run` | 74 |
| `timed-out: the job ID ran longer than the N minutes a KIND may take; it is stopped` | `locks.py run` | 76 |
| `NAME: failed in N s: lock-timeout: ...` (or `timed-out: ...`) | the push gate | 1; 74 or 76 in the record |
| `... *** no build now: ...` | `make`, which asks `locks.py busy` | 2 |

`run` passes its command's own exit code on. So a 74 or 76 without one of these lines is the command's own.
A job id `check-NAME-...` is the push gate's check `NAME`.

### 2. What holds what now

```sh
python3 agents/orchestrator/locks.py status
```

On Dec 30, with nothing held (`...` is the home folder, cut):

```text
0 jobs hold locks; 0 of 4 emulators in use; the locks are in .../.cache/monotype-locks
```

Before that last line comes one line for each holder, and one for each emulator that no lock accounts for. A
holder's line names the job, its kind, what it holds, its checkout, since when, its process and its state.

### 3. Does anything play this checkout's ROM

```sh
python3 agents/orchestrator/locks.py busy
```

It prints nothing (exit code 0), or one `no build now: ...` line that names the process (exit code 1). A
warning on the error output with exit code 0 is not a clear answer
([run the push gate](10-run-the-push-gate.md), "Preconditions").

### 4. What the failure log says

```sh
tail -n 5 "${MONOTYPE_LOCKS:-$HOME/.cache/monotype-locks}/failures.jsonl"
```

One line a failure: `job`, `kind`, `state`, `seconds`, `held_by`, `at`. On Dec 30 this machine had no file yet
(path cut):

```text
tail: cannot open '.../failures.jsonl' for reading: No such file or directory
```

### 5. The kind's limit

```sh
grep '^| `story-check` ' docs/ops/reference/queue-and-locks.md
```

```text
| `story-check` | `blocking-test` | 4 | 4 | `story` | 150 | 1 | no | - | `any` | - | `uv run tests/play/story_check.py`; ...
```

The columns and the wait for a lock are in [the queue and the locks](../reference/queue-and-locks.md).

## Expected result

The holder's state says what the repository does by itself ([the picture of the locks](../diagrams/2-locks-in-time.md)
shows it in time, [lock and job states](../reference/lock-states.md) each state and exit code):

| `status` says | What happens | What you do |
|---|---|---|
| `running` | the job goes on and frees its locks when it ends | wait for it |
| `gone (the next job takes over)` | the next job that asks takes over and says `took over from the job ...` | nothing to the locks |
| ``its `run` is gone and its command still runs`` (or `what its command left behind still runs`) | the lock stays held until the job's limit; then the next job that asks stops what is left, says `stopped what was left of the job ...` and takes over; what it may not stop, or could not, it names with `could not stop all that was left of the job ...`, and the lock stays held while it is counted; what outlived the first program of a session in a players job is never stopped for that alone. Past the limit, where only that is left, the next job stops none of it, a shell there neither: it says `could not stop all that was left of the job ...`, and the lock stays held until those programs end. Where `run` could neither write the command's session at the start nor stop the command, there is no limit: no job stops anything, and the lock stays held until those programs end | wait for the limit, or tell the orchestrator; where there is no limit, only tell the orchestrator. No script ends what outlived such a session: the orchestrator finds whose it is |
| `an emulator outside the locks: ...` | it is counted; a job waits while there is no room | find whose it is; do not stop another's |

**Recovery that the repository defines:**

- Your own `locks.py run`: Ctrl-C, SIGTERM or SIGHUP stops its command and frees its locks.
- A job that failed is not tried again by itself. Run it again only when `status` shows that what held it is
  gone:
  - a check of the gate: only whoever brings the change to `dev` (the orchestrator), with `--only NAME`. It
    writes a record, and can build and start emulators. The preconditions of
    [run the push gate](10-run-the-push-gate.md) hold; before a build, step 3's `busy` is clear. First copy the
    failed record. A committed record is never written over: a new run writes `NAME.run-2.json` beside it, and a
    check whose committed record is a pass is not run again. An uncommitted record in the folder is written again,
    so copy it first.
  - a part of a check: the orchestrator's; [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Which checks for which
    change".
  - a job of the queue: the orchestrator records what happened; the queue offers it again only as often as its
    kind's retries say.

**What it does not define:**

- No command frees a lock by hand. `locks.py` has `status`, `busy` and `run`.
- Deleting a lock's file by hand is not a documented way. With the holders file gone, `status` reads
  `0 jobs hold locks; ...` though the jobs may still run, and two jobs can then use the same run folders.
- One case is named by the script itself. For a holders file that cannot be read, `status` shows no holder, only
  one line (wrapped here, the folder cut):

  ```text
  no locks: .../holders.json cannot be read as the list of what holds the locks. Nothing is taken or freed
  until it is put right; delete it only when nothing that `locks.py status` could not show you is running,
  and never while
  `grep -Elas 'MONOTYPE_JO[B]=|locks\.py.ru[n]|run_job\.py|pre_push\.py' /proc/[0-9]*/environ /proc/[0-9]*/cmdline`
  lists a process (the processes of jobs). That command only reads. An empty list alone is not enough: a
  program started by hand or by another user may not be in it
  ```

  Leave the deleting to the orchestrator.

**What the locks do not hold:**

- For a kind with `detached` programs, a shell, `setsid` or `nohup` with the job's id that names this lock folder
  counts as the job's, whatever its checkout ([`WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks").
- When `run` cannot write its command's session into the record, cannot stop the command and cannot write the
  record again, the holder may read as gone once `run` has ended, while the command still runs. It takes all three
  faults; `run` says `the record of the job ID could not be written either ...`.

A program that someone starts by hand takes no lock: only `run` takes one (the first lines of
[`locks.py`](../../../agents/orchestrator/locks.py)).

## Evidence to inspect

- The line in `failures.jsonl`. For a check: `why` and `exit_code` in `agents/results/checks/<commit>/NAME.json`,
  or in the newest `NAME.run-M.json` after a rerun. A part's record is `NAME.part-K-of-N.json`, and
  `NAME.part-K-of-N.run-M.json` after a rerun.
- Tests in [`test_locks.py`](../../../agents/orchestrator/tests/test_locks.py):
  - refusals: `test_two_jobs_of_one_group_the_second_waits_and_fails_at_its_limit`,
    `test_a_job_that_cannot_have_its_locks_ends_with_the_named_state`,
    `test_a_command_that_runs_too_long_is_stopped_with_what_it_started`,
    `test_a_holders_file_that_cannot_be_read_stops_every_job_and_is_not_overwritten`,
    `test_the_message_for_a_damaged_holders_file_names_a_command_that_lists_who_is_there`,
    `test_the_guard_is_not_waited_for_without_end`;
  - recovery: `test_a_lock_whose_holder_died_is_taken_over_and_said_so`,
    `test_a_job_whose_run_was_killed_holds_on_while_its_command_runs`,
    `test_what_a_killed_run_left_behind_is_stopped_after_its_limit_by_the_next_job`,
    `test_a_run_that_is_asked_to_stop_stops_its_command_and_frees_its_locks`;
  - what is not stopped or not freed:
    `test_a_program_without_the_jobs_mark_is_not_stopped_and_the_lock_stays_held`,
    `test_the_lock_stays_held_while_something_could_not_be_stopped`,
    `test_a_holders_file_damaged_after_the_command_was_started`,
    `test_a_full_disk_when_the_locks_are_freed_does_not_hide_that_the_command_ran`;
  - other lines: `test_a_job_runs_once_and_an_unknown_kind_is_an_error`,
    `test_an_emulator_started_outside_the_locks_is_counted`, `test_an_emulator_on_this_checkouts_rom`,
    `test_a_build_beside_an_emulator_is_refused_with_one_line` (needs `make` and the compiler).
- The gate's record of a job that got no locks:
  [`test_pre_push.py`](../../../agents/orchestrator/tests/test_pre_push.py), `test_a_check_that_never_ran`.

## If it fails

| Line or finding | Next |
|---|---|
| `the job ID already holds locks on this machine: a job runs once` (exit 74, no line in the log) | it runs already; look at `status`; start no second one |
| `no locks: ... holders.json cannot be read ...` (exit 2) | stop; run the `grep` command that the line prints (it only reads); give the line and the list to the orchestrator; delete nothing |
| `no locks: the locks of the job ID could not be taken: ... Its command was not started` (exit 2) | nothing ran; tell the orchestrator, who has the disk or folder put right |
| `no locks: the guard of the locks (...) was not free for 30 s: ...` | a process holds it; no command frees it; tell the orchestrator |
| `'<kind>' is not a kind of job in agents/config/resources.yaml: ...` (exit 2) | take a kind from the reference page |
| `stopped: the job ID was asked to stop (...)` | someone's signal stopped it; find out whose before a new run |
| `timed-out` again | tell the orchestrator; do not raise the limit |
| a holder names a process that has nothing to do with the job | start no job; tell the orchestrator. A session without the job's mark is not stopped, and the lock stays held while it lives |
| `could not stop all that was left of the job ...` | the lock stays held unless a `took over from the job ...` line follows (`status` says). For a players job the line ends `; what outlived the first program of its session is not stopped for that alone, and holds the locks until it ends`; where only that was left, nothing was tried. Find whose the named process is; tell the orchestrator |
| `the job ID is over, and of its programs N still alive (process ...)` | `status` shows whether the lock is still held (it is while a program of the command's session lives; in a players job also for a listed program, or what outlived the first program of a session); tell the orchestrator |
| `the locks of the job ID could not be freed: ... Its command ...` | the end of the line says what became of the command; tell the orchestrator, who has the disk freed or the holders file put right; the next job takes the locks over once `run` and what it started have ended |
| `no locks: the command of the job ID was started, then the locks could not be written: ...` | the end of the line says whether the command ran to its end, was stopped (`has ended` where programs are left), or could not be stopped (then it still runs), and names what is still alive; tell the orchestrator; no new run before the cause is put right |

## Blast radius

`status` and `busy` take and free nothing; they can create the lock folder, which is outside the checkout. A
`run` that asks for locks is another matter: it can stop what is left of a killed job whose limit is past, and only
in a session where a program carries that job's mark (`MONOTYPE_JOB`).

## Rollback

The repository defines no rollback for this: a stopped job is not resumed, and no command restores a lock. Stop
and ask the orchestrator.

## Escalation

- The orchestrator: a damaged holders file or guard, another's job that holds a lock, a timeout that repeats.
- The owner, through the orchestrator: a run that costs tokens ([guide 14](14-escalate-owner-gated-work.md)).
