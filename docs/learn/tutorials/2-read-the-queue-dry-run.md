# Lesson 2: read what the job queue would do

Back to [the start page](../README.md) of these pages.

One computer can run only so much at once, and some work costs money. So work here is written down as **jobs**
(one piece of work each, with the command that does it) in a **queue** (a list of jobs that wait their turn). A
script reads the queue and says which job should go where. You watch it decide, and nothing is started. About
fifteen minutes.

## What you need

- A clone of the repository (your own copy of the project's folder, made with Git, the program that keeps the
  history of a project's files).
- Linux with Python 3.10 or newer (the outputs here come from 3.13). The script uses a part of Python (`fcntl`)
  that Windows does not have.
- A terminal in the top folder of the clone, with `git`, `sed` and `grep`.

You need no build of the game (a build makes the game's file from its sources) and no emulator (a program that
runs that file on a computer). Every command below only reads.

Work can run "here", on the machine of the **orchestrator** (the one AI session that runs the project), or in the
**pool**: up to 18 rented cloud computers. A **slot** is the place of one of them. Each is looked after by a
**session** (a running AI agent: a program that an AI model drives), and that costs **tokens** (the units in
which the use of an AI model is paid).

## Step 1: what is in the queue now

```
python3 agents/orchestrator/scheduler.py status
```

```
story-1-of-5-a28f6a81-ea2b242d: done, gate-part, pool, try 0
...
audit-dec30-sim-fire-92c1543dcd: done, sim-share, here, try 0
...
story-2-of-5-c21b6ed7-27f8bf6a: stopped, gate-part, pool, try 1, the slot was lost
...
12 jobs: 0 waiting, 0 assigned, 0 running, 11 done, 1 stopped
```

The queue is a file, `queue.json`, beside the script; if there were no such file, the queue would be empty. Your
queue holds other jobs, so your lines differ; `...` stands for lines left out here. A job's line gives its name,
its state, its **kind** (what sort of work it is, step 3), where it runs (`pool`, `slot 3` while it holds that
slot, or `here`), how many of its tries have failed and, after a failure, why.

The five counts are states of a job: **waiting** for a place, **assigned** a slot and not yet started,
**running**, **done**, or **stopped** (it failed and will not be tried again). A sixth state, **withdrawn** (the
orchestrator took the job out for good), is counted only when a job has it.

## Step 2: what would be ordered now

A **dry run** is a rehearsal: the program says what it would do and does none of it.

```
python3 agents/orchestrator/scheduler.py plan --dry-run
```

```
nothing to do
dry run: nothing was recorded, and nothing was started
```

No job of the queue above is waiting (each is done or stopped), so there is nothing to order. Without
`--dry-run`, `plan` writes into the queue which job got which slot. That is for the orchestrator alone.

Keep one thing in mind for the rest of this lesson: the script never starts anything. It prints **orders**, and
the orchestrator carries them out. A dry run that says "start this" is not permission to start it.

## Step 3: what one kind of job may take

Every job has a kind, and the kind is described in a settings file. Here is one:

```
sed -n '/^  story-check:/,/^  play-checks:/p' agents/config/resources.yaml
```

```
  story-check:
    priority: blocking-test
    emulators: 4
    cores: 4
    groups: [story]
    minutes: 150
    retries: 1
    needs_model: false
    commit: any
    commands:
      - start: [uv, run, tests/play/story_check.py]
        rest: " -j [1-4]( --scenes [a-z]+)?( --bosses( [A-Z0-9_]+)+)?( [A-Z]+)*"
      - start: [uv, run, tests/play/check_harness.py]
        rest: ""
      - start: [uv, run, tests/play/check_double_ko.py]
        rest: ""
  play-checks:
```

(The last line is only where the next kind begins.) The **story check** is a script that plays the mentor
scenes and the trials of every type (a type is what a player of this game picks, such as Fire) in an emulator.

- `priority` sets the order in which waiting jobs get a place.
- `emulators` and `groups` are what the job must **lock**. A lock is a mark that says "in use", so that a second
  job waits. One machine runs at most four emulators, and two jobs of the group `story` would write into the
  same working folders and spoil each other.
- `cores` counts the processor's computing units the job takes. It is a note for planning; no script holds a
  job to it.
- `minutes` is the time limit, and `retries` how often a failed job goes back into the queue.
- `commit` says on which saved version of the project a cloud machine may run such a job. A **commit** is one
  saved version, named by an id, and `dev` is the line of saved versions where the project's work is gathered.
  `any` means every commit, also one that `dev` does not hold yet: a check has to run before the work goes there.
  A kind that says `on dev` runs only on a commit that `dev` holds.
- `commands` are all that such a job may run: the first words exactly, the rest matching a pattern (a regular
  expression, a notation that describes which texts fit). Otherwise a job could smuggle in any command.

## Step 4: play a made-up day

To watch a whole day of orders, you use `replay`. It reads a file with invented jobs, events and times, and
prints every decision. It writes nothing and starts nothing. The times are taken from the file, not from your
clock, so you get the same lines on any day.

```
python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
```

The output is one run of 35 lines. It is shown below in six pieces, in order, and `...` marks where a long line
is cut.

### Jobs come in and get slots

```
2027-01-05T09:00:00Z added sim-fire, sim-water, story
2027-01-05T09:01:00Z START: slot 1 takes story (story-check) at commit 1111111111: a session with ...
2027-01-05T09:01:00Z START: slot 3 takes sim-fire (sim-share) at commit 1111111111: a session with ...
2027-01-05T09:01:00Z START: slot 4 takes sim-water (sim-share) at commit 1111111111: a session with ...
2027-01-05T09:05:00Z sim-fire: started on slot 3
2027-01-05T09:05:00Z sim-water: started on slot 4
2027-01-05T09:05:00Z story: started on slot 1
2027-01-05T09:20:00Z sim-fire: still running
2027-01-05T09:20:00Z sim-water: still running
2027-01-05T09:20:00Z story: still running
2027-01-05T09:35:00Z sim-water: still running
2027-01-05T09:35:00Z story: still running
```

- Each line begins with the time in UTC (the common clock that time zones are counted from; the `Z` says so).
- `added`: three jobs enter the queue. The two `sim` jobs are for the **simulator**, which fights thousands of
  boss battles inside the game, without AI.
- `START` is an order: give this job this slot. The commit says which version of the game it works on; the ids
  here are invented. The cut end of the line names the session's **brief** (the written instructions it starts
  with).
