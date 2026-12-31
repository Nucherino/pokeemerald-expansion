# How a change earns trust

Back to [the start page](../README.md) of these pages.

A change is not trusted because its author says it works. This page gives four rules that put distance between
making a change and accepting it. The pages beside it are [who may start and decide](1-who-may-start-and-decide.md)
and [machines that fail](3-machines-that-fail.md). What is built and what is missing is as of December 31, 2026; a
ticket's own file says where it stands now.

Words for all four rules:

- An **agent** is an AI model that works with tools, such as reading files and running commands. A **session**
  is one running conversation with such a model. The **orchestrator** is the main session, which starts the
  other agents. The **owner** is the person the game belongs to.
- A **ticket** is a small file about one fault or wish. Its **state** says how far it has come. Its **Log** is
  the part of the file with dated lines that record what happened to it.
- A **team** is a few agents that look at one side of the game, such as its bugs. A **round** is one piece of
  work by one team, except a **proposal round**, which only reads and proposes and covers several teams. A **job**
  is one piece of work that the project's scripts plan or start, such as a **build** (making the game's file from
  its source code) or a run of **players** (AI programs that play the game).
- An **audit** is a planned search through the project for faults and for what could go wrong.
- A **script** is a program kept as a text file. A **check** is a script or test that says pass or fail.
- A **repository** is the project's folder with its history.
- A **commit** is one saved step of the project's history. To **push** is to send commits to the **server**,
  the machine that holds the shared copy. A **branch** is a named line of that history; work lands on the branch
  `dev`. To **merge** is to join a change into a branch. A **checkout** is a folder with the files at one commit.

## A ticket moves only along allowed steps

**The rule.** "Any other move is refused, and a call that answers `refused:` has changed no ticket."
([`agents/tickets/README.md`](../../../agents/tickets/README.md), "States", which holds the table of states.)

This is a **state machine**: a fixed set of states, and a fixed set of arrows that say which state may follow
which. One row as an example: a ticket in `testing` moves on to `review`, goes back to
`implementing`, or is set aside for later.

**Without it.** A ticket could go from an idea straight to `complete`, with no one named as builder and no one as
reviewer. Several arrows ask for something (a builder, the paths to change, the tests, a reviewer), so a skipped
step shows. On record: the audit of December 30 found states that a hand edit of the file could reach and that
the script's check did not report, such as a ticket being built before what it depends on (ticket TLS-124,
which added them to `check`).

**What enforces it.** `agents/tickets/ticket.py`. Its word `move` refuses an arrow that is not in its table, and
a move whose conditions are not met. The test `test_every_move_that_is_not_legal_is_refused` in
`agents/orchestrator/tests/test_tickets.py` tries every arrow outside the table. Its word `check` reads every
ticket again and reports what the script would not have left so. It changes nothing:

```
python3 agents/tickets/ticket.py check
```

It prints (the number of tickets grows with time):

```
324 tickets, 0 faults
```

Lines that start with `note:` may stand before that line. They are about finished tickets whose files changed
later, and they are not faults.

This check is also asked for at every push to `dev` or `master` from a machine that has the project's push
script installed ([page 3](3-machines-that-fail.md)).

**What only words or a person hold.** Only the orchestrator makes the moves. The script checks that a field is
filled, not that what it names happened: a move to `testing` runs no test, and a move to `complete` does not look
whether the change was merged.

**Limits.** `check` judges a ticket as it stands, not how it got there. A state changed by hand, with every field
that state asks for filled in, passes.

## The builder of a change does not review it

**The rule.** "A `code-reviewer` that did not build the change reads it against its ticket and tries to make it
fail" ([`agents/teams/README.md`](../../../agents/teams/README.md), "A round", step 6). A **reviewer** reads a
change before it is accepted.

**Without it.** The builder's tests are written with the builder's picture of the problem. What the builder did not
think of is missing from the code and from the tests, so the tests pass. On record: this project has a script
that hands out **locks** (marks that let only so many jobs at a time use a thing). It had its own tests, and a
second review still found that it would wait for, and later stop, any program that only had one of certain file
names on its command line, such as an editor open on the file
([ticket TLS-102](../../../agents/tickets/archive/TLS-102-the-pool-s-settings-the-locks-and-no-reb.md), its Log).
There the builder was the orchestrator itself: its own work gets the same review.

