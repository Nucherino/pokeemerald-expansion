# Who may start work, and who may decide

Back to [the start page](../README.md) of these pages.

This project is a game that one person and several AI agents change together. This page gives three of its rules
and the reason for each. The next pages are [how a change earns trust](2-how-a-change-earns-trust.md) and
[machines that fail](3-machines-that-fail.md). What is built and what is missing is as of December 31, 2026; a
ticket's own file says where it stands now.

Words for all three rules:

- A **repository** is the folder of the project's files together with their history, kept by the program Git.
- An **agent** is an AI model that works with **tools**: actions it may call, such as reading a file or running a
  command. A **session** is one running conversation with such a model.
- The **owner** is the person who decides what the game should be.
- The **orchestrator** is the one main session, which starts the other agents and reviews their work.
- A **ticket** is a small file about one fault or wish, with its state.
- A **job** is one piece of work that the project's scripts plan or start, such as a **build** (making the game's
  file from its source code) or a run of **players** (agents that play the game).
- An **audit** is a planned search through the project for faults and for what could go wrong.
- A **team** is a few agents that look at one side of the game, such as its bugs. A **round** is one piece of
  work by one team, except a **proposal round**, which only reads and proposes and covers several teams.
- A **script** is a program kept as a text file, run by typing a command.
- A **server** is a machine that others send their work to and fetch it from.

## One orchestrator runs the project

**The rule.** "One AI session (the **orchestrator**) runs the project" ([`docs/README.md`](../../README.md), at
the top). About tickets: "Only the orchestrator runs the words that write, and only in the main checkout: the tool
gives out the numbers" ([`agents/tickets/README.md`](../../../agents/tickets/README.md), at the top). A
**checkout** is a folder with the repository's files at one point of their history. A **worktree** is an extra
checkout of the same repository, so that two changes can be built side by side.

**Without it.** Two sessions can each read "the last bug ticket is number 40" and both make number 41. Two can give
two builders the same file, or give the owner two different pictures of the project. This is the familiar problem
of two writers and one piece of shared data. No such accident is on record. The audit of December 30 found the
way it could still happen: two clones of the repository each give out numbers, and neither sees the other
([`risks.md`](../../../agents/results/audit-dec30/risks.md), path 11). A **clone** is a second full copy of the
repository. That file numbers fifteen **unsafe paths**: ways in which something unsafe could happen.

**What enforces it.** `agents/tickets/ticket.py` is the script that writes tickets.

- In a linked worktree it refuses every word that writes, with `refused: this is a linked worktree: ...`. The test
  `test_a_linked_worktree_reads_and_does_not_write` in `agents/orchestrator/tests/test_tickets.py` shows this.
- While it writes it holds a **lock**: a mark that lets only one program at a time do something. A second writer
  waits, and after a time limit is refused.
- It refuses to move a ticket to "being built" while another ticket that is being built or tested names some
  of the same files to change.

