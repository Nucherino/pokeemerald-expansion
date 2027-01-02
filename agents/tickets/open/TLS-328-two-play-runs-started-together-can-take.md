---
id: TLS-328
team: tools
owner_team: engineering
title: Two play runs started together can take the same port: one smoke run of four ended with 'address in use'
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: qa-release
evidence: QA's third look at 71477640: smoke run 3 crashed with ConnectionResetError; its log says 'port 55143: address in use' (free_port in agents/mcp mcp_server.py); the kernel log also shows mgba-qt segfaults during runs, cause not checked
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
