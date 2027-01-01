---
id: TLS-210
team: tools
owner_team: engineering
title: A check record that is not UTF-8 ends the gate with a traceback and not with a reason
status: implementing
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-31: Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from QA of TLS-177 (two notes older than that ticket)
evidence: QA of TLS-177 at `a02565ae` (its report of Dec 30; the note is in that ticket's Log): in a made-up repository a committed `lint.json` of the bytes 00 ff fe 01 made `pre_push.py --gate`, old script and new, end with exit 1 and a `UnicodeDecodeError` traceback, without a `no push` line
depends_on: -
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/reference.py, docs/ops/reference/push-gate-checks.md
assignee: coder-25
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
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: needs_owner is now yes: this ticket is in point 69 of agents/results/audit-dec30/owner-questions-4.md. On Dec 31 two reviewers that had approved none of the audit's follow-ups held them against the owner's rule of Dec 30 (the ledger, O29: a follow-up that brings a new fault of a check, a new guarded file or a new refusal of a tool is asked first). They found that this one changes a check, the push gate or a refusal, or could not rule it out. It is approved only on the owner's recorded yes.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:26 UTC
- 2027-01-01, the orchestrator: assignee set to 'coder-25' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
