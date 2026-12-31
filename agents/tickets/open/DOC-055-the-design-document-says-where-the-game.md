---
id: DOC-055
team: docs
owner_team: engineering
title: The design document says where the game is going
status: proposed
resume: -
priority: high
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed
evidence: agents/results/audit-dec30/ledger.md, section 4, O118 (the owner's answer of Dec 31, 12:28 UTC); the exact text was shown to the owner in the conversation on Dec 31, 13:16 UTC, before it went in
depends_on: -
paths: docs/DESIGN.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The owner's direction for the next version (a longer campaign, a League at level 90, a darker tone, no story after the League, all 18
types) stands only in the prompt for the next session.

## Expected outcome
Every session and every team finds it in the document the game's design lives in.

## Proposed change
A section "Where the game is going" in `docs/DESIGN.md`, after "The game", word for word as the owner saw it.

## Accepted when
- The section is there with the words shown, and says that nothing in it is built and that each change waits for the owner's yes.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
