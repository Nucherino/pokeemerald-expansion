---
id: TLS-330
team: tools
owner_team: engineering
title: A builder machine cannot hand in a fix round after its first publication
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: TLS-317: the reviewer's first verdict was 'fix' with no must-fix, so the brief published; the orchestrator then asked for a fix round, and build_parts.py publish refused a second publication (the branch holds the first report); the accepted text had to be taken from the machine's reply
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
