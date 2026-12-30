---
id: TLS-144
team: tools
owner_team: engineering
title: The engineer's reference tables are written from the files that hold the facts
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: two sets of documents for two readers
evidence: docs/README.md ("A fact lives in one document"); CLAUDE.md, rule 3 (generated files are changed in their script); agents/results/audit-dec30/plan.md, section 7
depends_on: -
paths: agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/ticket-states.md, docs/ops/reference/seats-and-models.md, docs/ops/reference/push-gate-checks.md, docs/ops/reference/queue-and-locks.md, docs/ops/reference/commands.md, docs/ops/reference/unsafe-paths.md
assignee: coder-21
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_reference.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
A reference page that repeats a settings file by hand is wrong the day after the file changes, and the documents'
rule is that a fact lives in one place. The states of a ticket, the seats and their models, the push gate's
checks, the queue's kinds and locks and the scripts' options each have one machine-readable home already.

## Expected outcome
Six reference pages that cannot go stale unnoticed: a script writes them from the files that hold the facts, and
a test fails when a page is not what the script would write today.

## Proposed change
- `agents/orchestrator/reference.py`: without options it writes the six pages; `--check` writes nothing and ends
  with 1 when a page differs from what it would write, naming the page. It only reads files: it runs and imports
  none of the scripts it describes (it reads their text), starts nothing and uses no network.
  - `ticket-states.md` from `agents/tickets/ticket.py` (the states in order, the moves each allows, the moves
    that need a reason, the fields, the sizes and priorities).
  - `seats-and-models.md` from `agents/config/models.yaml` (each seat with its model family and effort, the role
    file it starts from and that file's own header, the seats without a role file and who starts each, whether
    the table is in force and since when).
  - `push-gate-checks.md` from `agents/config/test-routing.yaml` (each check with tier, kind, command, whether it
    needs the ROM and its parts; the checks run for every change; each rule's paths and checks; each guard's
    paths; the second parties; whether `master` takes pushes).
  - `queue-and-locks.md` from `agents/config/resources.yaml` (each job kind with what it takes and its limits,
    the groups, the machine's emulators, the waiting time, the pool, and the spending approval: approved or not,
    since when, what it covers, until when, the marks; the owner's words are not copied).
  - `commands.md`: for each script of `agents/orchestrator/` (not `conf.py`), `agents/tickets/ticket.py`,
    `tests/docs_check.py`, `tests/evidence_check.py`, `tests/tools_check.py` and `agents/teams/worktree.sh`: the
    usage lines at the top of the file as they stand, and every `--option` its text defines, read without running
    the script.
  - `unsafe-paths.md` from `agents/results/audit-dec30/risks.md` and the tickets: for each of the fifteen paths
    its number and title, its status and disposition as the audit recorded them, and each ticket it names with
    that ticket's state today.
  Every page begins by saying which script wrote it from which files, and that it is not edited by hand.
- `agents/orchestrator/tests/test_reference.py`: tests with made-up settings in a temporary folder, and one test
  that the six pages in the repository are what the script writes today.

## Accepted when
- New tests: a changed seat, check, kind, ticket state or option changes the page; `--check` fails on a page
  edited by hand and on a page that is missing, and names it; the script opens no file for writing with
  `--check`; a script whose text cannot be read is listed as such instead of ending the run.
- `python3 agents/orchestrator/reference.py --check` passes on the repository, and `python3 tests/docs_check.py`
  finds no missing path and no stale command in the six pages.
- A change of one of the source files asks for the check that runs the new test: the report shows
  `pre_push.py --list` naming `orchestrator-tests` for a change of each source file, and says which page, if any,
  can be edited by hand without a check noticing (a follow-up for the routing table, not built here).
- Every test of `agents/orchestrator/tests` passes.

## Decided
2026-12-30: complete. built, reviewed by an agent that did not build it, and found ready by QA in its own checkout (fa64aab4); QA's should-fix points go to a follow-up ticket


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a tool for the documents: it writes reference pages from the files that hold the facts; no decision about the game or about paid work
- 2026-12-30, the orchestrator: assignee set to 'coder-21' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: Decision: the page of the unsafe paths does not copy the tickets' states. A ticket's state has its home in BOARD.md and CLOSED.md, which the ticket tool writes on every change; a copy would make the page wrong after every move of a ticket (a fact lives in one document). The page gives each path's number, title, status and disposition as agents/results/audit-dec30/risks.md records them and the ids of its tickets, and says where a ticket's state is read. Its only source is risks.md. The script may import conf.py to read the settings, as the folder's scripts do.
- 2026-12-30, orchestrator: coder-21 (bb61782f): reference.py writes six pages in docs/ops/reference/ from the files that hold the facts; --check writes nothing and names each page that differs or is missing; 15 tests. coder-22 (4cf2ad4f): ranges of tickets give every id and a cell that cannot be read ends the run; the register's text cannot add a column; a table changed after its assignment, an option whose name is not plain, or a changed pinned function (seven fingerprints) ends the run with its place; 9 more tests.
- 2026-12-30, code-reviewer: Review: ACCEPT with two should-fix points at bb61782f (15 tests fail when the script is broken; --check under strace starts nothing and opens no file for writing; pages byte for byte the same from another directory and locale); ACCEPT at 4cf2ad4f: each of the earlier three probes (a late assignment to MOVES, a changed condition in move(), a loop over option names) now ends with 1 and names what changed; a range gives every id in both forms; a '|' adds no column; each fix's test fails when the fix is broken. Notes: the routing table does not ask for the orchestrator's tests for five of the sources or for the pages (TLS-120); the module's first lines promise more than the code checks (a table changed through a second name, an option added through getattr, a helper of a pinned function pass); a bracketed number after a ticket id is dropped; the unsafe-paths page points to the board instead of giving each ticket's state.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as ac427428 with a section 'Reference pages' in docs/WORKFLOWS.md and a line in agents/README.md; the pages were written again in the main checkout (commands.md changed: the queue's new --record), --check reads 6 pages, 0 differ; test_reference.py 24 OK; documents' check 67 documents, 0 faults. Decided at the merge: the unsafe-paths page gives the register's own Status and Disposition and points to the board for a ticket's state today, because a page that held each ticket's state would be stale after every move.
- 2026-12-30, qa-release: QA of the merged change (ac427428), read at fa64aab4 in a checkout of its own: READY. 24 tests OK and 11 deliberate breaks of the script each failed them; --check 0 differ; strace shows no other program started and nothing opened for writing; the same bytes under another directory, locale and time zone; 503 facts of the seats, gate, queue and unsafe-path pages compared, 0 differ; all moves match ticket.py; options of 11 scripts match their --help; every required change of a source was named or ended the run with a clear line. For a follow-up ticket: the fixed sentence on commands.md about the how-to guides; a table changed through a loop, a second name, dict.update or an import passes; a 16th path under a later heading is left out; '###16.' without a space is merged into path 15.
- 2026-12-30, orchestrator: review to complete. built, reviewed by an agent that did not build it, and found ready by QA in its own checkout (fa64aab4); QA's should-fix points go to a follow-up ticket
