# How to move a ticket

**Who:** the orchestrator, in the main checkout. A builder or a reviewer reports; it moves nothing.

## Preconditions

- You know the ticket's state and what the next state needs:
  [the tickets guide](../../../agents/tickets/README.md), "States".
- A ticket with `needs_owner: yes` has the owner's words and their day recorded before `approved`.
- The move is true: the states' meanings are in the same section. The tool checks what the tickets say, not the
  work.

## Command or action

Look first (these only read; run from the repository's root). For your ticket, use `agents/tickets/open/`:

```text
$ grep -E '^(status|resume):' agents/tickets/archive/TLS-107-*.md
status: complete
resume: -
$ python3 agents/tickets/ticket.py move --help
usage: ticket.py move [-h] [--why WHY] [--commit COMMIT] [--by BY]
...                                       (shortened: the states and the options)
```

Then move it. **This writes.** Orchestrator only.

```sh
python3 agents/tickets/ticket.py move <ID> <STATE> --why "<reason>"
```

`--why` is needed for a move to `complete`, `rejected`, `blocked`, `deferred` or `discovered` (a reopening, or the
return of a ticket set aside there), and is optional elsewhere.

`--commit <SHA>` goes only with a move to `review` or `complete`. Once the ticket's Log holds a verdict line
([guide 05](05-assign-a-reviewer.md)), both moves need it.

The way forward, in order, each line run only when its condition is true. `section` replaces what the section
holds (on a ticket that was closed once, it adds under it). It is refused once the owner's yes is recorded, and
under that yes `tests` cannot be changed and `paths` only loses entries. So write the sections and set `paths` and
`tests` before the `yes` line. Read the ticket's file first, and run a `section` line only for a section that is
empty.

```sh
python3 agents/tickets/ticket.py move <ID> analyzed
python3 agents/tickets/ticket.py section <ID> What "<what is wrong>"                # `proposed` needs it; if empty
python3 agents/tickets/ticket.py section <ID> "Expected outcome" "<what is true afterwards>"   # `yes` needs all four; if empty
python3 agents/tickets/ticket.py section <ID> "Proposed change" "<what is changed, and where>" # if empty
python3 agents/tickets/ticket.py section <ID> "Accepted when" "<what must be true>" # `approved` needs it; if empty
python3 agents/tickets/ticket.py move <ID> proposed                                 # `yes` is taken from here on
python3 agents/tickets/ticket.py set <ID> paths "<path>, <path>"                    # what the builder may change
python3 agents/tickets/ticket.py set <ID> tests "<the checks the change needs>"
python3 agents/tickets/ticket.py yes <ID> <DATE> "<the owner's own words>"       # only if needs_owner is yes
python3 agents/tickets/ticket.py move <ID> approved
# set assignee: guide 04
python3 agents/tickets/ticket.py move <ID> implementing
python3 agents/tickets/ticket.py move <ID> testing
# set reviewer: guide 05
python3 agents/tickets/ticket.py move <ID> review --commit <SHA>
# QA's verdict: guide 06 (a `ready` is needed unless every path is a document or a record)
python3 agents/tickets/ticket.py move <ID> complete --why "<what was built, reviewed, checked, merged>" \
    --commit <SHA>
```

Guides: [assign a builder](04-assign-a-builder.md), [assign a reviewer](05-assign-a-reviewer.md),
[assign QA](06-assign-qa.md). Which checks to name: [WORKFLOWS](../../WORKFLOWS.md), "Which checks for which
change".

Other moves, from the states the "States" section allows:

- Back: `move <ID> implementing` (from `testing` or `review`, to have faults fixed), `move <ID> approved` (from
  `implementing`). A move to `implementing` checks its needs again. From `review` it is refused while another ticket
  in `implementing` or `testing` shares a path (`... share a path: ...`, under "If it fails"): a ticket in `review`
  does not keep others off its paths.
- Set aside: `move <ID> blocked --why "..."` or `deferred`. Return with `move <ID> <STATE>`, where `<STATE>` is
  the ticket's `resume` field. The needs of that state are checked again.
- Close as not wanted: `move <ID> rejected --why "..."`. A ticket in `testing` goes to `implementing` first. A
  ticket set aside from `testing` takes two moves before that: back to `testing`, then to `implementing`.
- Reopen a closed ticket: `move <ID> discovered --why "..."`.

## Expected result

Exit code 0 and one line that counts the tickets by state. The header's `status` changes. The Log gains
`- <DATE>, <WHO>: <old state> to <new state>.` A move to `complete` or `rejected` also adds a line under Decided
and moves the file to `archive/`.

## Evidence to inspect

The ticket's own Log. For example:

```text
$ grep -E ': [a-z]+ to [a-z]+\.' agents/tickets/archive/TLS-107-*.md
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: review to complete. ...        (shortened)
```

Tests in [test_tickets.py](../../../agents/orchestrator/tests/test_tickets.py):
`test_a_ticket_goes_through_every_state`, `test_every_move_that_is_not_legal_is_refused`,
`test_what_a_move_needs`, `test_the_owners_yes`, `test_blocked_and_deferred_go_back_to_where_they_were`,
`test_a_closed_ticket_is_reopened_and_only_gains_lines`. For the `section` lines:
`test_section_writes_a_ticket_that_is_not_yet_approved` (it replaces a section's text, is refused from
`approved` on, and only adds after a closing and reopening) and `test_section_is_refused_under_a_recorded_yes`.
For QA's `ready` at `complete`: the class `ClosingAsksForQa`.

## If it fails

`refused:` means no ticket is changed (exit code 1). Never edit a ticket's header to get past a rule.

- `refused: <ID> is <state>: from there it moves to <states>, not to <state>`
  Take one of the states it names.
- `refused: a move to <state> says why (--why)`
- `refused: <ID> has nothing under 'What'`
  Write the section.
- `refused: <ID> has nothing under 'Accepted when': what must be true, and which checks must pass`
  Write the section.
- ``refused: <ID> has nothing under 'Accepted when', which cannot be written under a recorded yes: add it first
  (`section <ID> "Accepted when" "..."`), then record the yes`` (from `yes`)
  Write the section, then record the yes. `section` is taken only before `approved`.
- ``refused: <ID> is <state>: a yes is recorded on a ticket that is `proposed` or later. First write what is empty
  of What, Expected outcome, Proposed change, Accepted when ..., then `move <ID> proposed`, then record the yes``
  (from `yes`) Do that, in that order: a yes on an earlier state would lock a ticket that cannot go on.
- `refused: <ID> has nothing under 'Accepted when' and is <state>: the section is written only before a ticket is approved, so this ticket takes no yes as it is; put the work into a new ticket` (from `yes`)
  Only a ticket from the old form can say this. Open the new ticket ([guide 02](02-create-a-ticket.md)).
- ``refused: <ID> needs the owner's yes, and none is recorded (`yes <ID> DATE "WORDS"`)``
  Ask the owner. See "Escalation".
- `refused: <ID>: the owner's yes of <DATE> holds its tests still. ...`
  From `set`; the same for `title` (for `paths`, [guide 04](04-assign-a-builder.md)).
  Leave the field, or take the yes back and ask the owner again
  ([guide 14](14-escalate-owner-gated-work.md), "Rollback").
- ``refused: <ID> has no builder or no paths (`set <ID> assignee NAME`, `set <ID> paths ...`)``
  [Guide 04](04-assign-a-builder.md).
- ``refused: <ID>: its paths are files, folders or patterns of the repository, written from its root, with commas
  between them: '<word>' is not one (`set <ID> paths ...`)``
  For an empty list the line says `, and it names none` in place of `: '<word>' is not one`.
  [Guide 04](04-assign-a-builder.md).
- `refused: <ID> depends on <ID>, which is not complete`
  Complete that ticket first.
- `refused: <ID> and <ID>, which is <state>, share a path: <path> and <path>`
  Build one after the other.
- `refused: <ID> and <ID> are both being built and share a path: <path> and <path>`
  The same cause, also met by a held ticket on its way back to `testing`. Build one after the other.
- ``refused: <ID> does not say which tests it needs (`set <ID> tests ...`)``
- ``refused: <ID> has no reviewer (`set <ID> reviewer NAME`)``
  [Guide 05](05-assign-a-reviewer.md).
- `refused: <WHO> built <ID> and cannot be its reviewer`
  [Guide 05](05-assign-a-reviewer.md).
- `refused: <ID>'s Log holds a verdict: a move to <state> names the commit it is about (--commit SHA)`
- `refused: <ID>: its Log holds no verdict of its reviewer <WHO>, ...`
- `refused: <ID>: the newest verdict of <WHO> is <verdict> for commit <commit>, ...`
  Each line goes on to say what is missing or why the verdict does not count. [Guide 05](05-assign-a-reviewer.md),
  and for `qa-release` [guide 06](06-assign-qa.md). Do not log a verdict that no reviewer or QA gave.
- ``refused: <ID>: its paths are not all documents or records, so it closes only with QA's `ready` ...``
  QA's `ready` is missing. [Guide 06](06-assign-qa.md).
- ``refused: <ID>: <WHO> is the QA seat and its reviewer, so the ticket does not close on QA's word (name another
  reviewer: `set <ID> reviewer NAME`)`` (at the move to `complete`)
  Do what the line says. Where it names a builder instead (`its builder`, or `a builder of it at some time`), it
  says to reject the ticket and file the work as a new one. [Guide 06](06-assign-qa.md), "If it fails".
