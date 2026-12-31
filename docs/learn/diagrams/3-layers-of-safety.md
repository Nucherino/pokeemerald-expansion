# The layers of safety

Back to [the start page](../README.md) of these pages.

This page answers: what stops a broken change from reaching `dev` and `master`, and where is that protection
thin?

`dev` and `master` are the two lasting **branches** (lines of history kept by **git**, the program that records
every change to the files). A **push** sends your **commits** (saved steps of that history) to another copy of
the **repository** (git's store of the files and their history), here the one on GitHub. Protection comes in
**layers**: several independent obstacles, so that a mistake that passes one is caught by the next. A layer that
is off protects nothing, however well it is written.

## The picture

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 260}}}%%
flowchart TD
    PUSH(["git push to<br/>dev or master"])
    HOOK["LAYER 1, built:<br/>the hook asks for each<br/>needed check: a pass, or a<br/>second party's leave-out"]
    RULE["LAYER 3, built:<br/>GitHub's ruleset refuses<br/>deletion and rewriting,<br/>asks for no check"]
    BR[("dev and master<br/>on GitHub")]
    STOP["push refused"]
    CI["LAYER 2, switched off:<br/>GitHub's own checks"]:::off
    MISS["missing: a check<br/>that GitHub requires"]:::off
    OWN{{"waits for the owner:<br/>turn the checks on<br/>and require them"}}
    HAND[/"one failure is enough:<br/>a record written by hand"/]
    OWNSCR[/"one failure is enough:<br/>a changed script in the<br/>checkout that pushes"/]

    PUSH -->|"hook<br/>installed"| HOOK
    PUSH -->|"one failure is<br/>enough: no hook,<br/>or --no-verify"| RULE
    HAND -->|"can look<br/>like a pass"| HOOK
    OWNSCR -->|"can weaken"| HOOK
    HOOK -->|"checks passed or<br/>left out, guarded<br/>files vouched for"| RULE
    HOOK -->|"a check or a<br/>word is missing"| STOP
    RULE -->|"only new commits"| BR
    RULE -->|"deletion or<br/>rewrite"| STOP
    BR -.->|"a push to master<br/>would start"| CI
    OWN -.->|"would turn on"| CI
    OWN -.->|"would require"| MISS
    BR ~~~ OWN

    classDef off stroke-dasharray: 8 5
    HAND ~~~ OWNSCR
