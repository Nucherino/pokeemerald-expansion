# How to assign QA and close a ticket

**Who:** the orchestrator only. It starts QA, records the verdict and closes the ticket. QA recommends.

## Preconditions

- The ticket is in `review`, its review is recorded ([guide 05](05-assign-a-reviewer.md)) and the change is
  merged. QA checks merged work.
- The QA seat neither built nor reviewed the change
  ([the teams guide](../../../agents/teams/README.md), "Who does what"). One run can cover a merged batch.
- A ticket has no QA field. QA is a line in its Log.

## Command or action

Look first (these only read; run from the repository's root). A recorded verdict looks like this:

```text
$ grep ', qa-release: ' agents/tickets/archive/TLS-107-*.md
- 2026-12-30, qa-release: QA of the merged commit bd2722c6, in a checkout of its own: READY. ...    (shortened)
$ grep -E '^(status|assignee|reviewer):' agents/tickets/archive/TLS-107-*.md
status: complete
assignee: coder-1
reviewer: code-reviewer
```

For your ticket, use `agents/tickets/open/`. Then the orchestrator starts one `qa-release` agent with the commits
or tickets and what was claimed about them. What the seat is told:
[qa-release.md](../../../.claude/agents/qa-release.md). It changes nothing; a check that needs an emulator runs
only if the orchestrator says so.

Record the verdict. **This writes.** Orchestrator only.

```sh
python3 agents/tickets/ticket.py log <ID> "QA of the merged commit <commit>: <verdict>, <findings>" --by qa-release
```

Close the ticket when the findings allow it, the change is in `dev` and the documents are updated (what
`complete` means: [the tickets guide](../../../agents/tickets/README.md), "States"). **This writes.**

```sh
python3 agents/tickets/ticket.py move <ID> complete --why "<built, reviewed, QA's verdict, the merge commit>"
```

**The tool does not check that QA happened, or that anything was merged.** The move asks for `review` as the
state it starts from, a reviewer who is not a builder, and `--why`. `--by qa-release` is text: whoever runs the
command can write it. Read the Log before you close.

## Expected result

`log` adds `- <DATE>, qa-release: <text>`. `move` makes the ticket `complete`, adds
`<DATE>: complete. <why>` under Decided and moves the file to `archive/`. Each ends with a line that counts the
tickets. A ticket that waited for this one can now be built.

## Evidence to inspect

```text
$ grep -A1 '^## Decided' agents/tickets/archive/TLS-107-*.md | tail -n 1
2026-12-30: complete. built by a coder (44fcbe57), accepted by a code-reviewer that did not build it, ...
                                          (shortened)
```

Tests in [test_tickets.py](../../../agents/orchestrator/tests/test_tickets.py):

- `test_a_closed_ticket_is_reopened_and_only_gains_lines`: a `qa-release` line on a closed ticket; reopening.
- `test_a_ticket_goes_through_every_state`: a ticket becomes `complete` with no QA line and no merge.
- `test_what_a_move_needs`: a move asks for what its state needs.
- `test_check_finds_a_dependency_that_is_not_complete`: which states of a dependent ticket the rule reads, and
  a reopening refused under an `implementing` one.

## If it fails

- QA finds a fault in this change: do not close. `move <ID> implementing`, fix, review and check again.
- QA finds something beyond the ticket: a new ticket ([guide 02](02-create-a-ticket.md)).
- A check that failed or did not run is not a pass. Do not change the check to make it pass.
- `refused: a move to complete says why (--why)`
- `refused: <ID> is <state>: from there it moves to <states>, not to complete`
- `` refused: <ID> has no reviewer (`set <ID> reviewer NAME`) ``
- `refused: <WHO> built <ID> and cannot be its reviewer`
- `not finished: ...`: the ticket is written; the board, and the move to `archive/`, may not be done
  ([guide 03](03-move-a-ticket.md), "If it fails").

## Blast radius

The ticket and the board files. Closing merges, pushes and releases nothing. It does let tickets that depend on
this one be built.

## Rollback

A closed ticket can be reopened (**this writes**; orchestrator only):

```sh
python3 agents/tickets/ticket.py move <ID> discovered --why "<what is wrong>"
```

It does not go back to `review`: it starts again at `discovered`, and its yes, builder, reviewer and tests are set
aside into the Log. The tool refuses this while a ticket that depends on this one is `implementing`, `testing`
or `review` (``refused: <file>: it is <state> and depends on <ID>, which is not complete``). A dependent ticket
that is `approved`, `complete`, `blocked` or `deferred` does not stop it. A later fault of QA's can also be
logged on the closed ticket. No rollback is defined for a Log line or a Decided line.

## Escalation

- QA recommends. The orchestrator decides about merging; the owner decides about the game and anything public
  ([qa-release.md](../../../.claude/agents/qa-release.md)).
- A red check is put right before anything else ([CLAUDE.md](../../../CLAUDE.md), "Rules for changes").
- A "ready" from QA is not the owner's yes.