- `refused: '<SHA>' is not the id of a commit this repository has`
  Give the commit's id, not a branch's name or `HEAD`.
- `refused: --commit goes with a move to review or to complete`
- `refused: there is no ticket <ID>`
- ``refused: <file>: its header cannot be read as a ticket's. Put it right by hand first (`check` says what is
  wrong)``
  Run `python3 agents/tickets/ticket.py check` and repair what it names.
- Any other `refused:` that starts with a ticket file's name is a fault the move would add. Correct what it says.
- `not finished: ...`: the ticket is written; the board, and a closed or reopened file's place, may not be.
  Correct the cause, then run `python3 agents/tickets/ticket.py board` (it writes). Do not repeat the move.

## Blast radius

One ticket, `BOARD.md` and `CLOSED.md`; closing and reopening move the file between `open/` and `archive/`. A
write can also move a misplaced ticket ([how to create a ticket](02-create-a-ticket.md), "Blast radius"). A
move commits, merges, pushes and starts nothing, and `complete` does not check that anything was merged or
reviewed in fact. A ticket in `implementing` or `testing` keeps others off its paths. A reopening sets the yes,
the builder, the reviewer and the tests aside into the Log: they are given again.

## Rollback

Only these moves go back: `implementing` to `approved`; `testing` or `review` to `implementing`; `blocked` or
`deferred` to the state in `resume`; `complete` or `rejected` to `discovered` (not to the state before).

