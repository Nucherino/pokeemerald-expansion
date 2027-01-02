---
id: TLS-328
team: tools
owner_team: engineering
title: Two play runs started together can take the same port: one smoke run of four ended with 'address in use'
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: qa-release
evidence: QA's third look at 71477640: smoke run 3 crashed with ConnectionResetError; its log says 'port 55143: address in use' (free_port in agents/mcp mcp_server.py); the kernel log also shows mgba-qt segfaults during runs, cause not checked
depends_on: -
paths: agents/mcp/mcp_server.py, tests/play/check_server.py
assignee: coder-69
reviewer: -
tests: uv run tests/play/check_server.py; uv run tests/play/smoke.py -j 4; python3 tests/evidence_check.py
tokens: 0
---

## What
In QA's third look one smoke run of four ended with ConnectionResetError; its log says 'port 55143: address in use'. free_port() in agents/mcp/mcp_server.py asks the system for a free port, closes the probe and returns the number; a second emulator started at the same moment can be given the same number before the first has bound it. The kernel log also showed mgba-qt segfaults during runs; their cause is not known.

## Expected outcome
Two play runs started together never take one port; a smoke run does not die of it.

## Proposed change
In agents/mcp/mcp_server.py: the start of an emulator takes its port under one lock across threads and, across processes, retries with a new port when the emulator's listener reports 'address in use' (three tries, then the fault as today). agents/mcp/harness.lua is not changed (the evidence check watches it). The segfaults: look at whether they are the loser of the same race; write what was found into the ticket's log, and file a ticket if they are something else.

## Accepted when
tests/play/check_server.py gets a case in which two starts are handed the same port and both come up on different ports; it fails on today's code; uv run tests/play/smoke.py -j 4 gives 55 of 55 three times in a row; python3 tests/evidence_check.py ends with '0 changed or missing'.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/mcp/mcp_server.py, tests/play/check_server.py' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'uv run tests/play/check_server.py; uv run tests/play/smoke.py -j 4; python3 tests/evidence_check.py' (it was '-').
- 2027-01-02, the orchestrator: size set to 'normal' (it was 'small').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool ticket that repairs a check (the owner's standing yes, Jan 1, 2027): the smoke test's verdicts are unchanged, only a crash of the tool goes.
- 2027-01-02, the orchestrator: assignee set to 'coder-69' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
