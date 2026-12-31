---
id: TLS-284
team: tools
owner_team: engineering
title: A map's doors, edges and paths are checked without playing it
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: what the first audits of the idea round showed the next session would lack
evidence: agents/work/ideas-1/audit/tools-making-a-chapter.md, section (b): "No check looks for a warp to nowhere, a wall that can be walked through, or a spot that cannot be reached. The story check would find it only on a path it walks"; its own scratch script compared 519 maps in seconds
depends_on: -
paths: agents/orchestrator/map_check.py, agents/orchestrator/tests/test_map_check.py
assignee: coder
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests -p test_map_check.py
tokens: 0
---

## What
A new or changed map can hold a door to nowhere, a person inside a wall, an item nobody can reach or an edge that does not fit its
neighbour, and the first to notice is a player.

## Expected outcome
One command says so in seconds, for one map or for all, before anything is built or played.

## Proposed change
One new script that only reads: for each named map (or all of them) it says which doors lead to a map or a door that does not exist or
stand on a tile that is no door, which connections are not returned by the neighbour or do not fit its size, which people, items, signs and
triggers stand outside the map or, for people and items, on a wall, and which doors, items and edges cannot be reached on foot from any
other door or edge of the map (ledges, water, Cut trees, rocks and bridges counted as passable once the player has the field move, and
named as such). It knows the base game's own oddities on the day it is written as a list with a reason each, so that only new ones are said.
It is not one of the push gate's checks.

## Accepted when
- Made-up maps for each kind of fault are named, and a clean one is not (tests with made-up files).
- Over the game's 519 maps it ends in under a minute, and each line it says is either on its list with a reason or shown to be a real fault
  in the builder's report.
- `git status --short` shows nothing new after a run.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-c.md.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: proposed to approved. approved by the orchestrator: a script that only reads (or a page), no rule, check or gate changes; within the owner's request of Dec 31, 12:12 UTC, for items that let the next session begin with the game
- 2026-12-31, orchestrator: approved to implementing. built now
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 0886b39140bd91f3dd112a82583a1c595d4415d2: Broken destinations at listed doors are now named, a cut route shows its groups to whoever names it, and water is mounted from elevation 3 only. 519 maps: 0 faults, 64 known. One minor test gap remains.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. Its first verdict was fix: a listed door also hid a new wrong destination at the same place (five doors pointed at no map ended with 0 faults). The builder let each listed oddity excuse one named fault only, and added the line that says into how many parts a map's ways in fall. The gap left: no test holds the step from water onto a shore.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 0886b39140bd91f3dd112a82583a1c595d4415d2: Ready at e34db986: 519 maps in 10 s, 0 faults, 64 listed oddities; broken doors, edges and a wall across the only way were each named in my copies; 22 tests pass. One test gap: water onto shore.
- 2026-12-31, orchestrator: The line above: QA's own words. QA looked at e34db986, where this ticket's two files are as at the closing commit (`git diff` between the two: empty). Its note stays open: no test holds the step from water onto a shore.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
