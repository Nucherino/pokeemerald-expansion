---
id: DOC-041
team: docs
owner_team: documentation
title: The picture of the rounds shows the cycle, an idea round and what each team reads from a play test
status: approved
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
assignee: -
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
