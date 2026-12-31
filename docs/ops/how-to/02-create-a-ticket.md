# How to create a ticket

**Who:** the orchestrator, in the main checkout. A builder, a reviewer or a team lead puts the finding in its
report; the orchestrator files it.

Every change is linked to a ticket. No tool checks this. The source of the rule is
[the audit's ledger](../../../agents/results/audit-dec30/ledger.md), section 4, "The brief's rules for a change
and for who starts agents".

## Preconditions

- You are in the main checkout, not a linked worktree.
- The fault has no ticket yet. Search `open/` and `archive/`: a rejected ticket says why it was rejected. A
  repeat raises `seen` instead. `new` does not look for duplicates; `propose` compares titles only.
- For `propose`: a file in the form of [the tickets guide](../../../agents/tickets/README.md), "A proposals
  file", saved under `agents/tickets/proposals/`.

## Command or action

Look first (these only read; run from the repository's root):

```text
$ grep -ril "push gate" agents/tickets/open agents/tickets/archive
agents/tickets/archive/TLS-144-the-engineer-s-reference-tables-are-writ.md
agents/tickets/archive/DOC-009-a-student-s-four-lessons-a-ticket-s-life.md
agents/tickets/archive/DOC-017-four-pictures-for-the-engineer-the-push.md
...                                       (shortened; your files and their order differ)
$ python3 agents/tickets/ticket.py check
324 tickets, 0 faults                     (your count differs)
$ python3 agents/tickets/ticket.py new --help
usage: ticket.py new [-h] [--seen SEEN] [--owner] [--size {small,normal,hard}]
...                                       (shortened: the teams and every option)
```

Before the count, `check` may print lines that start with `note:` on the error stream: closed tickets whose files
changed later. They are no faults.

Then file it. **This writes.** Orchestrator only.

```sh
python3 agents/tickets/ticket.py new TEAM "Title" --evidence "<file, line or table row>" --by "<who found it>"
```

- `TEAM` is one of the words `new --help` lists.
- Add `--seen`, `--priority` or `--size` where the default is wrong. Add `--owner` when the owner must say yes
  first ([CLAUDE.md](../../../CLAUDE.md), "Who decides").
- `new` leaves the text sections empty. The move to `proposed` needs `What`, the move to `approved` needs
  `Accepted when`. Write them:

```sh
python3 agents/tickets/ticket.py section <ID> What "<what is wrong>"
python3 agents/tickets/ticket.py section <ID> "Accepted when" "<what must be true, which checks must pass>"
```

For a team's proposals, one command files all of them or none:

```sh
python3 agents/tickets/ticket.py propose agents/tickets/proposals/<FILE>.md
```

## Expected result

Exit code 0. `new` prints the new file's path, then a count of the tickets by state. From a made-up ticket in a
throwaway copy of the folder (your number and counts differ):

```text
agents/tickets/open/UI-032-the-clock-overlaps-the-money.md
325 tickets: 4 review, 0 testing, ...     (shortened)
```

The tool gives the number. `new` files in state `discovered`; `propose` files in state `proposed` and prints one
path per proposal. What the other fields start as: [the tickets guide](../../../agents/tickets/README.md), "A
ticket".

## Evidence to inspect

The file under `agents/tickets/open/`, and its row on `agents/tickets/BOARD.md` (a closed ticket's row is in
`agents/tickets/CLOSED.md`). For example:

```text
$ grep -F "[TLS-107]" agents/tickets/CLOSED.md | cut -d'|' -f3-4
 tools | engineering
```

Tests in [test_tickets.py](../../../agents/orchestrator/tests/test_tickets.py):

- `test_the_command_line`: `new` prints the path and the board gets the row.
- `test_three_proposals_become_three_tickets_numbered_by_the_tool`
- `test_a_file_with_a_fault_files_nothing` and `test_whatever_goes_wrong_while_they_are_written_nothing_stays`
- `test_eight_tickets_made_at_once_get_eight_numbers`
- `test_a_linked_worktree_reads_and_does_not_write`
- `test_a_closed_ticket_is_reopened_and_only_gains_lines`: `set` is refused on a closed ticket.
- `test_the_owners_yes_is_not_taken_back_with_set`: on a ticket filed with `--owner`, `set` refuses `no`, `No`,
  `maybe` and an empty value for `needs_owner`; on another ticket it sets `yes`.
- `test_section_writes_a_ticket_that_is_not_yet_approved`: `section` writes and replaces a section's text and
  adds a Log line, is refused from `approved` on, and after a closing and reopening only adds.
- `test_section_is_refused_under_a_recorded_yes`: `section` is also refused while a yes of the owner is recorded.

## If it fails

`refused:` means no ticket is changed, and the exit code is 1. A wrong word on the command line ends with 2.

- `refused: this is a linked worktree: tickets are written in the main checkout only, by the orchestrator`
  Report the finding to the orchestrator.
- `ticket.py new: error: argument team: invalid choice: ...`
  Use one of the listed teams.
- `refused: --by is one line: a name of letters, digits, spaces, dots, dashes and underscores`
  Take out commas and other marks.
- ``refused: the proposal '<title>' is already a ticket (<ID>): raise its `seen` instead``
  Take it out of the file. Raise that ticket's count: `set <ID> seen <N>`. Titles in `archive/` match too, and
  on a closed ticket `set` is refused (`reopen it first`). Read why it was closed. If the fault is back, the
  orchestrator reopens it (`move <ID> discovered --why "..."`, which writes), then raises the count.
- ``refused: <file> starts with one line `# Who proposes this` (the team's lead and the round), before the first
  proposal``
  Give the file exactly one such line. Any other `refused:` about a proposal names what to correct.
- `refused: another ticket command has been writing for 30 seconds`
  Wait for the other command to end, then run yours again.
- `not finished: <file> is written. Not done: BOARD.md and CLOSED.md ...`
  The ticket exists: do not run `new` again. Correct the cause the line names, then run
  `python3 agents/tickets/ticket.py board` (it writes).
- `done. The tickets have <N> faults that were there before:`
  Your ticket is filed. The listed faults need their own repair.

## Blast radius

The new ticket files, `BOARD.md` and `CLOSED.md`. A write also moves each ticket with a readable header that lies
in the wrong one of `open/` and `archive/`. The tool commits nothing and starts nothing. It takes the next number
from the files it sees, so a second clone can give out the same number.

## Rollback

No rollback is defined for filing: the tool has no word that removes a ticket. A ticket filed by mistake is
moved to `rejected` with the reason, and keeps its number (**this writes**; orchestrator only):

```sh
python3 agents/tickets/ticket.py move <ID> rejected --why "<why, or the ticket it repeats>"
```

While the ticket is open, a field given wrongly at filing is written again with `set <ID> <field> "<value>"`
(**this writes**; orchestrator only). What `--by` gave is the field `found_by`. No rollback is defined for two:

- `team`: `set` refuses it, because the id and the team never change.
- A `--owner` given by mistake: a `needs_owner` of `yes` is not set back to `no`.

On a closed ticket, a rejected one included, `set` takes only `tokens`. Its refusal says to reopen the ticket
first: `move <ID> discovered --why "..."` (it writes; [how to move a ticket](03-move-a-ticket.md)). `team` is
refused there too with `is not set this way`, which does not mention reopening.

A new `title` does not rename the file. Before approval, and while no yes of the owner is recorded, `section`
writes a section's text again (on a ticket that was closed once, it only adds).

## Escalation

- A ticket about balance, story, wild lists, new maps, new art, a redesign, anything public or anything that costs tokens
  beyond the session needs the owner: file it with `--owner` (or `needs_owner: yes` in a proposal) and ask. It
  cannot become `approved` without the yes ([how to move a ticket](03-move-a-ticket.md)).
- The orchestrator checks a proposed ticket: real, a duplicate, already known not to be a fault
  ([the teams guide](../../../agents/teams/README.md), "A round").
- A proposal names its `team` and may name `priority` and `size` ([the tickets guide](../../../agents/tickets/README.md),
  "A proposals file"). No document says who decides `priority` and `size`.
