# The orchestrator, the audit of Dec 31: the prompt holds back the follow-ups that wait for the owner

## The next session's prompt names the follow-up tickets that wait for the owner's answer
team: docs
owner_team: documentation
priority: normal
size: small
seen: 1
needs_owner: no
evidence: The second and the third look at `agents/results/audit-dec30/owner-questions-4.md` (Dec 31; a reviewer that wrote none of it): a must-fix outside that page. `docs/NEXT_SESSION.md`, opening question 2, says of the approved tickets only that the handoff lists them, while ten of them wait for the owner's answer to point 70 of that page and eleven proposed ones for the answer to point 69.
paths: docs/NEXT_SESSION.md
tests: python3 tests/docs_check.py

### What
The page of the owner's open points holds 21 follow-up tickets that the owner's rule of Dec 30 (O29) says are
asked first. The prompt for the next session does not say so: a session that follows it could build the ten
approved ones before the owner has answered.

### Expected outcome
Opening question 2 of the prompt says that the ten approved tickets of point 70 are not built, and the proposed
tickets of point 69 not approved, before the owner's answer. No rule of the owner's draft is weaker.

### Proposed change
One sentence in opening question 2 of `docs/NEXT_SESSION.md`. The handoff's list is written under the audit's
records ticket (DOC-008).

### Accepted when
- The sentence is true to `agents/results/audit-dec30/owner-questions-4.md`, points 69 and 70, and to the
  handoff's list.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.
