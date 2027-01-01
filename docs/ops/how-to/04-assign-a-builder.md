# How to assign a builder

**Who:** the orchestrator only. It sets the fields, moves the ticket, makes the worktree and starts the agent.

The standard is a cloud machine for each builder, five at once at most, in one pool of five with the check machines
(the owner's standing yes of Jan 1, 2027). Its steps are in [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Builders on
machines of their own", and its brief is [BUILDER.md](../../../agents/orchestrator/BUILDER.md). Setting the ticket's
fields is the same. The worktree below is for a ticket that is built on the orchestrator's machine.

## Preconditions

- The ticket is `approved` ([how to move a ticket](03-move-a-ticket.md)) and what it depends on is `complete`.
- One ticket to a coder, each in its own worktree. [The teams guide](../../../agents/teams/README.md), "A round",
  step 5: "Several coders work at once only when the paths their tickets name do not overlap, three at most on one
  machine (the build needs its four cores)." A coder that puts a review's findings right takes one of the three
  places, and so does an artist's trial build. Writers of documents (the doc-keeper seat) are not among the three:
  they work beside the coders "while no file of a writer's is a coder's or another writer's". The tool refuses a
  shared path; it does not count builders.
- The tool does not refuse one builder's name on two tickets that are being built: it compares their paths, not
  their builders. One ticket to a builder is for the orchestrator to keep.
- Which seat writes code (`coder` or `senior-coder`) is in [CLAUDE.md](../../../CLAUDE.md), "Rules for the teams";
  the seats for other work are in the teams guide, "The seats". The tool does not compare the seat with the
  ticket's `size`.
- For the worktree: the main checkout has a finished build of its current commit
  ([worktree.sh](../../../agents/teams/worktree.sh), its header).

## Command or action

Look first (these only read; run from the repository's root). For your ticket, use `agents/tickets/open/`:

```text
$ grep -E '^(status|size|depends_on|paths|assignee):' agents/tickets/archive/TLS-107-*.md
status: complete
size: normal
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/pre_push.py, ...        (shortened)
assignee: coder-1
$ grep -l -E '^status: (implementing|testing)$' agents/tickets/open/*.md | xargs -r grep -H '^paths:'
agents/tickets/open/TLS-237-a-round-without-games-that-holds-an-inte.md:paths: agents/orchestrator/aggregate.py, ...
...                                       (shortened: one line for each ticket being built; yours differ)
$ git branch --list 't/*'
  t/DOC-009
...                                       (shortened; yours differ)
```

Then assign. **These write.** Orchestrator only.

```sh
python3 agents/tickets/ticket.py set <ID> paths "<path>, <path>"
python3 agents/tickets/ticket.py set <ID> assignee coder-1
python3 agents/tickets/ticket.py move <ID> implementing
```

`paths` is everything the builder may change. Under a recorded yes of the owner it only loses entries, so a ticket
that needs a yes has its `paths` set before the `yes` line ([guide 03](03-move-a-ticket.md)). The name is a seat's,
never a person's. The tool commits nothing: commit the ticket change, because the worktree is made from the current
commit. Then make the worktree (**this writes**; orchestrator only):

```sh
sh agents/teams/worktree.sh <ID>
```

It makes `../wt/<ID>` on a new branch `t/<ID>` with the build copied in, and prints the folder. It also links the
emulator folder when there is one, and can add a line to `.git/info/exclude`.

Last, the orchestrator starts one agent of the seat with this ticket and this folder. What the seat is told:
[coder.md](../../../.claude/agents/coder.md), [senior-coder.md](../../../.claude/agents/senior-coder.md).

That only the orchestrator starts agents is a rule ([the teams guide](../../../agents/teams/README.md), "Rules that
keep the cost down"), not a lock. On Dec 29 and 30, 2026, an agent started from a role file was not offered the
tools for cloud sessions and schedules that its `disallowedTools` names (the same guide, "What an agent can really
do"). The line leaves it the shell, and no file of this repository stops an agent that has a shell from starting the
`claude` program.

## Expected result

Each `set` and the `move` end with a line that counts the tickets. The ticket is `implementing`. The script prints
the new folder's path and exits 0.

The builder runs no `ticket.py` in its worktree. It reports a log line; the orchestrator writes it with
`log <ID> "<line>" --by coder-1` and moves the ticket on ([guide 03](03-move-a-ticket.md)).

## Evidence to inspect

- The header's `assignee` and `paths`, and the Log line `assignee set to 'coder-1' (it was '-').`
- `git branch --list 't/*'` shows `t/<ID>`.

Tests in [test_tickets.py](../../../agents/orchestrator/tests/test_tickets.py): `test_what_a_move_needs`,
`test_two_tickets_with_a_path_in_common_are_not_built_at_once`, `test_which_paths_overlap`,
`test_a_path_is_written_one_way`, `test_a_ticket_waits_for_what_it_depends_on`,
`test_the_builder_is_not_the_reviewer`. For the script, [tools_check.py](../../../tests/tools_check.py), class
`Worktree`: `test_build_of_this_commit`, `test_no_build`, `test_change_not_committed`,
`test_source_newer_than_the_build`, `test_build_older_than_the_log`,
`test_deletion_committed_after_the_build`.

## If it fails

The tool (`refused:`, nothing changed):

- `` refused: <ID> has no builder or no paths (`set <ID> assignee NAME`, `set <ID> paths ...`) ``
- `refused: <ID>: its paths are files, folders or patterns of the repository, written from its root, with commas
  between them: '<word>' is not one`
  Write each path from the root, without `./`, `..` or other marks.
- `refused: <ID>: the owner's yes of <DATE> holds its paths (an entry may be taken out, none added, the list not
  emptied). ...`
  Keep to the entries the ticket has, or take the yes back ("Escalation").
- `refused: a builder's or a reviewer's name is letters, digits, spaces, dots, dashes and underscores`
- `refused: <WHO> is the QA seat's name: QA's word closes a ticket, so that seat is never its builder or reviewer
  (the tool knows names, not agents)`
  Name the builder's own seat: never `qa-release`, with or without a number.
- `refused: <ID> is <state>: its builder does not change now. Move it back to implementing first`
- `refused: <ID> depends on <ID>, which is not complete`
- `refused: <ID> and <ID>, which is <state>, share a path: <path> and <path>`
  Wait for the other ticket to leave `implementing` and `testing`.
- `refused: <ID> and <ID> are both being built and share a path: <path> and <path>`
  The new paths reach into another builder's. Choose paths that do not, or wait.
- `refused: <file>: <WHO> is both its builder and its reviewer`

The script does not check that `<ID>` is a ticket that is `implementing`, or a ticket at all: with a mistyped id
it makes the folder and the branch under that name. Read the id before you run it.

The script (`no worktree:`, nothing made). Each line goes on to say what to do:

- `no worktree: this folder has no build: ...`
  Build in the main checkout: `make -j4`.
- `no worktree: app/ has changes that are not committed (<file>): ...`
  Find out whose the change is, then commit or undo it, and build again.
- `no worktree: the build is older than <file>: ...`
  Remove `app/pokeemerald.gba` and build again.
- `no worktree: nothing says which commit the build is of (it is older than this folder's log): ...`
  The ROM's time is older than the folder's log of commits, as after a new clone with a copied build. Remove it
  and build again.
- `no worktree: the build still holds <file>, which a commit made after it took away: ...`
  A commit made after the build deleted or moved that file. Remove the ROM and build again.

Before any rebuild, no simulation, story check or player may be running
([CLAUDE.md](../../../CLAUDE.md), "Rules for changes"). If the branch exists already, Git stops the script with
`fatal: a branch named 't/<ID>' already exists`: find out whose work is on it before anything else.

## Blast radius

The ticket, the board files, and outside the checkout the folder `../wt/<ID>` and the branch `t/<ID>`. While the
ticket is `implementing` or `testing`, no other ticket with a common path can be. The assignee's name stays in the
Log, and the tool never takes that name as this ticket's reviewer ([guide 05](05-assign-a-reviewer.md)).

## Rollback

- Another builder: `set <ID> assignee <name>` again (not in `testing` or `review`).
- Stop the work: `move <ID> approved` (from `implementing`). The paths are free again; the field keeps the name.
- No rollback is defined for the Log line: the first name stays barred from reviewing this ticket.
- No rollback is defined for a worktree whose branch is not merged, nor for a folder and branch made under a
  mistyped id. The script's header gives a removal "When the branch is merged" only: the procedure is missing, so
  report it to the orchestrator.

## Escalation

- A ticket with `needs_owner: yes` cannot reach `approved` without the owner's recorded yes. Spending tokens
  beyond the session also needs the owner ([CLAUDE.md](../../../CLAUDE.md), "Who decides").
- A builder that needs a decision or a file outside `paths` stops and says so. The orchestrator widens the paths
  or asks the owner. A recorded yes holds the paths: the orchestrator then moves the ticket back to `approved`,
  takes the yes back ([guide 14](14-escalate-owner-gated-work.md), "Rollback"), sets the paths and asks the owner
  again. A second try or a hard ticket can go to `senior-coder`: the orchestrator's call.
