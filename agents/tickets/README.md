# Tickets

What the teams found, one small file each. Tickets still to do are in `open/`; those complete or rejected are in
`archive/`. [`BOARD.md`](BOARD.md) lists the open ones by state and gives a count for each closed state; the
closed ones' rows are in [`CLOSED.md`](CLOSED.md). `ticket.py` writes both files: do not edit them.

```
python3 agents/tickets/ticket.py new ui "The clock overlaps the money" --seen 3 --priority high
python3 agents/tickets/ticket.py propose agents/tickets/proposals/r6-balance.md
python3 agents/tickets/ticket.py set UI-009 paths "app/src/monotype/ui/"
python3 agents/tickets/ticket.py yes BAL-041 2026-12-30 "Yes, lower Nosepass by two levels."
python3 agents/tickets/ticket.py unyes BAL-041 --why "recorded on the wrong ticket"
python3 agents/tickets/ticket.py move UI-009 approved
python3 agents/tickets/ticket.py log UI-009 "built: the clock moved two tiles left, the unit tests pass" --by coder-1
python3 agents/tickets/ticket.py log UI-009 "the picture is right" --by code-reviewer --verdict accept --commit 1a2b3c4d5e
python3 agents/tickets/ticket.py log UI-009 "checked again in a checkout of its own" --by qa-release --verdict ready --commit 1a2b3c4d5e
python3 agents/tickets/ticket.py move UI-009 complete --why "merged" --commit 1a2b3c4d5e
python3 agents/tickets/ticket.py section UI-009 "Accepted when" "A picture shows the clock clear of the money."
python3 agents/tickets/ticket.py check
python3 agents/tickets/ticket.py board
```

