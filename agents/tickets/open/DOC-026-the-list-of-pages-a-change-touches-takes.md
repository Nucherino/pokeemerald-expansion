---
id: DOC-026
team: docs
owner_team: documentation
title: The list of pages a change touches takes a path written from inside `app/`
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: a follow-up from QA of DOC-021 (the list of pages a change touches)
evidence: QA of DOC-021 (its Log, Dec 30, commit bf392aae): `named()` called with the changed file returns nothing for docs/DESIGN.md, lines 324 and 330; read again by the orchestrator on the audit's branch (the function reads a name from the repository's root and from the page's own folder only)
depends_on: DOC-021
paths: tests/docs_check.py, tests/tools_check.py, tests/README.md, agents/teams/docs.md
assignee: coder-132
reviewer: -
tests: python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
`python3 tests/docs_check.py --since BASE` lists the pages that name a file changed since BASE, so that a writer
knows which pages to read again after a merge. A page that names a file of the game by its path inside `app/` is
not listed when that file changes: `docs/DESIGN.md` names `src/monotype/party_grid.c` and
`src/monotype/field_moves.c` (lines 324 and 330), and the list reads a name only from the repository's root and
from the page's own folder. Two smaller things in the same option: the list cut short by a pipe
(`... --since origin/dev | head -1`) ends in a BrokenPipeError traceback, and the docs team's brief, step 4,
does not say what the list cannot see.

## Expected outcome
A page that names a file of the game the way the game's own documents do is listed when that file changes. A list
that is cut short ends without a traceback. The brief says what the list still misses.

## Proposed change
- A name is also read from inside `app/`. The builder reads how the plain run finds such a path today (it
  reports no missing path for them) and uses the same rule, so that the plain run and the list agree.
- A closed pipe ends the command quietly; the script's opening text says with which exit code.
- `agents/teams/docs.md`, step 4, names what the list does not see (a file named only by a word in running
  text, a name put together from parts), in one or two sentences.
- QA's note that `.githooks/`, named alone, counts as a name: the builder says whether that is wanted and leaves
  it as it is unless a test shows a page listed for no reason.

## Accepted when
- A test in a made-up repository, failing without the change: a page that names `src/x.c` is listed when
  `app/src/x.c` changes, and a page that names another file is not.
- The plain run prints what it prints today on the repository, and the existing tests pass unchanged.
- `python3 tests/docs_check.py --since origin/dev | head -1` ends without a traceback.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-t.md.
- 2026-12-30, orchestrator: proposed to approved. a fix of the documents check's new option that QA of DOC-021 asks for; no decision about the game, the story or paid work; filed after the owner's answer O27 and approved under CLAUDE.md (bug fixes and tool fixes are built without asking); its paths name no frozen surface (it reads the game's files and changes none); it waits for the other tickets on the tools' tests, one after another
- 2026-12-30, the orchestrator: assignee set to 'coder-132' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
