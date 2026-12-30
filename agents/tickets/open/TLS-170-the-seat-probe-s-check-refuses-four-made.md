---
id: TLS-170
team: tools
owner_team: engineering
title: The seat probe's check refuses four made-up answers that pass today
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: the Log of TLS-142 (QA's notes of Dec 30 on the probe's script); agents/results/audit-dec30/probe/README.md (the one real probe passed 25 of 25, so none of the four happened in it)
depends_on: -
paths: agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py
assignee: coder-52
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_seat_probe.py; python3 agents/orchestrator/seat_probe.py check agents/results/audit-dec30/probe
tokens: 0
---

## What
QA built four answers by hand that `seat_probe.py check` passes and should not: an entry that starts with another
server's `mcp__` name and holds a withheld tool's name; `SendMessage` written with a space or a prefix around it;
a seat started twice, where the second answer replaces the first without a word; and an answer the script did not
accept, whose list of tools is not stored, so nobody can read what the seat said. None of them happened in the
probe of Dec 30. They matter the next time the probe is run, after a change of the product or of a role file.

## Expected outcome
Each of the four ends as a fault with the seat's name, and the stored result of Dec 30 still passes.

## Proposed change
- Names are compared whole, after spaces are taken off; an entry that holds a withheld name inside another name
  is a fault.
- A seat with two answers, or an answer for a seat the plan does not hold, is a fault.
- An answer that is not accepted is stored with what it said.

## Accepted when
- Four new tests, each failing without the change.
- `python3 agents/orchestrator/seat_probe.py check agents/results/audit-dec30/probe` still prints 25 of 25
  planned seats pass, 0 faults; the existing tests pass unchanged.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: assignee set to 'coder-52' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
