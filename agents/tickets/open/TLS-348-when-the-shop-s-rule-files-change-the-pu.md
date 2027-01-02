---
id: TLS-348
team: tools
owner_team: engineering
title: When the shop's rule files change, the push gate asks for the tools' tests, and the saved-games converter's check has a route
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: 2027-01-02: I already said all needed tools are auto approved for your autonomy with in the next 12 hours
size: small
seen: 1
found_by: orchestrator
evidence: TLS-344's review (agents/config/test-routing.yaml:243); TLS-340's review
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
The showcase's data script reads app/src/monotype/shop_criteria.c, app/data/scripts/tm_shop.inc and app/src/data/items.h (since TLS-344), and tests/tools_check.py compares its output with the stored showcase/data.js. The push gate's routing table does not ask for the tools' tests when one of those three files changes, so a game change can pass a push with stale or broken showcase data. The same table has no route for tests/play/check_convert_saves.py (TLS-340): a change to agents/mcp/convert_saves.py runs no check of it.

## Expected outcome
A push that changes one of the three files runs the tools' tests; a push that changes the converter or its check runs the converter's check. Nothing that is asked for today stops being asked for.

## Proposed change
Two rules more in agents/config/test-routing.yaml (the push gate's table), each only adding a check for the named files, with a test of the table for each (agents/orchestrator/tests). docs/WORKFLOWS.md's table of checks gains the two rows.

## Accepted when
A dry run of the gate for a change to each of the three files lists the tools' tests; for a change to agents/mcp/convert_saves.py it lists the converter's check; for every other path the list of checks is the same as before (shown for the table's own test cases). The table's tests fail without the rules.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/WORKFLOWS.md' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "I already said all needed tools are auto approved for your autonomy with in the next 12 hours"
- 2027-01-02, orchestrator: proposed to approved. A tool ticket that only adds checks to the push gate's table: inside the owner's word of Jan 2, about 15:14 UTC, on tool tickets in the twelve hours (the ledger). Nothing asked for today stops being asked for.