**What enforces it.** `agents/tickets/ticket.py`:

- it refuses one name as both builder and reviewer, also spelled with other capitals or marks;
- it refuses as reviewer anyone the ticket's Log names as an earlier builder;
- it does not change the builder of a ticket that is in `testing` or `review`;
- it refuses `review` and `complete` without a reviewer, and `check` reports the same faults;
- once the Log holds a **verdict line** (what a reviewer or QA said about one commit, in a form the script writes
  and reads), it refuses those two moves unless the move names a commit and the reviewer's newest such line accepts
  that commit, or one in which the ticket's files are the same. Where the ticket's list of those files was set
  after the reviewer's line was written, only the commit that the line names counts.

The test `test_the_builder_is_not_the_reviewer` in `agents/orchestrator/tests/test_tickets.py` shows it.

**What only words or a person hold.** The names are typed text. The ticket guide says what makes the rule true:
"the orchestrator starts two different agents". The reviewer's
[role file](../../../.claude/agents/code-reviewer.md) (the text and settings an agent is started with) says that it
changes and approves nothing; its settings do not take away the tools that write files.

**Limits.** `coder-1` and `coder-01` count as two names. The script cannot see that two names are one session.
A review finds some faults, not all, and an "accept" is not yet a merge.

A comparison: you read your own essay and skip a missing word, because you know what you meant to write; a friend
stumbles on it. It stops fitting because this reviewer does not only read: it runs the change and tries to break
it.

## QA is a third party

**The rule.** "Builder, reviewer and QA are always three different agents." (the owner's choice of December 30,
recorded in [`ledger.md`](../../../agents/results/audit-dec30/ledger.md), row O6). **QA**, quality assurance, here
is the role [`qa-release`](../../../.claude/agents/qa-release.md), which checks work that is already merged:
"You built none of it and reviewed none of it."

**Without it.** A reviewer reads one change and has already said "accept" to it. Whoever said yes once is likely
to look for the same things again. QA starts from the claims ("these tests pass", "this is refused"), runs the
checks again in a checkout of its own, with the changes merged together, and compares. On record: the reviewer of
a change to the script that gathers a round's results accepted it, with a note: when a result file already in the
round's folder differed from the one of the machine that ran the work, the script only printed a line and listed
no fault. QA then showed what follows: with that as the only problem, the round was still marked complete. That
became ticket TLS-143. Since its change, a job's **record**, the small file that says how the job ran, also names
what each result file held, and a file that holds something else is a fault. A record made before the change
names none of this, and the script says that such files are not shown to be the ones the job wrote.

