---
id: TLS-283
team: tools
owner_team: engineering
title: A map can be sketched from a text plan with the game's own tiles
status: implementing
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


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-c.md.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: proposed to approved. approved by the orchestrator: a script that only reads (or a page), no rule, check or gate changes; within the owner's request of Dec 31, 12:12 UTC, for items that let the next session begin with the game
- 2026-12-31, orchestrator: approved to implementing. built now
