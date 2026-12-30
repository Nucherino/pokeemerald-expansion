---
id: DOC-007
team: docs
owner_team: documentation
title: Four sentences of CLAUDE.md that are no longer true
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Best practice: now and at the end. Correct the four sentences today and update once more when the audit ends. Each diff is shown to you before it is committed.
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/implementation-status.md, section 7; agents/results/audit-dec30/ledger.md, section 4, O11
depends_on: -
paths: CLAUDE.md
assignee: orchestrator
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
Four statements in `CLAUDE.md` are not true any more: the checks on GitHub run on a push to `master` (they have
not run since Dec 25; the push gate on the pushing machine runs them); players start from saved games (they start
at the beginning); coders work side by side (only when their tickets' paths do not overlap); and the `agents/` row
does not name the orchestrator's scripts.

## Expected outcome
The four statements say what is true on Dec 30. Nothing else in the file changes. The diff is shown to the owner
before it is committed, and once more at the end of the audit.

## Proposed change


## Accepted when
`tests/docs_check.py` passes, and a reviewer that did not write the diff finds each changed sentence true against
the repository.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best practice: now and at the end. Correct the four sentences today and update once more when the audit ends. Each diff is shown to you before it is committed."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: the owner saw the four sentences as old and new text and answered 'Commit as shown (Recommended)' (Dec 30, about 03:47 UTC; ledger, section 4, O17). The four are changed in CLAUDE.md; python3 tests/docs_check.py passes
