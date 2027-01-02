---
id: BAL-047
team: balance
owner_team: balance
title: Milcery, a Fairy exchange pick, cannot evolve: no Sweet can be had
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: The owner, Jan 1, 2027, about 10:40 UTC, asked which of three ways (a Strawberry Sweet sold in the shop beside the other evolution items; Milcery comes from the exchange holding one; Milcery replaced by another Fairy family): 'Sell a Strawberry Sweet in the shop.'
size: small
seen: 1
found_by: balance.reviewer
evidence: -
depends_on: -
paths: app/data/maps/*/scripts.inc, app/data/scripts/*.inc, app/src/data/items.h, tests/unit/monotype/shops.c, docs/DESIGN.md
assignee: coder-64
reviewer: -
tests: make check -j4 TESTS="test/monotype/shops.c"; make check -j4
tokens: 0
---

## What
Alcremie needs one of seven Sweets, and no shop, map or script gives one. BAL-037's test (tests/unit/monotype.c, sNoShopEvoItems) excepts the seven Sweets under a comment that says this is not another way. Closing it changes Fairy (a Sweet sold or given, or Milcery replaced), so it is the owner's; whoever fixes it removes the seven entries from the test's list. Found at the review of BAL-037.

## Expected outcome
A player of the Fairy type who takes Milcery at the exchange can evolve it into Alcremie.

## Proposed change
A Strawberry Sweet is sold in the shop that sells the other evolution items (where BAL-037 put them), at a price in line with them. The seven Sweets leave the list of exceptions in the test of BAL-037 (sNoShopEvoItems, now in tests/unit/monotype/shops.c) as far as the test then holds: the Strawberry Sweet at least, and the other six only if the test counts one obtainable Sweet as a way for Alcremie.

## Accepted when
The shop's list holds the Strawberry Sweet; the unit test of shop evolution items passes without excepting it and fails when the item is taken out of the shop again; make check -j4 passes.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Expected outcome' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'app/data/maps/*/scripts.inc, app/data/scripts/*.inc, app/src/data/items.h, tests/unit/monotype/shops.c, docs/DESIGN.md' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'make check -j4 TESTS="test/monotype/shops.c"; make check -j4' (it was '-').
- 2027-01-01, orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, about 11:15 UTC, asked which of three ways (a Strawberry Sweet sold in the shop beside the other evolution items; Milcery comes from the exchange holding one; Milcery replaced by another Fairy family): 'Sell a Strawberry Sweet in the shop.'"
- 2027-01-01, orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, about 10:40 UTC, asked which of three ways (a Strawberry Sweet sold in the shop beside the other evolution items; Milcery comes from the exchange holding one; Milcery replaced by another Fairy family): 'Sell a Strawberry Sweet in the shop.'"
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: assignee set to 'coder-64' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, coder-64: Built in a worktree of its own (2d3e45c4, cherry-picked as 3daee4b1). The Strawberry Sweet is sold by the TM clerk beside the stones (app/data/scripts/tm_shop.inc) at its own price of 1000, from 0 Badges like them. Only ITEM_STRAWBERRY_SWEET left the test's exceptions: the other six Sweets each lead to Alcremie forms of their own, which the test counts one by one. make ok; Monotype tests 192 of 192; with the Sweet taken out of the shop the evolution test fails ('Milcery can't become Alcremie'); evidence check 0 changed; docs check clean; smoke 55 of 55. Not done: docs/DESIGN.md (it does not describe the shop's evolution items); the whole make check; the spin evolution tried in the game.
