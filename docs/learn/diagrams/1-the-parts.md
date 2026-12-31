# The parts, and how they hang together

Back to [the start page](../README.md) of these pages.

This page answers one question: what are the big pieces of this project, and which piece uses which?

The project is a changed version of a Game Boy Advance game. AI **agents** help to build and test it. An agent is a
program that reads, runs commands and writes files, driven by a **language model** (a program that has learned from
large amounts of text to write text). All of the project lies in one **repository**: a folder whose files and whole
history are kept by **git**, the program that records every change to them.

## The picture

```mermaid
flowchart TD
    subgraph REPO["the repository"]
        B["short branch"] -->|"merged"| D["dev"]
        D -->|"fast-<br/>forward"| M["master"]
        GATE["push gate"] -->|"judges"| D
        GATE -->|"judges"| M
        GATE -->|"keeps,<br/>reads"| REC["check records"]
        M ~~~ QUEUE["queue"]
        QUEUE -->|"job"| JOB["run_job.py"]
        TK["ticket tool"] -->|"writes"| TF["tickets"]
        REC ~~~ TK
        GAMES["players'<br/>saved games"] -->|"counted"| EV["round's<br/>evidence"]
        TF -.->|"may cite"| EV
        JOB -->|"record"| EV
        JOB -->|"may run"| SIM["simulator"]
        JOB -->|"may run"| TESTS["tests and<br/>check scripts"]
        SIM -->|"results"| EV
        GATE -->|"runs"| TESTS
        APP["app<br/>game source"]
        EV ~~~ APP
    end
    APP -->|"builds"| ROM["the ROM<br/>not in git"]
    GAMES -->|"played<br/>on"| ROM
    SIM -->|"fights<br/>in"| ROM
    TESTS -->|"play"| ROM
```

## How to read it

The frame is the repository. Only the ROM lies outside it, because git does not keep it.

A **branch** is a line of history. A change is made on a short branch and is **merged** into `dev` (its
**commits**, the saved steps of its history, are brought over) when it has passed its **checks** (scripts and tests
that say pass or fail); `dev` moves into `master` in batches. The split lets work go on while visitors, who see
`master`, get only what the push gate (below) let through: each needed check passed, or someone who did not build
the change left it out, with a reason. So it does not mean that every check passed, and it holds only where the
gate's **hook** ran (a script that git runs by itself at a certain moment): not from a copy of the repository that
has not switched it on, and not with `--no-verify` ([the layers of safety](3-layers-of-safety.md)). A
**fast-forward** is a move of a branch that only adds new commits on top of it, so nothing that was there is
rewritten.

The **ROM** is the single file that the game is. `make`, a program that runs the build steps a project has written
down, builds it from `app/`. An **emulator** is a program that behaves like the Game Boy Advance and runs a ROM.
Three things use the ROM: the play scripts in `tests/play/`, the **simulator** in `agents/sim/` (it lets the game
itself fight thousands of boss battles, with no AI, so it costs no model time) and the players (agents that play
like a person).

The **push gate** stands before `dev` and `master`. A **push** sends commits to another copy of the repository,
here the one on GitHub. The hook runs just before a push and asks `pre_push.py`, which refuses the push unless each
needed check has a **record** (a small file about one check and how it ended) that says one of two things: the
check passed, or a **second party** left it out for this commit, with a reason. A second party is the owner (the
person who decides for the project), the reviewer (an agent that checks a change it did not build) or QA (quality
assurance: an agent that checks merged work once more), and never the one who built the change. That last part is
a rule that people keep: the script cannot know who types a name. Its limits are on the page [the layers of
safety](3-layers-of-safety.md).

A **job** is one command that waits to be run, and the **queue** (`scheduler.py`) is the list of them. The queue
only decides and records: it starts nothing. One job is run by `run_job.py`, with **locks**: notes that say
"this is taken", which other jobs respect ([locks and failures](4-locks-and-failures.md)). Each job has a **kind**,
such as a build or a run of the simulator, which says what it may run. A job of the kind `gate-part` runs one part
of a long check of the push gate, so that several machines can share the check.

