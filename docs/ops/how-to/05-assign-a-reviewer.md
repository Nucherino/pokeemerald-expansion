# How to assign a reviewer

**Who:** the orchestrator only. It sets the field, starts the reviewer, records its report and moves the ticket.

## Preconditions

- The change is built and the ticket is in `testing` ([how to move a ticket](03-move-a-ticket.md)).
- The reviewer built none of it. That holds for the orchestrator's own work too
  ([the teams guide](../../../agents/teams/README.md), "A round").
- You know everyone who built it. Read the Log: the tool knows only some of them. It reads the `assignee` field and
  the Log lines that `set <ID> assignee NAME` wrote (`assignee set to '...' (it was '...').`, a whole line). It
  reads no builder out of any other line, so an agent that put faults right or wrote a part without being set as
  `assignee` is yours to find there.

## Command or action

Look first (these only read; run from the repository's root). For your ticket, use `agents/tickets/open/`:

```text
$ grep -E '^(status|assignee|reviewer):' agents/tickets/archive/TLS-107-*.md
status: complete
assignee: coder-1
reviewer: code-reviewer
$ grep 'assignee set to' agents/tickets/archive/TLS-107-*.md
- 2026-12-30, the orchestrator: assignee set to 'coder-1' (it was '-').
$ python3 agents/tickets/ticket.py check
note: TLS-127 (complete in 9aab4b5c83): agents/orchestrator/tests/test_scheduler.py has a later commit, ...
...                                       (shortened; `note:` lines are no faults)
449 tickets, 0 faults                     (your notes and count differ)
```

The review is recorded while the ticket is still in `testing`: `review` is the state it reaches once the review is
in. The move to `review` asks first for a reviewer in the field who is not a builder; then, once the Log holds a
verdict line, for `--commit` and for the reviewer's accepting verdict on that commit ("Expected result").

So, first name the reviewer. **This writes.** Orchestrator only.

```sh
python3 agents/tickets/ticket.py set <ID> reviewer code-reviewer
```

The orchestrator then starts one `code-reviewer` agent with the ticket's id and the commits. What the seat is
told: [code-reviewer.md](../../../.claude/agents/code-reviewer.md). It changes nothing and approves nothing.
Record its report and move on (**these write**; orchestrator only). `<SHA>` is the id of the commit the reviewer
read:

```sh
python3 agents/tickets/ticket.py log <ID> "<the reviewer's own line>" --by code-reviewer \
    --verdict <accept|fix|reject> --commit <SHA>
python3 agents/tickets/ticket.py move <ID> review --commit <SHA>
```

For faults to be fixed: log the verdict, then `move <ID> implementing`. From `review` that move is refused while
another ticket that is being built shares a path (`... share a path: ...`; [guide 03](03-move-a-ticket.md),
"Command or action"). The tool has no word for "accept with fixes": of these verdicts only `accept` lets a move
through.

## Expected result

The `reviewer` field holds the name, and the Log gains `reviewer set to 'code-reviewer' (it was '-').` A verdict
adds `- <DATE>, code-reviewer: verdict <verdict> for commit <full id>: <text>`. This is a **verdict line**.

**What the tool compares.** Names only, read so that another spelling does not make another name (`coder-1`,
`Coder 1` and `the coder 1` are one; `coder-01` is another): [the tickets
guide](../../../agents/tickets/README.md), "A ticket". It does not know who is behind a name. That the two names
are two different agents is the orchestrator's doing.

**What the tool asks of verdicts.** While the Log holds no verdict line, the move to `review` looks at the field
only. Once it holds one, anyone's, the move needs `--commit`, and the reviewer's newest verdict must be `accept`
or `ready` and count for that commit: it names that commit, or one with the same files under the ticket's `paths`.
The second way is closed to a verdict logged before `set <ID> paths` was last run
([the tickets guide](../../../agents/tickets/README.md), "A verdict and its commit"). The tool does not check that
a review took place, or that the commit named is the last one.

## Evidence to inspect

- The `reviewer` field, the reviewer's line in the Log and its verdict.
- `python3 agents/tickets/ticket.py check` (reads only) names a reviewer that the Log or the header shows as a
  builder.

Tests in [test_tickets.py](../../../agents/orchestrator/tests/test_tickets.py):
`test_the_builder_is_not_the_reviewer`, `test_a_name_is_written_so_that_the_log_can_be_read_again`,
`test_check_finds_an_earlier_builder_as_reviewer`, `test_what_a_move_needs`,
`test_a_closed_ticket_is_reopened_and_only_gains_lines`,
`test_a_verdict_for_one_commit_does_not_move_with_another`, `test_whose_verdict_a_move_rests_on`.

## If it fails

Refusals (nothing is changed). Do not spell the name another way to get through: choose an agent that did not
build the change.

- `refused: <WHO> built <ID> at some time (its Log says so) and cannot be its reviewer`
- `refused: <file>: <WHO> is both its builder and its reviewer`
- `refused: <WHO> built <ID> and cannot be its reviewer` (at the move to `review` or `complete`)
- A refusal about a verdict or a commit: [guide 03](03-move-a-ticket.md), "If it fails".
- `` refused: <ID> has no reviewer (`set <ID> reviewer NAME`) ``
- `refused: a builder's or a reviewer's name is letters, digits, spaces, dots, dashes and underscores`
- `refused: <WHO> is the QA seat's name: QA's word closes a ticket, so that seat is never its builder or reviewer
  (the tool knows names, not agents)`
  Name the reviewer's own seat, such as `code-reviewer`: never `qa-release`, with or without a number.
- `` refused: <ID> is <state>: reopen it first (`move <ID> discovered --why ...`) ``

Lines of `check` (the ticket was written without the tool):

- `<file>: <WHO> is both its builder and its reviewer`
- `<file>: <WHO> built it at some time (its Log says so) and is its reviewer`
- `<file>: it is review without a reviewer`
- `<file>: <WHO> is the QA seat and <WHAT>: that seat is never a ticket's builder or reviewer`, where `<WHAT>` is
  `its builder`, `a builder of it at some time (its Log says so)` or `its reviewer` (open tickets only). For a
  builder, another name does not clear the Log: [guide 06](06-assign-qa.md), "If it fails".

For the first three, and for a QA seat that is `its reviewer`, on an open ticket, set a reviewer that did not build
it, and have the change reviewed again. On a
`complete` or `rejected` ticket (a file in `archive/`), `set` is refused (`reopen it first`). The orchestrator
reopens it (`move <ID> discovered --why "..."`, which writes; [guide 06](06-assign-qa.md), "Rollback"). That
sets the builder and the reviewer aside, and the ticket goes through the states again.

## Blast radius

One field, one Log line and the board files. A reviewer's "accept" merges nothing: the orchestrator merges.

## Rollback

Set the field again with `set <ID> reviewer <name>`, in any state but `complete` and `rejected`. No rollback is
defined for the Log lines: both settings stay. On a closed ticket, only a reopening sets the reviewer aside
([guide 03](03-move-a-ticket.md)).

## Escalation

- The orchestrator decides on the findings and has them fixed. A second try can go to `senior-coder`.
- A finding that is a question of balance, story or taste goes to the owner
  ([CLAUDE.md](../../../CLAUDE.md), "Who decides"). A review is never the owner's yes.
