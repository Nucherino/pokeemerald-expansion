---
id: DOC-041
team: docs
owner_team: documentation
title: The picture of the rounds shows the cycle, an idea round and what each team reads from a play test
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the picture of the rounds after the owner's answers of Dec 31, and follow-ups that reviewers and builders passed on
evidence: `docs/team-setup.html`, its head ("As round 4 ran it") and its band "Reading the round" ("One per team"; an interviewer that asks "about bosses, team and fun"); the owner's request of Dec 31, 04:12 UTC, for the updated diagram, and their four answers of 04:18 UTC (the audit's ledger, rows O91 to O95)
depends_on: -
paths: docs/team-setup.html, docs/team-setup.png, docs/README.md
assignee: orchestrator
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The one picture of how the play testers and the teams fit together shows round 4 as it ran. Since then the
owner set the order of rounds (an idea round, their picks, a build, the simulator, a play test, each team
reading its part), grouped the teams under four leads, chose eight topics for the interviewer and asked that a
play test be read team by team. The owner asked for the updated picture on Dec 31 and was shown it in the chat.

## Expected outcome
One picture, readable on a phone, that shows the cycle, an idea round and a play test from the inside, what
each team gets from a play test and what play cannot show it, and how a change is built.

## Proposed change
`docs/team-setup.html` is redrawn and `docs/team-setup.png` taken again with the command in
`docs/WORKFLOWS.md`. Its row in `docs/README.md` says what it shows now. It is committed only when the two
scripts it shows (the interviewer's topics, the round sorted by team) are merged, so that it is true on its
day; what the owner approved for the next session is marked as such.

## Accepted when
- An inspector has looked at the picture: nothing is cut off, runs over its box or cannot be read at the
  phone's width.
- A reviewer has compared every statement of the picture with the repository at its commit (the teams and
  their leads, the seats' model families in `agents/config/models.yaml`, the steps of a proposal round, the
  eight topics, the owner's four answers as the ledger holds them).
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bh.md.
- 2026-12-31, orchestrator: proposed to approved. A document; the owner asked for the updated picture on Dec 31, 04:12 UTC, and was shown it at 04:21. Drawn by the orchestrator, looked at by an inspector and read by a reviewer.
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. the owner asked for the updated picture on Dec 31 (04:12 UTC) and answered the four questions it needed at 04:18 UTC; drawn by the orchestrator
- 2026-12-31, orchestrator: Drawn by the orchestrator: docs/team-setup.html rewritten (the cycle's six steps with whose word each needs; an idea round from the inside: four owner teams under one lead each, the steps from scripts to the owner's pick; a play test from the inside: a machine a type, the interviewer's eight topics; what a play test gives each team and what it cannot show; what is approved for the next session, TLS-263 and TLS-264, marked as such; how a change is built). docs/team-setup.png taken with the command of docs/WORKFLOWS.md, "The setup picture" (680 wide, twice the pixels, the whole page: 1360 x 7074 pixels) and looked at whole by the orchestrator in three parts: nothing cut off or overlapping. The owner was shown an earlier drawing of it in the chat on Dec 31; two phrases were corrected since ("screens no report names: listed", "the parts no game reached"). docs/README.md: the picture's row. `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands. A code-reviewer compares every statement with the repository and the owner's answers, and an inspector looks at the picture, before it goes to review.
- 2026-12-31, orchestrator: Two more phrases corrected by the orchestrator before any reader saw the commit: in the box of scripts "screens no report names" (it read "screens nobody looked at": the script counts reports, not looks), and in the box of the leads "write proposals; the orchestrator files them" (it read "file proposals"). The picture was taken again with the same command (1360 x 7114 pixels) and the two changed places were looked at.
