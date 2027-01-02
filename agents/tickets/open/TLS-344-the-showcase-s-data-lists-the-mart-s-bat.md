---
id: TLS-344
team: tools
owner_team: engineering
title: The showcase's data lists the Mart's battle items as evolution items at 0 Badges
status: analyzed
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: BAL-053's review (balance.reviewer-44, Jan 2): showcase/showcase_data.py:211 takes every item after ITEM_TM100 in app/data/scripts/tm_shop.inc as an evolution item and reads its Badge count from GetEvoItemShopBadges; with BAL-053's six battle items in the list its own parsing gives all six under evolution items at 0 Badges
depends_on: BAL-053
paths: showcase/showcase_data.py, showcase/data.js, showcase/index.html, tests/tools_check.py, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What


## Expected outcome


## Proposed change


## Accepted when
On BAL-053's tree the script's output names the six battle items with 7, 9, 11, 13, 14, 14 and no battle item among the evolution items; on today's tree (without BAL-053) its output is unchanged byte for byte; an unknown item in the list stops the script with its name; a test in the tools' tests (or the script's own check) fails without the change; showcase/data.js regenerated; docs/WORKFLOWS.md's Showcase part says it if the data's shape changes.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'showcase/showcase_data.py, showcase/data.js, showcase/index.html, tests/tools_check.py, docs/WORKFLOWS.md' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'BAL-053' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
