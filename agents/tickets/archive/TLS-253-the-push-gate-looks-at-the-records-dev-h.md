---
id: TLS-253
team: tools
owner_team: engineering
title: The push gate looks at the records `dev` holds, not only at those of the checkout
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 31: the last follow-ups, from the reviews of TLS-218, TLS-219 and TLS-230, the writers and reviewers of DOC-018, and the audit's own way of working
evidence: two writers and a reviewer of DOC-018 (Dec 31; its Log; guide 10 of the operations set now states the limit as a rule): in `agents/orchestrator/pre_push.py`, `write_record` never writes over a record that HEAD holds but does not look at `origin/dev`, so a checkout that lacks dev's record commit writes a new record under the same name as dev's; `run` raises "run the build for this commit first (--only build)" also when only `dev` holds the commit's build record, where a build here can give another ROM than that record names; `passed_before` and `held()` look at HEAD alone. Read from the code by each of them, not tried with a push
depends_on: -
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, docs/ops/how-to/10-run-the-push-gate.md, docs/ops/how-to/12-triage-a-failed-push-gate.md, docs/WORKFLOWS.md
assignee: coder-33
reviewer: merge.reviewer-3
tests: cd agents/orchestrator/tests && python3 -m unittest test_pre_push test_routing; python3 agents/orchestrator/pre_push.py --list
tokens: 0
---

## What
A check's record is a file in the commit it speaks of. The gate protects the records its own checkout
holds. Records that only `dev` holds (a landing's records, when the working branch was not brought up to
date) are invisible to it: a second run writes a second record under the same name, and its advice to build
first is wrong where `dev` already holds the build's record. Today a guide tells the reader what to do by
hand, and one case has no defined way at all.

## Expected outcome
Where `dev` holds a record for the commit, the gate says so and does not write another under its name; its
advice names the case (bring the record from `dev`) and no longer tells the reader to build. The case guide
10 calls "no way is defined" gets a defined way.

## Proposed change
`agents/orchestrator/pre_push.py`: `write_record`, `passed_before` and `run` also read the records of
`refs/remotes/origin/dev` for the commit (as last fetched; no fetch by the script), with tests in a made-up
repository for each case. Guides 10 and 12 and the commands document replace the rule for the reader by what
the script now does.

## Accepted when
- In a made-up repository: with a record only on `dev`, a second run writes none under the same name and
  prints where the record is; with a build record only on `dev`, the refusal names that case.
- The new tests fail on the script before; every older test passes unchanged.
- A second party's word is recorded for the guard `gate` at the push.

## Decided
2027-01-02: complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bd.md.
- 2026-12-31, orchestrator: One more place for the writer of this ticket's documents (Dec 31, a reviewer of DOC-037): docs/ops/how-to/10-run-the-push-gate.md, step 4, 'It must show new files only (lines starting `??`)' lets a new record file through where `origin/dev` already holds another file of that name; the commands document says since DOC-037 that such a file is not committed but reported.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: needs_owner is now yes: this ticket is in point 69 of agents/results/audit-dec30/owner-questions-4.md. On Dec 31 two reviewers that had approved none of the audit's follow-ups held them against the owner's rule of Dec 30 (the ledger, O29: a follow-up that brings a new fault of a check, a new guarded file or a new refusal of a tool is asked first). They found that this one changes a check, the push gate or a refusal, or could not rule it out. It is approved only on the owner's recorded yes.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:26 UTC
- 2027-01-01, the orchestrator: assignee set to 'coder-33' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-33: Built on a machine (slot 7, from 62c5bd18, 23 minutes). A run of pre_push.py also reads origin/dev's records of the commit, as last fetched: a new record takes no name dev holds (numbered past dev's, with a line saying where dev's is); a pass that only dev holds is not run and one line says how to bring it (commit your own records, then git rebase origin/dev); a play check is refused with that advice when only dev holds the passing build record. The gate itself still judges the pushed commit alone. test_pre_push and test_routing 109 OK, test_gate_parts 16 OK, docs_check clean. Not run: the rest of the orchestrator's tests, a push against the real origin. The second party's words for the guards gate and test-folders are given at the push.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-17' (it was '-').
- 2027-01-01, tools.reviewer-17: verdict accept for commit dac1cea40d03f3d7c7656a2f5ade1038754bfec1: Review on the machine at 4db8ef9e: accept after one fix round. Must-fix, fixed: the advice to copy dev's records into a commit of one's own left a branch git refuses to push to dev (now: commit your own, then rebase). Open, not must-fix: 'commit your own records' is wrong for a record written before a fetch under a name dev holds (a conflict on the rebase, nothing lost); docs/WORKFLOWS.md and guide 10's Rollback lack the exception that dev holds a newer failure or skip of that name; guide 10 step 4's loop looks at untracked files only; where dev has moved on, the next run is for dev's newest commit and the script's line does not say so.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): ready. The batch's checks there: the orchestrator's tests 1100 OK, tools_check 275 OK, docs_check, reference pages, check_config and the ticket check clean.
- 2027-01-02, merge.reviewer-3: verdict accept for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: Merge review at f8ba2de1: whole; differences are TLS-312 and documents.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-3' (it was 'tools.reviewer-17').
- 2027-01-02, orchestrator: review to complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)
