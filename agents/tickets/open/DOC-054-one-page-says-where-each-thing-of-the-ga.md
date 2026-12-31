---
id: DOC-054
team: docs
owner_team: documentation
title: One page says where each thing of the game is, how it is changed and what limits it
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: what the first audits of the idea round showed the next session would lack
evidence: agents/work/ideas-1/audit/docs-for-the-design-phase.md, "The one page" and findings 2 to 4; audit/bugs-engine-room.md and audit/tools-making-a-chapter.md, the tables of limits
depends_on: -
paths: app/README.md, docs/README.md
assignee: doc-keeper
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
Whoever changes the game next must know for each thing which file holds it, whether it is written by hand or by a script, in which order its
rows stand, what its limit is, which check looks at it and whether the owner says yes first. Today the answers are spread over eight places,
and some (how a map is added, that every trainer id is taken) stand nowhere.

## Expected outcome
One page answers it, and `docs/README.md` leads to it.

## Proposed change
A section in `app/README.md` ("Changing the game: where each thing is"): one table by kind of work (a scene with text by type; a scene written
by hand; a boss's team and its order in `trainers.party`; a trainer on a route; a map, its layout, doors, people, wild list; a Next Step row; a
sprite of a Pokémon, a person, a trainer; an animation; a menu; a rule), and one of limits (trainer ids, flags, variables, save blocks, maps in a
group, metatiles, text width, the ROM's size), each number with the file it comes from and the day it was counted. What another document
already says is linked, not repeated.

## Accepted when
- Each file, constant and number in it was looked up in the files by the writer, and a sample of at least fifteen again by the reviewer.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-c.md.
- 2026-12-31, orchestrator: assignee set to 'doc-keeper' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: proposed to approved. approved by the orchestrator: a script that only reads (or a page), no rule, check or gate changes; within the owner's request of Dec 31, 12:12 UTC, for items that let the next session begin with the game
- 2026-12-31, orchestrator: approved to implementing. built now
