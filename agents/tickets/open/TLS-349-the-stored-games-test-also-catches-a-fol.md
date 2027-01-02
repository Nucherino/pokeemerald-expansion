---
id: TLS-349
team: tools
owner_team: engineering
title: The stored games' test also catches a folder that carries another round's tag but is in no round's plan
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: TLS-347's review (second look)
depends_on: -
paths: agents/orchestrator/tests/test_aggregate.py
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
After TLS-347, agents/orchestrator/tests/test_aggregate.py checks that every entry under agents/saved_runs carries the tag of a round that has a record. A stray folder that ends in a known tag of another round (junk-p20) still passes; before TLS-347 the old line caught it (and wrongly failed on every later round).

## Expected outcome
A stored folder that no round's plan names fails a test, whatever its tag.

## Proposed change
One test more: for every round with a record, aggregate.games_of reports no 'stored, and not in the plan' fault on the repository's own tree.

## Accepted when
With a folder junk-p20 added in a temporary copy the new test fails and names it; on the repository's tree it passes; the file's other tests are unchanged.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/orchestrator/tests/test_aggregate.py' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool ticket that makes a test stricter: the orchestrator's to approve (the owner's standing yes of Jan 1).
