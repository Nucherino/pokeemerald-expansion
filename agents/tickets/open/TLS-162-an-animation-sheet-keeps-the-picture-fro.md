---
id: TLS-162
team: tools
owner_team: art
title: An animation sheet keeps the picture from before the change
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, art: the verifier's missed points (no "before" is stored; anim_sheet.py has no test)
depends_on: -
paths: tests/play/anim_sheet.py, tests/tools_check.py
assignee: coder-126
reviewer: -
tests: python3 tests/tools_check.py
tokens: 0
---

## What
`agents/teams/animation.md` asks for sheets from before and after a change. `tests/play/anim_sheet.py` writes one
folder a move and stores no "before", so the comparison is made by memory, and the script has no test.

## Expected outcome
A changed move has two sheets side by side, and the script that draws them has a test.

## Proposed change
An option that names where the sheet from before is kept, and a comparison sheet of both; a test with a stand-in
for the emulator.

## Accepted when
- A test: two runs with the option leave a "before" and an "after" and one sheet of both.
- No emulator is started by the test.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: For the builder (coder-126, a worktree of its own): an option that names where the sheets from before a change are kept, and one comparison sheet of both for each move; without the option the script does what it does today. No emulator is started, by the builder or by the test (a long check run uses this machine; the script is run for real only with `--list-shared`). In `tests/tools_check.py` one class is added and nothing else changes. The 'before' is never kept under `agents/results/`.
- 2026-12-30, the orchestrator: assignee set to 'coder-126' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
