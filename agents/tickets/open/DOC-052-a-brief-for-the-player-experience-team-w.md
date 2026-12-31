---
id: DOC-052
team: docs
owner_team: documentation
title: A brief for the player-experience team: what its seats read after a play test and what they hand in
status: proposed
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: what the tracing of the audits' findings left over
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F7 (confirmed in part) and owner question 4 ("who writes the brief"), which was never put to the owner; the tracing of Dec 31. agents/config/models.yaml holds six seats of the team. Of three (research lead, playtest coordinator, research analyst) no page says what they read and hand in after a play test: the teams' guide gives two of them a team to research in a proposal round, and the coordinator only a line in its table. The owner keeps the seats and gives each a first task (O79)
depends_on: -
paths: agents/teams/player-experience.md, agents/teams/README.md, docs/README.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Every lens team has a brief in `agents/teams/`. The owner's team player-experience has none of its own: its lead
works from the briefs of text and story, and three of its seats have a model, an effort and a role file, and no
sentence that says what they read, what they do and what they hand in after a play test (the teams' guide gives two of
them a team to research in a proposal round, and the playtest coordinator nothing but its seat). A play test is what
the owner plans next.

## Expected outcome
One page that a started seat can work from: for each of the team's seats its inputs (the round's digest, the
interviews by topic, the reports, the tables), its output with its length, and what it may not do.

## Proposed change
Write `agents/teams/player-experience.md` in the form of the other briefs, from what exists: the cycle, the
digest by team, the interviewer's topics, the request for a play test and the seats table. No seat, model, effort
or rule is new. Where the guide does not say who does a thing, the page says so and the owner is asked.

## Accepted when
- A reader who knows only the page can say for each seat what it reads and what it hands in.
- Every command and file the page names exists; the settings check and the documents check pass.
- It is written before the first play test's evidence is read.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-br.md.
- 2026-12-31, orchestrator: evidence set to 'agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F7 (confirmed in part) and owner question 4 ("who writes the brief"), which was never put to the owner; the tracing of Dec 31. agents/config/models.yaml holds six seats of the team. Of three (research lead, playtest coordinator, research analyst) no page says what they read and hand in after a play test: the teams' guide gives two of them a team to research in a proposal round, and the coordinator only a line in its table. The owner keeps the seats and gives each a first task (O79)' (it was 'agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F7 (confirmed in part) and owner question 4 ("who writes the brief"), which was never put to the owner; the tracing of Dec 31. `agents/config/models.yaml` holds six seats of the team; three of them (research lead, playtest coordinator, research analyst) are named in that file, in the guide's table and nowhere else. The owner keeps the seats and gives each a first task (O79)').
- 2026-12-31, orchestrator: section 'What' written.