```

## How to read it

Follow a push downward from the box `git push`. Shapes and lines carry the meaning:

- a plain box with a solid edge is built;
- a box with a broken edge is switched off or missing, and says so;
- the six-sided box waits for the owner, the person who decides what the project does;
- a slanted box names a single thing that is enough to get past a layer;
- a dotted arrow shows what would happen, not what happens now.

**Layer 1** is a **hook**: a script that git runs by itself at a certain moment. `.githooks/pre-push` runs before a
push and asks `agents/orchestrator/pre_push.py`, the **push gate**. The gate wants a **record** for each check the
change needs: a small file that says which check, on which commit, and how it ended. It lets a check through when
the record says that it passed, or that a **second party** left it out for this commit (`--skip`, with a reason). A
left-out check has no pass, and the push goes through without one. A second party is never the one who built the
change, so that nobody excuses their own work. It is the owner, the reviewer (an AI program that checks a change it
did not build) or QA (quality assurance: another one, which checks merged work once more).

The gate asks one more thing when a push changes a **guarded** file: a second party's recorded word for those
files, which the picture calls "vouched for". Without it the push is refused, also when every check passed.
Guarded are the gate's own files, the scripts and test folders of the checks, the files that say what each job may
use, the files that say how the game is built and the scripts these run, the files that decide whether a job that
costs money may start, and the scripts that start the AI programs such a job pays for, with some of the files that
those scripts load or start, such as the program that gives the players their tools. A **job** is one piece of
work that the project's scripts plan or start. A **build** is one: it makes the game's file from its source code.
There is an exception: the data a build reads is not guarded. The list of music, for example, changes with every
new song, and a guard on it would ask a second party's word for ordinary work on the game. Neither is the source
code of the tools that the build compiles and then runs.
The guarded files are listed under `guards` in the gate's table,
[`test-routing.yaml`](../../../agents/config/test-routing.yaml), which also says which checks a change needs.

The gate also refuses a push that is not a **fast-forward** (one that only adds commits on top). It judges pushes
to `dev` and `master` only. The hook lives on the machine that pushes, and each **clone** (a copy of the repository
made with `git clone`, which has its own settings) has to be told to use it. All the worktrees of a clone (further
folders with files of the same clone) share that setting. That is why the hook keeps a mistake out, not someone who
means to get past it. A **checkout** is one copy of the repository's files on disk.

**Layer 2** is GitHub's own checks: the same kind of tests on a clean machine that nobody has set up by hand. The
workflow file (the list of steps GitHub would run) exists. It is written to run every check of the gate's table
and the release build, and to judge each by its **exit code**, the number a program leaves when it ends (0 means
success). The check named `sets`, which looks for moves that an important enemy's Pokémon cannot learn, must also
print nothing. The repository records that these checks have not run since Dec 25, so the workflow has never run
in this form, and that turning them on is the owner's. Whether that is still so today: [UNVERIFIED], only GitHub
shows it.

**Layer 3** is a **ruleset**, a setting on GitHub that binds everyone who pushes. When it was read back on
Dec 30 it refused to delete `dev` and `master` and refused a push that rewrites their history, with no one
allowed to bypass it. It asks for no check, so a broken change that only adds commits goes through. Whether the
ruleset is the same today, or other settings exist: [UNVERIFIED], only GitHub shows it.

## Where one failure is enough

With layer 2 off and layer 3 asking for no check, layer 1 is the only automatic layer that looks at what a change
does. A reviewer and QA look too, but no layer asks for a review of every change; for the guarded files the push
gate asks for a second party's word, which may be that of a reviewer, QA or the owner. So each of these is enough
on its own:

1. **No hook.** A clone where it was never installed, or `git push --no-verify`, which skips hooks. This is not a
   way to use: it removes the only check of the change.
2. **A record written by hand.** The gate judges a record from what it holds. It cannot tell a typed one from
   a real run. Nor can it know who typed the second party's name on a left-out check.
3. **Changed scripts.** The hook runs the scripts of the checkout that pushes. A changed gate can stop asking.

A fourth gap is narrowed, not closed: the gate asks for a second party's name before a check's own script can
change. The script cannot know who typed the name, and a guard does not cover what a guarded file imports or reads.

The whole list, with what would close each gap, is the audit's risk register (its list of unsafe paths),
[`risks.md`](../../../agents/results/audit-dec30/risks.md), "The register", rows 4, 5 and 6. The register is the
place for each row's state: its "Since" line says what has changed since the row was first read.

## Where each line comes from

| From | To | What the arrow means | Where it is shown |
|---|---|---|---|
| git push | layer 1 | git runs the hook first | `.githooks/pre-push`; `docs/WORKFLOWS.md`, "Set up a machine" |
| git push | layer 3 | without the hook, only GitHub's rules look | `agents/results/audit-dec30/risks.md`, row 4 |
| record written by hand | layer 1 | it can be taken for a run | `agents/orchestrator/pre_push.py`, the text at its top |
| changed script | layer 1 | the gate runs from the pushing checkout | `.githooks/pre-push`, the line that runs `pre_push.py` |
| layer 1 | layer 3 | each check passed or left out, guarded files vouched for: on to GitHub | `agents/orchestrator/pre_push.py`, `gate`, `unapproved` |
| layer 1 | push refused | a needed check has neither pass nor leave-out, or a guarded file has no second party's word | `agents/orchestrator/pre_push.py`, `gate`, `unapproved` |
| layer 3 | dev and master | a fast-forward is accepted | `agents/results/audit-dec30/evidence/branch-ruleset.json` |
| layer 3 | push refused | deletion and non-fast-forward are refused | the same file, `rules` |
| dev and master | layer 2 | a push to `master` is its trigger | `.github/workflows/ci.yml`, `on` |
| owner | layer 2 | only the owner can turn it on | `agents/results/audit-dec30/risks.md`, row 6 |
| owner | missing check | requiring a check is a setting on GitHub | `agents/results/audit-dec30/risks.md`, rows 4 and 6 |

That the checks are off is recorded in `docs/WORKFLOWS.md`, "The checks on GitHub".

## Look for yourself

These commands only read. Run them from the repository's root.

Is the hook installed in this clone?

```
git config --get core.hooksPath
```

```
.githooks
```

In a clone without it the command prints nothing and ends with exit code 1. Installing it is a step of
[`WORKFLOWS.md`](../../WORKFLOWS.md), "Set up a machine".

On which branch do GitHub's checks start by themselves?

```
grep -n 'branches:' .github/workflows/ci.yml
```

```
13:    branches: [master]
```

The file says what would run. It does not say that anything does.

What did the ruleset refuse when it was read?

```
grep -n '"type"' agents/results/audit-dec30/evidence/branch-ruleset.json
```

```
17:   "type": "deletion"
20:   "type": "non_fast_forward"
```

This is a stored copy of GitHub's answer, not a fresh one.

## Where to read the whole

- What the gate asks: [`WORKFLOWS.md`](../../WORKFLOWS.md), "Which checks for which change".
- GitHub's checks: [`WORKFLOWS.md`](../../WORKFLOWS.md), "The checks on GitHub".
- A change's way to the gate: [a change's way](2-a-changes-way.md).
