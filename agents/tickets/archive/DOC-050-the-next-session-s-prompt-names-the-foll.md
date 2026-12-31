---
id: DOC-050
team: docs
owner_team: documentation
title: The next session's prompt names the follow-up tickets that wait for the owner's answer
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the prompt holds back the follow-ups that wait for the owner
evidence: The second and the third look at `agents/results/audit-dec30/owner-questions-4.md` (Dec 31; a reviewer that wrote none of it): a must-fix outside that page. `docs/NEXT_SESSION.md`, opening question 2, says of the approved tickets only that the handoff lists them, while ten of them wait for the owner's answer to point 70 of that page and eleven proposed ones for the answer to point 69.
depends_on: -
paths: docs/NEXT_SESSION.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The page of the owner's open points holds 21 follow-up tickets that the owner's rule of Dec 30 (O29) says are
asked first. The prompt for the next session does not say so: a session that follows it could build the ten
approved ones before the owner has answered.

## Expected outcome
Opening question 2 of the prompt says that the ten approved tickets of point 70 are not built, and the proposed
tickets of point 69 not approved, before the owner's answer. No rule of the owner's draft is weaker.

## Proposed change
One sentence in opening question 2 of `docs/NEXT_SESSION.md`. The handoff's list is written under the audit's
records ticket (DOC-008).

## Accepted when
- The sentence is true to `agents/results/audit-dec30/owner-questions-4.md`, points 69 and 70, and to the
  handoff's list.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-31: complete. The prompt's opening question 2 holds back the ten approved follow-ups of point 70 and the proposed ones of points 69 and 73 until the owner has answered; a reviewer that wrote none of it accepted the sentence at the candidate.


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bn.md.
- 2026-12-31, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: Approved by the orchestrator: it changes no rule, check or refusal; it makes the prompt say what the owner's page says (a must-fix of the reviewer that read that page on Dec 31).
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, code-reviewer: verdict accept for commit 85fe25cef90c1c7907a4e5af5cadaff47e3f366b: Review of DOC-050 at 85fe25ce: accept; true to points 69, 70 and 73 and the tickets (by script); no rule weaker than at 0b7e7bab; docs_check 0 missing, 0 stale.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review.
- 2026-12-31, orchestrator: The line above is the reviewer's own, from the last look at the landing's candidate (Dec 31; an agent that wrote none of it). Three earlier readings of the sentence at 0b7e7bab, by reviewers of the whole candidate, gave accept, then fix (for a line of the handoff outside this ticket, since corrected), then accept with one wording fault that erred on the strict side; the orchestrator then reworded the reason as that reviewer proposed and named point 73, and this last reviewer read the sentence as it stands. A document ticket: it closes on the reviewer's word; QA of the candidate read the same commit and found no must-fix.
- 2026-12-31, orchestrator: review to complete. The prompt's opening question 2 holds back the ten approved follow-ups of point 70 and the proposed ones of points 69 and 73 until the owner has answered; a reviewer that wrote none of it accepted the sentence at the candidate.
- 2026-12-31, qa-release: verdict ready for commit 8dde2a2b555943c02615cf47009c606e8c19eb6f: QA of DOC-050 at 8dde2a2b: ready; point 70: ten approved, held in each Log; 69 and 73: eleven and four proposed, needs_owner yes; the handoff names the ten; nothing unanswered may be built or approved; docs_check 0 missing, 0 stale.
- 2026-12-31, qa-release: QA on what it read: Read the ticket, docs/NEXT_SESSION.md question 2, points 69, 70, 73 and the handoff's list. Script over ticket files: TLS-221, 225, 231, 238, 239, 241, 242, 249, 270, 271 are approved, needs_owner no, each naming point 70 once; the 15 tickets of points 69 and 73 are proposed, needs_owner yes, owner_yes '-'. The ten are among the handoff's 26. git diff 85fe25ce HEAD on the prompt is empty. docs_check: 91 documents, 0 missing, 0 stale. Note: for the ten the hold is words only (Log, page, handoff, prompt); the ticket tool's needs_owner does not enforce it.
- 2026-12-31, orchestrator: The two lines above are QA's own, written after the ticket was closed on its reviewer's word, as a ticket of documents may be. The audit's report says that every change had QA, and on Dec 31 at 09:24 UTC the orchestrator saw that this one had none; the QA agent of the audit's end records, new to this ticket, read it at once and before anything of it reached dev.
