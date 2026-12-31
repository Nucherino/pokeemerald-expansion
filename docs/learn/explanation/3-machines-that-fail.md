# Machines that fail

Back to [the start page](../README.md) of these pages.

Programs hang, get killed and run at the same time as one another, and machines come up half set up. This page
gives three rules that expect it. The pages before it are [who may start and decide](1-who-may-start-and-decide.md)
and [how a change earns trust](2-how-a-change-earns-trust.md). What is built and what is missing is as of
December 31, 2026; a ticket's own file says where it stands now.

Words for all three rules:

- A **process** is one running program on a machine.
- A **repository** is the project's folder with its history, kept by the program **Git**.
- A **ticket** is a small file about one fault or wish; its number, such as TLS-116, names it.
- An **audit** is a planned search through the project for faults and for what could go wrong.
- A **script** is a program kept as a text file. A **check** is a script or test that says pass or fail.
- The **ROM** is the one file that is the built game. To **build** is to make it from the source files; here the
  program `make` does it, following files called Makefiles.
- An **emulator** is a program that plays the ROM in place of a handheld console.
- A **checkout** is a folder with the repository's files; each checkout builds its own ROM.
- An **agent** is an AI model that works with tools; the **orchestrator** is the main one, which starts the
  others. The **owner** is the person the game belongs to.

## A lock needs a time limit

**The rule.** "A job that cannot have its locks waits, and not without end"
([`agents/orchestrator/locks.py`](../../../agents/orchestrator/locks.py), its first lines). A **job** is one piece
of work started through that script. A **lock** is a record that says "this is taken", so that two jobs do not use
the same **run folders** (where a test's or a game's files are while it runs), or more emulators than the
machine can carry.

**Without it.** A lock that is freed only when its holder finishes is never freed when the holder hangs. Every job
after it waits, and no one is told. A holder that was killed cannot free anything either. No hung lock is on
record. Two findings are of the same family: a job that was refused a folder could ask again for ever
([ticket TLS-098](../../../agents/tickets/archive/TLS-098-a-refused-run-folder-has-a-time-limit-an.md)), and the
simulator, which fights the game's boss battles without a player, still retries some other failures with no count
([`risks.md`](../../../agents/results/audit-dec30/risks.md), path 13; that file numbers the audit's **unsafe
paths**, ways in which something unsafe could happen).

**What enforces it.** `agents/orchestrator/locks.py run` puts two limits on a job, both set in
[`resources.yaml`](../../../agents/config/resources.yaml):

- **A limit on waiting.** A job that cannot get its locks gives up with the state `lock-timeout` and exit code 74,
  and writes one line that says what held them. An **exit code** is the number a program returns to say how it
  ended; 0 means success. A **timeout** is such a limit running out.
- **A limit on running.** Each job has a **kind**, such as a build, which sets how long it may run. A job that
  runs longer is stopped, with the state `timed-out` and exit code 76.

If every process of a holder is gone, the next job takes the lock over and says so. If only the `run` process was
killed and its command goes on, the lock stays held until the job's limit; then the next job that asks stops what
is left, if it can show that it is the job's. The proof is the job's **mark**: `run` gives its command the job's
name, and the programs started from there are given it too. What `run` may not stop, because nothing shows that it
is the job's, or cannot stop, is named.

