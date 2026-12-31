---
id: TLS-272
team: tools
owner_team: engineering
title: The evidence check holds the audit's five working pages still, now that the audit has ended
status: rejected
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the evidence check's lines for the audit's own pages
evidence: `tests/evidence_check.py`, the list `ALLOWED`: five pages of `agents/results/audit-dec30/` (`ledger.md`, `plan.md`, `registry.md`, `risks.md`, `baseline/tests.md`) may differ from what `dev` holds, under the comment "These lines go when that audit ends"; `tests/tools_check.py` holds the list in a test. Seen on Dec 31 by the writer of DOC-046 and named again by that ticket's reviewer.
depends_on: -
paths: tests/evidence_check.py, tests/tools_check.py
assignee: -
reviewer: -
tests: python3 tests/evidence_check.py; python3 tests/tools_check.py
tokens: 0
---

## What
While the audit of Dec 30 and 31 ran, its five working pages had to change although `dev` already held them,
so the evidence check was told to let them differ. The comment above those lines says that they go when the
audit ends. They are still there: a later session could change the audit's ledger, plan, registry, risk
register or page of tests, and the check would say nothing.

## Expected outcome
The five pages are held like every other stored file: a change of one of them fails the evidence check unless
a new dated line allows it.

## Proposed change
Take the five entries and their comment out of `ALLOWED`, and out of the test that holds the list. It changes
a check script: the owner's yes first (`CLAUDE.md`, "Who decides"), and the push needs a second party's word
(guard `check-scripts`). Build it only once the audit's last correction of those pages is on `dev`.

## Accepted when
- `python3 tests/evidence_check.py` passes on `dev` after the change, and fails in a made-up clone in which
  one of the five pages differs from what `dev` holds.
- No other entry of `ALLOWED` changed.
- The test of the list in `tests/tools_check.py` names the entries that are left, and fails with the old list.

## Decided
2026-12-31: rejected. the same change as the first half of TLS-250, which was filed first (found by a reviewer on Dec 31); TLS-250 now needs the owner, and point 66 names it


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bk.md.
- 2026-12-31, orchestrator: proposed to rejected. the same change as the first half of TLS-250, which was filed first (found by a reviewer on Dec 31); TLS-250 now needs the owner, and point 66 names it
