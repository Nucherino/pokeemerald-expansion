---
id: TLS-003
team: tools
title: Split play_tools.py (3,900 lines) into modules by job
status: building
needs_owner: no
size: hard
seen: 1
found_by: the owner (Dec 24)
evidence: agents/mcp/play_tools.py
tokens: 0
---

## What
One file holds the map reader and route planner, walking, battles, catching, shops, healing, the quest hints, the run's books and the reports. A reader cannot find anything in it.

## Proposed change
A package of modules by job next to `mcp_server.py`, each with a header saying what it holds. No change to what any tool does, says or is called. The same tools with the same descriptions must be registered before and after.

## Log
