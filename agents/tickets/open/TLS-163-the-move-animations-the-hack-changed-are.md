---
id: TLS-163
team: tools
owner_team: art
title: The move animations the hack changed are played by a standing check
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, art: the verifier's missed point (the animation tests are compiled out; art tickets switched them on by hand and back)
depends_on: -
paths: tests/unit/, agents/config/test-routing.yaml
assignee: -
reviewer: -
tests: make check -j4
tokens: 0
---

## What
The base project's animation tests are compiled out by default. Each animation ticket switched them on, narrowed
them to its move by hand, and switched them off again, so no check plays the animations the hack changed after
their ticket is closed.

## Expected outcome
A later change that breaks one of the hack's changed animations fails a check.

## Proposed change
To be analysed first: what a narrowed, standing animation test costs in minutes of `make check`, and whether it
can live in the hack's own test file without a change to the base's settings. Built only after that analysis is
in the ticket.

## Accepted when
- The analysis (minutes, files touched) is in the ticket's Log before a builder starts.
- A deliberately broken animation of one changed move fails the check.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: Stays proposed in the audit of Dec 30: its paths are the game's own tests (`tests/unit/`), which are compiled with the game. The audit's brief freezes the game's source; the owner's answer O27 does not lift that. It goes to the owner with the report.
- 2026-12-30, orchestrator: The owner's word of Dec 30 on this ticket, which did not wait for it by its head: Heavily recommended: after audit. As ordinary game work in a later session. The audit's freeze on the game holds to the end, so its last proof (no game file changed) stays simple. [The option the owner chose, as it was put to them on Dec 30; answered at 20:00 UTC.]
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, orchestrator: Not built in this audit, by the owner's word: the game's own test folder is compiled with the game, and the audit's freeze on the game holds to its end. It stays approved for a later session as ordinary game work.
