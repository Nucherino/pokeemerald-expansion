---
id: TLS-305
team: tools
owner_team: engineering
title: The reach test counts a sold held item on a trade evolution as a way
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: balance.reviewer
evidence: -
depends_on: -
paths: -
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
tests/unit/monotype.c, CountStuckEvolutions: an EVO_TRADE way with a held item counts as met when the item is sold, although no trade is possible in this game. A pick whose only way is to trade holding an item would pass wrongly. The reviewer of BAL-037 saw no such pick and did not scan for one.

## Expected outcome


## Proposed change


## Accepted when


## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
