---
id: TLS-208
team: tools
owner_team: engineering
title: Two broken draw files are refused without the file's name
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the writing and the review of DOC-031
evidence: DOC-031's Log (Dec 30): the writer of its third part and its reviewer each tried `read_draw` of `agents/players/playthrough.py` alone, with made-up files; docs/WORKFLOWS.md says it since DOC-031 (the sentence on the two broken draw files)
depends_on: -
paths: agents/players/playthrough.py, tests/tools_check.py, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
A players launcher reads its draw (which starters a game plays) from a file and refuses a broken file with one
line that names it. Two broken files are not refused that way: a file nested very deep ends in a traceback
(`RecursionError`), and a number of more than 4300 digits gives a line without the file's name. Both start
nothing, so no game is paid for; the reader is only left without the name of the file to put right.

## Expected outcome
Every draw file that cannot be read is refused with the one line that names it, and nothing starts.

## Proposed change
`read_draw` in `agents/players/playthrough.py` catches the two cases and gives the line its other refusals
give. No file that is read today is refused, and no refusal of today changes. The sentence of
`docs/WORKFLOWS.md` that names the two cases goes.

## Accepted when
- Two new tests in `tests/tools_check.py`, each failing without the change: a made-up draw file nested 5000
  deep, and one with a number of 5000 digits, each give the one line with the file's name and start nothing.
- Every other test of the draw's reading passes unchanged.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-al.md.
