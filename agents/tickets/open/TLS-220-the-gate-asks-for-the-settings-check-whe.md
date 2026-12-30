---
id: TLS-220
team: tools
owner_team: engineering
title: The gate asks for the settings check when a link named like a settings folder changes
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the owner's answers of 19:29 to 20:21 UTC and from one review
evidence: TLS-193's Log (the second reviewer's note at c80a2928): since TLS-193 the settings check faults a tracked link in or in place of any `.claude` folder, and the routing table (`agents/config/test-routing.yaml`) asks for that check for a path below such a folder, not for a path that IS named `.claude`: a push that adds a link `app/.claude` is routed by the rule for `app/**`, which does not ask for the settings check
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The settings check can find a link put in the place of a settings folder, and the gate does not ask for the
check when such a link is all a push adds. The fault would be found at the next push that touches a settings
file or a script, not at the one that brought it.

## Expected outcome
A push that adds, changes or removes a path named `.claude`, in any spelling of its letters' case and
anywhere in the tree, asks for the settings check.

## Proposed change
`agents/config/test-routing.yaml`: the rule that asks for the settings check for what lies below a `.claude`
folder also names the path itself, in the spellings the table already writes out. A test in
`test_routing.py` that fails on the table before.
It changes the push gate's table: the owner's yes.

## Accepted when
- Old table against new over every tracked file and made-up paths: nothing asks for less; exactly the paths
  named `.claude` ask for the settings check more.
- The new test fails on the table before; the generated page follows.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aq.md.
- 2026-12-30, orchestrator: Stays proposed: it changes the push gate's table, so it waits for the owner (their rule of Dec 30, 16:25 UTC: the orchestrator approves a follow-up only when it changes no rule). It goes onto the owner's page with three options.
