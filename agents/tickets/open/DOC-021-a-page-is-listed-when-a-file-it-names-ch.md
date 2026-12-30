---
id: DOC-021
team: docs
owner_team: engineering
title: A page is listed when a file it names changed after it
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: agents/results/audit-dec30/audit/groups.json (the documentation group's findings 1, 3 and 4: pages were written while their subjects still changed; nothing looks again at output a page shows; a fix round cost almost a writing round); the Logs of DOC-010 to DOC-014 (each needed sentences corrected after a ticket merged beside it)
depends_on: -
paths: tests/docs_check.py, tests/tools_check.py, tests/README.md, docs/WORKFLOWS.md, agents/teams/docs.md
assignee: coder-53
reviewer: -
tests: python3 tests/docs_check.py; python3 tests/tools_check.py
tokens: 0
---

## What
`tests/docs_check.py` finds a path that is gone and a command that is stale. It does not see that a page was
written before the script it describes changed: in the audit of Dec 30, five of the engineer's guides said
something a ticket merged an hour later made false, and each was found by a person reading, at the cost of a
whole fix round. The same holds for output a page shows: nobody runs the command again.

## Expected outcome
One read-only command lists, for a range of commits, the pages that name a file the range changed, so that the
writer of the change and the docs team read those pages and no others.

## Proposed change
- An option of `tests/docs_check.py` (it only reads and writes nothing): given a base commit, it prints each
  document that names a path the commits since the base changed, with the path and the line. It ends with 0:
  it is a list for a reader, not a check that fails.
- `agents/teams/docs.md` and `docs/WORKFLOWS.md` ("Which checks for which change") say when it is run: before a
  merge that changes a script, and by the docs team after a batch.
- A page shows a command's output only where the output does not move (no counts of tickets, no commit ids, no
  line numbers); the docs team's brief says so.

## Accepted when
- New tests, each failing without the change: a made-up repository with two pages and one changed script lists
  the page that names it and not the other; a page that names a folder is listed when a file under it changed.
- Run with the base of the audit's branch, it lists the pages that the audit's fix rounds corrected (name three
  in the ticket's Log).
- The plain run of `python3 tests/docs_check.py` prints what it prints today.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: assignee set to 'coder-53' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: paths set to 'tests/docs_check.py, tests/tools_check.py, tests/README.md, docs/WORKFLOWS.md, agents/teams/docs.md' (it was 'tests/docs_check.py, tests/README.md, docs/WORKFLOWS.md, agents/teams/docs.md').
- 2026-12-30, orchestrator: tests set to 'python3 tests/docs_check.py; python3 tests/tools_check.py' (it was 'python3 tests/docs_check.py; python3 -m unittest discover -s tests -p "test_docs*.py"').
- 2026-12-30, orchestrator: Put right before the build: the tests of `tests/docs_check.py` live in `tests/tools_check.py` (the class that makes a made-up repository), which the push gate's check `tools` runs; there is no `tests/test_docs*.py`, and a new file of that name would be run by no check. So `tests/tools_check.py` is added to the paths and the ticket's tests are the two commands the gate runs. Both scripts are check scripts of the gate: the change only adds (an option, and tests), and the plain run prints what it prints today.
