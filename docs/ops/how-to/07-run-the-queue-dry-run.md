# Run the queue's dry run

See what the queue holds and what `plan` would order now, without recording or starting anything. Every command
here only reads. What the queue keeps to: [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks".

**Who runs it:** anyone with a checkout. The words that write the queue are the orchestrator's.

## Preconditions

- You are at the repository's root.
- The queue read is your checkout's file `queue.json` in `agents/orchestrator/`. No such file reads as an empty
  queue. A pool machine reads the copy that `dev` holds on GitHub, so your checkout's answer can differ from it.
- The settings read are your checkout's `agents/config/resources.yaml`.
- A job for a slot can also be held for its commit, which is looked up in your checkout's `origin/dev` as you
  last fetched or pushed it.
- Type `--dry-run`. `plan` without it records each job that it gives a slot as assigned.

## Command or action

Outputs are from Dec 31. `...` marks what was cut. Your queue holds other jobs: counts, ids and times differ.

### 1. What the queue holds

```sh
python3 agents/orchestrator/scheduler.py status
```

```text
story-1-of-5-a28f6a81-ea2b242d: done, gate-part, pool, try 0
...
story-2-of-5-c21b6ed7-27f8bf6a: stopped, gate-part, pool, try 1, the slot was lost
...
12 jobs: 0 waiting, 0 assigned, 0 running, 11 done, 1 stopped
```

One line for each job comes first: id, state, kind, where it runs, try, and a reason if there is one.

### 2. What would be ordered now

```sh
python3 agents/orchestrator/scheduler.py plan --dry-run
```

```text
nothing to do
dry run: nothing was recorded, and nothing was started
```

`--now`, with a time like `2026-12-30T10:00:00Z`, asks for that moment instead.

### 3. A made-up day, to see the lines

A queue prints an order only when one of its entries needs one. `replay` plays the made-up day of
[`lost-slot.json`](../../../agents/orchestrator/tests/lost-slot.json) with a made-up clock. Its pool and its
spending approval exist only inside the replay.

```sh
python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
```

```text
2027-01-05T09:00:00Z added sim-fire, sim-water, story
2027-01-05T09:01:00Z START: slot 1 takes story (story-check) at commit 1111111111: a session with the brief ...
...
2027-01-05T09:55:00Z LOOK: sim-fire on slot 3 has sent no 'still running' file for 35 minutes (two are ...
2027-01-05T09:56:00Z REFUSED: sim-fire: end the session of slot 3 first (a slot is free only when its ...
2027-01-05T09:58:00Z sim-fire: slot-lost (the slot was lost), try 1: stopped, a ticket is asked for
...
2027-01-05T10:00:00Z TICKET: sim-fire failed 1 times (the slot was lost) and is stopped: open a ticket for it. To run the work again: a new entry with a new id, its own result folder if it writes results, `repeat_on_purpose` and, where the job needs one, the owner's yes for it.
...
2027-01-05T11:40:00Z STOP: story on slot 1 has run 155 minutes, and a story-check may take 150: stop it, ...
...
end: sim-fire: stopped, sim-share, pool, try 1, the slot was lost
end: sim-water: done, sim-share, pool, try 0
end: story: assigned, story-check, slot 1, try 1, timed-out
end: 3 jobs: 0 waiting, 1 assigned, 0 running, 1 done, 1 stopped
```

### 4. Nothing changed

```sh
git status --short
```

On a clean tree it prints nothing, before and after the steps above.

## Expected result

All three commands exit 0. `status` ends with the count of jobs, the dry run with `dry run: ...`.

A plan's lines are orders for the orchestrator's session. Do not run a command that a line names.

| Line starts | What it says | What follows |
|---|---|---|
| `START:` | a free slot would take the job | the orchestrator's order; a dry run gives no slot |
| `RUN HERE:` | the next job for the orchestrator's machine | the orchestrator's order |
| `HELD:` | the job may not run; the line says why | report it; a missing yes is the owner's |
| `WAITS:` | a slot or the machine is taken, or an entry that may be running cannot be read | as the line says |
| `LOOK:` | a job is silent, or got a slot and never started | the orchestrator looks at that session |
| `STOP:` | a job has run longer than its kind may | the orchestrator stops it |
| `TICKET:` | a job failed and has no retry left | the orchestrator opens a ticket |
| `INVALID:` | an entry of the queue is not whole | the orchestrator puts it right |

A held job's line, as `test_add_a_dry_run_a_plan_and_what_happened` expects it:

```text
HELD: fleet (fleet-share): the spending approval does not cover fleet-share jobs: it covers script-check, build, unit-tests, smoke, play-checks, story-check, gate-part (spending.covers.kinds); any other job needs an entry for its round, and this one names no round (spending.rounds).
```

## Evidence to inspect

Tests in [`test_scheduler.py`](../../../agents/orchestrator/tests/test_scheduler.py):

- `test_add_a_dry_run_a_plan_and_what_happened`: a dry run leaves the queue file byte for byte.
- `test_the_real_queue_and_the_replay_write_nothing`: the replay and a dry run change neither the queue file
  nor the settings.
- `test_a_lost_slot_a_long_run_and_the_second_failure`: the lines of the made-up day.
- `test_settings_that_cannot_be_read_are_refused_in_one_line`: a setting that is not whole.

## If it fails

A line that starts `refused:` comes with exit code 1.

| The line | Next |
|---|---|
| `refused: '<word>' is not a time like 2026-12-30T10:00:00Z` | write the time in that form |
| `refused: [Errno 2] No such file or directory: ...` | check the path you gave `replay` |
| `refused: queue.json cannot be read as a queue` | tell the orchestrator; do not edit the file |
| `refused: agents/config/resources.yaml: the kind NAME does not have its priority ...` (a setting has the wrong shape) | tell the orchestrator: the line names the kind |
| `refused: resources.yaml, line N: ...` (the file cannot be read as settings) | tell the orchestrator: the line gives the file's line number and what is wrong there |

## Blast radius

None on the repository: these commands write no queue and start nothing. The script's words `add`, `plan`
without `--dry-run`, `event` and `authorize` write. They are the orchestrator's and no step of this guide.

## Rollback

The steps here have nothing to roll back. For a queue that was written by mistake, the repository defines no
rollback: stop and tell the orchestrator.

## Escalation

- The orchestrator: an `INVALID`, `LOOK`, `STOP` or `TICKET` line, or an entry you cannot explain.
- The owner, through the orchestrator: a job that is held for want of a yes
  ([guide 14](14-escalate-owner-gated-work.md)). A dry run that shows no fault is not a yes.
