---
id: TLS-157
team: tools
owner_team: player-experience
title: A fleet job can end its games at a Badge
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Heavily recommended: per job. An authorized job may name the Badge its games end at; your yes names it. [The option the owner chose, as it was put to them on Dec 30; answered at 19:50 UTC.]
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F1 (partly), PLA-F8 (confirmed) and PLA-O2 (partly: it needs launcher code)
depends_on: -
paths: agents/players/fleet.sh, agents/players/batch.sh, agents/orchestrator/job_auth.py, tests/tools_check.py
assignee: -
reviewer: -
tests: python3 tests/tools_check.py
tokens: 0
---

## What
`playthrough.py` can end a game at a Badge (`--until`), but an authorized fleet job cannot say so: `fleet.sh`,
`job_auth.py` and `batch.sh` pass no such word. 16 of the 22 text tickets players found were seen by 11 or more
games, so a fleet of 54 mostly repeats what a few games report.

## Expected outcome
A round's plan can name its question and games that end at the Badge the question concerns.

## Proposed change
An authorized job may name the Badge its games end at; the play line passes it on. This changes what an
authorized job is made of, which is the owner's to allow.

## Accepted when
- With stand-ins: a job that names a Badge starts games that end there, and a job without the word plays as today.
- The owner's yes for the change to the authorized job is recorded in the ticket.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Heavily recommended: per job. An authorized job may name the Badge its games end at; your yes names it. [The option the owner chose, as it was put to them on Dec 30; answered at 19:50 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
