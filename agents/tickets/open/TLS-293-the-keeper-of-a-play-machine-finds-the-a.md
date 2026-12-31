---
id: TLS-293
team: tools
owner_team: engineering
title: The keeper of a play machine finds the author where the clone holds only its own branch
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, 2026: what the trial of three real games showed, and the push gate's question on working papers
evidence: agents/results/trial-dec31/machine.md, section (d) ("fatal: ambiguous argument 'origin/master'"); agents/players/keep.sh, the line with --author
depends_on: -
paths: agents/players/keep.sh, agents/players/fleet_machine.md, tests/tools_check.py
assignee: -
reviewer: -
tests: python3 tests/tools_check.py
tokens: 0
---

## What
`keep.sh` takes the author of its commits from the last commit of `origin/master`. A cloud machine that was started on one branch has no such name in its clone: the look-up fails with an error in `keep.log`, the option that names the author is empty, and git then gives the backup the name of the commit before it. In the trial of Dec 31 the first backup got the project's author that way, and the last one, made after a commit of the machine's own session, got that session's (QA made both happen again in a scratch repository).

## Expected outcome
The backups carry the project's author on every machine, and `keep.log` holds no error for it.

## Proposed change
`keep.sh` takes the author from `origin/master` where it is there, else from the commit the machine's branch began at; the machine's brief says the
same for a commit the session makes itself.

## Accepted when
- A test with a clone that holds one branch only, and a history whose newest commit has another author than the project's: the backup's commit has the project's author, and nothing is written to the error output.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-h.md.
- 2026-12-31, orchestrator: section 'What' written.
- 2026-12-31, orchestrator: section 'Accepted when' written.
- 2026-12-31, orchestrator: section 'What' written.
