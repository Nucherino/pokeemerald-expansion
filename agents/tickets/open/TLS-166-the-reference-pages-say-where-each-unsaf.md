---
id: TLS-166
team: tools
owner_team: engineering
title: The reference pages say where each unsafe path stands today, and the script sees a table changed by another way
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA left for follow-up tickets (the reference script, the workflow's test)
evidence: the Log of TLS-144, QA's line of Dec 30 (four points for a follow-up ticket); agents/results/audit-dec30/risks.md, the line "Since" of each path (added Dec 30)
depends_on: TLS-144
paths: agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/, agents/README.md
assignee: coder-104
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_reference.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
The page `docs/ops/reference/unsafe-paths.md` shows each path's status as the register's `Status` line has it: read
at the commit on `master` at the audit's start. The register now also has a line `Since` for each path, which says
what the audit's tickets changed afterwards; the page does not show it, so an engineer reads a status that is no
longer the whole truth. QA of TLS-144 also left four points: the page of commands holds a fixed sentence about the
how-to guides that the script cannot check; a table of a source that is changed through a loop, a second name,
`dict.update` or an import passes the script's look at that source; a sixteenth path under a later heading of the
register is left out without a word; and a heading `###16.` without a space is read as part of path 15.

## Expected outcome
The unsafe-paths page gives, for each of the fifteen paths, the status as read and what changed since, each from
the register's own line. A register or a source that the script cannot read as it expects ends the run with a line
that says what it found.

## Proposed change
- `unsafe_paths` reads the register's `Since` line where a path has one and shows it in a column of its own; a
  path without one shows that it has none. The page's first lines say which commit the status was read at.
- A path heading the script cannot read (no space after the number, a number out of order, a sixteenth path
  anywhere in the file) ends the run and names the line.
- The look at a source's table refuses, or at least names, a table that the source changes after it is written
  (a loop, a second name, `dict.update`, an import), for the tables the pages are written from.
- The fixed sentence about the how-to guides on the page of commands is either checked against the folder
  (`docs/ops/how-to/`) or leaves the page.
- `agents/README.md`: the sentence on `reference.py` says what is true of it after this change.

## Accepted when
- New tests, each failing without the change: a register with a `Since` line shows it on the page and one
  without shows none; a heading `###16.` and a sixteenth path under a later heading end the run with the line
  named; a made-up source whose table is changed by each of the four ways is refused or named.
- `python3 agents/orchestrator/reference.py --check`: 0 differ after the pages are written again; the fifteen
  rows of the unsafe-paths page hold the register's `Status` and `Since` word for word.
- The 24 existing tests pass unchanged.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-k.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, the orchestrator: depends_on set to 'TLS-144' (it was '-').
- 2026-12-30, orchestrator: From the review of TLS-189 (Dec 30, at `0af48f79`), three notes on `agents/orchestrator/reference.py`: (1) `repository_files` reads git's index by hand and takes every entry to hold a 20-byte hash: in a checkout made with `--object-format=sha256` it returns garbage names without a refusal, so existing files would be marked '(no such file today)' (this repository is SHA-1; refuse the other format in one line, as the split and sparse index are refused); (2) `table_paths` escapes `|` twice in an absent name (`a\\|b`), which would split the table's cell; (3) a file that the index lists and the disk lacks keeps its code span, and the documents check then names it missing: that follows the decision that the index decides, say it in the script's text. Build (1) and (2) with a test each if this ticket touches those functions.
- 2026-12-30, orchestrator: assignee set to 'coder-104' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