Only the orchestrator runs the words that write, and only in the main checkout: the tool gives out the numbers.
It refuses to write in a linked worktree (a coder's, a reviewer's) and holds a lock while it writes, so two calls
cannot give out one number. `check` changes nothing and runs anywhere (it also lists, as notes, "Closed tickets
whose files changed", below). The tool cannot see a second clone of the
repository; there the rule is what holds. A ticket is a file, and whoever can write files can write into one
without the tool: the rules below are what the tool does when it is asked, and `check` reads every ticket, the
board and the closed list again and says what is not as the tool would have left it:

- a header that cannot be read (also a ticket's file that is not UTF-8 text, and a folder named like a ticket: the
  line names it and says its fields are not the tool's, and the rest is still checked), a missing section (What,
  Proposed change and Log for a ticket from the old form; all six for a new one), a file in `open/` or `archive/` that
  is no ticket;
- a path named like a ticket that is a pipe, a socket or a device, or a link to one: the line names it, and no word
  of the tool opens it;
- a `migration.tsv` that is not UTF-8 text: the line names it, and the rest is still checked, reading the table as
  far as it can be read. Nothing is written from the table: `set`, `move`, `section`, `propose` and `board` are
  refused, and `new`, `log`, `yes` and `unyes` write their ticket and then answer `not finished:`;
- a reviewer who is the builder, or whom the Log names as an earlier builder;
- a ticket that is not closed whose builder or reviewer is the QA seat, or whose Log names that seat as an earlier
  builder ("When QA is asked"). Only `check` lists this one: `board` and the other words that write do not;
- two tickets being built on one path, or two files with one id;
- a ticket from `implementing` on whose dependency is not complete (one set aside as `blocked` or `deferred` is not
  being built; a `complete` one stays right when a dependency that was complete is reopened), and dependencies in a
  circle;
- nothing under What from `proposed` on, or under Accepted when from `approved` on (tickets from the old form excepted);
- a yes dated after today;
- a ticket in `archive/` whose Log has a line that begins as the builder's line of `set ID assignee NAME` and is
  not that whole line;
- `BOARD.md` or `CLOSED.md` that is not what `board` would write: one fault each. It names the first line that
  differs; for a page that is missing or cannot be read, it says that it cannot be read and names no line.

A team lead proposes tickets in a proposals file (below), a coder gives its log line in its report, and the
orchestrator files both.

`section ID NAME TEXT` writes What, Expected outcome, Proposed change or Accepted when of a ticket that is not yet
`approved`, in place of what the section said; on a ticket that was closed once it adds under it, since such a text
only gains lines. A line of the text does not start a heading (`#`). `--by` is one line of letters, digits, spaces,
dots, dashes and underscores (so `new --by` takes no comma; `propose` names the finder from the file's title).
`log`, `set`, `move`, `yes`, `unyes` and `section` refuse an id that two files share, and name both.

The order is: write What, Expected outcome, Proposed change and Accepted when, move the ticket to `proposed`, then
record the yes. `yes` is refused before `proposed`, and while one of the four is empty (under a recorded yes none
could be written), with one line that says what to do first. A held ticket counts by its `resume` state. On a ticket
that is `approved` or further with one of the four empty, the refusal says instead that the section is written only
before a ticket is approved, so this ticket takes no yes as it is; put the work into a new ticket.

A yes of the owner is for the ticket as the owner saw it. On a ticket that has one recorded, `section`,
`set ID title` and `set ID tests` are refused, and `set ID paths` is taken only where the list is not empty and
every entry of it is an entry of the old one, compared as written (`app/src` and `app/src/` are two): the files
only shrink. So `paths` and `tests` are set before `yes`: where one is `-`, it cannot be set under a yes. The yes
holds no other field.

`unyes ID --why TEXT [--by WHO]` takes a yes back. It writes one line into the Log, with the yes word for word and
the reason, and empties `owner_yes`. It takes a `proposed` or `approved` ticket; an `approved` one is `proposed`
again in the same step, which is no `move`. A ticket in `implementing`, `testing` or `review` is first moved back
to `approved`, a held one first goes back to its `resume` state, and a `discovered` or `analyzed` one first moves
on to `proposed`. A closed ticket keeps its yes, which a reopening sets aside. Then the ticket is changed and the
owner is asked again (`yes`). `log` refuses a text that is the line `unyes` writes.

Who built a ticket is read only from the Log line `set ID assignee NAME` writes, taken as a whole line, so a text that
quotes the words names nobody. `log` refuses a text that is that line and nothing more.

A file that `tests/evidence_check.py` watches can reach `dev` changed only when the check's table lets it, which
takes the owner's yes. So `set ID paths`, `propose` and `check` print, on stderr, one line for a ticket that is not
closed and whose paths cover such a file: `warning: ID: FILE: this file is watched by the evidence check: the change
needs the owner's yes for its table, or another way`. A warning is no fault. A ticket so warned of does not move to
`approved` unless `needs_owner` is `yes`: give it paths that do not cover the file, or record the yes and then
`set ID needs_owner yes`. Watched here: the check's `FILES` and `PINNED` names, and a file that is there under one of
its `FOLDERS`, unless its `ALLOWED` table writes its name out (what the table unpacks into itself counts as watched,
a new file is not watched, and a `PINNED` one stays watched). A folder or a pattern among the paths covers what is in
it or begins as it does: where only other files of a folder change, name them. The tool reads those lists from the
check's text and does not run it; where it cannot read them, no ticket without `needs_owner` moves to `approved`.
Only the move to `approved` is refused: paths set after it are warned of and nothing more.

## A ticket

| Field | Meaning |
|---|---|
| `id`, `team` | the lens that found it and the id's prefix: `BAL` balance, `BUG` bugs, `UI`, `TXT` text, `ANI` animation, `SPR` sprites, `STY` story, `MAP` maps, `DOC` docs, `TLS` tools, `REL` release |
| `owner_team` | who owns it: `balance`, `player-experience`, `art`, `engineering`, or a specialist, `documentation` or `qa`. Filled from the lens (bugs and tools to engineering; ui, animation, sprites and maps to art; text and story to player-experience; docs to documentation; release to qa); `set` changes it |
| `status`, `resume` | the state (below). `resume` is the state a blocked or deferred ticket goes back to, `-` otherwise |
| `priority` | `blocker`, `high`, `normal`, `low` |
| `needs_owner`, `owner_yes` | `yes`: not built before the owner says so (balance, story, wild lists, new maps, new art, redesigns, anything public or that costs tokens). `set` makes it `yes` and never `no` again. `owner_yes` is the day of that yes and the owner's words, written by `yes`; a ticket that needs one does not become `approved` without it. `unyes` takes a recorded yes back and keeps it in the Log. The tool records the words; it cannot know who said them |
| `size` | `small` (one place), `normal`, `hard` (crosses systems: goes to the senior coder) |
| `seen` | how many games or checks showed it. A repeat raises this; it does not get a new ticket |
| `found_by`, `evidence` | who, and a file, line, picture or table row that shows it |
| `depends_on` | tickets that must be complete before this one is built |
| `paths` | what the builder may change: files, folders or patterns written from the repository's root (`app/src/monotype/`, `docs/*.md`), with commas between them; `./x`, `/x`, `a//b`, `a/../b` and anything with other marks is refused, so that one folder has one spelling. The tool does not move a ticket to `implementing` while another that is `implementing` or `testing` has a path in common (a folder covers what is in it; a pattern is read as its start) |
| `assignee`, `reviewer` | who builds it and who reviews it: seats, never people's names (`orchestrator`, `coder-2`, `code-reviewer`). A name is letters, digits, spaces, dots, dashes and underscores. The tool refuses one name in both, however it is spelled (case, marks, the word "the" before it; `coder-1` and `coder-01` are two), refuses as reviewer anyone its Log names as an earlier builder, and does not change the builder of a ticket that is `testing` or in `review`. In both it refuses the name of the QA seat ("When QA is asked"). What makes it true is that the orchestrator starts two different agents |
| `tests` | the checks the change needs ([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "Which checks for which change") |
| `tokens` | what its agents cost (builder, reviewer, fixer; the orchestrator's own work is not in an agent's record, so not in the number), as the allowance counts tokens (input 1, cache write 1.25, cache read 0.1, output 5); read from the agents' records with `agents/orchestrator/agent_cost.py` |

`-` in a field means nothing yet. `unknown` means it was never recorded: only a ticket carried over from the old
form may say so (below), and `unknown` never satisfies a move.

Below the fields: **What** (what a player sees, or what is wrong), **Expected outcome** (what should be true
instead), **Proposed change** (the smallest one), **Accepted when** (what must be true, and which checks must
pass), **Decided** (what became of it and why: the tool writes it when a ticket is closed), **Log** (one line a
step: who did what, which checks ran; the tool adds a line for every move, every field it sets and every section it
writes).

## States

| State | Means | Moves on to | What that move needs |
|---|---|---|---|
| `discovered` | filed, not yet looked at | `analyzed` | |
| `analyzed` | real, new, and understood | `proposed` | something under What |
| `proposed` | a change is proposed | `approved` | something under Accepted when; the owner's dated yes if `needs_owner`; `needs_owner` if a path covers a file the evidence check watches |
| `approved` | may be built | `implementing` | a builder and paths; what it depends on is complete; no ticket being built shares a path |
| `implementing` | one builder is on it | `testing`, or back to `approved` | its tests named |
| `testing` | built; its checks are run | `review`, or back to `implementing` | a reviewer who is not the builder; once the Log holds a verdict, the reviewer's for `--commit` |
| `review` | reviewed; waits for QA, where it is asked, and for the orchestrator to close it | `complete`, or back to `implementing` | the reviewer named, not the builder; why (`--why`); once the Log holds a verdict, the reviewer's and QA's for `--commit`; QA's `ready`, unless every path is a document or a record ("When QA is asked") |
| `complete` | merged into `dev`, documents updated (in an audit: "When QA is asked") | | |
| `rejected` | not a fault, a duplicate, or the owner said no | | from any state before `testing`, or from `review` (held from one of these too); why |
| `blocked`, `deferred` | set aside: something else must happen first, or not now | back to the state it was in, or `rejected` if that state could be | why |

Any other move is refused, and a call that answers `refused:` has changed no ticket. A call that fails after it wrote
a ticket answers `not finished:` instead, says which file is written and what may not be, and ends with 1: put the
cause right and run `ticket.py board`. A call that does its work
while other tickets have faults says `done`, lists those faults and ends with 0; `board` alone ends with 1 then,
after writing the board as the tickets are. A closed ticket is reopened with `move ID discovered --why ...`: its
text only ever gains lines (`tests/evidence_check.py`), and its yes, builder, reviewer and tests, which belonged
to the closed work, are set aside into the Log. The tool moves the files between `open/` and `archive/`: do not
move them by hand. `dev` reaches `master` in batches;
`docs/HANDOFF.md` says which tickets are not there yet.

## A verdict and its commit

A reviewer's or QA's verdict is written with the commit it was given for:

```
python3 agents/tickets/ticket.py log ID "TEXT" --by WHO --verdict accept|fix|reject|ready|not-ready --commit SHA
```

`--verdict` and `--commit` go together. SHA is the id (from 4 characters on) of a commit this repository has; a
branch's name or `HEAD` is refused. The line in the Log has this one form, with the commit's full id:

```
- DAY, WHO: verdict VERDICT for commit FULL-ID: TEXT
```

Only a whole line in this form is a verdict: any other line is a free line, whatever it says, and `log` refuses a
free text that would be one.

`ready` and `not-ready` are QA's words: `log` refuses them under any other `--by` than `qa-release`, written
exactly so. A reviewer's are `accept`, `fix` and `reject`. A verdict line that is in a Log already is not a fault,
whoever it names.

Once a ticket's Log holds a verdict line, `move ID review` and `move ID complete` need `--commit SHA`, the commit the
move is about. A move to `review` looks at the newest verdict of the ticket's `reviewer`; a move to `complete` at that
one and at the newest verdict of `qa-release`, where there is one. Each must be there (the reviewer's), be `accept`
or `ready`, and count for the move's commit: it names that commit, or every file under the ticket's `paths` is the
same, byte for byte and in its mode, in both commits. So a verdict on a builder's commit holds for its merge as long
as no file under the paths differs, the generated ones too. Paths are read as git reads them: a folder with all that
is in it, and in a pattern `*` also goes through folders. Where `paths` is `-` or cannot be read, or names no file of
either commit, only the same commit counts. A verdict logged before the ticket's paths were last set (the Log line
`paths set to ...` that `set ID paths` writes, also where the value stayed the same) counts only for the commit it
names. A ticket whose Log holds no verdict line moves without `--commit`, as before (to `complete` only where QA is not
asked, below); a ticket's older free lines stay as they are.

## When QA is asked

The owner's choice of Dec 30, 2026: a ticket that touches the game, a check or the push gate closes only on QA's word;
documents and records close on the reviewer's. `move ID complete` is refused unless the newest verdict of
`qa-release` is `ready` and counts for the move's commit (above), except where every one of the ticket's `paths` is a
document or a record: a file ending `.md` (in small letters), or anything under `docs/`, `agents/results/` or
`agents/tickets/proposals/`, a script kept there too. Nothing in a `.claude/` folder is either, whatever its ending and
in whatever letter case (the role, command and skill files there steer the agents and are read by the settings
check), and nor is a pattern that stops inside that name (`.cl*.md`). Of a pattern the folders are read only from
the text before its first `*`, `?` or `[`: a `.claude/` named after it is not seen, so `docs/*/.claude/a.py` counts
as a record. Everything else asks for QA: a script, a settings file, a test, a file of the game, a folder or
pattern that can hold one, and paths that are `-`, `unknown` or cannot be read. QA's line is a verdict, so the
reviewer's is then asked too. The refusal names the words that record it.

In an audit a ticket closes on QA's word on the audit's branch (the owner, Dec 30, 2026): the change need not be on
`dev` first, and the audit's report lists what has landed on `dev`.

The QA seat is never a ticket's builder or reviewer. Its name is `qa-release`, alone or with a number after it;
capitals, marks, spaces and a "the" before it change nothing. `set` refuses the name. `move ID complete`, where it
asks for QA, refuses a ticket whose builder, earlier builder (by its Log) or reviewer is that seat. `check` names
such a ticket while it is not closed. The tool knows names, not agents: it cannot prove that QA was a third agent;
the orchestrator's records do.

`check` does not look for QA's missing word: tickets closed before the rule stay as they are, and a ticket moved to
`archive/` by hand without QA's word is not reported.

## Closed tickets whose files changed

After its faults and before its count line, `check` prints a note (on stderr) for each ticket in `archive/` that
was closed in a commit after `origin/dev` as last fetched (`--base COMMIT` names another start) and one of whose
`paths` has a later commit than that closing: the ticket's id, one such path, the first later commit and how many
follow it. These are not faults: the count stays the last line, also where both streams are read as one, and the
exit code does not change. It says that what was verified may not be what is there now, not that something is
wrong. Where git knows no such start, one note says so.

## A proposals file

A team lead ends its report with its proposals in this form; the orchestrator saves them under
`agents/tickets/proposals/` and runs `ticket.py propose FILE`. The proposals of a proposal round are saved first as
`agents/work/ROUND/proposals-NAME.md`, where `agents/orchestrator/research_check.py` reads them before they are
filed; one that would use art from outside holds a plain line `uses: PIECE` for each piece in the text of a section
(`agents/teams/research.md`). Every proposal becomes a ticket in state `proposed`,
numbered by the tool, or none does: a fault in any proposal refuses the file before anything is written, and if
writing fails part-way, the tickets already written are taken back. A proposal never names a
number, a state, a builder or a reviewer. A fault that already has a ticket is not proposed again: the lead names
the ticket and the orchestrator raises its `seen`.

```
# The balance lead, round 6

## Roxanne's Nosepass walls a Fire team for twelve turns
team: balance
priority: high
size: normal
seen: 4
needs_owner: yes
evidence: agents/results/rounds/6/digest.md, table 2
paths: app/src/monotype/data/bosses.h

### What
Four of six Fire games needed more than twelve turns against Nosepass.

### Expected outcome
The fight is decided within eight turns either way.

### Accepted when
The simulator's table for the fight moves into the band, and the unit tests pass.
```

`team`, `evidence`, **What** and **Expected outcome** are required. The other lines (`owner_team`, `priority`,
`size`, `seen`, `needs_owner`, `paths`, `depends_on`, `tests`) and the sections **Proposed change** and **Accepted
when** may be left out.

## The tickets from before Dec 29, 2026

Until then a ticket had ten fields and six states. [`migrate.py`](migrate.py) carried all 274 over and says how;
[`migration.tsv`](migration.tsv) lists each with its old status and its new state (open to discovered, building to
implementing, done to complete, dropped to rejected). Their text was not touched and no value was guessed: what the
old form never recorded (priority, dependencies, builder, reviewer, tests, the day of the owner's yes) reads
`unknown`. A ticket's Log often says what the field does not.

## Rules

1. Search before filing, `archive/` too: a rejected ticket says why. One fault, one ticket.
2. A ticket must be clear to someone who has not played today: say where, what was expected and what happened.
3. No names, addresses, ids or raw logs in a ticket: the repository is public.
4. Things that are the base game's own go in [`../teams/known_not_faults.md`](../teams/known_not_faults.md), not on the board.