**What only words or a person hold.** No script knows who the orchestrator is. The script looks at the folder it
runs in, not at who runs it. That only the orchestrator merges, pushes the branch `dev` and writes the list of
paid jobs is held by words. Merging stands in the orchestrator's row of
[`agents/teams/README.md`](../../../agents/teams/README.md), "Who does what"; the row does not say "only", so
that nobody else merges is practice. For the list, [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Players", says:
"By rule only the orchestrator writes it". For pushing `dev`, no guide spells it out: it is practice, which
[`risks.md`](../../../agents/results/audit-dec30/risks.md) calls a rule (path 3). A
**branch** is a named line of history, a **merge** joins two of them, and to **push** is to send commits to the
server. A **commit** is one saved step of the history.

**Limits.** A session that works in the main checkout and is not the orchestrator is not stopped. A second clone
is not seen. A ticket is a file, and whoever can write files can write into it without the script.

A comparison: a club has one person who keeps the list of members, so that no number is given twice. It stops
fitting here because the club knows that person's face, and the script knows only the folder it is run in.

## Only the orchestrator starts agents

**The rule.** "only the orchestrator starts agents, cloud sessions and scheduled tasks; no lead, coder, reviewer
or other agent does" ([`agents/teams/README.md`](../../../agents/teams/README.md), "Rules that keep the cost
down"). A **lead** heads one team (in a proposal round, all the teams of one owner team, such as art), a **coder**
builds a ticket and a **reviewer** reads a change before it is accepted. A **cloud session** is a session that runs
on a rented machine. A **scheduled task** is work set to start by itself at a later time.

**Without it.** Every agent costs **tokens**, the units in which a model's work is counted and paid. If an agent
can start agents, and those can start more, the number running has no upper bound and no single place counts it.
The same guide records an audit and its follow-up that used 75 agents and about 42.8 million weighted tokens,
after which the owner set how many agents a kind of work may start. ("Weighted" means that each sort of token
counts with its own factor.) That record is about how many agents were started, not about an agent starting
another. No case of the latter is on record.

**What enforces it.** Each agent with a fixed role has a **role file** in
[`.claude/agents/`](../../../.claude/agents). Its **header**, the settings at the top of the file, has a line
`disallowedTools`. It names the tools the agent is not to be given: the ones that start cloud sessions and
scheduled tasks. `agents/orchestrator/check_config.py` fails when a role file lacks one of those names. It only
reads files, so you can run it (`python3` runs a script written in **Python**, a programming language):

```
python3 agents/orchestrator/check_config.py
```

It prints this (the first line is shortened here; the counts of role files and scripts, and the version of Python,
can differ for you). The second line is about each agent's model and its **effort**, how hard the model is set to
think. The third is about what may run without a question.
[`.claude/settings.json`](../../../.claude/settings.json), the project's settings file for the Claude product, has
an empty list of commands that may run so, and holds nothing else. Git **tracks** no second settings file under a
`.claude/` folder: a tracked file is one that Git keeps in the history. Nor does it track a **link**, an entry that
only points to another place, in such a folder or in its place. No role file's header names a **permission mode**,
the setting for whether a session asks before it acts, or **hooks**, commands that the Claude product runs by
itself at set moments. A **command file** and a **skill file** hold instructions for that product, in a folder
`commands/` or `skills/` of `.claude/`. No header of one names `allowed-tools`, a list of what may run without a
question; the repository has no such file today. A header stands between two lines `---` and is written in a form
called **YAML**. The script reads it with a reader of its own and, where **PyYAML**, an add-on that holds YAML's
reader, is installed, with that one too. A header of these three kinds of file that YAML's reader cannot read is a
fault. Without the add-on the line says that the script's own reader read alone. The fourth is about the names of
files written in Python. A **module** is a file of ready code that a script can load, and Python's **standard
library** is the set of modules that come with Python. A script can load a file that lies beside it in place of
that set's module of the same name. The line says that no tracked Python file is named like a module of that
library, either outside `app/`, the game's folder, or directly in one of the six folders that the line names, in
each of which the build runs a script. The fifth is about one paragraph of words: how an agent may run a command
that works through a folder and everything below it, such as one that removes the folder. It says that every role
file, below its header, and the teams' guide, [`agents/teams/README.md`](../../../agents/teams/README.md), hold
that paragraph word for word. That a file holds the words does not show that an agent follows them.

```
checked 9 role files (analyst, ..., team-lead) for the session tools: ...: 0 faults
checked the settings files and 208 scripts for a model or an effort set elsewhere, and agents/config/models.yaml against the role files, the launchers and agents/teams/README.md: 0 faults
checked the .claude/ folders for a link, the heads of the role files for a permission mode and hooks and those of the command and skill files for allowed tools (by YAML's reader and its own), the tracked files for a second settings file, and .claude/settings.json for an empty permissions.allow and nothing else: 0 faults
checked the tracked Python files outside app/ and beside the build's scripts in 6 folders of app/ (app, app/dev_scripts, app/tools/learnset_helpers, app/tools/mining_minigame, app/tools/misc, app/tools/wild_encounters) for a name of a module of Python 3.13's standard library: 0 faults
checked 9 role files and agents/teams/README.md for the paragraph on commands that work through a folder: 0 faults
```

This shows what the files ask for, not what the running agent gets. About the tool that starts another agent
inside a session: the header line does not name it. The teams guide records, as measured on December 29, that no
agent the orchestrator starts has that tool ("Who does what", "What an agent can really do").
A **seat** is one position among the agents, such as a team's lead, with its own model setting. A **probe** is a
small trial that asks a running thing what it has. [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "The seat probe",
says how this one goes: an agent of each seat is started once and asked about its tools, and a script judges the
record of the run. The [stored result of one such run](../../../agents/results/audit-dec30/probe/README.md) passes
all 25 seats: none of them could load a tool that starts sessions or scheduled tasks. It shows neither a seat's
behaviour on real work nor a later change of the Claude product or of a role file
([`registry.md`](../../../agents/results/audit-dec30/registry.md), section 6). What the product withholds from an
agent started today is therefore [UNVERIFIED]: it cannot be read from this repository.

**What only words or a person hold.** Every role file says "You start no sessions and schedule nothing". An agent
started without a role file is offered the tools for sessions and scheduled tasks; the teams guide says so. Its
brief, the text that tells it what to do, is then all that asks it not to use them.

**Limits.** Every agent that the orchestrator starts from a role file has a **shell**, a command line in which it
can run any program on the machine. That includes the scripts that start paid players. Players and the
**interviewer** (the agent that puts questions to them) are started without a shell:
`agents/players/playthrough.py` and `agents/players/interview.py` pass `--tools ""`, which asks for none of the
built-in tools. About starting sessions the teams guide states it plainly: where a setting does not hold an agent,
"a rule" does, "not a lock".

## The owner's yes is not the same as ready to build

**The rule.** "A ticket marked `needs_owner: yes` is not built before the yes."
([`CLAUDE.md`](../../../CLAUDE.md), "Who decides", which also lists what needs the yes.)

**Without it.** "Ready" says that the work is understood: what is wrong, what to change and how to tell that it is
done. The yes says that the person who owns the game, and pays for the work, wants it. A change can be perfectly
described and still be unwanted: a fight made easier, or a round of paid players. If readiness counted as
permission, an agent that writes a good ticket would have given itself permission. So an `approved` ticket, a
**dry run** (a trial that only shows what would happen) that passes, or a setting that allows something is not
the owner's yes. The standing list of what stays closed without the owner's explicit, dated yes is in
[`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks". It ends: "An approval is never read from an earlier
recommendation, an empty or permissive configuration, a ticket marked ready, a dry run that passed, an agent's
suggestion, an earlier conversation or an allowance that is there to use." The record of the owner's own words of
December 30 is [`ledger.md`](../../../agents/results/audit-dec30/ledger.md), section 4. Not every ticket needs a
yes: the section of `CLAUDE.md` named above says what is built without asking.

The audit of December 30 drew up a list of unsafe paths. It records no change to the game built without the yes.
Two findings show how the line could be crossed. Old tuning scripts rewrote boss teams and levels as soon as
they were run, and the documents listed them as ordinary commands
([ticket TLS-088](../../../agents/tickets/archive/TLS-088-the-old-tuning-scripts-change-bosses-wit.md); they
have since been made to ask). And the audit tried a queued job and found that a yes a year old still let it
through after its command and commit had changed
([`risks.md`](../../../agents/results/audit-dec30/risks.md), path 8). A **queue** is a list of jobs that wait
their turn. Since the ticket TLS-131, the queue notes in a yes which job it was given for. It holds a job whose
command or version of the game was changed afterwards, or whose yes is past its last day. Someone who also edits
that note by hand is not stopped.

**What enforces it.** For tickets, `agents/tickets/ticket.py`:

- it refuses the state `approved` for a ticket with `needs_owner: yes` and no recorded yes;
- its word `yes` records the day and the owner's words, and refuses a day after today or empty words;
- its word `set` turns `needs_owner` to `yes` and never back to `no`;
- its word `check` reports a ticket that is `approved` or further without the yes.

The test `test_the_owners_yes` in `agents/orchestrator/tests/test_tickets.py` shows the refusal. For work that
costs money there are more barriers, apart from the tickets:

- `agents/orchestrator/scheduler.py`, which plans the queue, holds a paid job that has no dated yes, or that the
  recorded spending approval does not cover. A paid job is one that runs on a rented machine or runs AI sessions.
  The approval is the block `spending` in [`resources.yaml`](../../../agents/config/resources.yaml), in two parts.
  `covers` names seven kinds of check that only run scripts, at most ten rented machines at once (the file calls
  each a **slot**), and the words `no end day`. A paid round, of players or of the **simulator** (the program that plays
  fights to measure the game's balance), is covered only by an entry of its own under `rounds`, written from the
  owner's dated yes, with its own last moment. Such an entry is taken out again when its round is over.
- `agents/players/fleet.sh play` asks `agents/orchestrator/job_auth.py` first. Among other conditions, the job
  must be listed on `dev` with a dated yes that is not out of date, and the spending approval must cover the
  kinds of job that start players. A refused job ends the command with **exit code** 3, the number a program
  returns to say how it ended (0 means success). [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Players", says
  how the list is written and what the approval must cover.

How far a yes reaches differs. Every paid job is held while its entry in the queue has no dated yes. For a check
that only runs scripts, one yes of the owner may serve many jobs. A simulator job, a job that starts players and a
job that runs AI sessions need the owner's own yes. Of that, the scripts hold four things: such a job is held
without a dated yes in its entry; that yes must name its last day, at most 7 days after its date; it must carry the
queue's note of this job (TLS-131, above), which `scheduler.py add` writes; and when the job fails it is not tried
again by itself (its kind must have `retries: 0`). They do not hold that the yes was said for this one job. One yes
can serve every job of one plan: `agents/orchestrator/sim_jobs.py`, which cuts a simulator run into jobs, writes it
into each entry. The queue's note of which job a yes stands in (TLS-131, above) is written for whatever yes
`scheduler.py add` is handed. So a new entry that repeats an old yes, before its last day is over, is taken. That
nobody repeats one is a rule, except for a standing yes, within what it covers. The owner gave one on Dec 31, 2026,
good until Jan 7, 2027 ([`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Balance"): the orchestrator writes it into each
new simulator job on its own machine, and that it goes into no other job is a rule too.

A push to `dev` or `master` that changes the queue's file asks for one more word, as for every file that
[page 2](2-how-a-change-earns-trust.md) calls guarded: that of a **second party**, from a fixed list (the owner, a
reviewer or QA, an agent that checks merged work once more), which holds neither a builder nor the orchestrator.
The word is a small file in the pushed commit that holds a name from that list, a reason, the commit and the
changed guarded files. Whoever gives it is meant to read the changed entries. The script that judges the push,
the **push gate**, cannot check that they did or who typed the name, and it does not check that the owner said
the words of a yes. Nor does it see anything before a push: `scheduler.py add` writes an entry into the queue's
file on its own machine at once, and `run_job.py` with `--here`, which runs a job on that machine, reads that file.

**What only words or a person hold.** The script records words; it cannot know who said them. Whether a ticket is
marked `needs_owner` at all is the judgement of whoever files it. That the orchestrator asks the owner and writes
down the true answer is a rule.

**Limits.** With a wrong `needs_owner: no`, the ticket script asks for no yes. The recorded yes does not freeze the
whole ticket. On a ticket with a yes, the word `section`, which writes the parts of a ticket's text, is refused.
The word `set` then takes no new title and no new tests (the checks the change needs), and the list of files to be
changed may lose an entry but not gain one. It still changes other things, such as who builds the ticket. To change
what is held, the yes is first taken back and the owner asked again. And `fleet.sh play` is not the only way to
start players. It runs
`agents/players/batch.sh`, which runs `agents/players/playthrough.py`, and these two, run by themselves, ask for
no approval: they start players for whoever runs them (path 2 of the same list).

A comparison: a builder's finished drawing of a new kitchen says how it can be built, and your signature says that
you want it and will pay. It stops fitting because a signature is hard to forge, and the recorded words here are
a line of text that any writer of the file could type.
