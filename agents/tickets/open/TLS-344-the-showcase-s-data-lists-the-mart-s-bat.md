---
id: TLS-344
team: tools
owner_team: engineering
title: The showcase's data lists the Mart's battle items as evolution items at 0 Badges
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: BAL-053's review (balance.reviewer-44, Jan 2): showcase/showcase_data.py:211 takes every item after ITEM_TM100 in app/data/scripts/tm_shop.inc as an evolution item and reads its Badge count from GetEvoItemShopBadges; with BAL-053's six battle items in the list its own parsing gives all six under evolution items at 0 Badges
depends_on: BAL-053
paths: showcase/showcase_data.py, showcase/data.js, showcase/index.html, tests/tools_check.py, docs/WORKFLOWS.md
assignee: coder-81
reviewer: -
tests: -
tokens: 0
---

## What
showcase/showcase_data.py reads the TM clerk's list (app/data/scripts/tm_shop.inc) and treats everything after the last TM as an evolution item whose Badge count comes from GetEvoItemShopBadges in app/src/shop_criteria.c. BAL-053 adds six battle items to that list (Focus Sash from 7 Badges, Assault Vest 9, Life Orb 11, Choice Scarf 13, Choice Band and Choice Specs 14, one of each), whose counts are in a function of their own. The script would show them to visitors as evolution items sold from the start.

## Expected outcome
The showcase's data stays true to the game when BAL-053 lands: no battle item is shown as an evolution item, and an item the script does not know stops it instead of being shown wrongly.

## Proposed change
The script reads the battle items' Badge counts from the function BAL-053 adds and gives them a list of their own in the data (name, Badge count, one of each); an item of the clerk's list that neither function knows stops the script with a message that names it. The page shows the new list only if that needs no new wording; if it needs words, the data holds it and the wording waits for the owner. showcase/data.js is written again by the script. Built on top of BAL-053's commit; lands with it.

## Accepted when
On BAL-053's tree the script's output names the six battle items with 7, 9, 11, 13, 14, 14 and no battle item among the evolution items; on today's tree (without BAL-053) its output is unchanged byte for byte; an unknown item in the list stops the script with its name; a test in the tools' tests (or the script's own check) fails without the change; showcase/data.js regenerated; docs/WORKFLOWS.md's Showcase part says it if the data's shape changes.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'showcase/showcase_data.py, showcase/data.js, showcase/index.html, tests/tools_check.py, docs/WORKFLOWS.md' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'BAL-053' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool repair that keeps the showcase's data true to the game; the orchestrator's to approve (CLAUDE.md, 'Who decides': the owner's standing yes of Jan 1, 2027, and the blanket yes of Jan 2 for tool faults). It changes no rule and no wording of the page.
- 2027-01-02, the orchestrator: assignee set to 'coder-81' (it was '-').
- 2027-01-02, orchestrator: Built in a worktree on top of BAL-053's fix commit 18e89d92 (BAL-053 is in review, not complete: the tool keeps this ticket at approved until then).
