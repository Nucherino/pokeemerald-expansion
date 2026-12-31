# The learning set: start here

These pages show how a game project is run when AI **agents** do much of the work. An agent is a program, driven
by an AI model, that reads files, runs commands and writes files. The project is a changed version of a Game Boy
Advance game.

They are written for a first-year computer science student. You need to program a little. You do not need to know
anything about AI agents, or about how a team keeps a broken change away from its users: a page explains its
terms as it goes.

There is a second set of documents, for engineers at work on the project: the operations set. The two sets are
kept apart, and no page here sends you into it.

## What you need

- A **clone** of the **repository**: your own copy of the project's folder and its history, made with **Git**,
  the program that keeps the history of a project's files.
- Linux with **Python** (the programming language of most of the scripts here), version 3.10 or newer.
- A terminal in the top folder of the clone.

You need no **build** (making the game's file from its source files), no **emulator** (a program that runs that
file on a computer) and no account anywhere.

To see that you are ready, run these three commands. Each of them only reads.

```sh
python3 --version
git rev-parse --verify origin/dev
git status --short
```

The first prints your Python's version, such as `Python 3.13.18`. A **branch** is a named line of the history, and
`dev` is the branch where finished work lands; `origin/dev` is that branch as your clone last saw it on the shared
copy of the project. The second command prints the id of its newest **commit** (one saved step of the history);
yours will be your own. The third lists the files you have changed, so in a fresh clone it prints nothing.

## The order of reading

Look first at picture 1, which is the map. Then take the lessons in order, then the explanations in order, then the
other three pictures.

### The map

- [Picture 1: the parts, and how they hang together](diagrams/1-the-parts.md): the big pieces of the project and
  which piece uses which.

### Lessons: you run commands and read what they print

Each takes about fifteen minutes.

- [Lesson 1: follow one ticket from start to end](tutorials/1-follow-a-ticket.md): a **ticket** is a file about one
  fault or wish; you read a finished one and the tool that checks them all.
- [Lesson 2: read what the job queue would do](tutorials/2-read-the-queue-dry-run.md): a **job** is one piece of
  work and the **queue** is the list of jobs; you watch a script decide where each would go, and nothing starts.
- [Lesson 3: inspect the evidence of round 4](tutorials/3-inspect-round-4-evidence.md): what is recorded about one
  large test of the game by agents, and what is not known about it.
- [Lesson 4: read what the push gate asks](tutorials/4-read-a-push-gate-record.md): the **push gate** is the script
  that asks for proof of checking before a change is sent on; you read what it asks and one such proof.

### Explanations: why the rules are as they are

- [Who may start work, and who may decide](explanation/1-who-may-start-and-decide.md): why one agent runs the
  project, why only it starts others, and why work that is ready to build still waits for the owner's yes where
  one is needed (the **owner** is the person who decides what the game should be).
- [How a change earns trust](explanation/2-how-a-change-earns-trust.md): why its author's word that it works is not
  enough.
- [Machines that fail](explanation/3-machines-that-fail.md): what is done about programs that hang or disturb one
  another, and why a check on your own machine does not protect the shared copy.

### Pictures: one question each

The pictures are written as text in a language called **Mermaid**. A viewer that does not draw Mermaid shows you
that text.

- [Picture 2: a change's way](diagrams/2-a-changes-way.md): what one change goes through, and what happens when a
  step says no.
- [Picture 3: the layers of safety](diagrams/3-layers-of-safety.md): what stops a broken change, and where that
  protection is thin.
- [Picture 4: locks, and what happens when something fails](diagrams/4-locks-and-failures.md): how jobs share one
  machine by **locks** (a lock is a note that says "in use", so that another job waits), and what happens when a job
  waits too long, runs too long or dies.

These pages are about how work is checked. For the game itself,
[`app/README.md`](../../app/README.md#changing-the-game-where-each-thing-is) says where each thing is, and
[`WORKFLOWS.md`](../WORKFLOWS.md), "A round's evidence", describes the scripts that draw and check its maps and work
out the level a party reaches.
