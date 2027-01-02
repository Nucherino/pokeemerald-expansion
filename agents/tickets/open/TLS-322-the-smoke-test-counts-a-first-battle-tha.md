---
id: TLS-322
team: tools
owner_team: engineering
title: The smoke test counts a first battle that the wild Pokémon flees as a fault
status: discovered
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: bugs.reviewer-34
evidence: agents/results/builds/BUG-025.from-dbb1d40e.json, the review's findings: AI_FirstBattle (app/src/battle_ai_main.c) makes the wild Pokémon flee when the starter has 20% HP or less; smoke.py reports battle outcome 6 as a failure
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
