---
id: TLS-210
team: tools
owner_team: engineering
title: A check record that is not UTF-8 ends the gate with a traceback and not with a reason
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from QA of TLS-177 (two notes older than that ticket)
evidence: QA of TLS-177 at `a02565ae` (its report of Dec 30; the note is in that ticket's Log): in a made-up repository a committed `lint.json` of the bytes 00 ff fe 01 made `pre_push.py --gate`, old script and new, end with exit 1 and a `UnicodeDecodeError` traceback, without a `no push` line
depends_on: -
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/reference.py, docs/ops/reference/push-gate-checks.md
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_pre_push test_reference; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The push gate reads each check's committed record. A record whose bytes are not UTF-8 text makes the gate
end with a Python traceback. The push is still refused, so nothing gets through; the reader is left without
the gate's own sentence that names the record to put right.

## Expected outcome
A record that cannot be read as text is one more reason of the gate, said in the gate's own words with the
record's path, and the push is refused as it is today.

## Proposed change
Where the gate reads a committed record, bytes that are not UTF-8 count as a record that cannot be read
(the reason the gate already gives for a record that is not JSON). No record that passes today is refused,
and no refusal of today is loosened. If the change touches a function whose fingerprint `reference.py`
keeps, that script and its page are changed with it.

## Accepted when
- A new test in `test_pre_push.py`, failing without the change: a made-up repository with a committed record
  of bytes that are not UTF-8: `--gate` ends with 1, prints the `no push` line with a reason that names the
  record, and no traceback.
- Every other test of the gate passes unchanged.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-an.md.
