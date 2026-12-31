---
id: TLS-288
team: tools
owner_team: engineering
title: The map table counts people and things apart
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, from the builder of TLS-130 and from QA of TLS-267
evidence: agents/orchestrator/map_table.py, the column `people` and the blue squares of --with-events; MossdeepCity_Gym reads 36 people, 21 of them statues
depends_on: -
paths: agents/orchestrator/map_table.py, agents/orchestrator/tests/test_map_table.py, agents/orchestrator/map_check.py
assignee: -
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests -p "test_map_*.py"
tokens: 0
---

## What
Everything that stands on a map and is neither an item ball nor one of four obstacles counts as a person, so statues, ships, boats,
trucks, moving boxes and cable cars do too: 46 of them over all maps. Who reads the column to see how lively a place is reads too much.

## Expected outcome
A reader of the table sees how many people a place has.

## Proposed change
Things (statues, ships, boats, trucks, boxes, cable cars, fossils, a bag) get a column of their own, or are named in the file's opening
text and left out of `people`; the picture marks them like the obstacles. The map check, which reads the same list, says "person" only
of a person.

## Accepted when
- MossdeepCity_Gym reads 15 people.
- No other column changes for any of the 519 maps.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-e.md.
