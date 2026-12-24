---
id: DOC-001
team: docs
title: The hack's code in its own folder, tables apart from rules
status: approved
needs_owner: no
size: hard
seen: 1
found_by: the owner (Dec 24)
evidence: app/src/monotype.c
tokens: 0
---

## What
The hack's C files sit among the base game's 500, and `monotype.c` mixes 1,600 lines of tables and rules.

## Proposed change
`app/src/monotype/` for the hack's files; the big tables in their own files. Every script and document that names the old paths follows.

## Log
