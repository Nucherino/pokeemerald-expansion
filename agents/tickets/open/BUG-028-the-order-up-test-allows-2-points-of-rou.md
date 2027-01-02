---
id: BUG-028
team: bugs
owner_team: engineering
title: The Order Up test allows 2 points of rounding since Dondozo's retype; make it exact again
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: qa-release
evidence: agents/results/checks/a621e72104afeecbbf51172db99c3202a6ca7391/guard-unit-tests.json
depends_on: -
paths: tests/unit/battle/move_effect_secondary/order_up.c
assignee: coder-50
reviewer: -
tests: make check -j4 TESTS="Order Up"
tokens: 0
---

## What
tests/unit/battle/move_effect_secondary/order_up.c compared the boosted damage with 1.3 times the plain damage to 1 point (EXPECT_MUL_EQ). BAL-040 made Dondozo Water/Dragon, so Order Up gets the same-type bonus and rounds once more; the test now allows 2 points either way. The second party of the fifteenth landing gave its word and named it as the one widened expectation of the batch.

## Expected outcome


## Proposed change
The test states the exact damage again: either the expected figure worked out with the same steps of rounding as the game, or an attacker set up so that the same-type bonus does not enter (no other species learns Order Up, so by the first way unless a cleaner one is found). No tolerance wider than the base test's.

## Accepted when
The test passes with the base's tolerance or an exact figure, and fails if Sheer Force's 1.3 is changed to 1.2 or 1.4.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'tests/unit/battle/move_effect_secondary/order_up.c' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make check -j4 TESTS="Order Up"' (it was '-').
- 2027-01-02, the orchestrator: discovered to analyzed.
- 2027-01-02, the orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: proposed to approved. Makes a test stricter; no rule changes (the owner's standing yes of Jan 1, 2027 for tickets that make a check stricter)
- 2027-01-02, the orchestrator: assignee set to 'coder-50' (it was '-').
- 2027-01-02, the orchestrator: approved to implementing.
