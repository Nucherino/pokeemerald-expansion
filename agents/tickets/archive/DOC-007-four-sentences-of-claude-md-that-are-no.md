---
id: DOC-007
team: docs
owner_team: documentation
title: Four sentences of CLAUDE.md that are no longer true
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. the owner approved the four sentences as shown (Dec 30); written by the orchestrator, accepted by a code-reviewer that did not write them, found ready by QA. The second diff of CLAUDE.md, at the end of the audit, is a new ticket

## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best practice: now and at the end. Correct the four sentences today and update once more when the audit ends. Each diff is shown to you before it is committed."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: the owner saw the four sentences as old and new text and answered 'Commit as shown (Recommended)' (Dec 30, about 03:47 UTC; ledger, section 4, O17). The four are changed in CLAUDE.md; python3 tests/docs_check.py passes
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, code-reviewer: review of commit 1763becc: ACCEPT. Exactly four sentences of CLAUDE.md changed (the agents/ row, rule 1, players, coders) and each is true of the repository at bd2722c6: the hook .githooks/pre-push calls pre_push.py --gate for dev and master; docs/WORKFLOWS.md and docs/HANDOFF.md say GitHub's checks are off; agents/teams/README.md item 5 says every game starts at the beginning; ticket.py refuses a second ticket being built on a shared path. tests/docs_check.py passes. Notes outside the ticket: docs/WORKFLOWS.md 'The checks on GitHub' and agents/teams/README.md step 6 still say master is closed; the push gate holds only in a checkout with the hook installed (TLS-116); the orchestrator also writes routine script work (teams guide line 101)
- 2026-12-30, qa-release: QA: READY. The diff of 1763becc holds exactly the four approved changes, word for word, and each is true of the repository (the hook gates dev and master; the teams guide's rule 5 and its coder rule; ticket.py refuses or flags a shared path). docs_check passes. Two qualifications, both known: the gate runs only in a checkout where the hook is installed (TLS-116), and 'at most three' is a rule the ticket tool does not enforce
- 2026-12-30, orchestrator: review to complete. the owner approved the four sentences as shown (Dec 30); written by the orchestrator, accepted by a code-reviewer that did not write them, found ready by QA. The second diff of CLAUDE.md, at the end of the audit, is a new ticket
