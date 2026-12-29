---
id: TLS-052
team: tools
owner_team: engineering
title: Hints: the Wailmer line sends players to the hideout too early; state never says the quest log has a LEGENDS entry
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: text lead
evidence: agents/mcp/play/maps.py:104 and :97; state prints only Next Step; 14 games at Lilycove, 52 at the legends
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What


## Proposed change


## Log
- Fix: the WAILMER's line says the grunts leave after the last of several story steps, not to start with the hideout; the Legends next step names the quest log's LEGENDS entry and how to reach it. Steps in check_play.py `check_tools`.
