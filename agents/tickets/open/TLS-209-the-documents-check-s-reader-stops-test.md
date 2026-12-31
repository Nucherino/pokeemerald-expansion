---
id: TLS-209
team: tools
owner_team: engineering
title: The documents check's reader-stops test holds on a machine that sets PYTHONUNBUFFERED
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from QA of batch I
evidence: QA of DOC-026 at `a02565ae` (its line in that ticket's Log, Dec 30): with `PYTHONUNBUFFERED=1`, which the cloud machine sets, `test_a_reader_that_stops_early` of `tests/tools_check.py` still passes with `flush=True` taken out of `tests/docs_check.py`; without the variable it fails, as it should
depends_on: -
paths: tests/tools_check.py
assignee: coder-207
reviewer: -
tests: python3 tests/tools_check.py DocumentsSince; python3 tests/tools_check.py
tokens: 0
---

## What
`tests/docs_check.py --since` ends with exit 0 and no traceback when its reader stops early (DOC-026); a final
flush makes that so. The test that holds it hands the machine's own environment to the script. Where the
machine sets `PYTHONUNBUFFERED`, the one-line case never reaches the flush, so the test passes whether the
flush is there or not. The behaviour is right; the test cannot see it break on such a machine.

## Expected outcome
The test fails without the flush on every machine, whatever the machine's environment says about buffering.

## Proposed change
The test's run of the script takes `PYTHONUNBUFFERED` out of the environment it hands on (and runs the case
once with the variable set, where the script must also end with 0). Nothing else changes: no expectation is
loosened, no test is removed, the script is not touched.

## Accepted when
- With `flush=True` taken out of a scratch copy of `tests/docs_check.py`, the test fails with the variable set
  in the machine's environment and without it; with the script as it is, it passes both ways.
- `python3 tests/tools_check.py`: the same tests as before pass; none is removed or skipped anew.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-am.md.
- 2026-12-30, orchestrator: Filed from QA of DOC-026 (its should-fix, Dec 30). Approved by the orchestrator under the owner's answer of Dec 30, 16:25 UTC (the ledger, O29): it makes one test stronger and changes no rule, no script and no expectation of another test. The file is under the guards `check-scripts` and `test-folders`: the push that carries it needs a second party's word. Built in the line of the tickets that change the same file (TLS-195, TLS-197, TLS-153, TLS-161), one after another.
- 2026-12-30, the orchestrator: proposed to approved. a test made stronger, which a QA finding asks for; no rule, script or other expectation changes (O27, O29)
- 2026-12-31, orchestrator: assignee set to 'coder-207' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. one builder (coder-207) in a worktree of its own; its one path is no other ticket's that is being built (TLS-216, which changed the same file, is in review)
