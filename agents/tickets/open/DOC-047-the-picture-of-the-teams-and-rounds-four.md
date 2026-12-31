---
id: DOC-047
team: docs
owner_team: documentation
title: The picture of the teams and rounds: four labels
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: what QA's last pass left (sentences in the guides, a proposal round's review form, the rounds picture)
evidence: QA of DOC-041 at 7f5a8d94 on Dec 31 (three notes) and a reviewer's look at TLS-257 the same day (one note), in those tickets' Logs
depends_on: -
paths: docs/team-setup.html, docs/team-setup.png
assignee: -
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The picture the owner asked for on Dec 31 holds four labels that are not exact: the legend's "largest model
(leads, research leads)" leaves out the other seats on it (the architect, the art director, the simulation
analyst); the box of what the owner decides leaves out redesigned screens; step 4 of the cycle says "No
tokens" where a job on a cloud machine does cost some (its caretaker); the ui team is called "screens", which
is not the ticket tool's name for it.

## Expected outcome
The picture's labels agree with the seats table, `CLAUDE.md` and the ticket tool.

## Proposed change
The four labels are corrected in `docs/team-setup.html`, the picture is drawn again and looked at, and the
owner is shown the new one.

## Accepted when
- The four labels are corrected, and the stored picture equals a fresh drawing of the page.
- `python3 tests/docs_check.py` finds 0 missing paths and 0 stale commands.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bj.md.
