# Locks, and what happens when something fails

Back to [the start page](../README.md) of these pages.

This page answers: how do several jobs share one machine without spoiling each other, and what happens when one
waits too long, runs too long or dies?

A **job** here is one command with a name, such as a test run. An **emulator** is a program that behaves like
the game console and runs the **ROM**, the game's file, which a **build** makes from the source code. A machine
can carry only a few emulators at once, and two jobs must not use the same working folders. So a job first takes
a **lock**: a note that says "this is mine until I am done", which other jobs respect.
`agents/orchestrator/locks.py` keeps the locks of one machine.

## The picture

```mermaid
flowchart TD
    ASK(["a job asks"]) -->|"free"| RUN["running<br/>holds its locks"]
    ASK -->|"not free"| WAIT["waiting"]
    WAIT -->|"freed"| RUN
    WAIT ~~~ LEFT
    WAIT -->|"10 minutes"| LT["lock-timeout<br/>code 74<br/>never ran"]
    RUN -->|"killed run"| LEFT["run is gone,<br/>command runs,<br/>locks held"]
    RUN -->|"command ends<br/>(and any games<br/>it started)"| FREE(["locks freed"])
    RUN -->|"over limit:<br/>code 76"| TO["timed-out<br/>stopped"]
    LEFT -->|"all ended"| FREE
    LEFT -->|"limit past:<br/>no code"| TO
    RUN -.->|"may start"| EMU["live<br/>emulator"]
    EMU -->|"counts<br/>toward 4"| WAIT

    EMU -->|"found by"| MAKE(["make asks<br/>locks.py busy"])
    RUN -->|"found by"| MAKE
    MAKE -->|"busy"| NOB["no build now"]
    MAKE -->|"idle"| OKB["build goes on"]

    WT(["worktree.sh"]) -->|"source file<br/>taken away"| STALE["no worktree:<br/>build is out<br/>of date"]
    STALE -.->|"says: build"| MAKE2(["make"])

    FREE ~~~ MAKE
    TO ~~~ MAKE
    NOB ~~~ WT
```

## How to read it

Rounded boxes are a start or an end. The dotted arrow from `running` means "may", the one at the bottom is
what a message says.

