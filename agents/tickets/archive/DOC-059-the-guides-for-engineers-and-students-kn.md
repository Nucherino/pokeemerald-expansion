---
id: DOC-059
team: docs
owner_team: engineering
title: The guides for engineers and students know today's tools
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: Two documents of the audit's second close-out (Dec 31, 2026)
evidence: agents/tickets/archive/TLS-130-a-players-job-runs-no-more-emulators-tha.md
depends_on: -
paths: docs/ops/diagrams/3-who-may-start-what.md, docs/ops/README.md, docs/ops/how-to/08-stage-a-zero-cost-change.md, docs/ops/reference/teams.md, docs/ops/reference/unsafe-paths.md, docs/learn/README.md, docs/learn/explanation/3-machines-that-fail.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/learn/diagrams/4-locks-and-failures.md, agents/results/audit-dec30/risks.md
assignee: doc-keeper
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
Since the morning of Dec 31 a players' job counts its emulators rightly (TLS-130), the trial's launcher refuses what
it cannot tie to the job's commit, and five map and level tools exist. Two pages of `docs/ops/` still call TLS-130
open, and neither set of guides names the map tools.

## Expected outcome
A reader of either set is told what is so on Dec 31, 2026, 19:00 UTC.

## Proposed change
One pass of the documents' keeper over both sets, against today's changes, that corrects what is stale and adds a
pointer to the new tools where a reader looks for them.

## Accepted when
- No page of the two sets says something about the tools changed on Dec 31 that the code does not do.
- A reviewer who did not write the change has read every changed sentence against the code.

## Decided
2026-12-31: complete. a ticket of documents closes on the reviewer's word


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-g.md.
- 2026-12-31, orchestrator: evidence set to 'agents/tickets/archive/TLS-130-a-players-job-runs-no-more-emulators-tha.md' (it was 'agents/tickets/archive/TLS-130-the-players-kinds-count-too-few-emulator.md').
- 2026-12-31, orchestrator: proposed to approved. a ticket of documents that changes no rule; the owner's word of Dec 31, 12:12 UTC asks for these files
- 2026-12-31, orchestrator: assignee set to 'doc-keeper' (it was '-').
- 2026-12-31, orchestrator: paths set to 'docs/ops/diagrams/3-who-may-start-what.md, docs/ops/README.md, docs/ops/how-to/08-stage-a-zero-cost-change.md, docs/ops/reference/teams.md, docs/ops/reference/unsafe-paths.md, docs/learn/README.md, docs/learn/explanation/3-machines-that-fail.md, agents/results/audit-dec30/risks.md' (it was 'docs/ops/diagrams/3-who-may-start-what.md, docs/ops/reference/unsafe-paths.md, docs/ops/README.md, docs/learn/README.md').
- 2026-12-31, orchestrator: approved to implementing. the documents' keeper wrote it in a worktree of its own
- 2026-12-31, orchestrator: paths set to 'docs/ops/diagrams/3-who-may-start-what.md, docs/ops/README.md, docs/ops/how-to/08-stage-a-zero-cost-change.md, docs/ops/reference/teams.md, docs/ops/reference/unsafe-paths.md, docs/learn/README.md, docs/learn/explanation/3-machines-that-fail.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/learn/diagrams/4-locks-and-failures.md, agents/results/audit-dec30/risks.md' (it was 'docs/ops/diagrams/3-who-may-start-what.md, docs/ops/README.md, docs/ops/how-to/08-stage-a-zero-cost-change.md, docs/ops/reference/teams.md, docs/ops/reference/unsafe-paths.md, docs/learn/README.md, docs/learn/explanation/3-machines-that-fail.md, agents/results/audit-dec30/risks.md').
- 2026-12-31, orchestrator: implementing to testing. written in a worktree; the documents' checks pass
- 2026-12-31, code-reviewer: First look, verdict fix: every added or changed sentence holds against the code; both checks pass. One fix: rows 9 and 15 of the unsafe-paths page still call TLS-128 not built. Correct them in risks.md with row 14 and regenerate.
- 2026-12-31, code-reviewer: verdict accept for commit b445efbdb643790ff320ff2438f2dab5cc2320e1: Second look: the four additions agree with the code, the tickets and the trial's record; the reference check passes, and the one missing path is the trial's README, which already lies in the main checkout.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch
- 2026-12-31, orchestrator: review to complete. a ticket of documents closes on the reviewer's word
