---
id: TLS-136
team: tools
owner_team: engineering
title: The simulator's worker gives up after failures in a row
status: approved
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-30: Heavily recommended: with next change. Build it together with the next change of the simulator that moves the fingerprint anyway (the import fix can go in at the same time). Not in this audit. [The option the owner chose, as it was put to them on Dec 30; answered at 19:52 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe item 13 (confirmed); agents/sim/sim.py lines 244-248 and 745
depends_on: -
paths: agents/sim/sim.py
assignee: -
reviewer: -
tests: uv run tests/play/check_sim.py
tokens: 0
---

## What
When an emulator cannot be started for a reason that does not pass (a full disk, a missing program), the
simulator's worker asks again every five seconds with no count. What ends it is outside it: the queue's limit of
120 minutes. `agents/sim/sim.py` is one of the files whose hash names a set of results, so it is frozen.

## Expected outcome
The worker ends after a number of failures in a row and says why.

## Proposed change
Count failures in a row in `worker()`. The file's hash changes with it, so this waits for the owner and for the
next change that moves the hash anyway.

## Accepted when
- A test with a stand-in emulator that never starts: the worker ends within the count.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: From the balance lead's audit of Dec 30 (BAL-F10, confirmed by its verifier): the ticket names a test that does not exist (tests/play/check_sim.py), and no test fights a known battle through sim.py (agents/sim/tests holds test_tuning_guard.py only). The builder writes the test it needs; the ticket's 'tests' line is corrected when it is approved.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Heavily recommended: with next change. Build it together with the next change of the simulator that moves the fingerprint anyway (the import fix can go in at the same time). Not in this audit. [The option the owner chose, as it was put to them on Dec 30; answered at 19:52 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: Not built in this audit, by the owner's word: with the next change of the simulator that moves its fingerprint anyway; the guard against importing the file goes in at the same time. Until then the check of TLS-213 holds the rule.
- 2026-12-31, orchestrator: From the tracing of Dec 31 (BAL-F10): the 'tests' line still names tests/play/check_sim.py, which does not exist, and the ticket's files do not hold the test that 'Accepted when' asks for. The owner's yes of Dec 30 holds both lines still (TLS-180), so they cannot be corrected here. Point 75 of the audit's report asks the owner for the yes again on the corrected ticket. Until then nobody starts it.