The machine keeps running programs in groups called **sessions**, and `run` starts its command in a session of its
own. A program **detaches**, that is, cuts itself loose to run on by itself, by starting another session. The lock
stays held while a program of the command's session is alive. A job that starts **players** (AI programs that play
the game) leaves programs running after its command has ended. Such a job is also held by a program that runs the
players and has the mark, and by every session whose first program has ended while a program still alive in it has
the mark and **points to the same locks**: it names the same folder for the locks, or names none where that folder
is the usual one. A session held in this way is not stopped for that alone, so it can hold the lock past the job's
limit. The tests
`test_two_jobs_of_one_group_the_second_waits_and_fails_at_its_limit`,
`test_a_command_that_runs_too_long_is_stopped_with_what_it_started`,
`test_a_lock_whose_holder_died_is_taken_over_and_said_so`,
`test_a_program_without_the_jobs_mark_is_not_stopped_and_the_lock_stays_held` and
`test_after_a_killed_run_what_a_player_left_holds_the_lock_past_the_limit` in
`agents/orchestrator/tests/test_locks.py` show these. [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and
locks", holds the whole behaviour.

To see what holds a lock on your machine (the first run creates the locks' folder; it takes no job's lock):

```
python3 agents/orchestrator/locks.py status
```

On an idle machine it prints (the end of the line, the folder's place, is left out here):

```
0 jobs hold locks; 0 of 4 emulators in use; the locks are in ...
```

**What only words or a person hold.** That long work is started through `locks.py run`. A tool started by hand
takes no lock and has no limit from it; its emulators are still counted.

**Limits.** A program that detaches and that the settings do not name is not seen. The one exception is the case
above, for a job of players: the session of such a program is seen once the session's first program has ended, if a
program still alive in it has the mark and points to the same locks. A job whose `run` was killed is cleared only
when another job asks. For a job of players, a **shell** (a program that runs commands) from somewhere else that
carries the same job's name and points to the same locks is taken for this job's. And the limit that the next job
reads for a killed `run` is a time by the machine's clock, which can be set back.

A comparison: a study room booked "from 2 to 3" is free at 3 even if the last group forgot to hand back the key.
It stops fitting because a booking ends by itself, and here a process has to notice the time and stop the holder.

## A running emulator stops a build

**The rule.** "Never rebuild the ROM while a simulation, a story check or a player runs."
([`CLAUDE.md`](../../../CLAUDE.md), "Rules for changes", rule 2.) The **story check** plays the game's scenes; a
**player** is an agent that plays the game.

**Without it.** A build writes a new ROM file over the old one while other programs go on reading it. The
simulator loads the ROM afresh every 150 fights but notes its **hash** (a short fingerprint of a file's bytes)
only once, at the start. After a rebuild in the middle, fights of the new game are filed under the old
fingerprint, and the numbers look fine. The audit of December 29 reported this as open: a rebuild was "never
refused" ([`architecture-audit.md`](../../../agents/results/architecture-audit.md), finding T2). The lines below
were added after it. No spoiled result from such a rebuild is on record.

**What enforces it.** A few lines in [`app/Makefile`](../../../app/Makefile) run `locks.py busy` before `make`
builds. If it answers with a line, `make` stops and shows that line, which starts `no build now:`. It answers when

- an emulator plays a game in this checkout's run folders, or plays its built ROM;
- a script of the simulator, of the play checks or of the players runs in this checkout;
- a job that holds emulators for this checkout is alive.

The goals `check` and `generated`, asked for alone, are let through: they do not write the ROM. (A **goal** is
what you ask `make` to make.) The test `test_a_build_beside_an_emulator_is_refused_with_one_line` in
`agents/orchestrator/tests/test_locks.py` shows the refusal.

**What only words or a person hold.** The rule itself, for every way of changing the ROM that does not pass
through these lines.

**Limits.** The Makefile's own comment says it: this "keeps a build from happening by mistake; it is not a lock on
the linker" (the **linker** is the last tool of a build, which writes the program). It looks once, when `make`
starts. A build started by hand takes no lock, so a job can start while it runs. If `locks.py` or Python is not
there, or the look itself fails, the build goes on ([`risks.md`](../../../agents/results/audit-dec30/risks.md),
path 15).

A comparison: you do not swap the question sheet while students are writing the exam, or the answers belong to
two different papers. It stops fitting because the students would notice the swap, and a program does not.

## A hook on your own machine is not protection on the server

**The rule.** "This is a hook on the machine that pushes. It is not GitHub's branch protection"
([`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Which checks for which change").

To **push** is to send your commits to the **server**, here GitHub, which holds the shared repository. A
**commit** is one saved step of its history, and a **branch** is a named line of it; this project keeps `dev` and
`master`. A **hook** is a script that Git runs by itself at a certain moment. The hook
[`.githooks/pre-push`](../../../.githooks/pre-push) runs just before a push, and if it fails, Git does not send.

**Without it.** If you take the hook for the server's protection, you believe that nothing unchecked can arrive.
In fact the hook exists only where someone has switched it on. On record: on December 30 the cloud machine of
an audit came up without it (ticket TLS-116). A **cloud machine** is a rented computer that the project works
on.

**What enforces it.** Two different things, in two places.

On your machine, the hook asks `agents/orchestrator/pre_push.py` whether a push to `dev` or `master` may go: each
check the change needs must have, in the pushed commit, a **record**: a small file that says that the check
passed, or that a **second party** (someone other than the builder, from a fixed list) left it out. The hook
lets other branches through unasked. You can see whether a checkout has it switched on:

```
git config --get core.hooksPath
```

With the hook on it prints:

```
.githooks
```

If it prints nothing, this checkout pushes without the check. Switching it on is a step of
[`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Set up a machine".

On the server, a **ruleset** (GitHub's list of what a branch refuses) was read back on December 30 and stored in
[`branch-ruleset.json`](../../../agents/results/audit-dec30/evidence/branch-ruleset.json). It refuses two things
for `dev`, `master` and the **default branch** (the one GitHub treats as the repository's main one), for
everyone:

- deleting the branch;
- a push that is not a **fast-forward**. A fast-forward only adds commits after the ones already there; anything
  else would drop or replace history.

It asks for no check and no review. So the server keeps history from being lost, and does not judge what is
added. The file [`ci.yml`](../../../.github/workflows/ci.yml) describes checks that GitHub would run on its own
machines: that is **continuous integration** (CI), checking each change on a clean machine.
[`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "The checks on GitHub", says that they have not run since December 25.
Whether GitHub runs them, or holds the same ruleset, on the day you read this is [UNVERIFIED]: only GitHub shows
it.

**What only words or a person hold.** That every machine switches the hook on. That a red check is put right
first. Turning on GitHub's checks and requiring them is the owner's decision.

**Limits.** An unchecked change can get past the hook: in a checkout without it, with Git's option
`--no-verify` (which skips hooks), with a record written by hand, or with a change to the scripts the hook runs.
None of these is a way to get a change through: the project's rule is that both pushes are checked
([`CLAUDE.md`](../../../CLAUDE.md), "Rules for changes", rule 1), and the server would not notice a breach. Since
ticket TLS-116 a missing hook is at least visible: a run of the checks in a checkout without the hook says so in
its last line. The same ticket added the line that switches the hook on to the repository's copy of the script
that prepares a new cloud machine (`agents/mcp/cloud_setup.sh`). A new cloud machine does not run that copy: it
runs the script stored in the settings of the service that rents the machines out. The repository records that the
owner approved the same line for the stored script on December 30, at about 19:53 UTC, and that a new cloud machine
at 22:45 UTC that day found the hook already switched on by that script
([the audit's ledger](../../../agents/results/audit-dec30/ledger.md), row O58a and section 9a). What the stored
script holds today is [UNVERIFIED]: the service keeps it, not the repository.

A comparison: an alarm clock you set yourself wakes you only if you set it; the building's doors are locked
whether you remember or not. It stops fitting because the server's lock guards only the past: the ruleset, as
[`branch-ruleset.json`](../../../agents/results/audit-dec30/evidence/branch-ruleset.json) holds it from December
30, asks for no check, so it does not refuse a push that only adds unchecked commits.
