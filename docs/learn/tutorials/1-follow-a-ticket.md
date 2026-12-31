# Lesson 1: follow one ticket from start to end

Back to [the start page](../README.md) of these pages.

Work on this project is done by several programs that do not share a memory: AI **agents** (programs, driven by
an AI model, that read files and run commands). What one of them learned is lost when it ends, unless it is in a
file. A **ticket** is such a file: one finding or wish, what should change, and everything that happened to it.
You read one finished ticket, TLS-107, and the tool that keeps tickets honest. About fifteen minutes.

## What you need

- A **clone** of the **repository**: your own copy of the project's folder and its history, made with Git,
  the program that keeps the history of a project's files.
- Linux with Python 3.10 or newer (the outputs here come from 3.13). The ticket tool uses a part of Python
  (`fcntl`) that Windows does not have.
- A terminal in the top folder of the clone, with `git`, `ls`, `sed`, `head`, `cut` and `echo`. Start every
  command there.

You need no build of the game (a build makes the game's file from its sources) and no emulator (a program that
runs that file on a computer). Every command below only reads.

Who appears in the story: the **owner** (the person who decides what the game should be), the **orchestrator**
(the one AI **session**, that is one running agent, that runs the project), a **coder** (an agent that builds
one ticket), a **reviewer** (an agent that judges what another one built) and **QA** (quality assurance: a last
test by one who built nothing).

## Step 1: find the ticket

```
ls agents/tickets/archive/TLS-107-*.md
```

```
agents/tickets/archive/TLS-107-a-change-to-a-check-s-own-script-needs-a.md
```

The `*` stands for any text, so you need only the ticket's number. `archive/` holds the tickets that are closed
(finished or turned down); the others are in `open/`.

## Step 2: read its header

`sed -n '1,21p'` prints lines 1 to 21 and nothing else.

```
sed -n '1,21p' agents/tickets/archive/TLS-107-*.md
```

Long lines are cut with `...` here; your terminal shows them whole.

```
---
id: TLS-107
team: tools
owner_team: engineering
title: A change to a check's own script needs a second party's word
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/implementation-status.md, section 5, item 5, and section 9, item 5
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/pre_push.py, ...
assignee: coder-1
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; ...
tokens: 0
---
```

The header is a list of named fields, so a program can read it as easily as you can. Look at four of them:

- `status` is where the ticket stands now.
- `paths` is what the builder may change. Two builders must not edit one file at once.
- `assignee` built it and `reviewer` judged it. The two must differ: whoever wrote something is the worst one to
  find its faults, because they read what they meant to write.
- `needs_owner: no` says that no decision of the owner was needed. With `yes`, the ticket is not built before the
  owner's own dated words are written into `owner_yes`.

In the title, a **second party** is someone other than the one who made the change. Such a word may come from the
owner, a reviewer or QA (all three are introduced above), never from the one who made the change. The script that
records it, `agents/orchestrator/pre_push.py`, accepts only the names `owner`, `code-reviewer` and `qa-release`,
but it cannot know who types a name: "never the maker" is a rule that people keep, not one the script can check.

`tokens` is the field for what the ticket's agents cost, counted in **tokens**, the units in which the use of an
AI model is paid.

