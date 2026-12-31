---
id: DOC-054
team: docs
owner_team: documentation
title: One page says where each thing of the game is, how it is changed and what limits it
status: complete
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
2026-12-31: complete. a ticket of documents closes on the reviewer's word


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-c.md.
- 2026-12-31, orchestrator: assignee set to 'doc-keeper' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: proposed to approved. approved by the orchestrator: a script that only reads (or a page), no rule, check or gate changes; within the owner's request of Dec 31, 12:12 UTC, for items that let the next session begin with the game
- 2026-12-31, orchestrator: approved to implementing. built now
- 2026-12-31, orchestrator: implementing to testing. written in a worktree; the documents check ran there
- 2026-12-31, code-reviewer: verdict accept for commit c5fe3f9f732b03fdd3c9f011adde28f3d07c8dc9: Looked at again: the nine findings are put in and hold against the files; the animation row matches that team's brief; only app/README.md and docs/README.md changed; docs check clean.
- 2026-12-31, orchestrator: The line above: the reviewer's own words, for the page as merged. The first look had asked for changes: the ROM's size was 1,024 bytes too high (copied from an audit paper), the wild lists' row left out one script, the map row one file, and six more points.
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch
- 2026-12-31, orchestrator: review to complete. a ticket of documents closes on the reviewer's word
