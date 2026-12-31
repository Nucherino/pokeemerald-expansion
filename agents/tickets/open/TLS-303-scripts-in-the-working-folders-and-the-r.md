---
id: TLS-303
team: tools
owner_team: engineering
title: Scripts in the working folders and the results also ask the check that reads every Python file
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: What the reviewer of TLS-294 found beside it, Dec 31, 2026
evidence: the review of TLS-294 (its Log, Dec 31): `pre_push.needed()` over every tracked file and made-up ones, before and after the change
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/WORKFLOWS.md, docs/ops/reference/push-gate-checks.md
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing
tokens: 0
---

## What
The check `tools` (`tests/tools_check.py`) reads every tracked Python file outside `app/` for an import of the simulator, which would start
it. A Python script under `agents/work/` does not ask for that check since TLS-294, and one under `agents/results/` never did. Such an import
would pass its own push and turn a later push red, one that has nothing to do with it. No script is tracked under `agents/work/` today.

## Expected outcome
A push that brings a Python script into one of the two folders asks the check that would find the import.

## Proposed change
`tools` in the rules for `agents/work/**/*.py` and `agents/results/**/*.py`, and in the test's list of what each folder must ask at least. The
check takes about a minute and a half. Lists, pictures and texts there ask what they ask today.

## Accepted when
- `pre_push.py --list` names `tools` for a Python script in either folder, and for no other file more than before.
- The test of the routing table fails without the change.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-p.md.