- `story` was added last and is ordered first, because a test that blocks other work comes before an experiment.
  The simulator jobs get slots 3 and 4, not 2: the first two slots are kept free of simulation for tests.
- `started` and `still running` are reports that came back. A machine sends a "still running" note (a
  **heartbeat**) at least every 15 minutes, so that silence can be noticed.

### A machine falls silent

```
2027-01-05T09:40:00Z nothing to do
2027-01-05T09:55:00Z LOOK: sim-fire on slot 3 has sent no 'still running' file for 35 minutes ...
2027-01-05T09:56:00Z REFUSED: sim-fire: end the session of slot 3 first ...
2027-01-05T09:58:00Z sim-fire: slot-lost (the slot was lost), try 1: stopped, a ticket is asked for
```

- At 09:40 one note is missing, which is not enough: `nothing to do`.
- `LOOK`: two notes are missing. The script only asks for someone to look.
- `REFUSED`: the job was reported lost while its session may still be alive. A note that does not arrive looks
  the same as a dead machine. If the slot were given away now, two machines could do one job. (The cut part
  says "a failed push": to **push** is to send saved work to the shared copy, which is how the notes arrive.)
- After the session was ended, the loss is recorded. A simulator job gets no second try (`retries: 0`): it stops
  at its first failure, and a **ticket** (a small file that holds one finding) is asked for.

### The same work is not queued twice

```
2027-01-05T09:59:00Z REFUSED: sim-fire-again: the job sim-fire already has its key (hash-aaaa:FIRE): ...
2027-01-05T10:00:00Z TICKET: sim-fire failed 1 times (the slot was lost) and is stopped: open a ticket for it. To run the work again: a new entry with a new id, its own result folder if it writes results, `repeat_on_purpose` and, where the job needs one, the owner's yes for it.
2027-01-05T10:02:00Z REFUSED: sim-fire is stopped: only a job that has a slot, or one that runs here, is started
2027-01-05T10:05:00Z story: still running
```

A job's **key** is a short name for what it measures. A second job with the same key would pay for the same
answer again, so it is refused, unless it says that it is a repeat on purpose. `TICKET` asks the orchestrator
to write the fault down as a ticket, and it asks once. A stopped job is not started again: the line says what a
new **entry** (one job's lines in the queue's file) for the same work needs.

### A job that is done, and one that is stopped

```
2027-01-05T10:09:00Z REFUSED: sim-water: end the session of slot 4 first, then say --session-ended (...), or give the job's own record, ... with --record FILE: ...
2027-01-05T10:10:00Z sim-water: done
2027-01-05T10:35:00Z story: still running
2027-01-05T10:40:00Z REFUSED: sim-fire is stopped: only a job with a slot, or one that runs, fails or ...
2027-01-05T10:41:00Z nothing to do
2027-01-05T10:42:00Z nothing to do
```

The refusal at 10:09 shows that `done` alone does not free a slot, and it names two ways out. The orchestrator
says that the session has been ended (`--session-ended`), as the made-up day does at 10:10, or it gives the job's
own **record** (a small file that says how the job ended) with `--record` and keeps the session. At 10:40 the made-up day reports the lost job once more. A stopped job
cannot fail a second time, so the report is refused, and the next plans have nothing to add.

### A job takes too long

