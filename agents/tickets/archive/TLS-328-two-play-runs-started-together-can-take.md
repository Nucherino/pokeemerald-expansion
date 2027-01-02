---
id: TLS-328
team: tools
owner_team: engineering
title: Two play runs started together can take the same port: one smoke run of four ended with 'address in use'
status: complete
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
reviewer: tools.reviewer-36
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
2027-01-02: complete. Landed on dev with the seventeenth landing (19 checks here and five story parts on check machines, five guards' words from a second party); QA's ready and the reviewer's accept are on the ticket.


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
- 2027-01-02, coder-69: Built in a worktree of its own (0f2d21b8, cherry-picked). A lock and a set of ports being started keep threads of one process apart; a start connects only once /proc shows its own mGBA listening on the port; 'address in use' in mgba.log takes a new port, three tries, then today's error with the ports tried. New case two_starts_on_one_port in tests/play/check_server.py (a real mGBA): on the old code both halves fail (another listener: 'mGBA stopped'; the same port twice: 'mGBA exited while starting'). Passed: make, check_server, check_play, check_harness, smoke 55 of 55 three times, tools_check 275, evidence 0 changed, docs check. The segfaults in the kernel log are not the port clash: mgba-qt's painter thread reads a null address at a stop, in 1 of 20 stops after frames ran, none at a start. Not run: the story check (tests/README.md asks for it after a change under agents/mcp/) and make check.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-36' (it was '-').
- 2027-01-02, tools.reviewer-36: verdict fix for commit cc36ad2a7bd5b3063b2130b748015b47d557276e: First read at cc36ad2a: accept, no must-fix; should fix: a listener behind a wrapper that does not exec was not counted, so such a start failed after 30 s; cases where /proc cannot tell failed the start instead of falling back; a retry left no trace. Held by reading: the lock covers only the taking of a port, so parallel starts stay parallel; ports leave the set on every path; the log is per run folder and cut before each launch; the final failure is still ToolError with the ports; nothing else changed; harness.lua, agents/sim and agents/results unchanged. The reviewer's own run of check_server.py in a scratch worktree failed at the first start (no emulator answered there at all, also without mcp_server.py); the orchestrator's run in the main checkout at cc36ad2a passed whole.
- 2027-01-02, coder-69: Second round (ccf9051a, built in the main checkout): a listener held by the started process or any running descendant counts; every cannot-tell case connects as before the ticket, and another's listener is still refused; each clash adds a line to ports.log in the run folder. New cases: a start through two shells, a cannot-tell case, and the ports.log line; with cc36ad2a's mcp_server.py the wrapper case alone fails after 30 s ('harness.lua never answered'). check_server, check_play, check_harness pass; smoke 55 of 55 twice, 0 of 54 fled; tools_check 275 with the one expected failure (the six play jobs); evidence 0 changed; docs clean. Not run: story check, double-KO check, make check. Unchanged: of a wrapped emulator that hangs only the wrapper is stopped, as before the ticket.
- 2027-01-02, tools.reviewer-36: verdict accept for commit ccf9051a46b94f3a61d54227c2f0d1c565c28825: Second read at ccf9051a: accept, no must-fix. Held: the parent's id is parsed after the last ')'; vanishing processes are tolerated; /proc is walked only when the started process itself lacks the socket; the wrapper case is fixed; ports.log is in the run folder, one line a clash; only the two files changed; the new cases stop what they start. Should fix (a follow-up): the write of ports.log has no guard, so a failed write fails the start. Notes: there is no check of whom the server talks to (ping and the layout check pass on another game of the same ROM), so a cannot-tell that coincides with a clash could reach another's emulator: very unlikely; a listener appearing between the look and the connect has a tiny window.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit df8628db233ee151e486784d74ff1dea2384edbe: Ready. check_server.py passes with its new cases; smoke 55 of 55 four times running. In a checkout of its own at df8628db: make ok (ROM sha1 db867522, equal to the main checkout's); Monotype tests 192 of 192; smoke 55 of 55 four times, 0 of 54 fled; check_server, check_play, check_harness, double-KO check pass; docs, evidence, config, reference and ticket checks clean; tools_check 275 with only the expected failure (the six play jobs). Not run: the new cases on the old code.
- 2027-01-02, orchestrator: review to complete. Landed on dev with the seventeenth landing (19 checks here and five story parts on check machines, five guards' words from a second party); QA's ready and the reviewer's accept are on the ticket.