**What enforces it.** Two rules of a script. A ticket has no field for QA. QA's verdict is a line in the ticket's
Log, written by the orchestrator. Since December 30, 2026, `agents/tickets/ticket.py` moves a ticket to `complete`
only if QA's newest verdict line says `ready` (its word for yes) for the commit the move names, or for one in which
the ticket's files are the same. It asks for no such line where all of those files are documents (texts to read) or
records (such as stored results). The role files of the agents are texts too, but count as neither; the
[tickets' guide](../../../agents/tickets/README.md), "When QA is asked", says which files count. A verdict line of
QA that is there must accept in every case.
[Ticket TLS-107](../../../agents/tickets/archive/TLS-107-a-change-to-a-check-s-own-script-needs-a.md) was closed
before this rule, with QA's word in a line of free words. A script also gives QA a say in the list `second_parties`
in [`test-routing.yaml`](../../../agents/config/test-routing.yaml): QA is one who may speak for a change in the
rule below.

The second rule keeps QA's name apart. The script's word `set` does not take `qa-release`, alone or with a number
after it, as a ticket's builder or reviewer. Where the move to `complete` asks for QA's `ready`, it also refuses a
ticket that has the name in one of those two places already, or whose Log shows it as an earlier builder. `check`
reports such a ticket while it is not closed. The tests in the class `TheQaSeat`, in
`agents/orchestrator/tests/test_tickets.py`, show it.

**What only words or a person hold.** That QA did run: the script reads a line, and the name in it is typed text.
That QA is a third agent, and that it changes nothing. The orchestrator starts it and decides what happens with
what it finds.

**Limits.** A ticket of documents and records can be `complete` with no QA line. So can one closed before this
rule, or closed by hand in its file: `check` does not look for QA's word. The list of a ticket's files can be
changed until the ticket is closed, and the script asks by the list as it is then (the Log shows the change). The
second rule compares names, not agents: it cannot prove that QA was a third agent, and a name that only begins
like QA's, such as `qa-release-v2`, passes. QA too can miss a fault.

## A check cannot approve a change to its own script

**The rule.** "A push that changes a guarded file needs a second party's word for exactly those files"
([`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Which checks for which change"). A **guarded file** is one that a
check, or the gate, runs from, or one that decides whether a job that costs money may start, or starts its paid
sessions, or one of the three files named under "Limits" below that such starters load or start. The **gate** is
the script `agents/orchestrator/pre_push.py`, which decides whether a push may go. A **second party** is someone
other than the builder, from a fixed list.

**Without it.** A check is a program in the same repository as the work it judges. One push can change both: the
work, and the check that would have refused it. The changed check then passes, and its pass says nothing. On
record: QA showed on December 29 that a push could lengthen the list of allowed changes inside
`tests/evidence_check.py` together with the files that script watches
([ticket TLS-107](../../../agents/tickets/archive/TLS-107-a-change-to-a-check-s-own-script-needs-a.md), "What").

**What enforces it.** The list `guards` in the table of checks,
[`test-routing.yaml`](../../../agents/config/test-routing.yaml), and the gate. For a push that changes a guarded
file, the gate asks for a **record**: a small file in the pushed commit that names the second party, the reason,
the commit and exactly the changed guarded files.

- A record is written by the gate's option `--approve`. It is for the second party to give, after reading the
  committed change. Neither the builder nor the orchestrator is on the list. The exact form is in the section
  named above.
- The gate reads the guards of the table the branch already has as well as those of the pushed one, so a push
  cannot remove a guard for itself.

The tests `test_a_changed_guarded_script_needs_a_second_partys_word` and
`test_a_push_cannot_drop_a_guard_for_itself` in `agents/orchestrator/tests/test_pre_push.py` show both.

**What only words or a person hold.** The script cannot know who typed the name. That the second party read the
change before giving its word is a matter of that party.

**Limits.** A guard covers the files it names, not what they import (load as part of their own program) or run. A
file that a check's command reaches without naming it is not caught. The guard `approvals` names scripts, settings
and lists that decide whether a job that costs money may start, such as the script that plans the queue of jobs (a
**queue** is a list of jobs that wait their turn) and the list of the runs of players that have been allowed
(tickets TLS-141, TLS-185 and TLS-218). It names the queue's own file, `agents/orchestrator/queue.json`, where each
job stands with the owner's dated yes for it. It also names the scripts behind a job's paid sessions, all in
`agents/players/`: `fleet.sh`, which runs `batch.sh`, which runs `playthrough.py`, the script that starts the
players; and `interview.py`, which `fleet.sh` can also start, and which starts an AI session that asks the players
questions. And it names three files that these scripts load or start: `agents/players/backup.py`, which copies the
players' saved games and reports into a folder that is kept in the repository; `agents/players/keep.sh`, which
keeps saving that work to the server while players run; and `agents/mcp/mcp_server.py`, the program that gives the
players their tools (their **tool server**). It does not name everything these scripts load: `interview.py` also
loads `agents/mcp/play/common.py`, names and tables that the players' tools share, which no guard names. Nor does
it name what the tool server itself imports or starts. So a change in those places asks for no word from this
guard. And every push to `dev` or `master` that changes the queue's file asks for the word, also a push that only
records that jobs ran. The guard does not stop a run: it asks for a second party's word when a push changes one of
its files, and `batch.sh`, `playthrough.py` and `interview.py` still start for whoever runs them by hand. What
holds such a run is what a session may run without asking a person, and who may start a session at all, not this
guard. The gate runs on the machine that pushes, with that checkout's own scripts, which is the subject of the last
rule on [page 3](3-machines-that-fail.md).

A comparison: a student who may rewrite the answer key can pass any exam, so a change to the key needs a second
teacher's signature. It stops fitting because this signature is a name in a file, which nothing proves.
