# A change's way

Back to [the start page](../README.md) of these pages.

This page answers: what does one change go through, from "somebody saw a fault" to `dev`, and what happens
when a step says no?

A **ticket** is a small file that holds one finding or wish. It always has exactly one **state**. A fixed set of
states with a fixed list of allowed moves between them is a **state machine**. Here a **script** (a small program)
`agents/tickets/ticket.py` keeps it and refuses any other move. `dev` is the branch where finished work lands. A
**branch** is a line of history kept by **git**, the program that records every change to the files.

## The picture

```mermaid
flowchart TD
    FILE["a ticket<br/>is filed"]
    subgraph OPEN["open states,<br/>can be<br/>set aside"]
        subgraph EARLY["before testing"]
            DI(["discovered"]) --> AN(["analyzed"])
            AN --> PR(["proposed"])
            PR -->|"owner's yes,<br/>if needed"| AP(["approved"])
            AP --> IM(["implementing<br/>builder works"])
            IM -->|"back"| AP
        end
        IM --> TE(["testing<br/>checks run"])
        TE -->|"a check<br/>fails"| IM
        TE --> RE(["review<br/>reviewer,<br/>then QA"])
        RE -->|"a fault<br/>is found"| IM
    end

    FILE -->|"new"| DI
    FILE -->|"propose"| PR

    EARLY -->|"rejected"| RJ(["rejected"])
    RE -->|"rejected"| RJ
    RJ -->|"reopened"| DI
    OPEN <-->|"set aside,<br/>resumes"| HE(["blocked or<br/>deferred"])
    HE -->|"rejected, not<br/>from testing"| RJ
    RE -->|"closed, with<br/>a reason"| CO(["complete"])
    CO -->|"reopened"| DI

    RE -.->|"the change"| GATE[["push gate"]]
    GATE -.->|"if it passes"| DEV[("dev")]
    CO ~~~ GATE
```

## How to read it

The square box at the top is where a ticket starts. The tool has two words that file one: `new` files one ticket,
and `propose` files every proposal of a proposals file. Rounded boxes are states of the ticket. Solid arrows from
the square box are those two words, and the other solid arrows are moves the ticket tool allows. An arrow that
starts at a frame stands for "from any of the states in it". The two-headed arrow `set aside, resumes` is two
moves: out of any open state, and back to one state only, the one the ticket was set aside from. The dotted arrows
are **not** moves of the ticket: they show where the changed files go.

Three kinds of actor do the work, each an **agent**: a program driven by a language model, which reads, runs
commands and writes files. The **builder** writes the change, on a short branch in a **worktree** of its own (a
second folder with the same **repository**, git's store of the files and their history, so that two builders do not
disturb each other). The **reviewer** is an agent that did not build it. It tries to make the change fail, because
a builder tends to test only what it had in mind. **QA** (quality assurance) is a third agent that built and
reviewed none of it and runs the **checks** (scripts and tests that say pass or fail) again in a **checkout** (a
copy of the files on disk) of its own.

