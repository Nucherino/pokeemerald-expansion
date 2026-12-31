---
id: DOC-056
team: docs
owner_team: engineering
title: Lines of the design, story and workflow pages that no longer hold are put right
status: proposed
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed
evidence: agents/work/ideas-1/audit/docs-for-the-design-phase.md and the word of the round's second checker on it (agents/work/ideas-1/checks.md): each line below was looked up in the code
depends_on: -
paths: docs/DESIGN.md, docs/STORY.md, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
Seven lines would lead a designer astray: that boss tuning is free (the owner's yes comes first, `CLAUDE.md`), that within 10 points of a
target is good enough (the targets are bands now), three spare pairs for every Gym (two, three or four), 8 under the ace for all three late
Leaders (10 for Juan), old win targets "until the new measurements replace it" (they exist), the worth of advice from a run before the last
boss change, and that all dialogue is generated (much of it is written by hand).

## Expected outcome
The three pages say what the game is on Dec 31, 2026.

## Proposed change
The checker's words, one line each, with the file that shows it.

## Accepted when
- Each of the lines is looked up in the code by the reviewer and holds.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
