---
id: DOC-066
team: docs
owner_team: documentation
title: Three pages say a holder that is only outlived is stopped or reported in a way the lock script no longer does
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: qa-release
evidence: -
depends_on: -
paths: -
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
Found by the machine's reviewer of TLS-248 and confirmed by QA of the batch on Jan 1, 2027: after TLS-248, docs/ops/reference/lock-states.md lines 39 to 40, docs/ops/how-to/11-triage-a-failed-lock.md lines 90 and 178, and docs/WORKFLOWS.md lines 894 to 900 are untrue for a holder of which only programs are left that outlived the first program of a session: the script now says that nothing was tried, and why. QA's report (agents/work/ideas-1/reviews/qa-batch13.md) quotes each sentence.

## Expected outcome


## Proposed change


## Accepted when


## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
