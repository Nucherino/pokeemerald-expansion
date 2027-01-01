---
id: BAL-047
team: balance
owner_team: balance
title: Milcery, a Fairy exchange pick, cannot evolve: no Sweet can be had
status: discovered
resume: -
priority: normal
needs_owner: yes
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
Alcremie needs one of seven Sweets, and no shop, map or script gives one. BAL-037's test (tests/unit/monotype.c, sNoShopEvoItems) excepts the seven Sweets under a comment that says this is not another way. Closing it changes Fairy (a Sweet sold or given, or Milcery replaced), so it is the owner's; whoever fixes it removes the seven entries from the test's list. Found at the review of BAL-037.

## Expected outcome


## Proposed change


## Accepted when


## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
