---
id: TLS-333
team: tools
owner_team: engineering
title: The emulator's start: a failed write of ports.log must not fail the start, and the server checks whom it talks to
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: tools.reviewer-36
evidence: TLS-328's second read at ccf9051a: agents/mcp/mcp_server.py near line 567 (no OSError guard); no hello or run name is checked after connecting
depends_on: -
paths: -
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What


## Expected outcome


## Proposed change


## Accepted when


## Decided


## Log
