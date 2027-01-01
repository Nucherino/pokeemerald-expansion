---
id: TLS-210
team: tools
owner_team: engineering
title: A check record that is not UTF-8 ends the gate with a traceback and not with a reason
status: complete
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
reviewer: merge.reviewer-2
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
2027-01-01: complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578); a merge reviewer accepted the files as landed.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-an.md.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: needs_owner is now yes: this ticket is in point 69 of agents/results/audit-dec30/owner-questions-4.md. On Dec 31 two reviewers that had approved none of the audit's follow-ups held them against the owner's rule of Dec 30 (the ledger, O29: a follow-up that brings a new fault of a check, a new guarded file or a new refusal of a tool is asked first). They found that this one changes a check, the push gate or a refusal, or could not rule it out. It is approved only on the owner's recorded yes.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:26 UTC
- 2027-01-01, the orchestrator: assignee set to 'coder-25' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-25: Built on a machine of its own (branch claude/build-slot-7, 758884cb, 8 minutes): a committed record whose bytes are not UTF-8 refuses the push with a 'no push' line that names the file, in both places where the gate reads a committed record (a check's record and a guard's word). Two new tests fail on a traceback without the change. Not fixed: a how-to page outside the paths (docs/ops/how-to/16-investigate-a-check-script-change.md, about lines 180 to 184); a committed routing table or settings file that is not UTF-8 can probably still end in a traceback (read, not run).
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-11' (it was '-').
- 2027-01-01, tools.reviewer-11: verdict accept for commit 758884cb1bb7274aa69f53623c21ee7e6a920628: The machine's reviewer: accept after 0 fix rounds.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit c4a0bdafc6187481db99e85b4256476ae548e1f9: QA of the tools batch at c4a0bdaf: ready. With the old script the three new test cases fail. Paper: agents/work/ideas-1/reviews/qa-tools14.md.
- 2027-01-01, the orchestrator: reviewer set to 'merge.reviewer-2' (it was 'tools.reviewer-11').
- 2027-01-01, merge.reviewer-2: verdict accept for commit 43d8257825d906d256441af4d8f8cdb5a25e0c16: Merge review at 43d82578: accept. Only reference.py differs from the reviewed commit: TLS-229's unyes fingerprint and sentence. The other three files are identical, both new tests included.
- 2027-01-01, the orchestrator: review to complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578); a merge reviewer accepted the files as landed.
