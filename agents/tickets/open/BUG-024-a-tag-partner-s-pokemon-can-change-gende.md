---
id: BUG-024
team: bugs
owner_team: engineering
title: A tag partner's Pokemon can change gender from one build to the next
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: coder-8
evidence: -
depends_on: -
paths: -
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
Steven's Skarmory and Aggron showed another gender mark in two builds' pictures, seen while building UI-033. From the code: MakePartnerGenerator (app/src/trainer_util.c) seeds from a CRC of a struct that holds a ROM address, so the seed moves when the ROM's layout does. Read from the code and two builds' pictures; no fight's result was compared.

## Expected outcome


## Proposed change


## Accepted when


## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
