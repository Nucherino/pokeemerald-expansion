---
id: TLS-049
team: tools
owner_team: engineering
title: `heal` in the Champion's room after the win plays the ending scene on inside its refusal
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 3
found_by: tools lead
evidence: normal-2 13:11, ghost-1 14:02, water-2 12:41: the reply to `heal` is "there is no Pokemon Center between rooms", then WALLACE's closing lines and the Hall of Fame screen; agents/mcp/play/services.py heal (`report(g, *g.advance())`)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
A call that says it did nothing moves the game: the text after the win is read on into the Hall of Fame, with no battle report before it (the fight itself was already over in these three). Players read it as `heal` starting or ending Wallace's fight. `state` just before still named WALLACE as the next fight.

## Proposed change
The refusal should not advance a waiting scene: report what is up without pressing on. After the Champion is beaten, `state` should not name him as next.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- coder: cause. `heal`'s refusal inside the League called `advance`, which played the waiting scene on; `state` named WALLACE whenever all four rooms' flags were set.
- coder: done. The refusal presses nothing when a scene or battle is up; `state` says WALLACE is beaten. check_play.py check_replies (with the map name and flags faked: no save stands in the Champion's room).
