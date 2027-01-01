---
id: TLS-160
team: tools
owner_team: art
title: A picture that a ticket cites is kept where a clone can see it
status: complete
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
reviewer: tools.reviewer-10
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
2027-01-01: complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578): the reviewer's accept and QA's ready stand for the files as landed.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Heavily recommended: cited sheet. The one picture sheet a ticket cites is kept in the repository with the round. The public repository grows a little with each. [The option the owner chose, as it was put to them on Dec 30; answered at 19:52 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-24' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-24: Built on a machine of its own (branch claude/build-slot-6, 8af2d3d6, 50 minutes): anim_sheet.py as a picture job may write into the round's job folder; aggregate.py lists the PNG and GIF files there as the job's results, takes them from a machine's branch, and puts a .gitignore beside them; backup.py sheet ROUND FILE copies the one cited sheet into the round's sheets folder and prints the path to cite. 16 of 16 checks. Not done: sprite sheets are not in the picture kind (a new start there changes a generated reference page outside the paths). Not fixed: no document names backup.py sheet; check_play.py and check_server.py are owed at the landing because backup.py changed.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-10' (it was '-').
- 2027-01-01, tools.reviewer-10: verdict accept for commit 8af2d3d6dc864bf47beac7a523cf1e897f179384: The machine's reviewer: accept after 1 fix round (a comment and a docstring said only the cited sheet is kept in git, while a machine's branch holds every sheet; fixed).
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit c4a0bdafc6187481db99e85b4256476ae548e1f9: QA of the tools batch at c4a0bdaf: ready. Bad inputs refused, two mutations caught; check_play 35 ok, check_server all passed. Should-fix: no document names 'backup.py sheet' or 'cited'; no test holds keep_sheets_out() in aggregate.main. Paper: agents/work/ideas-1/reviews/qa-tools14.md.
- 2027-01-01, the orchestrator: review to complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578): the reviewer's accept and QA's ready stand for the files as landed.
