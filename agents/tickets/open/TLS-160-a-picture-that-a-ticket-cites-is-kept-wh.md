---
id: TLS-160
team: tools
owner_team: art
title: A picture that a ticket cites is kept where a clone can see it
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Heavily recommended: cited sheet. The one picture sheet a ticket cites is kept in the repository with the round. The public repository grows a little with each. [The option the owner chose, as it was put to them on Dec 30; answered at 19:52 UTC.]
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, art: ART-F1 (partly), ART-F2, ART-F7 and ART-O1 (confirmed), and the verifier's missed points (proposal branches gone; the picture job cannot draw sprite sheets)
depends_on: -
paths: agents/orchestrator/aggregate.py, agents/config/resources.yaml, agents/players/backup.py, agents/orchestrator/tests/test_aggregate.py
assignee: coder-24
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py
tokens: 0
---

## What
About 50 of the 52 art tickets that cite a sheet or picture cite one that no clone holds: album, screen and
animation sheets are left out of git, a picture job writes only into such folders, and the album exists only on a
machine that played. The branches that hold rejected proposals are gone too. A sprite round today needs paid
players before it can look at anything.

## Expected outcome
The picture a ticket was judged on can be seen from a clone, and sheets drawn on a pool machine reach an
inspector.

## Proposed change
A picture job may write into its round's job folder, and the collection lists the sheets as results; when a ticket
is filed, the one sheet it cites is copied there. The picture job's kind may also draw sprite sheets. The public
repository grows with every kept picture: how much is kept is the owner's.

## Accepted when
- A script counts the tickets whose cited picture is a file of the repository; a new art ticket's is.
- The owner's decision on what is kept is recorded in the ticket.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Heavily recommended: cited sheet. The one picture sheet a ticket cites is kept in the repository with the round. The public repository grows a little with each. [The option the owner chose, as it was put to them on Dec 30; answered at 19:52 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-24' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
