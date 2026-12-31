# Lesson 4: read what the push gate asks, and one of its records

Back to [the start page](../README.md) of these pages.

Git keeps a project's history as **commits** (saved versions of the files, each with an id), on **branches**
(named lines of commits). To **push** is to send your commits to the shared copy of the project. Here two
branches matter: `dev`, where work lands, and `master`, what visitors see. Before a push to either, a script asks
for proof that the change was checked. You read what it asks for and one such proof. About fifteen minutes.

## What you need

- A clone of the repository (your own copy of the project's folder) that has `origin/dev`, the branch `dev` as
  the clone last saw it on the shared copy. `git rev-parse --verify origin/dev` prints a commit's id if it does,
  and `fatal: Needed a single revision` if it does not.
- Linux with Python 3.10 or newer (the outputs here come from 3.13).
- A terminal in the top folder of the clone, with `git`, `grep`, `sed`, `ls`, `cat`, `sort` and `uniq`.

You need no build of the game (a build makes the game's file from its sources) and no emulator (a program that
runs the game's file on a computer). Every command below only reads.

Words for this lesson: a **check** is a script that passes or fails; a **record** is a small file that says how
one check went on one commit; the **push gate** is the script that reads the records and lets a push through or
not; the **ROM** is the built game file.

## Step 1: the hook

A **hook** is a script that Git runs by itself at a certain moment. This one runs before a push.

```
grep -v '^#' .githooks/pre-push
```

`grep -v '^#'` leaves out the lines that start with `#`, which are comments. One long line is cut with `...`.

```
status=0
while read -r local_ref local_sha remote_ref remote_sha; do
    case "$remote_ref" in
        refs/heads/dev|refs/heads/master)
            python3 "$(git rev-parse --show-toplevel)/agents/orchestrator/pre_push.py" --gate ... || status=1
            ;;
    esac
done
exit $status
```

Git tells the hook which commit is going to which branch: `while read` takes one line for each branch that is
pushed. `case` chooses by the branch's name on the shared copy, where the `|` between the two names means "or";
`|| status=1` notes a failure. For `dev` and `master` the hook asks `pre_push.py`, and an **exit code** (the
number a program leaves behind when it ends) other than 0 stops the push. The script also refuses a push that is
not a **fast-forward**: one that only adds commits on top of what the branch has, so that nothing of it is lost.

The hook runs on the machine that pushes, so it guards against mistakes, not against someone who sets out to get
round it.

## Step 2: how a change picks its checks

A table says which changed files ask for which checks:

```
sed -n '/^always:/,/why: "what the game is built from"/p' agents/config/test-routing.yaml
```

```
always: [docs, evidence, tickets]
rules:
  - paths: ["app/**", Makefile]
    except: ["app/**/*.md"]
    checks: [unit-tests, smoke, story]
    why: "what the game is built from"
```

`always` is asked for every change. A rule says: if a changed file fits `paths` (`**` stands for any folders),
run `checks`. `except` takes files out of the rule again: by this rule, a document under `app/` does not ask
for `unit-tests` (tests that run inside the game), `smoke` (a short test that plays the start of the game) or
`story` (a long one that plays the story's scenes; step 6 shows its record). So a change of a document does not
wait hours for tests that play the game, and a change of the game always asks for them. A changed file that no
rule names gets every check: what is unknown gets more testing, never less.

## Step 3: the smallest question

`pre_push.py --list` says what a change would be asked, and runs nothing. A change goes from a **base** (the
commit you compare with) to `HEAD` (the commit you stand on). Take `HEAD` as the base too, which is a change of
nothing. Never leave out `--list`: without it the script runs the checks, which can build the game, and writes
their records.

```
python3 agents/orchestrator/pre_push.py --list --base HEAD
```

```
docs (quick): python3 tests/docs_check.py
    run for every change
    the table the branch holds now asks for it (run for every change)
evidence (quick): python3 tests/evidence_check.py
    run for every change
    the table the branch holds now asks for it (run for every change)
tickets (quick): python3 agents/tickets/ticket.py check
    run for every change
    the table the branch holds now asks for it (run for every change)
3 of 20 checks for the change from HEAD to HEAD. The hook is installed in this checkout (git config ...
```

(The last line is cut with `...`.) For each check: its name, its **tier** in brackets (`quick`, then `build`,
then `play`: the fast ones run first), its command, and below it why it is asked.

Why two reasons? The gate judges a change by the table the change brings and by the table the branch already
has. Otherwise a commit could empty the rules and pass its own empty rules.

The last line also says whether the hook is **installed** in your **checkout** (the folder of your clone with
the files you work on). A fresh clone says `NOT installed`: Git
runs no hook from this folder until it is told to, once for each clone.

## Step 4: a real change

Without `--base`, the change starts at `origin/dev`. What you get depends on the branch you stand on:

```
git branch --show-current
python3 agents/orchestrator/pre_push.py --list
```

This is what it printed on the branch where this lesson was written, a branch well ahead of `origin/dev`. Most
of it is left out with `...`:

```
t/DOC-009
docs (quick): python3 tests/docs_check.py
    run for every change
    the push changes the table of checks: every check, each as the branch's table has it
...
story (play): uv run tests/play/story_check.py -j 4
    the push changes the table of checks: every check, each as the branch's table has it
guard gate: a second party's word (--approve gate): the gate, its hook and this table: ...
    agents/config/test-routing.yaml
    agents/orchestrator/pre_push.py
...
20 of 20 checks for the change from origin/dev to HEAD. The hook is installed in this checkout (git config ...
```

Yours will differ. On a branch equal to `origin/dev` it asks for few checks. Here the change alters the table of checks
itself, so every check is asked.

A **guard** is a list of files that need a second look: those the checks or the gate run from, and those behind
a **job** (a piece of work handed to a machine) that costs money, which are what decides whether it may start,
what starts it, and some of the files that those starters load or start. A script that judges
a change could be edited by that same change to approve it. So a change of a guarded file also needs the word of
a **second party**: the owner (the person who decides about the game), a reviewer or QA (quality assurance),
never the one who built the change.

## Step 5: a passed record

Records are **JSON** files (a plain text format of names and values), kept in one folder for each commit. Here
is the folder of an earlier commit:

```
ls agents/results/checks/239fcb8f1a0c350c03d37a591b7ba6c46de210b4/
```

```
build.json
calibration-check.json
...
tickets.json
tools.json
unit-tests.json
```

```
cat agents/results/checks/239fcb8f1a0c350c03d37a591b7ba6c46de210b4/docs.json
```

```
{
 "check": "docs",
 "commit": "239fcb8f1a0c350c03d37a591b7ba6c46de210b4",
 "state": "passed",
 "why": "",
 "command": [
  "python3",
  "tests/docs_check.py"
 ],
 "kind": "script-check",
 "exit_code": 0,
 "started": "2026-12-30T02:30:19Z",
 "ended": "2026-12-30T02:30:20Z",
 "seconds": 0.2,
 "tree_clean": true,
 "rom_sha1": "015f9ed3b7783a2c8a3d083925d49304634591b3",
 "judged_on": [
  "39 documents checked, 0 missing paths, 0 stale commands"
 ],
 "last_lines": [
  "39 documents checked, 0 missing paths, 0 stale commands"
 ]
}
```

The record names the check, the commit and the command, so it cannot stand for another. `passed` takes at least
three things: exit code 0, the line that a passing run prints (`judged_on`), and no line that reports a fault. The
check `sets` (of the enemy teams' moves) is the exception: it passes by printing nothing, so it has no such line.
For `smoke` and `story`, two numbers in the result line must also be equal (`equal` in the table). And for
`story`, a full set of records of its parts (shares that several machines can run) counts in place of the one
record (`parts`).
`tree_clean: true` means that no change lay uncommitted beside the commit (records aside), so what ran is what
the id names. `rom_sha1` is a fingerprint of the ROM that was there: a short text that a different file would not
give.

## Step 6: a skipped record

```
cat agents/results/checks/239fcb8f1a0c350c03d37a591b7ba6c46de210b4/story.json
```

```
{
 "check": "story",
 "commit": "239fcb8f1a0c350c03d37a591b7ba6c46de210b4",
 "state": "skipped",
 "by": "owner",
 "why": "The owner, Dec 30: ... It has no result for any commit: it did not pass and it did not fail.",
 "recorded": "2026-12-30T02:32:59Z"
}
```

(The middle of the line `why`, the owner's words and how far the check had come, is left out with `...`; read it
whole in your terminal.) The **story check** is the script that plays, for every type of the game, the scenes of
the player's mentors and the three trials the game sets. A skipped record has no command, no exit code and no
output: the check gave no result. It says who decided to leave it out and why. That is a decision of a second
party about this one commit, written where everyone can see it. The gate accepts it only with such a name and a
reason. It is not a pass.

Count the states of the whole folder:

```
grep -h '"state"' agents/results/checks/239fcb8f1a0c350c03d37a591b7ba6c46de210b4/*.json | sort | uniq -c
```

```
     10  "state": "passed",
      9  "state": "skipped",
```

(`grep -h` prints the matching lines without file names. Each `|` is a **pipe**, which hands what one command
prints to the next, and `sort | uniq -c` counts equal lines.)

## What the gate would refuse

The gate reads the records from the pushed commit itself. A failed record stops the push, and so does a missing
one, with a line of this form:

```
no push to refs/heads/dev: NAME: no record for ID in the pushed commit (a check without a record has not passed)
```

`NAME` is the check and `ID` the commit's first ten characters. This is shown by the test
`test_a_checked_change_goes_to_dev_and_an_unchecked_one_does_not` in
`agents/orchestrator/tests/test_pre_push.py`, which pushes in a made-up **repository** (a project's files with
their history). A record is for one commit: after one more change, the old records no longer count. (A commit
that only adds the records is not such a change: they are committed after the checks ran.) A record that says
`passed` is judged again from what it holds.

## The forms that write (not part of this lesson)

Without `--list` the script runs the checks and writes their records. Some checks build the ROM (make it anew
from its sources) and some play it. The **orchestrator** (the AI program that runs the project) runs them before
work goes to `dev`. Two things must be true first:

- every change is committed, because a record is for a commit;
- no simulation (boss battles the game fights by itself), story check or player (an AI program that plays the
  game) runs on the machine, because each loads the ROM, and it must not be rebuilt under them.

Two words are only for a second party, never for the builder of the change:

```
python3 agents/orchestrator/pre_push.py --skip NAME --by WHO --why "..."
python3 agents/orchestrator/pre_push.py --approve NAME --by WHO --why "..."
```

The first leaves one check out for one commit, the second gives the word for a guard's changed files. After
`--by` the script accepts only `owner`, `code-reviewer` or `qa-release`, but it cannot know who types a name:
"never the builder" is a rule that people keep. A record is written by the script, not by hand.

## If something looks different

- `--list` asks for many more or fewer checks than shown: it answers for your branch and your `origin/dev`.
- A line `refused: ...`: the script would not go on, for example because it could not read its table; the line
  says why.
- A line of Python with `can't open file`: you are not in the top folder of the clone.
- `ls` finds no such folder: your clone does not have it. Pick any other folder under `agents/results/checks/`.

## What you saw

A hook asks a script before a push to `dev` or `master`, and a table turns the changed files into a list of
checks. Each check leaves a record for one commit, and a skipped check says who left it out instead of passing.
You succeeded if you can say why a missing record stops a push.

## Check that nothing changed

```
git status --short
```

It prints nothing. (`git status --short` lists every changed or new file, one a line.)

## Where the whole is

[`WORKFLOWS.md`](../../WORKFLOWS.md), section "Which checks for which change", has the whole table and every rule
of the gate, with what it does not protect against.
