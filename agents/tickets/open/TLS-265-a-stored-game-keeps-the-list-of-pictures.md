---
id: TLS-265
team: tools
owner_team: engineering
title: A stored game keeps the list of pictures its player was shown
status: approved
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-31: Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: play tests that feed the Story and Art teams, after the owner's request of Dec 31 (what round 4's stored games hold, counted)
evidence: `agents/players/backup.py`, `FILES` (nine files of a run are stored; the list of shown pictures that the interviewer's ticket of this file adds is not one of them)
depends_on: -
paths: agents/players/backup.py, agents/orchestrator/team_digest.py, tests/tools_check.py, agents/orchestrator/tests/test_team_digest.py
assignee: -
reviewer: -
tests: python3 tests/tools_check.py; cd agents/orchestrator/tests && python3 -m unittest test_team_digest
tokens: 0
---

## What
The run's folder will hold the list of pictures its player was shown, but a stored game does not keep it, so
after the machine is gone nobody can say which places, Pokémon and screens a game's player saw as a picture.

## Expected outcome
The digest for the Art teams says how many games were shown each place and each Pokémon, and which were shown
to none.

## Proposed change
`backup.py` stores `shown.csv` with the game; `team_digest.py` counts it into "what no game met".

## Accepted when
- A test: a made-up run's `shown.csv` is stored and counted; a stored game without one is counted as such.
- A second party's word is recorded for the guard over paid work at the push.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bg.md.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: needs_owner is now yes: this ticket is in point 69 of agents/results/audit-dec30/owner-questions-4.md. On Dec 31 two reviewers that had approved none of the audit's follow-ups held them against the owner's rule of Dec 30 (the ledger, O29: a follow-up that brings a new fault of a check, a new guarded file or a new refusal of a tool is asked first). They found that this one changes a check, the push gate or a refusal, or could not rule it out. It is approved only on the owner's recorded yes.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:26 UTC
