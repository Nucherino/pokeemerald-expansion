---
id: TLS-187
team: tools
owner_team: engineering
title: The workflow's test says where its two readers still differ
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from QA of TLS-167, TLS-135 and TLS-171
evidence: QA of TLS-167 at 72fd07f1 (its Log, Dec 30) and the ticket's reviewer before it: a `run: |` whose first line is only spaces, more of them than the script's indent, and U+FFFE in a comment, are each refused by PyYAML and taken by the test's own reader; both differed before TLS-167 too
depends_on: -
paths: agents/orchestrator/tests/test_ci.py
assignee: coder-86
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_ci.py
tokens: 0
---

## What
The test of the GitHub workflow file reads the file with PyYAML where the package is there and with a reader
of its own where it is not. TLS-167 made the two agree on spaces and comments. QA found two shapes on which
they still differ: PyYAML refuses the file, the test's own reader takes it. Neither lets a shell text through
that the file does not show. The opening text of `test_ci.py` says the test "judges a line the same with and
without PyYAML", which is not true of these two. GitHub's checks are off and have never run.

## Expected outcome
The test gives one answer for a workflow file whether PyYAML is installed or not, or its opening text names the
shapes on which the answers differ.

## Proposed change
- The test's own reader refuses the two shapes as PyYAML does, each with a test that runs with and without the
  package; or, where that cannot be done in a few lines, the opening text names the shape and says which reader
  is the stricter.
- No existing test is changed or removed.

## Accepted when
- For both shapes the test gives the same answer with PyYAML and with it hidden, shown by tests that fail on the
  file as it is; or the opening text names what is left.
- `python3 -m unittest agents/orchestrator/tests/test_ci.py` passes with and without PyYAML.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-w.md.
- 2026-12-30, orchestrator: proposed to approved. A tool fix that adds no rule: a test's two readers are made to agree on two shapes, or its opening text says where they differ. O27 (the owner, Dec 30).
- 2026-12-30, orchestrator: assignee set to 'coder-86' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
