---
id: TLS-288
team: tools
owner_team: engineering
title: The map table counts people and things apart
status: complete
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
assignee: coder
reviewer: code-reviewer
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
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-e.md.
- 2026-12-31, orchestrator: proposed to approved. a tool fix that changes no rule; the leads of the next round read this column
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. small; before the trial starts
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 64bfac61801320a41b1dba10550bc93af6a1b54c: TLS-288 second look: decoration slots count and draw as neither; only people changed since the first version (360 fewer, 26 maps); 2,161 people, 55 things; no living being in THINGS; new test fails without is_slot; 45 tests, docs and reference checks pass.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. The first look said fix: 360 empty decoration slots on 26 maps still counted as people. The builder put that right in the same worktree, and the reviewer read it again. The merge brings the three sentences of the documents and the word 'things' in the two lists the reviewer named. One note stays open: map_check.py keeps its own test for a decoration slot, which agrees with map_table.py's.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 64bfac61801320a41b1dba10550bc93af6a1b54c: QA for closing commit 64bfac61801320a41b1dba10550bc93af6a1b54c: ready. All 519 maps compared: every other column byte for byte; Mossdeep Gym 15 people, 21 things; 2,161 people, 55 things, 360 decoration slots on 26 maps. No being among things, no thing among people. 45 map tests and the document checks pass.
- 2026-12-31, orchestrator: The line above: QA's own words. QA worked at 25a8425f, which holds this commit and no later change of its files. Its notes: people still holds script-filled places (Union Room, contest halls); map_check.py keeps its own test for a decoration slot beside map_table.py's, and the two agree today.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
