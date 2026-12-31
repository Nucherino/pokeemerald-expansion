---
id: TLS-283
team: tools
owner_team: engineering
title: A map can be sketched from a text plan with the game's own tiles
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: what the first audits of the idea round showed the next session would lack
evidence: agents/work/ideas-1/audit/tools-making-a-chapter.md, rank 2 ("No way to write or check a map") and section (b): a layout is binary, no sheet shows a tileset's tiles with their numbers, and Totem Den, the one new map so far, left no script behind; the owner's answer of Dec 31, 12:33 UTC: the three campaign directions are shown with a map sketch each
depends_on: -
paths: agents/orchestrator/map_sketch.py, agents/orchestrator/tests/test_map_sketch.py
assignee: coder
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests -p test_map_sketch.py
tokens: 0
---

## What
The next session shows the owner three directions for a longer campaign, each with a map sketch, and later builds maps. Today
`map_table.py --draw` draws a map that exists. Nothing draws one that does not exist yet, nothing shows which tiles a tileset has,
and nothing turns a drawing into the game's layout file.

## Expected outcome
An agent or a person writes a plan as plain text (which tilesets, which size, what stands where) and gets a picture made of the
game's own tiles in a second or two, and, when asked, the layout file the game would need, outside the game's folder.

## Proposed change
One new script beside `map_table.py`, which uses its reading and drawing code and changes nothing in the game:
- `--tiles PRIMARY SECONDARY --out FILE.png`: every metatile of the two tilesets with its number, and a mark on those one cannot walk on
  as far as the maps that use them show;
- `--plan PLAN --out FILE.png`: the picture of a plan. A plan is a text file: the two tilesets, the size, a legend that gives a sign to a
  metatile, to a small block of metatiles written out, or to a piece copied from a map that exists (map, corner, size), and the rows of
  signs; walls are taken from the metatile's use or from the copied piece;
- `--layout DIR` with a plan: `map.bin` and `border.bin` as the game reads them, in a folder that is refused under `app/`.

## Accepted when
- A plan that copies the whole of a small real map gives, byte for byte, that map's `map.bin` and `border.bin`, and the same picture as
  `map_table.py --draw` (held by a test on real files that are only read).
- A plan with a house copied from one map, a path and trees draws; a sign the legend lacks, a row of another length, a piece that leaves
  its map, an unknown tileset and a folder under `app/` are each refused in one line.
- `git status --short` shows nothing new after a run.
- The guide of the maps team names the commands (the orchestrator writes it at the merge).

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-c.md.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: proposed to approved. approved by the orchestrator: a script that only reads (or a page), no rule, check or gate changes; within the owner's request of Dec 31, 12:12 UTC, for items that let the next session begin with the game
- 2026-12-31, orchestrator: approved to implementing. built now
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 89ea21a2f9c6ed592f1e64116e0efb9445daf96d: Second look: all findings are put right. Sizes over 10,240, foreign or empty borders and writing over the plan are refused in one line; all 519 maps copied whole match byte for byte; 11 tests pass, and the new border and foreign-sign tests fail on broken copies.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. Its first verdict was fix, with five points (the game's size limit, a border from other tilesets, tests for the copied border and for a piece over another sign, the plan as its own output); all five were built. The size limit also holds for a picture alone: kept, a plan too large for the game would mislead.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 89ea21a2f9c6ed592f1e64116e0efb9445daf96d: Ready at e34db986: all 519 maps copied whole give their layout files byte for byte; my own plan drew correctly; refusals are one line; app/ untouched; 11 tests and the whole orchestrator run (944) pass.
- 2026-12-31, orchestrator: The line above: QA's own words. QA looked at e34db986, where this ticket's two files are as at the closing commit (`git diff` between the two: empty). Its note, that a change under app/data asks for none of these tests, goes into a follow-up ticket with the same finding on TLS-285.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
