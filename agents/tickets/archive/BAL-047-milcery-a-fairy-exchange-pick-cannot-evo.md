---
id: BAL-047
team: balance
owner_team: balance
title: Milcery, a Fairy exchange pick, cannot evolve: no Sweet can be had
status: complete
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
reviewer: merge.reviewer-5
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
2027-01-02: complete. Landed on dev with the seventeenth landing; QA's ready and the merge reviewer's accept at the landed commit are on the ticket.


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
- 2027-01-02, the orchestrator: reviewer set to 'balance.reviewer-41' (it was '-').
- 2027-01-02, balance.reviewer-41: verdict accept for commit 3daee4b1b64d16471b6125e573b2b8b6f86d2361: Accept, no must-fix. The list is the clerk's beside the stones and ends with its marker; no length kept elsewhere and no generator; the Sweet has no Badge condition, like the 0-Badge stones; the evolution is a spin with the Sweet held and the game's field code for it exists; only one exception left the test and the other six Sweets lead to other forms; price 1000 against 1600, 2200 and 3000 of its neighbours. Notes: no Strawberry form evolves in the morning (06:00 to 10:00), the evening needs a spin of 10 seconds or more, and nothing in the item's text tells a player to spin; Alcremie is possible before Roxanne, as Clefable is with Cleffa on the same exchange and the Moon Stone. The builder's checks were not rerun; the spin was not tried in the game.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit df8628db233ee151e486784d74ff1dea2384edbe: Ready. The clerk sells the Sweet; with its line taken out the shops test fails ('Milcery can't become Alcremie'), restored it passes with the same ROM. In a checkout of its own at df8628db: make ok (ROM sha1 db867522, equal to the main checkout's); Monotype tests 192 of 192; smoke 55 of 55 four times, 0 of 54 fled; check_server, check_play, check_harness, double-KO check pass; docs, evidence, config, reference and ticket checks clean; tools_check 275 with only the expected failure (the six play jobs). Not run: whole make check (the landing's gate runs it), the spin in the game.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-5' (it was 'balance.reviewer-41').
- 2027-01-02, merge.reviewer-5: verdict accept for commit 2ed8622f8ee8bbf47f9b97088d08abad917fd507: Accept at the landed commit: only items.h differs from 3daee4b1, by TXT-055's text and comment (accepted on its own); price and other fields untouched; the shop line and the test's exception list unchanged.
- 2027-01-02, orchestrator: review to complete. Landed on dev with the seventeenth landing; QA's ready and the merge reviewer's accept at the landed commit are on the ticket.
