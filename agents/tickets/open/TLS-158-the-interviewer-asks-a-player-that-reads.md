---
id: TLS-158
team: tools
owner_team: player-experience
title: The interviewer asks a player that reads the game as text nothing about looks
status: implementing
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-30: Heavily recommended: only shown. Questions about looks are asked only of what a player was shown a picture of; you see the new list of questions before it is used. [The option the owner chose, as it was put to them on Dec 30; answered at 19:50 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: the verifier's missed points (139 of 194 answers on looks are second-hand; the next round's interviewer is another model)
depends_on: -
paths: agents/players/interview.py, tests/tools_check.py
assignee: coder-219
reviewer: -
tests: python3 tests/tools_check.py
tokens: 0
---

## What
Players read the game as text and see pictures only of new places, bosses, catches and menus. The interviewer's
brief still asks about animations, the aura and the VS screen, and the answers on looks have the highest share of
second-hand ones. What a round asks its players is part of the round, which the owner starts.

## Expected outcome
An interview asks only what its player could have seen.

## Proposed change
The questions about looks are asked only of what a player was shown a picture of; the rest go to the picture
sheets and an inspector. The owner sees the changed list of questions first.

## Accepted when
- A test: the brief built for a text player holds no question about an animation.
- The owner's yes for the changed questions is recorded in the ticket.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Heavily recommended: only shown. Questions about looks are asked only of what a player was shown a picture of; you see the new list of questions before it is used. [The option the owner chose, as it was put to them on Dec 30; answered at 19:50 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: This ticket's rule is built as part of TLS-261 (one change of the interviewer's brief for both; one coder, one ticket): TLS-158 follows TLS-261 through review and QA with the same commits, and its two bullets of "Accepted when" are read there. The owner's yes for the changed questions: the eight topics were shown to the owner on Dec 31, about 04:05 UTC; they answered at 04:11 UTC "Option 1: all eight topics in turn".
- 2026-12-31, orchestrator: assignee set to 'coder-219' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built by TLS-261's commits (coder-219 built them, coder-222 and coder-224 fixed review points); merged as f7e22ac8