The upper part is one job. It is **waiting** while another job holds what it needs: the same group of **run
folders** (folders under `agents/runs/` where the tools keep the games they play) in the same checkout (a
**checkout** is one copy of the repository's files on disk), or too many of the machine's emulators. Waiting has an
end, so that a stuck job cannot hold up all the others for ever. After ten minutes, the usual limit, the job fails
with the state `lock-timeout` and **exit code** 74. An exit code is the number a program leaves when it ends; 0
means success. The command never ran, so nothing is known about what it would have checked. A job asked for from
inside the job that alone is in its way fails so at once: waiting could not help.

A job that is **running** has a time limit too, set for its kind (test runs, builds and so on each have one). Past
it, the job is stopped: `timed-out`, code 76. A stopped check has no result, and no result is not a pass. When the
command ends by itself, the locks are freed and the job ends with the command's own exit code. A job that is asked
to stop (Ctrl-C) stops its command and frees its locks.

A job that starts **players** (AI programs that play the game like a person) is the exception. The script that
launches them returns at once while the games go on. So the job keeps its locks, and its time limit, until the
programs it started have ended.

The **process** (a program while it runs) called `run` is the one that took the locks and watches the command. If
it is killed, nobody watches: the command goes on and the locks stay held, which is right, because the command may
still use what they guard. `locks.py status` shows this, but nothing acts on it until another job asks for locks.
After the limit, that job stops what is left, writes down `timed-out` and takes over. Here no exit code exists,
only that line. It stops only what it can show to be the job's, by the job's name, which the programs a job
starts are given. One thing it does not stop, in a job that starts players: where the command and the players'
programs are gone and only what they left running apart from the command still runs, that job says so, stops
nothing and does not take over. If something is left, it says so, and the locks stay held while what is left still
counts as the job's ("What fails together" says what counts). If everything has ended by itself, the next job
takes over and says so.

An emulator that no lock accounts for, started by hand, counts toward the machine's four too. A job waits only if
it needs emulators and the total would then pass four. Beside one such emulator a job that needs two still runs,
and one that needs none, such as a build, does not wait for it. `make` may still refuse, see below.

Below it is the build. A build (`make`) writes a new ROM. A game that is running would then change under its
own feet, so `make` first asks `locks.py busy`, which looks for an emulator that plays this checkout's ROM, a tool
that plays it, or a job that holds emulators for it. `make check` and `make generated` do not write the ROM, and
each is let through only when it is the only **goal** (a thing `make` is asked to make) asked for. It is a
question asked once, not a lock: a build started by hand takes none. The arrows `found by` point from what `busy`
looks for to the one that asks.

At the bottom is a different guard. A **worktree** is a second folder with a checkout of the same **repository**
(**git** is the program that records every change to the files, and the repository is its store of them), on its
own **branch** (a line of that history), so that two **builders** (the AI agents that write a change) do not
disturb each other. `agents/teams/worktree.sh`
makes one and copies the finished build into it. A build made before a **commit** (one saved step of the history)
deleted or moved a source file still contains that file's code, though no file looks newer than the ROM. So the
script reads git's own log of the commits since the build, and refuses.

## What fails together

A fault reaches as far as what is shared. The picture follows one job; this is what stands around it.

- **One job** has its own locks. Its time limit ends them: `timed-out`. `run` sees to that or, if `run` was killed,
  the next job that asks. A program that cannot be stopped keeps them held while it counts as the job's. What
  counts is the command and what it started, as long as that has not cut itself loose, that is, set itself up to
  run apart from them, in a group of its own that the computer calls a **session**. In a job that starts players,
  more counts. A program that runs them and has the job's name counts, loose or not. So does any program with that
  name that points to the same locks (it names the same folder for them, or none where that folder is the usual
  one), loose too, once the first program of its session has ended, whoever started that session; it is not stopped
  for that alone. A job that never got its locks held none. It usually ends as `lock-timeout`, or with `no locks:`
  (below). A kind of job that the settings do not know ends with a line that says so and exit code 2, and a job
  can also be stopped by hand while it still waits.
- **One checkout** shares a ROM and run folders. A second job of the same group waits, and may end as
  `lock-timeout`. While something plays this ROM, `make` refuses to build it. That is no state of a job: `make`
  stops with a line that says `no build now:` and why. Another checkout has its own ROM and run folders.
- **One machine** shares its emulators and one file of locks among all its checkouts. A job that needs emulators
  waits when too few are left. If that file cannot be read, every `run` ends with a line that starts `no locks:`
  and exit code 2.
- **A lost cloud machine** (a rented computer that the project works on) takes its locks with it, but not its entry
  in the **queue** (`scheduler.py`, the list of jobs that wait or run). The queue gives a job for a cloud machine a
  **slot**, a numbered place for one machine. The entry stays `assigned` or `running` until the **orchestrator** (the
  main AI, which runs the project) ends the AI's run on that machine and records the event `slot-lost` with
  `--session-ended`. The word `session` there means that run, a **cloud session**, not the group of programs called
  a session above. Then the queue has the job as `waiting` again, or as `stopped` once its retries are used up, and
  the slot is free. Nothing notices by itself: `scheduler.py plan --dry-run`, which only reads, says to look when it
  is run. The stored queue, `agents/orchestrator/queue.json`, holds jobs that cloud machines have run: their entries
  say `"where": "pool"`, the queue's word for those machines.

## An everyday comparison

Think of a shared laundry room with four washing machines, as the machine has four emulators, and a list on the
door.

- You stand with your basket because the machines are taken: **waiting**.
- After ten minutes you give up and go home with dirty washing. Nothing was washed: **lock-timeout**.
- Your name is on the list and your load turns: **running**.
- A load turns longer than its programme may take and is switched off half done: **timed-out**.
- You leave the building while it turns. The machine stays yours: **run is gone, command still runs**. The next
  person, once your time is up, switches it off and notes it.
- Someone uses a machine without signing the list. You see it turning and do not use it: the emulator that no
  lock accounts for.

The comparison stops fitting in one place: a laundry room has an attendant, or at least neighbours who notice. Here
nobody watches a job left behind. `locks.py status` shows it to someone who looks, but nothing acts on it until the
next job asks for locks.

## Where each line comes from

`locks.py` stands for `agents/orchestrator/locks.py`.

| From | To | What the arrow means | Where it is shown |
|---|---|---|---|
| a job asks | running | the locks were free | `locks.py`, `acquire` |
| a job asks | waiting | something is in the way | `locks.py`, `in_the_way` |
| waiting | running | freed before the limit | `locks.py`, `acquire` |
| waiting | lock-timeout | `locks.wait_minutes` passed | `locks.py`, `acquire`; `agents/config/resources.yaml`, `locks` |
| running | locks freed | the command ended; a players job: its games too | `locks.py`, `run` and `release`; `agents/config/resources.yaml`, `detached` |
| running | timed-out | longer than the kind's `minutes` | `locks.py`, `run`; `agents/config/resources.yaml`, `job_kinds` |
| running | run is gone | the `run` process was killed | `locks.py`, the text at its top, and `alive` |
| run is gone | locks freed | all ended; the next job takes over | `locks.py`, `acquire` ("took over") |
| run is gone | timed-out | past the limit, the next job stops the rest | `locks.py`, `living` |
| running | live emulator | a job's command may start emulators | `agents/config/resources.yaml`, `job_kinds` |
| live emulator | waiting | it counts toward the four; a job that needs more than are left waits | `locks.py`, `in_the_way` |
| make asks | no build now | something plays this checkout's ROM | `app/Makefile`, the lines with `MONOTYPE_BUSY` |
| make asks | build goes on | nothing was found | `app/Makefile`, the same lines |
| live emulator | make asks | `busy` looks for it | `locks.py`, `busy` |
| running | make asks | `busy` also looks for a job that holds emulators | `locks.py`, `busy` |
| worktree.sh | no worktree | a commit after the build took a file away | `agents/teams/worktree.sh`, the loop over `STEPS` |
| no worktree | make | its message says to remove the ROM and build | `agents/teams/worktree.sh`, the same `no` line |

## Look for yourself

These commands change nothing in the repository. Run them from its root. (The two `locks.py` words make its
empty lock folder outside the repository if there is none.)

```
python3 agents/orchestrator/locks.py status
```

```
0 jobs hold locks; 0 of 4 emulators in use; the locks are in ...
```

The end of the line, a folder on the machine, is left out here. The numbers differ while something runs, and
each job or loose emulator then has a line of its own above.

```
python3 agents/orchestrator/locks.py busy
echo $?
```

```
0
```

`busy` prints nothing and ends with 0 when a build may go on. `echo $?` shows the last command's exit code.

```
grep -A2 '^locks:' agents/config/resources.yaml
```

```
locks:
  wait_minutes: 10                # how long a job waits for a lock before it fails with the state lock-timeout
  poll_seconds: 5
```

## The two commands this page does not ask you to run

Both write, so they are not exercises.

`python3 agents/orchestrator/locks.py run --job ID --kind KIND -- COMMAND ...` takes a kind's locks, runs the
command and frees them. The **push gate** (the script that checks a change before it is sent to GitHub) and the
runner of the queue go through it.

No document says who may type it by hand, and `run` neither looks at what the command is nor asks for anyone's yes.
So what must be true first is what the command itself asks. `KIND` is one of `job_kinds` in
`agents/config/resources.yaml`. A command that starts players or a **round** (one piece of work by a team of AI
programs, or by several teams side by side when it only reads and proposes) waits for the word of the **owner**, the person who decides for the project
([`CLAUDE.md`](../../../CLAUDE.md), "Who decides"). A command that rebuilds the ROM waits until no simulation,
story check or player runs (the same file, "Rules for changes", rule 2).

In the ordinary case, with the locks free and nothing left of an earlier job to take over, `run` prints nothing of
its own: the command's output comes through, and the job ends with the command's exit code. When they are not had
in time, it prints a line that starts with `lock-timeout:`, ends with 74 and never starts the command. Two tests
show this, in `agents/orchestrator/tests/test_locks.py` (class `Run`):
`test_the_commands_exit_code_and_the_lock_while_it_runs` and
`test_a_job_that_cannot_have_its_locks_ends_with_the_named_state`.

`sh agents/teams/worktree.sh UI-002` makes a folder and a branch for one builder (`UI-002` stands for a ticket's
id, the short name of one finding or wish). The orchestrator runs it, in
a checkout whose build is of the current commit. When that build still holds a deleted file, it makes nothing,
ends with exit code 1 and says:

> no worktree: the build still holds FILE, which a commit made after it took away: run
> 'rm app/pokeemerald.gba && make -j4' here, then again

`FILE` stands for the deleted file, and the message is one line, broken here. The test
`test_deletion_committed_after_the_build` in `tests/tools_check.py` (class `Worktree`) shows it on a small
made-up repository.

## Where to read the whole

- Locks, limits and the queue: [`WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks".
- What a build refuses: [`WORKFLOWS.md`](../../WORKFLOWS.md), "Build".
- Everything the worktree script refuses: the text at the top of `agents/teams/worktree.sh`.
