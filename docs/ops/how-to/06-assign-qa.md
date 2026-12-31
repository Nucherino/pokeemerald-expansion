# How to assign QA and close a ticket

**Who:** the orchestrator only. It starts QA, records the verdict and closes the ticket. QA recommends.

## Preconditions

- The ticket is in `review`, its review is recorded ([guide 05](05-assign-a-reviewer.md)) and the change is
  merged. QA checks merged work.
- The QA seat neither built nor reviewed the change
  ([the teams guide](../../../agents/teams/README.md), "Who does what"). One run can cover a merged batch.
  The tool refuses `qa-release`, with or without a number, as a ticket's builder or reviewer. It knows names, not
  agents, so that QA is a third agent is yours to see to.
- A ticket has no QA field. QA is a line in its Log.

## Command or action

Look first (these only read; run from the repository's root). A verdict recorded as a free line, without
`--verdict`, looks like this:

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

Record the verdict. **This writes.** Orchestrator only. `<SHA>` is the id of the merged commit that QA read.

```sh
python3 agents/tickets/ticket.py log <ID> "<QA's own line>" --by qa-release \
    --verdict <ready|not-ready> --commit <SHA>
```

Close the ticket when the findings allow it, the change is in `dev` and the documents are updated (what
`complete` means: [the tickets guide](../../../agents/tickets/README.md), "States"). **This writes.**

```sh
python3 agents/tickets/ticket.py move <ID> complete --why "<built, reviewed, QA's verdict, the merge commit>" \
    --commit <SHA>
```

The reviewer's verdict has to count for this commit too. Where the merge changed a file under the ticket's
`paths`, the reviewer reads the merged commit, and that verdict is logged first
([guide 05](05-assign-a-reviewer.md)).

**The tool asks for QA's `ready` on some tickets, and never checks that anything was merged.** The move asks for
`review` as the state it starts from, a reviewer who is not a builder, and `--why`. Unless every path of the ticket
is a document or a record, the newest verdict of `qa-release` must also be `ready` (what counts as one:
[the tickets guide](../../../agents/tickets/README.md), "When QA is asked"), and the QA seat must be neither its
reviewer nor, now or earlier, its builder. Once the Log holds a verdict line, QA's included, the move asks for
`--commit` and for the reviewer's `accept` or `ready` for that commit. Where one of the verdict lines is
`qa-release`'s, its newest must be `accept` or `ready` for that commit too: a `not-ready`, or a verdict for other
files, refuses the move. So a ticket of documents and records with no QA verdict line closes without QA, and such a
ticket with no verdict line at all moves as before. `log` writes `ready` and `not-ready` only under
`--by qa-release`. That name is text: whoever runs the command can write it. Read the Log before you close.

## Expected result

`log` adds `- <DATE>, qa-release: verdict <verdict> for commit <full id>: <text>`. `move` makes the ticket
`complete`, adds `<DATE>: complete. <why>` under Decided and moves the file to `archive/`. Each ends with a line
that counts the tickets. A ticket that waited for this one can now be built.

## Evidence to inspect

```text
$ grep -A1 '^## Decided' agents/tickets/archive/TLS-107-*.md | tail -n 1
2026-12-30: complete. built by a coder (44fcbe57), accepted by a code-reviewer that did not build it, ...
                                          (shortened)
```

Tests in [test_tickets.py](../../../agents/orchestrator/tests/test_tickets.py):

- `test_a_closed_ticket_is_reopened_and_only_gains_lines`: a `qa-release` line on a closed ticket; reopening.
- `test_a_ticket_goes_through_every_state`: a ticket of documents becomes `complete` with no QA line and no merge.
- The class `ClosingAsksForQa`: which tickets close only with QA's `ready`, and what does not count as one.
- The class `TheQaSeat`: the seat's name as a ticket's builder or reviewer.
- `test_what_a_move_needs`: a move asks for what its state needs.
- `test_a_verdict_that_says_no_refuses_the_move` and `test_whose_verdict_a_move_rests_on`: which verdicts a move
  to `complete` reads.
- `test_check_finds_a_dependency_that_is_not_complete`: which states of a dependent ticket the rule reads, and
  a reopening refused under an `implementing` one.

## If it fails

- QA finds a fault in this change: do not close. `move <ID> implementing`, fix, review and check again. From
  `review` that move is refused while another ticket that is being built shares a path (`... share a path: ...`;
  [guide 03](03-move-a-ticket.md), "Command or action").
- QA finds something beyond the ticket: a new ticket ([guide 02](02-create-a-ticket.md)).
- A check that failed or did not run is not a pass. Do not change the check to make it pass.
- `refused: a move to complete says why (--why)`
- `refused: <ID> is <state>: from there it moves to <states>, not to complete`
- `` refused: <ID> has no reviewer (`set <ID> reviewer NAME`) ``
- `refused: <WHO> built <ID> and cannot be its reviewer`
- ``refused: <ID>: its paths are not all documents or records, so it closes only with QA's `ready` ...``
  Record QA's verdict, as above. If QA gave none, start QA. Do not change `paths` to get round the rule.
- `refused: <ID>: <WHO> is the QA seat and its reviewer, so the ticket does not close on QA's word ...`
  Name another reviewer ([guide 05](05-assign-a-reviewer.md)). That reviewer reads the commit, and its verdict is
  logged. Where the line says builder instead (`its builder`, or `a builder of it at some time`), do as it says:
  move the ticket to `rejected` and file the work as a new ticket. Another builder's name does not clear a Log that
  names the seat.
- A refusal about a verdict or a commit: [guide 03](03-move-a-ticket.md), "If it fails".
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
aside into the Log. Its verdict lines stay in the Log, and the next moves to `review` and `complete` read them.
The tool refuses this while a ticket that depends on this one is `implementing`, `testing`
or `review` (``refused: <file>: it is <state> and depends on <ID>, which is not complete``). A dependent ticket
that is `approved`, `complete`, `blocked` or `deferred` does not stop it. A later fault of QA's can also be
logged on the closed ticket. No rollback is defined for a Log line or a Decided line.

## Escalation

- QA recommends. The orchestrator decides about merging; the owner decides about the game and anything public
  ([qa-release.md](../../../.claude/agents/qa-release.md)).
- A red check is put right before anything else ([CLAUDE.md](../../../CLAUDE.md), "Rules for changes").
- A "ready" from QA is not the owner's yes.