All fields are explained in the [tickets' README](../../../agents/tickets/README.md), section "A ticket".

## Step 3: read what "done" means

The `|` below is a **pipe**: it hands what the command on its left prints to the command on its right.
`sed -n '/A/,/B/p'` prints from the first line that matches `A` to the next line that matches `B`; a `^` in a
pattern means the start of a line.

```
sed -n '/^## Accepted when/,/^## Decided/p' agents/tickets/archive/TLS-107-*.md | head -n 4 | cut -c1-100
```

```
## Accepted when
- New tests in `agents/orchestrator/tests/test_pre_push.py`, in a made-up repository with the real s
  a changed guarded script without a word is refused; with a second party's word it goes; a word by 
  other paths, or for another commit is refused; a push that takes the guard out of the table is sti
```

This was written before anyone built anything. Once a ticket is approved, the ticket tool's command `section`,
which writes such parts of a ticket, refuses to rewrite it: a goal rewritten later could be made to fit what
came out.
(`head -n 4` keeps four lines and `cut -c1-100` keeps 100 characters of each. Leave them off to read it all.)

## Step 4: read the Log

The **Log** is the ticket's diary: one line a step, added at the end and not rewritten. In the command, `$`
stands for the last line.

```
sed -n '/^## Log/,$p' agents/tickets/archive/TLS-107-*.md | cut -c1-110
```

```
## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-1' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-1: built in its own worktree (commit 44fcbe57 on the ticket's branch): guards in test-rout
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, code-reviewer: review of 44fcbe57: ACCEPT. All three files are in the ticket's paths, no frozen 
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of the merged commit bd2722c6, in a checkout of its own: READY. The rule holds en
- 2026-12-30, orchestrator: review to complete. built by a coder (44fcbe57), accepted by a code-reviewer that 
```

The story, line by line:

- It was **filed** as a proposal, then **approved**: it may now be built.
- A builder was named, and the ticket moved to **implementing**.
- The coder built it in a **worktree** (a second working folder of the same repository, so that builders do not
  step on each other) and reported a **commit** (a saved version of the files, with an id) on the ticket's
  **branch** (a named line of commits, here one for this ticket alone).
- In **testing** the checks are run. A reviewer that had not built it was named and accepted it: **review**.
- After the **merge** (the builder's commits are joined into the shared line of work), QA tested the result again.
- **complete**, with the reason.

Read the whole review line (leave off the `cut`): the reviewer broke the change on purpose and saw tests fail. It
also listed smaller faults for a later ticket instead of widening this one.

## Step 5: see which moves exist

A **state machine** is a thing that is always in exactly one of a few named states and may change only along
listed arrows. A ticket is one. The arrows are a table in the tool's own code:

```
sed -n '/^MOVES = {/,/^NEEDS_WHY/p' agents/tickets/ticket.py | cut -c1-110
```

```
MOVES = {  # state: the states it may move to. A held ticket goes back to its `resume`; a closed one can be re
    "discovered": ["analyzed", "rejected", *HELD],
    "analyzed": ["proposed", "rejected", *HELD],
    "proposed": ["approved", "rejected", *HELD],
    "approved": ["implementing", "rejected", *HELD],
    "implementing": ["testing", "approved", "rejected", *HELD],
    "testing": ["review", "implementing", *HELD],
    "review": ["complete", "implementing", "rejected", *HELD],
    "complete": ["discovered"],
    "rejected": ["discovered"],
    "blocked": ["rejected"],  # only where its `resume` state could be rejected
    "deferred": ["rejected"],
}
NEEDS_WHY = ["rejected", "complete", "discovered", *HELD]  # a move there says why
```

Read `"testing": [...]` as "from testing a ticket may go to these". `*HELD` adds `blocked` and `deferred` (set
aside; `resume` remembers where to go back to). No arrow leads from `implementing` to `complete`, so the tool
does not let a builder skip testing and review.

## Step 6: see what a move asks for

An arrow is not enough. Some moves also have conditions:

```
sed -n '/^    if state == "testing"/,/^        named, given/p' agents/tickets/ticket.py | cut -c1-110
```

```
    if state == "testing" and t["tests"] in (NONE, UNKNOWN):
        raise No(f"{ticket_id} does not say which tests it needs (`set {ticket_id} tests ...`)")
    if state in ("review", "complete"):
        if t["reviewer"] in (NONE, UNKNOWN):
            raise No(f"{ticket_id} has no reviewer (`set {ticket_id} reviewer NAME`)")
        if person(t["reviewer"]) in {person(name) for name in [t["assignee"], *earlier_builders(body)]}:
            raise No(f"{t['reviewer']} built {ticket_id} and cannot be its reviewer")
        if state == "complete" and not documents_only(t["paths"]) and (found := seated_qa(t, body)):
            way = (f"name another reviewer: `set {ticket_id} reviewer NAME`" if found[1] == "its reviewer"
                   else f"`move {ticket_id} rejected --why ...`, and file the work as a new ticket")
            raise No(f"{ticket_id}: {found[0]} is the QA seat and {found[1]}, so the ticket does not close on 
        named, given = named_commit(commit) if commit else "", verdicts(body)
```

`raise No(...)` stops the tool with that reason, and the ticket stays as it was. So testing needs named tests,
and review needs a reviewer who never built this ticket. The tool only compares names. What makes the two really
different is that the orchestrator starts two different agents.

The last line shown is where the tool starts to read **verdict lines**: lines of the Log, in a form the tool
writes, that say what a reviewer or QA found about one commit. TLS-107 has none. On a ticket that has one, a move
to `review` or `complete` also names a commit, and the tool refuses it unless the newest verdicts accept that
commit's files. A move to `complete` also asks for QA's verdict `ready` (its word for yes), unless every one of the
ticket's `paths` is a document (a text to read) or a record (such as a stored result): the README's section "When
QA is asked". TLS-107 was closed before that rule, with QA's word in a line of free words (step 4).

The condition that starts with `if state == "complete"` keeps QA apart from the builder and the reviewer. A
ticket has no field for QA: QA's verdict is a line of the Log under the name `qa-release`. The tool calls that
name, with or without a number after it, the **QA seat**. Where a move to `complete` asks for QA's `ready`, it
refuses a ticket whose `assignee` or `reviewer` is that seat, or whose Log says that the seat built it earlier.
So one name cannot build or judge a change and also give QA's word on it. The command `set`, which fills in
those two fields, refuses the name as well. The other conditions are in the README's section "States".

## Step 7: let the tool check every ticket

```
python3 agents/tickets/ticket.py check
echo $?
```

```
324 tickets, 0 faults
0
```

Your count of tickets will differ. `echo $?` prints the **exit code** of the command before it: a number that a
program leaves behind when it ends, where 0 means that all went well.

Lines that start with `note:` may stand before the count. They are about finished tickets whose files changed
later. They are not faults, and the exit code stays 0.

A ticket is a plain file, so anyone who can write files can change one without the tool. `check` reads every
ticket again and says what is not as the tool would have left it. It reads the **board** too: the lists of the
tickets that the tool writes into `agents/tickets/BOARD.md` and, for the closed ones, `agents/tickets/CLOSED.md`.

## The words that write (not part of this lesson)

`check` is the only word of this tool that you run here. The others (`new`, `propose`, `set`, `yes`, `unyes`,
`move`, `log`, `section`, `board`) change files. Only the orchestrator runs them, and only in the main checkout
(the first working folder of its clone). A move has this form:

```
python3 agents/tickets/ticket.py move ID STATE [--by WHO] [--why TEXT] [--commit SHA]
```

`--commit` names the commit a move to `review` or `complete` is about (step 6).

While it writes, the tool holds a **lock** (a mark that says "in use", so that a second writer waits), and two
calls cannot give one number to two tickets. In a worktree it answers `refused: this is a linked worktree: ...`,
and a move with no arrow is refused too, for example
`refused: UI-001 is discovered: from there it moves to analyzed or rejected or blocked or deferred, not to review`.
Both answers are shown by tests in `agents/orchestrator/tests/test_tickets.py`
(`test_a_linked_worktree_reads_and_does_not_write` and `test_the_command_line`).

## If something looks different

- `sed` or `ls` says that there is no such file: you are not in the top folder of the clone.
- Python stops with an error before it prints anything of the tool's: see which Python you run (3.10 or newer).
- `check` lists faults and a line like `N tickets, M faults`, and its exit code is 1: a ticket is not as the rules
  say, or the board is not what the tool would write. Do not edit those files to quiet it. Tell the orchestrator
  the lines it printed.

## What you saw

A ticket is one file that holds a finding, the meaning of "done" and its own history. Its states form a state
machine, so the tool allows only some steps, and some of them only with a named test or a second agent.
TLS-107 went from proposed to complete, built by one agent and judged by others. You succeeded if you can say
why its builder could not have closed it alone.

## Check that nothing changed

```
git status --short
```

It prints nothing. (`git status --short` lists every changed or new file, one a line.)

## Where the whole is

The [tickets' README](../../../agents/tickets/README.md) has every field, state and condition;
[`WORKFLOWS.md`](../../WORKFLOWS.md), section "Tickets", has the tool's words.
