---
id: DOC-056
team: docs
owner_team: engineering
title: Lines of the design, story and workflow pages that no longer hold are put right
status: complete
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
assignee: orchestrator
reviewer: code-reviewer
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
2026-12-31: complete. a ticket of documents closes on the reviewer's word


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31 is recorded (DOC-056 needs none: false lines of documents)
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. written in a worktree of its own with DOC-055 and DOC-057
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 6414c0ff14e30718177398cdfac221e868be1ea0: Reviewer accepts after the second reading: the Route 110 figures now match calibration_bal034 (88, 87, 89), and the other changed lines hold against the code and the stored tables.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. First look: fix; second look: accept, after its corrections went in.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, orchestrator: review to complete. a ticket of documents closes on the reviewer's word
