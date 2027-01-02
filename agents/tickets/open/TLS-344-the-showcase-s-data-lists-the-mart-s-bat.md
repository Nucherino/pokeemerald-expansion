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
reviewer: tools.reviewer-42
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
- 2027-01-02, coder-81: Built in a worktree (058f8301 on tls-344-build, on BAL-053's 18e89d92). The data's new key: battleItems, six rows (Focus Sash 7, Assault Vest 9, Life Orb 11, Choice Scarf 13, Choice Band 14, Choice Specs 14, each once: true), read from the game's own function; none among the evolution items. The page is unchanged: showing the list needs new words (the smallest: a heading 'Battle items', rows like the evolution ones, 'One of each.'), which wait for the owner; with eight Badges only the Focus Sash can be bought today. Unknown items: Fire Stone and 8 others are in neither function, so an item passes only if items.h sorts it as an evolution item; anything else stops the script. On 80506b5d's files the old and the new script give identical data.js and sprites; on the built tree battleItems is the only difference in data.js. Without the change both new tests fail (test_battle_items_are_a_list_of_their_own, test_an_item_the_script_does_not_know_stops_it). tools_check 277 OK; docs check clean; the script exit 0; data.js loads in node. Outside the paths: agents/config/test-routing.yaml does not ask for the tools' tests when shop_criteria.c, tm_shop.inc or items.h change.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-42' (it was '-').
- 2027-01-02, tools.reviewer-42: verdict accept for commit 058f83016e32e6e7db83accc053b6614312ad112: Accept at 058f8301, no must-fix. The script's output equals the stored data.js byte for byte; six rows (7, 9, 11, 13, 14, 14), none among the evolution items; changing the Focus Sash to 8 in the C file changed the data. NUGGET, LEFTOVERS and EVIOLITE stop it (exit 1, the item named). Fire Stone and the 8 have no shop criteria in items.h, so 0 Badges is true for them; King's Rock stays at 3. On 80506b5d old and new output identical. index.html unchanged and reads only named keys. Both new tests fail on the old script; tools_check 277 OK. Notes: showcase_data.py:220-229: items.h's evolution sort also covers EVERSTONE and OVAL_STONE, which would pass as evolution items at 0 Badges if added to the list without criteria (the count true, the label perhaps not); :205-217 the Badges come from the switches, not each item's shopCriteriaFunc (already so for the evolution items); the routing hole is real (agents/config/test-routing.yaml:243: shop_criteria.c, tm_shop.inc and items.h do not ask for the tools' tests): the smallest follow-up is a rule, which touches the push gate's table and waits for the owner. On the session branch as bdefe359.
