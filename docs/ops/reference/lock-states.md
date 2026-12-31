# Lock and job states

Two things have states: a job that holds a machine's locks (`agents/orchestrator/locks.py`), and a job in the
queue (`agents/orchestrator/scheduler.py`). To handle a failure:
[guide 11, triage a failed lock](../how-to/11-triage-a-failed-lock.md). The limits of each kind of job:
[the queue and the locks](queue-and-locks.md). How both behave: [`WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and
locks".

## Look

Run at the repository's root. Neither command takes or frees a lock, or changes the queue. `locks.py status` can
make the locks' folder and its guard file, outside the checkout.

```
python3 agents/orchestrator/locks.py status
python3 agents/orchestrator/scheduler.py status
```

With nothing held and nothing queued (`...` is the home folder, cut):

```
0 jobs hold locks; 0 of 4 emulators in use; the locks are in .../.cache/monotype-locks
0 jobs: 0 waiting, 0 assigned, 0 running, 0 done, 0 stopped
```

## A holder's line in `locks.py status`

One line for each job that holds locks. A job that still waits has no line. Tests are in
`agents/orchestrator/tests/test_locks.py`.

| The line ends with | Means | What ends it | Shown by |
|---|---|---|---|
| `running` | its `run` process is alive | the command and its detached programs end, or the time limit | `test_the_commands_exit_code_and_the_lock_while_it_runs` |
| "its `run` is gone and its command still runs (process N)" | `run` was killed, or it ended and could not stop a program of its command's session | the command ends; past the limit, the next job that asks stops it if a program in that session carries the job's mark; if not, or if the stop fails, it says `could not stop all that was left of the job ...` and the lock stays held. Where `run` could neither write the session at the start nor stop the command, there is no limit: no job stops it, and the lock stays held until those programs end | `test_a_job_whose_run_was_killed_holds_on_while_its_command_runs`, `test_a_program_without_the_jobs_mark_is_not_stopped_and_the_lock_stays_held`, `test_the_lock_stays_held_while_something_could_not_be_stopped`, `test_a_command_that_could_not_be_recorded_or_stopped_holds_its_lock` |
| "its `run` is gone and what its command left behind still runs (process N)" | `run` was killed or ended; detached programs go on, or what one left in its session does | the same, but what outlived the first program of its session is not stopped for that alone: it ends by itself or by hand | `test_a_killed_run_of_such_a_job_holds_its_lock_while_the_program_runs`, `test_what_a_player_leaves_in_its_session_holds_the_lock_and_is_not_stopped`, `test_after_a_killed_run_what_a_player_left_holds_the_lock_past_the_limit` |
| `gone (the next job takes over)` | nothing of the holder is left, or the machine was started again since, or its numbers now belong to later programs (where there is no start to compare, in the record or of a session's first program, the number alone says who holds) | the next job that asks takes over and says so | `test_a_lock_whose_holder_died_is_taken_over_and_said_so`, `test_a_holder_of_another_boot_is_gone_and_what_has_its_numbers_now_is_left_alone`, `test_a_session_number_that_was_given_out_again_is_not_the_holders`, `test_a_record_of_the_script_of_before_holds_as_it_did`, `test_a_session_number_whose_new_first_program_has_ended_holds_and_is_not_stopped` |

Past the limit, no program of the command's session and none of the detached programs may be left, and only what
outlived the first program of a session still holds. The next job that asks then stops none of it, a shell there
neither: it says `could not stop all that was left of the job ...`, and the lock stays held until those programs
end (`test_after_a_killed_run_a_shell_a_player_left_is_not_stopped_at_the_limit`).

A line that starts `an emulator outside the locks:` is not a holder: an emulator that no lock accounts for. It is
counted (`test_an_emulator_started_outside_the_locks_is_counted`).

## How `locks.py run` ends

| Exit code | State | When | Written beside the locks | Shown by |
|---|---|---|---|---|
| the command's own | - | the command and its detached programs ended; if the locks then cannot be freed, one line says so | - | `test_the_commands_exit_code_and_the_lock_while_it_runs`, `test_a_full_disk_when_the_locks_are_freed_does_not_hide_that_the_command_ran` |
| 74 | `lock-timeout` | no locks within the wait; the command did not start | a line in `failures.jsonl` | `test_a_job_that_cannot_have_its_locks_ends_with_the_named_state` |
| 74 | `lock-timeout` | the same job id already holds locks | nothing | `test_a_job_runs_once_and_an_unknown_kind_is_an_error` |
| 74 | `lock-timeout` | asked for from inside a job (`MONOTYPE_JOB`) that alone is in its way: refused at once, the command did not start | a line in `failures.jsonl`, 0 s | `test_a_job_that_would_wait_for_the_job_it_runs_in_is_refused_at_once`, `test_a_run_inside_a_run_of_the_same_group_is_refused_and_not_waited_out` |
| 76 | `timed-out` | longer than the kind's minutes; stopped | a line in `failures.jsonl` | `test_a_command_that_runs_too_long_is_stopped_with_what_it_started` |
| 128 + N | - | `run` got SIGTERM, SIGHUP or Ctrl-C; command stopped, locks freed (held while a program of the command's session is still alive, or, for a kind with detached programs, one of those or what outlived the first program of a session with the job's mark) | - | `test_a_run_that_is_asked_to_stop_stops_its_command_and_frees_its_locks` |
| 127 | - | the command could not be started | - | `locks.py`, `run` |
| 2 | - | unknown kind, or the locks cannot be read or written before the start (a damaged holders file, a guard that is not let go, a full disk, a folder it may not write): the command does not start. The locks cannot be written right after the start: the command is stopped (one that had already ended keeps its own code if its kind has no `detached` programs) | - | `test_no_command_and_an_unknown_kind`, `test_a_full_disk_at_the_first_write_is_one_line_and_nothing_is_started`, `test_a_holders_file_damaged_after_the_command_was_started`, `test_a_full_disk_right_after_the_start_is_not_a_command_that_could_not_start` |
| none | - | `run` was killed (SIGKILL): the command goes on, the lock stays held | - | `test_a_run_that_is_killed_leaves_its_lock_held_while_its_command_runs` |

`python3 agents/orchestrator/locks.py busy` ends with 1 and a `no build now:` line when something plays this
checkout's ROM, else with 0.

The locks' folder is `~/.cache/monotype-locks`, or the folder `MONOTYPE_LOCKS` names. It holds `holders.json`
(who holds what), `guard.lock` and `failures.jsonl`. Do not delete a file there to free a lock: guide 11 says what
is and is not defined.

## A job in the queue

States: `waiting`, `assigned`, `running`, `done`, `stopped`, `withdrawn`. By rule only the orchestrator queues a
job and records what happens to it; these words write the queue. Tests are in
`agents/orchestrator/tests/test_scheduler.py`.

| From | What happens | To | Condition | Shown by |
|---|---|---|---|---|
| - | `add` | `waiting` | every job of the plan passes, else none is added | `test_add_a_dry_run_a_plan_and_what_happened` |
| `waiting` (pool) | `plan`, without `--dry-run` | `assigned` | a free slot; the job is not held | `test_first_come_inside_one_priority_and_a_job_keeps_its_slot` |
| `assigned` | `event started` | `running` | still not held | `test_what_may_follow_what` |
| `waiting` (here) | `event started`, or `run_job.py ID --here` | `running` | not held; no unreadable entry may be running; no other queued job runs here | `test_on_this_machine_one_queued_job_at_a_time_and_tests_first`, `test_a_running_entry_that_was_damaged_still_holds_what_it_held` |
| `running` | `event heartbeat` | `running` | - | `test_a_lost_slot_a_long_run_and_the_second_failure` |
| `running` | `event done` | `done` | pool: with `--session-ended` or `--record` | `test_done_frees_the_slot_and_the_next_plan_gives_it_again` |
| `assigned`, `running` | `event failed` | `waiting` | a retry is left; pool: with `--session-ended` or `--record` | `test_failed_puts_the_job_back_and_then_stops_it` |
| `assigned`, `running` | `event slot-lost --session-ended` | `waiting` | pool only; a retry is left | `test_a_job_that_got_a_slot_and_never_started_is_reported`, `test_what_may_follow_what` |
| `assigned`, `running` | `event failed` or `event slot-lost` | `stopped` | no retry is left; pool: `failed` with `--session-ended` or `--record`, `slot-lost` (pool only) with `--session-ended` | `test_a_kind_without_a_retry_stops_at_its_first_failure` |
| `waiting`, `stopped` | `event withdrawn --reason` | `withdrawn` | a reason; one entry has the id | `test_a_job_that_waits_on_a_slot_or_here`, `test_a_job_that_failed_or_is_stopped` |
| `assigned` | `event withdrawn --reason` | `withdrawn` | a reason; one entry has the id; pool: with `--session-ended` | `test_an_assigned_pool_job_frees_its_slot_only_when_its_session_was_ended` |
| not whole, and not `running`, `done` or `withdrawn` | `event withdrawn --reason` | `withdrawn` | a reason; one entry has the id; `--session-ended` unless it is `waiting` or `stopped` | `test_an_entry_that_is_not_whole_blocks_nothing_once_withdrawn`, `test_an_entry_that_is_not_whole_and_may_run_here_needs_the_word` |

No event moves a `done` or a `withdrawn` job. A `stopped` job can only be withdrawn. `event withdrawn` is refused
in one line, and nothing is written, for a reason with a line break, for `--slot`, and for an entry whose history
is not a list (`test_a_reason_is_one_line_and_no_slot_is_named`,
`test_a_history_that_is_not_a_list_is_refused_in_one_line`).

What `plan` prints and that moves no state:

| Order | Means |
|---|---|
| `HELD` | the job lacks a yes or an approval that covers it, it is idle simulator work while `pool.idle_simulator_allowed` is not true, a limit is reached, its history is not a list, or it is for a slot and it is a players job while `pool.players_run_measured` is not true, its commit is a tag's or another object's id, or (without `commit: any`) `dev` does not show it |
| `WAITS` | no slot, or another job runs here, or an entry of the queue cannot be read |
| `RUN HERE` | the command to run it on this machine |
| `LOOK` | a slot's job has not started, or sends no "still running" file, for over 30 minutes |
| `STOP` | the job has run longer than its kind's minutes |
| `TICKET` | a job is `stopped`: open a ticket |
| `INVALID` | the queue's entry is not whole; it is never planned |

## `run_job.py`: what it returns and writes

Only a job of the queue is run with it ([`WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks"). The tests
are in `agents/orchestrator/tests/test_scheduler.py`.

| Exit code | Means | Shown by |
|---|---|---|
| 0 | ran; record state `done` | `test_a_made_up_job_runs_here_to_its_record` |
| 1 | ran, and not `done`; or the queue did not take its end; or its record could not be written | `test_a_failure_goes_back_once_and_then_stops`; `test_on_a_slot_the_line_says_that_the_command_ran` (in `test_run_job.py`) |
| 3 | does not run; one line says why | `test_two_runs_of_one_job_at_once_and_a_second_job_beside_it` |

| Written | Where | When |
|---|---|---|
| for a job with `builds_on`, the rows of the files it names, the header once | the file its `--out` names, in the job's folder | before the command starts and before its locks are taken; a file there that begins with these rows is kept |
| for a job with `builds_on`, the settings file of the first file it names | beside the `--out` file, ending `.json` | with the rows; one there that begins with these runs and holds no run with other settings is kept |
| the job's record, `record-tryN.json`: state `done`, `failed`, `lock-timeout` or `timed-out` | `agents/results/rounds/ROUND/jobs/ID/` if the job names a round, else `agents/runs/jobs/ID/` | the try ends |
| `still-running.json` | beside the record | every minute, removed at the end |
| `record-tryN.json.part`, to see that the record can be kept | beside the record | written and removed before the command starts; one that a cut-off run of this try left is removed first; where git tracks a file of that name the job does not run |
| the job's state, tries, slot, reason and history | `queue.json` in `agents/orchestrator/` | by `scheduler.py`; by `run_job.py` only with `--here` |