```
2027-01-05T11:05:00Z story: still running
2027-01-05T11:40:00Z story: still running
2027-01-05T11:40:00Z STOP: story on slot 1 has run 155 minutes, and a story-check may take 150: ...
2027-01-05T11:41:00Z story: failed (timed-out), try 1: back in the queue
2027-01-05T11:42:00Z START: slot 1 takes story (story-check) at commit 1111111111: a session with ...
```

The machine still sends its notes, yet it is past the 150 minutes of its kind. `STOP` is again an order to the
orchestrator. The job fails as `timed-out` and gets its one retry.

### The end of the day

```
end: sim-fire: stopped, sim-share, pool, try 1, the slot was lost
end: sim-water: done, sim-share, pool, try 0
end: story: assigned, story-check, slot 1, try 1, timed-out
end: 3 jobs: 0 waiting, 1 assigned, 0 running, 1 done, 1 stopped
```

The lines that begin with `end:` are what `status` would print for this made-up queue.

## Step 5: held, or waiting

Two words that a plan can print did not occur on that day: `HELD` and `WAITS`. `HELD` means that a rule does not
let the job start, and the line says which. A test of the script shows one:

```
grep -o 'HELD: one (story-check)[^"]*' agents/orchestrator/tests/test_scheduler.py
```

```
HELD: one (story-check): it costs tokens (a cloud slot or model sessions) and has no dated yes of the owner.
```

(This is from `test_every_job_still_needs_its_own_dated_yes`.) The **owner** is the person who decides about the
game and the money. A job that costs tokens needs the owner's dated yes and a **spending approval**: the owner's
permission, recorded in the settings file (`agents/config/resources.yaml`, under `spending`). It has two parts.
The first, `covers`, names only script-only checks (jobs that run a test or a build, with no AI model playing and
no simulation). It lets them hold five slots at once, and where an end day would stand it says `no end day`. The
second, `rounds`, is for paid **rounds**: a round is a batch of work of the simulator or of **players** (AI
agents that play the game to test it) that the owner said yes to. Each round needs an entry of its own, written
from that dated yes, with its own number of machines and its own last moment. None is recorded, so no simulator job on a slot and no players are covered. A job that
falls under neither part, comes after its part's last moment or would take one slot too many is `HELD`.

The other word, `WAITS`, means that a job is allowed but cannot start yet, for example because no slot is free.

## The words that write (not part of this lesson)

`add`, `plan` without `--dry-run`, `event` and `authorize` change files. Only the orchestrator runs them. Their
forms are, for example (in them `a|b` means one of the words):

```
python3 agents/orchestrator/scheduler.py add PLAN.json
python3 agents/orchestrator/scheduler.py event started|heartbeat|done|failed|slot-lost|withdrawn --job ID
```

Something must be true first. For `add`, the queue takes every job in the file: if it refuses one, it adds none.
For `event`, the thing has happened and the job is in a state that fits it (only a running job can be `done`).
For a job of the pool, `done`, `failed` or `slot-lost` frees its slot. So its session is ended first and the
command says `--session-ended`; or, for `done` and `failed` only, the command gets the job's own record of this try
with `--record FILE`, and the session is kept. `withdrawn` is for a job that is not wanted any more. It needs
`--reason TEXT`, of one line. It needs `--session-ended` where the job may still have a session, and also where the
job may be running on this machine and its entry is damaged.

`authorize` writes down a play job: one that may start players. A student never types it. The orchestrator uses
it only on the owner's dated yes: the command asks for the day and the words of that yes and for the last day on
which the job may still start, but it cannot know who said the words. It also needs a
spending approval that covers players (step 5) and a built ROM (the game's file). It may take
`--round ROUND`, which names the paid round (step 5) that the job belongs to; a job that names none is covered by
`covers` alone, which names no job that starts players, so as the settings stand it is refused.

The test `test_add_a_dry_run_a_plan_and_what_happened` in the same file shows what `add`, `plan --dry-run` and
`event` print, in a temporary folder.

## If something looks different

- A line `refused: ...` and exit code 1 (the number a program leaves behind when it ends; 0 means all is well):
  the script could not do what was asked, and the line says why. Check that you typed the command as shown and
  that you are in the top folder.
- `status` shows other jobs, or the dry run prints orders: the queue holds other work than on the day this was
  written. Read the lines with what you learned here. Do not edit the queue file.
- The replay differs: the script, the settings or the made-up day has changed since this was written.

## What you saw

The queue is a file, and the script is a judge of it: it orders, refuses, holds and asks, and starts nothing.
Locks and slots keep jobs from getting in each other's way, and a lost or slow job is noticed by the clock. You
succeeded if you can say why a lost job's slot is not given away before its session has been ended.

## Check that nothing changed

```
git status --short
```

It prints nothing. (`git status --short` lists every changed or new file, one a line.)

## Where the whole is

[`WORKFLOWS.md`](../../WORKFLOWS.md), section "Jobs and locks", describes the queue, the locks and what each rule
is; the numbers are in `agents/config/resources.yaml`.