QA has no state in the tool, and the push gate does not ask for it. The tool asks for it at one move: it closes a
ticket only with QA's `ready` (its word for yes), unless every file of the ticket is a document (a text to read) or
a record (such as a stored result). Which files count is in
[the tickets' guide](../../../agents/tickets/README.md), "When QA is asked". That QA comes before a change reaches
`dev` is practice (the audit's plan, [`plan.md`](../../../agents/results/audit-dec30/plan.md), "Landing"). In the
audit of December 30, QA read work already **merged** (brought in) into the branch where a **batch** (several
changes that move on together) was gathered, which was not yet `dev`. The diagram draws QA in `review`, where a
ticket waits for the reviewer and for the **orchestrator** (the main AI **session**, one running conversation with
an agent, which runs the project). The orchestrator decides on the findings, merges, and closes the ticket. The
Logs (the dated lines at each ticket's end) show QA unevenly: in a line of its own, only inside a line of the
orchestrator (often the closing one), or nowhere, as in most closed tickets. In TLS-107, shown below, the
reviewer's line stands just before the move to `review` and QA's line just after it.

The **push gate** is a script that git runs before a **push**, which sends **commits** (saved steps of the
history) to another copy of the repository (see [the layers of safety](3-layers-of-safety.md)). The documents
say that `complete` means merged into `dev`. No move of the tool checks that the work has arrived there, so it
cannot hold anyone to that: `docs/HANDOFF.md` says which closed work has not arrived yet.

## Why a move can be refused

The tool asks for something at most forward moves; the table below gives each in a few words. It refuses the
move otherwise, and says why. Two examples show the reason behind such rules:

- To `approved` a ticket needs something under "Accepted when", so that "done" is defined before work starts. A
  ticket marked `needs_owner: yes` also needs the owner's yes, recorded with its date and words, because some
  choices about the game belong to the person alone.
- To `implementing` it needs, among other things, that no ticket already being built shares a path with it,
  because two builders in one file would overwrite each other.

The whole list is in [the tickets' guide](../../../agents/tickets/README.md), "States".

Closing a ticket (`complete`), a move to `rejected`, `blocked` or `deferred`, and a reopening also need a reason
(`--why`), so that the next reader knows why. A ticket filed with `new` starts as `discovered`. One filed with
`propose` starts as `proposed`: its proposals file is what a **team** (agents that look at one side of the game,
with one agent that leads them) hands in.

Only the orchestrator runs the tool's writing commands, and only in the main checkout, because the tool gives
out the ticket numbers. A builder or reviewer reports its line, and the orchestrator writes it in.

## Where each line comes from

`MOVES` is the table of allowed moves in `agents/tickets/ticket.py`.

| From | To | What the arrow means | Where it is shown |
|---|---|---|---|
| a ticket is filed | discovered | the word `new` files it there | `ticket.py`, `new`, the default of `state` |
| a ticket is filed | proposed | the word `propose` files it there | `ticket.py`, `propose`, `state="proposed"` |
| discovered | analyzed | it is real, new and understood | `ticket.py`, `MOVES`; the guide's "States" |
| analyzed | proposed | a change is proposed; needs What | `MOVES`; `move()`, the `proposed` line |
| proposed | approved | may be built; needs "Accepted when", and the owner's yes if `needs_owner` | `MOVES`; `move()`, the `approved` branch |
| approved | implementing | one builder starts; needs a builder, paths, finished dependencies, no shared path | `MOVES`; `move()`, the `implementing` branch |
| implementing | approved | the ticket goes back before testing | `MOVES` |
| implementing | testing | built, its checks run; needs its tests named | `MOVES`; `move()`, the `testing` line |
| testing | implementing | a check fails | `MOVES`; the guide's "States" |
| testing | review | it waits; needs a reviewer who never built it, and, once the Log holds a **verdict** (a reviewer's or QA's recorded yes or no for one commit), that commit named (`--commit`) with the reviewer's `accept` for it | `MOVES`; `move()`, the `review` and `complete` lines |
| review | implementing | the review finds a fault | `MOVES` |
| open states (frame) | blocked or deferred | set aside for now | `MOVES`, every state from `discovered` to `review` lists `HELD` |
| blocked or deferred | open states (frame) | back to the state in `resume` | `move()`, `legal`; the guide's "States" |
| review | complete | closed; the reviewer rule again, a reason (`--why`), and QA's `ready` unless every file is a document or a record. Where `ready` is asked, the move is refused if the QA seat (the name `qa-release`, with or without a number) is the ticket's reviewer or a builder of it. A recorded verdict counts as in the row `testing` to `review`, and QA's as well if there is one | `MOVES`; `NEEDS_WHY`; `move()`; `documents_only()`; `seated_qa()`; `.claude/agents/qa-release.md`; `agents/results/audit-dec30/plan.md`, section 1 |
| before testing (frame) | rejected | not a fault, a duplicate, or a no | `MOVES`, `discovered` to `implementing` |
| review | rejected | the same, after review | `MOVES` |
| blocked or deferred | rejected | only if `resume` could be rejected | `MOVES` and `move()` |
| complete | discovered | reopened | `MOVES` |
| rejected | discovered | reopened | `MOVES` |
| review | push gate | the change, not the ticket, goes to the gate | `CLAUDE.md`, "Rules for changes", rule 1; `.githooks/pre-push` |
| push gate | dev | accepted only if each needed check passed or a second party left it out | `agents/orchestrator/pre_push.py`, `gate` |

## Look for yourself

Both commands only read. Run them from the repository's root.

```
python3 agents/tickets/ticket.py check
```

```
324 tickets, 0 faults
```

The number grows with time. `check` reads every ticket again and says what is not as the tool would have left
it. Lines that start with `note:` may stand before the count: they are about finished tickets whose files changed
later, and they are not faults.

Who wrote each Log line of one closed ticket, TLS-107 (`-o` prints only the matched start of a line):

```
grep -o '^- [0-9-]*, [^:]*' agents/tickets/archive/TLS-107-a-change-to-a-check-s-own-script-needs-a.md
```

```
- 2026-12-30, the orchestrator
...
- 2026-12-30, coder-1
...
- 2026-12-30, code-reviewer
- 2026-12-30, orchestrator
- 2026-12-30, qa-release
- 2026-12-30, orchestrator
```

The output is shortened with `...`. The order is the way of this page: builder, reviewer, QA, then the
orchestrator closes. Open the file to read what each one found.

## Where to read the whole

- The fields, states and rules of a ticket: [the tickets' guide](../../../agents/tickets/README.md).
- Which checks a change needs: [`WORKFLOWS.md`](../../WORKFLOWS.md), "Which checks for which change".
- Who does what: [the teams' guide](../../../agents/teams/README.md), "Who does what" and "A round".
