# Who waits for whom, and what happens when a job runs too long or dies?

```mermaid
%%{init: {"sequence": {"actorMargin": 30, "width": 70, "noteMargin": 5}}}%%
sequenceDiagram
    participant W as worktree.sh
    participant C as caller
    participant M as make
    participant Y as locks.py<br/>busy
    participant A as run of<br/>job A
    participant L as locks.py
    participant B as run of<br/>job B

    C->>W: a folder for<br/>a ticket
    Note over W,C: only if a file<br/>left app/ since<br/>the build
    W-->>C: no worktree: the build<br/>still holds FILE, which<br/>a commit made after it<br/>took away

    C->>M: make (not check<br/>or generated<br/>alone)
    M->>Y: does anything<br/>play this ROM?
    Note over M,Y: if something<br/>plays it
    Y-->>M: no build now: ...
    M-->>C: the build<br/>stops
    Note over M,Y: if nothing<br/>plays it
    Y-->>M: no line, go on

    A->>L: run --job A --kind K:<br/>the kind's locks
    L-->>A: held
    Note over A: command runs,<br/>limit: the<br/>kind's minutes
    B->>L: run --job B --kind K:<br/>a lock is taken
    Note over L,B: B asks again<br/>every 5 seconds,<br/>at most<br/>10 minutes
    Note over A,B: case 1: job A<br/>ends in time
    A->>L: frees its locks
    L-->>B: B takes them
    Note over A,B: case 2: B waited<br/>10 minutes
    B->>L: one line in<br/>failures.jsonl
    Note over B: lock-timeout:<br/>... gives up<br/>(exit code 74)

    Note over A,B: other ways<br/>job A can end
    Note over A,B: case 3: A runs<br/>past its limit
    A->>L: one line in<br/>failures.jsonl
    Note over A: timed-out:<br/>... it is stopped<br/>(exit code 76)
    A->>L: frees its locks
    Note over A,B: case 4: run of A<br/>is killed, its<br/>command lives on
    Note over L: held until the<br/>limit of A. status:<br/>its run is gone<br/>and its command<br/>still runs
    B->>L: the next job<br/>asks, after<br/>that limit
    B->>L: one line in<br/>failures.jsonl:<br/>A timed-out
    L-->>B: stopped what<br/>was left of<br/>the job A
    L-->>B: took over from<br/>the job A
    Note over A,B: case 5: run of A<br/>and all it<br/>started are gone
    B->>L: the next<br/>job asks
    L-->>B: took over from<br/>the job A
    Note over W,B: to act: worktree.sh in guide 04, a failure in guide 11
```

## How to read it

Time runs downward. A yellow note with "if" or "case" names one way things can go, and the arrows right under it
belong to that way only. A job is one command run by `locks.py run` under a name. `status` and `busy` are words of
the same script. A job waits while another job in the same checkout holds a group of run folders it needs, or
while it would take the machine past its emulator count (`machine.emulators`, 4, over every checkout; emulators started
outside the locks count too). The build lock is the kind `build`: it holds every group of run folders of its
checkout. `make` typed by hand takes no lock and only asks `busy`. The numbers are the settings' on Dec 30:
`locks.wait_minutes`, `locks.poll_seconds` and each kind's `minutes` in `agents/config/resources.yaml`. Messages
are shortened with "...", and A, B and FILE stand for names.

`worktree.sh` and `run` write. The orchestrator makes worktrees
([assign a builder](../how-to/04-assign-a-builder.md), which also lists the script's other refusals). `busy` and
`status` change no lock; each can create the locks folder where there is none. When something here failed, go to
[triage a failed lock](../how-to/11-triage-a-failed-lock.md): no command frees a lock by hand. Case 4 shows a
stop that reaches all that is left. When the next job may not or cannot stop it, the lock stays held. That, a
players job, and what the locks do not see, are in [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks".

Case 3 shows the locks freed after the stop. They stay held when a program of the command's session survives it.
For a players job, one of its listed programs holds them too, and so does a session whose first program has ended,
while a live program in it has the job's mark (`MONOTYPE_JOB` in its environment) and points to this lock folder.

## Where each line comes from

In this table `locks.py` is `agents/orchestrator/locks.py`, and "tests" is
`agents/orchestrator/tests/test_locks.py`. The boxes `locks.py` and `locks.py busy` are that one script: its
holders of the locks, and its word `busy`.

| From | To | The arrow means | Shown by |
|---|---|---|---|
| caller | worktree.sh | asks for a ticket's folder | `agents/teams/worktree.sh`, its first lines |
| worktree.sh | caller | refuses: the ROM still holds a removed file | `agents/teams/worktree.sh`, the loop over `STEPS` |
| caller | make | starts a build | `app/Makefile`, the lines with `MONOTYPE_BUSY` |
| make | locks.py busy | asks before it builds | `app/Makefile`, `MONOTYPE_BUSY` |
| locks.py busy | make | something plays this checkout's ROM | `locks.py`, `busy`; tests `test_a_build_beside_an_emulator_is_refused_with_one_line` |
| make | caller | the build stops with that line | `app/Makefile`, `$(error ...)` |
| locks.py busy | make | no line: the build goes on | `locks.py`, `busy`; `app/Makefile` |
| run of job A | locks.py | asks, with --job and --kind, for the kind's locks | `locks.py`, `run`, `acquire` |
| locks.py | run of job A | held: A has its locks | `locks.py`, `acquire`, `bind` |
| run of job B | locks.py | asks, with --job and --kind, for a lock that is taken | `locks.py`, `in_the_way`; tests `test_two_jobs_of_one_group_the_second_waits_and_fails_at_its_limit` |
| run of job B | the note over both | a note, not an arrow: B asks again every 5 seconds, for at most 10 minutes | `locks.py`, `acquire`; `resources.yaml`, `locks` |
| run of job A | locks.py | frees its locks at the end | `locks.py`, `run`, `release` |
| locks.py | run of job B | the waiting job gets them | tests `test_it_gets_the_lock_when_the_holder_ends_while_it_waits` |
| run of job B | locks.py | records the `lock-timeout` | `locks.py`, `acquire`, `failure` |
| run of job B | the note under it | a note, not an arrow: prints why and gives up, exit code 74 | `locks.py`, `run`, `LOCK_TIMEOUT`; tests `test_a_job_that_cannot_have_its_locks_ends_with_the_named_state` |
| run of job A | locks.py | records the `timed-out` | `locks.py`, `run`, `failure` |
| run of job A | the note under it | a note, not an arrow: prints that it is stopped, exit code 76 | `locks.py`, `TIMED_OUT`; tests `test_a_command_that_runs_too_long_is_stopped_with_what_it_started` |
| run of job A | locks.py | frees its locks | `locks.py`, `run`, `release` |
| run of job B | locks.py | asks after a killed run's limit | `locks.py`, `living`; tests `test_a_run_that_is_killed_leaves_its_lock_held_while_its_command_runs` |
| run of job B | locks.py | records job A as `timed-out`, after the stop was tried | `locks.py`, `living`, `note` |
| locks.py | run of job B | what was left is stopped | tests `test_what_a_killed_run_left_behind_is_stopped_after_its_limit_by_the_next_job` |
| locks.py | run of job B | the lock is taken over, after the stop | the same test |
| run of job B | locks.py | asks when nothing of A is left | `locks.py`, `living`, `alive` |
| locks.py | run of job B | takes over and says so | tests `test_a_lock_whose_holder_died_is_taken_over_and_said_so` |
