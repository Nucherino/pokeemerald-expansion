---
id: TLS-032
team: tools
owner_team: engineering
title: `state` gives only the number of Badges, so new sessions think one is missing
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: players, round all54 (first pass)
evidence: agents/mcp/play/looking.py:22; steel-average-0 reports (Roxanne 'beaten but no Stone Badge': journal shows she was beaten at 0:32 and the 3 Badges were Stone, Knuckle, Dynamo)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
A player that took over a game found Roxanne marked beaten, saw 'Badges 3' and filed a missing Stone Badge twice. Nothing was missing.

## Proposed change
Name them: 'Badges 3 (Stone, Knuckle, Dynamo)'.

## Log
- Checked against the run's journal and battles.csv.
- Fix: `state` prints "Badges 3 (Stone, Knuckle, Dynamo)". Step in check_play.py `check_tools`.
