---
id: TLS-118
team: tools
owner_team: engineering
title: master and dev refuse a force-push and a deletion on GitHub (decision D3, first part)
status: blocked
resume: approved
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Best for us: no-force, no-delete. Protect both branches against force-push and deletion today. Works without Actions and does not block our fast-forward pushes. The required check is added to master later, once a GitHub run has been seen green.
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/audit-dec30/ledger.md, section 1 (no protection, no rulesets) and section 9 (the API refuses the session)
depends_on: -
paths: agents/results/audit-dec30/
assignee: -
reviewer: -
tests: gh api repos/OWNER/REPO/rulesets (read only)
tokens: 0
---

## What
Neither `master` nor `dev` is protected on GitHub: anyone who may push can rewrite or delete them. The owner
decided on Dec 30 to protect both against force-push and deletion. The session's GitHub access may not write
branch rules: both calls were refused.

## Expected outcome
A ruleset on GitHub for `master` and `dev` with "Restrict deletions" and "Block force pushes", no bypass.

## Proposed change


## Accepted when
The read-only call shows the ruleset, and the ledger records what it shows.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: no-force, no-delete. Protect both branches against force-push and deletion today. Works without Actions and does not block our fast-forward pushes. The required check is added to master later, once a GitHub run has been seen green."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: approved to blocked. the session's GitHub access may not write branch rules (HTTP 403 from the proxy on the rulesets call and on the branch protection call, Dec 30 03:35 UTC): the owner sets the ruleset by hand, ledger section 9
- 2026-12-30, orchestrator: correction of the line above: the two refused calls were made at about 03:20 UTC on Dec 30, not 03:35