A **round** is one piece of work by one team of agents (a proposal round, which only reads and proposes, is the
work of several teams side by side). Its **evidence** is what it left: games, job records and,
where one was collected, a **manifest**, a list of all of them that also says what is missing. A **ticket** is one
finding or wish in a small file, and the ticket tool (`ticket.py`) is the script that moves it from state to state
([a change's way](2-a-changes-way.md)). The tool also writes the **board**, one page that lists the open tickets by
state.

The dotted line is weak on purpose: it is a text field that a person or an agent fills in, not something a
script follows.

## Where each line comes from

| From | To | What the arrow means | Where it is shown |
|---|---|---|---|
| the repository (frame) | every box inside it | git keeps these | `docs/ARCHITECTURE.md`, "The four parts" |
| short branch | dev | merged when the checks for the change pass | `CLAUDE.md`, "Rules for changes", rule 1 |
| dev | master | a batch moves on, as a fast-forward | `docs/WORKFLOWS.md`, "The checks on GitHub" |
| push gate | dev | a push to it is judged | `.githooks/pre-push`, the `case` on `refs/heads/dev` |
| push gate | master | a push to it is judged | `.githooks/pre-push`, the `case` on `refs/heads/master` |
| push gate | check records | `pre_push.py` writes them when it runs; the gate reads them | `agents/orchestrator/pre_push.py`, `run_check` and `gate` |
| push gate | tests and check scripts | `pre_push.py` runs each check's command | `agents/config/test-routing.yaml`, `checks` |
| app | the ROM | `make` builds it | `docs/WORKFLOWS.md`, "Build" |
| tests and check scripts | the ROM | the scripts in `tests/play/` play it | `docs/ARCHITECTURE.md`, "How the game is checked" |
| simulator | the ROM | boss fights run inside it | `agents/sim/sim.py`, the text at its top |
| players' saved games | the ROM | each game was played on its own copy | `agents/README.md`, "How an agent plays" |
| queue | run_job.py | the job's entry is read from the queue | `agents/orchestrator/run_job.py`, the text at its top |
| run_job.py | simulator | a job may run it | `agents/config/resources.yaml`, the kind `sim-share` |
| run_job.py | tests and check scripts | a job may run them | `agents/config/resources.yaml`, the kinds `smoke`, `story-check` |
| run_job.py | round's evidence | writes the job's record, if the job names a round | `agents/orchestrator/run_job.py`, "Where the record goes" |
| simulator | round's evidence | a queued job writes its result files there | `agents/orchestrator/scheduler.py`, the text at its top |
| players' saved games | round's evidence | the games are listed in `manifest.json` | `agents/orchestrator/aggregate.py`, the text at its top |
| ticket tool | tickets | it writes the ticket files, and the board | `agents/tickets/README.md`, its first paragraph and the commands under it |
| tickets | round's evidence | a ticket's `evidence` field may name such a file | `agents/tickets/README.md`, "A proposals file" |

On disk, "players' saved games" is `agents/saved_runs/`, a round's evidence is `agents/results/rounds/ROUND/`, the
check records are in `agents/results/checks/<commit>/`, and "tickets" is `agents/tickets/`, the board too.

## Look for yourself

These three commands only read. Run them from the repository's root.

The evidence that is stored today:

```
git ls-files agents/results/rounds
```

```
agents/results/rounds/audit-dec30-sim-pool/jobs/audit-dec30-sim-pool-fire-fdb71b55b1/calibration_m1.csv
...
agents/results/rounds/r4/interviews.json
agents/results/rounds/r4/manifest.json
agents/results/rounds/r4/round.json
```

The list is cut with `...`, and a later **checkout** (one copy of the repository's files on disk) lists more. Each
folder under `rounds/` has the name of one round; a `record-try1.json` under `jobs/` is the record of one job.
Some folders hold only the records of work that no team did, such as the parts of a long check that several
machines shared.

What the evidence of round 4, `r4`, shows, without writing it anew:

```
python3 agents/orchestrator/aggregate.py r4 --check
```

```
round r4: complete: yes; comparable: unknown
games: 126 of 126 planned found, 0 missing, 0 failed or without their files; 959 interview answers, 2186 pictures
jobs: 0 planned, 0 missing, 0 failed
GAP: no game of the round records its commit, rom_sha1, model, ...
...
```

The lines are shortened with `...`. The command ends with **exit code** 1. An exit code is the number a program
leaves when it ends; 0 means success. Here 1 is the honest answer: the games did not record which version of
the game they played, so the round cannot be shown comparable.

What the queue of this checkout holds:

```
python3 agents/orchestrator/scheduler.py status
```

```
story-1-of-5-a28f6a81-ea2b242d: done, gate-part, pool, try 0
...
12 jobs: 0 waiting, 0 assigned, 0 running, 11 done, 1 stopped
```

It prints one line a job, cut here with `...`, and then the count. In the line shown, `pool` means that the job ran
on a rented cloud machine (a computer elsewhere that the project pays for), not on this one, and `try` counts the
attempts at it that failed: `try 0` means none. These are the stored queue's lines on December 31, 2026; yours will
hold other jobs.

## Where to read the whole

- The folders: [`ARCHITECTURE.md`](../../ARCHITECTURE.md), "The four parts".
- The queue and the locks: [`WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks".
- The evidence: [`WORKFLOWS.md`](../../WORKFLOWS.md), "A round's evidence".