A recorded yes is taken back with `python3 agents/tickets/ticket.py unyes <ID> --why "<reason>"` (**this writes**;
orchestrator only; [guide 14](14-escalate-owner-gated-work.md), "Rollback"). On a `proposed` or `approved` ticket it
clears the yes, leaves the ticket `proposed` and keeps the yes word for word, with the reason, in one Log line. It
refuses a ticket with no recorded yes, a closed ticket, one in any other state (the line says which move comes
first) and an empty `--why`.

From `analyzed`, `proposed`, or `approved` without a yes, there is no step back: no rollback is defined; such a
ticket goes on, is set aside or is rejected. No rollback is defined for a Log line or a Decided line: no word of the
tool removes one. Nor is one defined for a section's text that `section` replaced: the old text is only in Git, if
it was committed.

## Escalation

- The owner decides what [CLAUDE.md](../../../CLAUDE.md), "Who decides", lists. Ask in plain words, with what it
  changes. Record the answer with its day and the owner's own words (**this writes**; orchestrator only):
  `python3 agents/tickets/ticket.py yes <ID> <DATE> "<WORDS>"`. The tool cannot know who said them: a
  recommendation, a ticket marked ready or an earlier talk is not a yes.
- Everything else, the merge and a rejection included, is the orchestrator's to decide.
