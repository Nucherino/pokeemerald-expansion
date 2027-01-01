---
id: TLS-161
team: tools
owner_team: art
title: A check redraws each generated screen and compares it with the file in the game
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, art: ART-F3 and ART-O2 (confirmed); CLAUDE.md, rule 3
depends_on: -
paths: tests/gfx_check.py, tests/tools_check.py, agents/config/test-routing.yaml, tests/README.md
assignee: coder-26
reviewer: -
tests: python3 tests/gfx_check.py; python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Generated files are changed in their script, never by hand (rule 3). Of the 19 generator scripts in
`app/dev_scripts/` one has a check. For the ten that draw screens nothing compares a picture in the game with what
its script draws, so a hand edit or a stale picture is found by nothing.

## Expected outcome
A generated screen that is not what its script draws fails a check, with the file's name.

## Proposed change
A check outside `app/` runs each screen generator into a scratch folder and compares the result with the committed
file; it writes nothing under `app/`. The routing table runs it for a change of a generator or of a generated
picture. If a generator does not draw today's file, that is a finding for the orchestrator: the check's first run
lists such files, and none is "repaired" by the ticket.

## Accepted when
- A test with a made-up generator: one changed pixel fails the check and names the file.
- The first run's result on the repository is in the report, file by file; nothing under `app/` changed.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2027-01-01, the orchestrator: assignee set to 'coder-26' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
