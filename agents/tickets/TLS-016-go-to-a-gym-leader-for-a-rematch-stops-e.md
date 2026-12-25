---
id: TLS-016
team: tools
title: go to a Gym Leader for a rematch stops early with 'WINONA_1 is beaten'
status: building
needs_owner: no
size: small
seen: 1
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/travel.py:290-292; note of electric (Route 110 and Route 105)
tokens: 0
---

## What
`go(to="WINONA")` picks the Leader's first trainer entry. After any trainer fight on the way it sees that entry as beaten (it was, long ago) and ends the trip there, far from the Gym. The League needs four rematches, so this hits every late game that walks to one.

## Proposed change
Stop early only for a trainer that was not beaten when the call began; a Leader asked for by name is walked to.

## Log

- Night 1 bugs round: read in the code, not run.
