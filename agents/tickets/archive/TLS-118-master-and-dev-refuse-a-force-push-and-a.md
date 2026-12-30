---
id: TLS-118
team: tools
owner_team: engineering
title: master and dev refuse a force-push and a deletion on GitHub (decision D3, first part)
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Best for us: no-force, no-delete. Protect both branches against force-push and deletion today. Works without Actions and does not block our fast-forward pushes. The required check is added to master later, once a GitHub run has been seen green.
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/audit-dec30/ledger.md, section 1 (no protection, no rulesets) and section 9 (the API refuses the session)
depends_on: -
paths: agents/results/audit-dec30/evidence/branch-ruleset.json
assignee: owner
reviewer: orchestrator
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
2026-12-30: complete. the owner made the ruleset on GitHub (Dec 30, 03:49 UTC); the orchestrator read it back and stored the answer; QA read it again from GitHub and found it equal to the stored file. Deletion and force-push of master and dev are refused for everyone; no check of GitHub's is asked for (the owner's choice O3)

## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: no-force, no-delete. Protect both branches against force-push and deletion today. Works without Actions and does not block our fast-forward pushes. The required check is added to master later, once a GitHub run has been seen green."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: approved to blocked. the session's GitHub access may not write branch rules (HTTP 403 from the proxy on the rulesets call and on the branch protection call, Dec 30 03:35 UTC): the owner sets the ruleset by hand, ledger section 9
- 2026-12-30, orchestrator: correction of the line above: the two refused calls were made at about 03:20 UTC on Dec 30, not 03:35
- 2026-12-30, orchestrator: blocked to approved. the owner set the ruleset by hand at 03:49 UTC on Dec 30 (the owner's answer: 'Best practice: now')
- 2026-12-30, orchestrator: assignee set to 'owner' (it was '-').
- 2026-12-30, orchestrator: the owner made the ruleset 'ProtectionRules' on GitHub by hand (created 03:49 UTC, Dec 30): active; branches master, dev and the default branch; rules deletion and non_fast_forward; no bypass. Read back by the orchestrator through the API for the ruleset and for each branch: agents/results/audit-dec30/evidence/branch-ruleset.json
- 2026-12-30, orchestrator: reviewer set to 'orchestrator' (it was '-').
- 2026-12-30, orchestrator: paths set to 'agents/results/audit-dec30/evidence/branch-ruleset.json' (it was 'agents/results/audit-dec30/').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'orchestrator' (it was 'orchestrator').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA: READY. The ruleset read again from GitHub, read only: one ruleset, active, on the default branch, dev and master; rules deletion and non_fast_forward; no bypass actors; both branches list both rules. The stored file against the live answer: 9 keys compared, none differs. No write was tried. Should fix (done in the next commit): docs/HANDOFF.md and the opening of 'The checks on GitHub' in docs/WORKFLOWS.md still said the branches are unprotected and master closed. Note: the handoff says the owner means to delete every branch but master; dev cannot be deleted while the rule stands
- 2026-12-30, orchestrator: review to complete. the owner made the ruleset on GitHub (Dec 30, 03:49 UTC); the orchestrator read it back and stored the answer; QA read it again from GitHub and found it equal to the stored file. Deletion and force-push of master and dev are refused for everyone; no check of GitHub's is asked for (the owner's choice O3)
