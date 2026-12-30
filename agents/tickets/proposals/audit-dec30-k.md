# The orchestrator, the audit of Dec 30: what QA left for follow-up tickets (the reference script, the workflow's test)

## The reference pages say where each unsafe path stands today, and the script sees a table changed by another way
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: the Log of TLS-144, QA's line of Dec 30 (four points for a follow-up ticket); agents/results/audit-dec30/risks.md, the line "Since" of each path (added Dec 30)
paths: agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/, agents/README.md
tests: python3 -m unittest agents/orchestrator/tests/test_reference.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py

### What
The page `docs/ops/reference/unsafe-paths.md` shows each path's status as the register's `Status` line has it: read
at the commit on `master` at the audit's start. The register now also has a line `Since` for each path, which says
what the audit's tickets changed afterwards; the page does not show it, so an engineer reads a status that is no
longer the whole truth. QA of TLS-144 also left four points: the page of commands holds a fixed sentence about the
how-to guides that the script cannot check; a table of a source that is changed through a loop, a second name,
`dict.update` or an import passes the script's look at that source; a sixteenth path under a later heading of the
register is left out without a word; and a heading `###16.` without a space is read as part of path 15.

### Expected outcome
The unsafe-paths page gives, for each of the fifteen paths, the status as read and what changed since, each from
the register's own line. A register or a source that the script cannot read as it expects ends the run with a line
that says what it found.

### Proposed change
- `unsafe_paths` reads the register's `Since` line where a path has one and shows it in a column of its own; a
  path without one shows that it has none. The page's first lines say which commit the status was read at.
- A path heading the script cannot read (no space after the number, a number out of order, a sixteenth path
  anywhere in the file) ends the run and names the line.
- The look at a source's table refuses, or at least names, a table that the source changes after it is written
  (a loop, a second name, `dict.update`, an import), for the tables the pages are written from.
- The fixed sentence about the how-to guides on the page of commands is either checked against the folder
  (`docs/ops/how-to/`) or leaves the page.
- `agents/README.md`: the sentence on `reference.py` says what is true of it after this change.

### Accepted when
- New tests, each failing without the change: a register with a `Since` line shows it on the page and one
  without shows none; a heading `###16.` and a sixteenth path under a later heading end the run with the line
  named; a made-up source whose table is changed by each of the four ways is refused or named.
- `python3 agents/orchestrator/reference.py --check`: 0 differ after the pages are written again; the fifteen
  rows of the unsafe-paths page hold the register's `Status` and `Since` word for word.
- The 24 existing tests pass unchanged.

## The workflow's test reads a line as GitHub would, whatever spaces it starts with
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the Log of TLS-119, QA's second look of Dec 30 (one should-fix and two notes)
paths: agents/orchestrator/tests/test_ci.py
tests: python3 -m unittest agents/orchestrator/tests/test_ci.py

### What
QA of TLS-119 showed one way past the hardened test: where the Python package that reads YAML is missing, a line
under a check that starts with a space that is not ASCII (U+3000 or U+2003) and then `# || true` counts as a
comment in the test, while YAML makes it part of the command, and the shell would then end with 0 on a failed
check. With the package the test fails as it should. It takes a deliberate edit. Two notes beside it: a comment at
the indent of the script inside the job of all quick checks passes without the package, and the documents' word
"comments outside a step's script" holds for whole-line comments only.

### Expected outcome
The test judges the workflow's lines the same with and without the YAML package, and a line it cannot place fails.

### Proposed change
- The test's own reading refuses a line whose leading space holds anything but ASCII spaces, and treats as a
  comment only what YAML treats as one.
- One test shows that the result with and without the package is the same for the cases above (the package's
  import is made to fail inside the test).

### Accepted when
- New tests, each failing without the change: the two spaces followed by `# || true` under a check, with the
  package and without it; a comment at the script's indent inside a `run` block.
- The 15 existing tests pass unchanged, and the unedited workflow gives no fault.
