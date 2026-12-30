# The orchestrator, the audit of Dec 30: from QA of batch I

## The documents check's reader-stops test holds on a machine that sets PYTHONUNBUFFERED
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: QA of DOC-026 at `a02565ae` (its line in that ticket's Log, Dec 30): with `PYTHONUNBUFFERED=1`, which the cloud machine sets, `test_a_reader_that_stops_early` of `tests/tools_check.py` still passes with `flush=True` taken out of `tests/docs_check.py`; without the variable it fails, as it should
paths: tests/tools_check.py
tests: python3 tests/tools_check.py DocumentsSince; python3 tests/tools_check.py

### What
`tests/docs_check.py --since` ends with exit 0 and no traceback when its reader stops early (DOC-026); a final
flush makes that so. The test that holds it hands the machine's own environment to the script. Where the
machine sets `PYTHONUNBUFFERED`, the one-line case never reaches the flush, so the test passes whether the
flush is there or not. The behaviour is right; the test cannot see it break on such a machine.

### Expected outcome
The test fails without the flush on every machine, whatever the machine's environment says about buffering.

### Proposed change
The test's run of the script takes `PYTHONUNBUFFERED` out of the environment it hands on (and runs the case
once with the variable set, where the script must also end with 0). Nothing else changes: no expectation is
loosened, no test is removed, the script is not touched.

### Accepted when
- With `flush=True` taken out of a scratch copy of `tests/docs_check.py`, the test fails with the variable set
  in the machine's environment and without it; with the script as it is, it passes both ways.
- `python3 tests/tools_check.py`: the same tests as before pass; none is removed or skipped anew.
