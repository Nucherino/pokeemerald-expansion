---
id: DOC-020
team: docs
owner_team: art
title: Animation proposals get the cheap checks before the owner's pick
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, art: ART-F5 (confirmed) and ART-O3 (partly: the suite ran once a batch)
depends_on: -
paths: agents/teams/animation.md
assignee: doc-keeper-30
reviewer: -
tests: python3 tests/docs_check.py; python3 tests/tools_check.py
tokens: 0
---

## What
All 13 rejected art tickets were dropped on the owner's taste, and four animation proposals were built and fully
checked before the pick, then restored byte for byte.

## Expected outcome
What may still be rejected costs the cheap checks only; the full checks run once, on what the owner picked.

## Proposed change
In `agents/teams/animation.md`: before the pick, the build, the narrowed animation test and the sheet; the full
checks once, on the batch the owner approved.

## Accepted when
- The brief says so in its steps; `python3 tests/docs_check.py` and `python3 tests/tools_check.py` pass.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-30' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
