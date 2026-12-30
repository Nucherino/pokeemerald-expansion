# How to assign a reviewer

**Who:** the orchestrator only. It sets the field, starts the reviewer, records its report and moves the ticket.

## Preconditions

- The change is built and the ticket is in `testing` ([how to move a ticket](03-move-a-ticket.md)).
- The reviewer built none of it. That holds for the orchestrator's own work too
  ([the teams guide](../../../agents/teams/README.md), "A round").
- You know everyone who built it: the `assignee` and every earlier one in the Log.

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
324 tickets, 0 faults                     (your count differs)
```

Then name the reviewer. **This writes.** Orchestrator only.

```sh
python3 agents/tickets/ticket.py set <ID> reviewer code-reviewer
```

The orchestrator then starts one `code-reviewer` agent with the ticket's id and the commits. What the seat is
told: [code-reviewer.md](../../../.claude/agents/code-reviewer.md). It changes nothing and approves nothing.
Record its report and move on (**these write**; orchestrator only):

```sh
python3 agents/tickets/ticket.py log <ID> "review of <commit>: <verdict>, <findings>" --by code-reviewer
python3 agents/tickets/ticket.py move <ID> review
```

For faults to be fixed: `move <ID> implementing`.

## Expected result

The `reviewer` field holds the name, and the Log gains `reviewer set to 'code-reviewer' (it was '-').`

**What the tool compares.** Names only, read so that another spelling does not make another name (`coder-1`,
`Coder 1` and `the coder 1` are one; `coder-01` is another): [the tickets
guide](../../../agents/tickets/README.md), "A ticket". It does not know who is behind a name. That the two names
are two different agents is the orchestrator's doing. The tool also does not check that a review took place: the
move to `review` looks at the field only.

## Evidence to inspect

- The `reviewer` field, the reviewer's line in the Log and its verdict.
- `python3 agents/tickets/ticket.py check` (reads only) names a reviewer that the Log or the header shows as a
  builder.

Tests in [test_tickets.py](../../../agents/orchestrator/tests/test_tickets.py):
`test_the_builder_is_not_the_reviewer`, `test_a_name_is_written_so_that_the_log_can_be_read_again`,
`test_check_finds_an_earlier_builder_as_reviewer`, `test_what_a_move_needs`,
`test_a_closed_ticket_is_reopened_and_only_gains_lines`.

## If it fails

Refusals (nothing is changed). Do not spell the name another way to get through: choose an agent that did not
build the change.

- `refused: <WHO> built <ID> at some time (its Log says so) and cannot be its reviewer`
- `refused: <file>: <WHO> is both its builder and its reviewer`
- `refused: <WHO> built <ID> and cannot be its reviewer` (at the move to `review` or `complete`)
- `` refused: <ID> has no reviewer (`set <ID> reviewer NAME`) ``
- `refused: a builder's or a reviewer's name is letters, digits, spaces, dots and dashes`
- `` refused: <ID> is <state>: reopen it first (`move <ID> discovered --why ...`) ``

Lines of `check` (the ticket was written without the tool):

- `<file>: <WHO> is both its builder and its reviewer`
- `<file>: <WHO> built it at some time (its Log says so) and is its reviewer`
- `<file>: it is review without a reviewer`

For these, on an open ticket, set a reviewer that did not build it, and have the change reviewed again. On a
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
