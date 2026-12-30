---
id: TLS-167
team: tools
owner_team: engineering
title: The workflow's test reads a line as GitHub would, whatever spaces it starts with
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA left for follow-up tickets (the reference script, the workflow's test)
evidence: the Log of TLS-119, QA's second look of Dec 30 (one should-fix and two notes)
depends_on: TLS-119
paths: agents/orchestrator/tests/test_ci.py
assignee: coder-57
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_ci.py
tokens: 0
---

## What
QA of TLS-119 showed one way past the hardened test: where the Python package that reads YAML is missing, a line
under a check that starts with a space that is not ASCII (U+3000 or U+2003) and then `# || true` counts as a
comment in the test, while YAML makes it part of the command, and the shell would then end with 0 on a failed
check. With the package the test fails as it should. It takes a deliberate edit. Two notes beside it: a comment at
the indent of the script inside the job of all quick checks passes without the package, and the documents' word
"comments outside a step's script" holds for whole-line comments only.

## Expected outcome
The test judges the workflow's lines the same with and without the YAML package, and a line it cannot place fails.

## Proposed change
- The test's own reading refuses a line whose leading space holds anything but ASCII spaces, and treats as a
  comment only what YAML treats as one.
- One test shows that the result with and without the package is the same for the cases above (the package's
  import is made to fail inside the test).

## Accepted when
- New tests, each failing without the change: the two spaces followed by `# || true` under a check, with the
  package and without it; a comment at the script's indent inside a `run` block.
- The 15 existing tests pass unchanged, and the unedited workflow gives no fault.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-k.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, the orchestrator: depends_on set to 'TLS-119' (it was '-').
- 2026-12-30, orchestrator: assignee set to 'coder-57' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
