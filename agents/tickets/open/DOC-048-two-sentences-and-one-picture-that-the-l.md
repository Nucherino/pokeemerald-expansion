---
id: DOC-048
team: docs
owner_team: documentation
title: Two sentences and one picture that the last readers found incomplete
status: testing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: what the last look and QA of the documents left
evidence: The second look and QA of DOC-046 and DOC-036 (Dec 31; their lines in those tickets' Logs), three should-fix points. `docs/ops/reference/approvals.md`, the row "Change a stored file or one of the simulator's hashed files": it says "that is the owner" only of a stored file, while `tests/evidence_check.py` holds the five hashed files (`FILES`) by the same list `ALLOWED` and `docs/WORKFLOWS.md`, "Jobs and locks", names them among what stays closed. `docs/ops/diagrams/3-who-may-start-what.md`, the paragraph "Today": it puts a players' job's dated yes in the authorized jobs file only, while the same page says lower down that the queue holds such a job without a dated yes in its queue entry (`agents/orchestrator/scheduler.py`, `held()`). `docs/ARCHITECTURE.md`, the picture "How a change travels": its list of what the owner decides leaves out new maps (`CLAUDE.md`, "Who decides", names them since Dec 31), and it shows no reviewer and no QA between the coder and the orchestrator.
depends_on: -
paths: docs/ops/reference/approvals.md, docs/ops/diagrams/3-who-may-start-what.md, docs/ARCHITECTURE.md
assignee: orchestrator
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/results/audit-dec30/tools/sets_check.py
tokens: 0
---

## What
Three places in the documents say less than the repository does. None makes a rule looser: each is said in full
elsewhere. A reader who meets only that place could still take the wrong thing from it.

## Expected outcome
The approvals row says of both kinds of file that the owner decides. The picture's paragraph names both places
of a queued players' job's yes. The architecture picture names new maps, and shows the reviewer and QA.

## Proposed change
One clause in the approvals row; one clause in the paragraph "Today" under the third picture of the engineer's
set (its Mermaid block is not touched); in `docs/ARCHITECTURE.md` one label of the picture gains "new maps" and
one box is added between the coder and the orchestrator.

## Accepted when
- The three places read as said, and each new sentence is true to the script or the rule it names.
- The picture of `docs/ARCHITECTURE.md` still draws.
- `python3 tests/docs_check.py` finds 0 missing paths and 0 stale commands, and the check of the two sets finds
  no link from one set into the other.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bl.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of documents that changes no rule (the owner's O29): three places say less than the repository does
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. three small corrections written by the orchestrator itself at the audit's end; a reviewer and QA read them like any builder's
- 2026-12-31, orchestrator: implementing to testing. written by the orchestrator in 955e37da; the documents' checks pass, and the changed picture draws
