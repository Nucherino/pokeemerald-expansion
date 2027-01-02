---
id: BAL-053
team: balance
owner_team: balance
title: The Mart sells battle items from the seventh Badge on, one of each
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Yes as in the calendar, keep the advice rows [the owner's own words, Jan 2, 2027, to the question: May I approve BAL-052, BAL-053 and TLS-320 with the calendar I sent (the mentor gives a Mega Stone at Badges 8 and 14, a third is won in the Totem Den from Badge 10, and the battle items go on sale at Badges 7, 9, 11, 13 and 14)? Option 1: Yes, as in the calendar.]
size: normal
seen: 1
found_by: balance.lead
evidence: agents/work/ideas-1/late-game-gifts-table.md
depends_on: BAL-052
paths: app/src/shop_criteria.c, app/include/shop_criteria.h, app/src/shop.c, app/src/data/items.h, app/data/scripts/tm_shop.inc, app/src/monotype/mentor.c, tests/unit/monotype/shops.c, tests/unit/monotype/mentor.c, docs/DESIGN.md, docs/STORY.md
assignee: coder-78
reviewer: balance.reviewer-44
tests: make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Focus Sash, Assault Vest, Life Orb and the Choice items cannot be had before the League, and the Mart has nothing new after the seventh Badge. The owner named the Mart as a lever (agents/work/ideas-1/ledger.md, Jan 2, 2027, 'the late gifts' table, and how they are spread'). The Badge counts, the prices and 'one of each' are the Balance lead's and wait for the owner's yes.

## Expected outcome
The TM clerk in every Mart sells Focus Sash from 7 Badges, Assault Vest from 9, Life Orb from 11, Choice Scarf from 13, Choice Band and Choice Specs from 14, at the items' present prices (50,000 for the first three, 100,000 for the Choice items). A player can own one of each. Today's game sells the Focus Sash only.

## Proposed change
app/src/shop_criteria.c: GetBattleItemShopBadges and ShopCriteria_BattleItemUnlocked, on the pattern of the evolution items; the criterion is set on the six items (app/src/data/items.h) and they are added to Common_TMShop_AllTMs (app/data/scripts/tm_shop.inc). app/src/shop.c: these six are bought one at a time, and 'sold out' while the player has one in the Bag, the PC, or held by a Pokémon in the party or a box (not the item's importance field: it does not see held items). The clerk's welcome names battle items. The mentor's advice before a Gym (BufferMonotypeGymTip) gets one box naming the item that is new at this Badge count. docs/DESIGN.md and docs/STORY.md say it.

## Accepted when
Tests in tests/unit/monotype/shops.c fail without the change: each item's Badge count; at 6 Badges none is sold, at 7 and 8 the Focus Sash alone; one that is owned cannot be bought again, wherever it is. A test in tests/unit/monotype/mentor.c shows the new box at 7 Badges and not at 6, and that it fits the message box. A picture of the Mart's card for the Focus Sash was looked at by an inspector. make check -j4, the smoke test and the story check pass.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/src/shop_criteria.c, app/include/shop_criteria.h, app/src/shop.c, app/src/data/items.h, app/data/scripts/tm_shop.inc, app/src/monotype/mentor.c, tests/unit/monotype/shops.c, tests/unit/monotype/mentor.c, docs/DESIGN.md, docs/STORY.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'BAL-052' (it was '-').
- 2027-01-02, the orchestrator: discovered to analyzed.
- 2027-01-02, the orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Yes as in the calendar, keep the advice rows [the owner's own words, Jan 2, 2027, to the question: May I approve BAL-052, BAL-053 and TLS-320 with the calendar I sent (the mentor gives a Mega Stone at Badges 8 and 14, a third is won in the Totem Den from Badge 10, and the battle items go on sale at Badges 7, 9, 11, 13 and 14)? Option 1: Yes, as in the calendar.]"
- 2027-01-02, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: assignee set to 'coder-78' (it was '-').
- 2027-01-02, orchestrator: Being built by coder-78 on the session branch at d7e223ff, which holds BAL-052 as accepted by its reviewer; the tool keeps the state at approved until BAL-052 is complete (landing 19). The orchestrator's choice, to use the hours the owner is away.
- 2027-01-02, coder-78: Built in a worktree (2a27c0c6 on bal-053-build, from 33c8b2b2, which holds BAL-052). Tests: each item's Badge count; at 6 none, at 7 and 8 the Focus Sash alone; owned anywhere cannot be bought again; the mentor's box at 7 and not at 6, and it fits: shops.c 10 of 10, mentor.c 17 of 17, Monotype 212 of 212. Broken on purpose: 'shops.c:69: EXPECT_EQ(8, 9) failed'; 'shops.c:145: EXPECT failed' (boxes; the first test missed this and was fixed); 'mentor.c:581: EXPECT_EQ(0, 1) failed'. make exit 0; smoke 55 of 55; docs check clean; tools_check 275. The story check has no TM-clerk step; --scenes p for FIRE and WATER (Juan's advice) 2 of 2 clean. In the game: one YES/NO, 50000 paid; OWNED when in the Bag or held; not listed at 6 Badges. Choices where the ticket was silent: the Day Care and the fusion storage count as owned; the game's own 'OWNED' and 'You already have one of these!'; at 14 the mentor names both Choice items; the clerk's welcome 'Welcome! TMs, evolution items and / battle items arrive with BADGES.'; the mentor after 'Good luck!': 'Oh, and one more thing: the POKé MART sells the FOCUS SASH now.' Outside the paths: agents/mcp/play/services.py's buy refusal says 'in the bag or the PC', not held. Pictures in the scratch folder bal053 (focus-sash-card, focus-sash-sold-out, mentor-advice-boxes); the message box half-covers the cursor row (the shop's own code). Not run: the whole make check, the whole story check.
- 2027-01-02, the orchestrator: reviewer set to 'balance.reviewer-44' (it was '-').
- 2027-01-02, inspector: Inspector (pictures of the TM shop and the mentor's boxes): no fault in the list, card, prices, OWNED mark or icon; the mentor's seven boxes fit, spelling and capitals fine. One thing a player can see: while the message box is up ('You wanted Focus Sash? That'll be ...', 'You already have one of these!') the list's row just above it is cut through the middle; the builder says this is the shop's own behaviour for every item. For the owner as suggestions, not faults: the card does not say beforehand that the item can be bought once; the mentor says 'the POKé MART' while the screen is titled 'TM SHOP'.
- 2027-01-02, balance.reviewer-44: verdict fix for commit 2a27c0c68b9fc9b838b87bca6ee8f57389232b6c: Fix at 2a27c0c6: the shop behaves as the owner asked; a test is missing. Must fix: app/src/shop.c:851 and :1018 (sold out, and one at a time) are untested: with shop.c put back to 33c8b2b2 the 'Monotype: ' tests still pass 188 of 188; move the decision into shop_criteria.c and test it. Outside the paths, before this lands: showcase/showcase_data.py:211 would list all six under evolution items at 0 Badges (its own ticket). Not must: shop_criteria.c:147 scans once per battle-item row drawn and on A, not every frame; a full PC costs about 358,000 cycles (1.3 frames) for one item today, up to six later. docs/DESIGN.md:208 leaves out the fusion storage. Follow-up: agents/mcp/play/services.py says 'in the bag or the PC', which hides 'held'. Held: all six counts and prices right, items.h only adds the criterion, CountBadges used; 'owned' covers Bag, PC items, party, all 14 boxes, both Day Care places and fusions through the decrypting accessor; one YES/NO and the list redraws; a full Bag takes no money; no other shop list carries these items; the list has no fixed size; names and prices do not overlap, the 100,000 ones included; the 14-Badge mentor line fits one box with one scroll; the new box follows 'Good luck!' and comes before BAL-052's offers; at 7 Badges it is the advice before Juan. For the owner: the Day Care and fusions count as owned; beating Juan without hearing the advice means never being told; the Battle Frontier can still give a second Choice Band (after the League, unchanged); at 14 one box names both Choice items; with eight Gyms only the Focus Sash can be reached. Not checked: the shop in an emulator, smoke, the story check, the whole make check.
- 2027-01-02, coder-78: The fix round (18e89d92 on bal-053-build): shop.c now only asks IsShopItemSoldOut and IsShopItemSoldSingly (three lines differ from 33c8b2b2); the decisions are in shop_criteria.c and tested: broken on purpose, sold out 'shops.c:201: EXPECT failed', one at a time 'shops.c:183: EXPECT failed'. A limit the builder names: putting shop.c alone back would still pass the tests; only the run in the game covers those calls. The scan: each battle item is searched once per list build and the Bag checked every time; six items still mean six first scans; its test breaks without it ('shops.c:227: EXPECT failed'). DESIGN names the fusion storage. make exit 0; Monotype 215 of 215; smoke 55 of 55; docs check clean. In the game: bought one for 50000, the row says OWNED, a second A buys nothing.
- 2027-01-02, balance.reviewer-44: verdict accept for commit 18e89d9247f9326274f029a3b0dcd41b01d7cf7a: Accept at 18e89d92. The must-fix is met: the two calls in shop.c (three lines) check out by reading and the builder ran them in the game; no call-site test required (static menu code). The remembered scan is safe: cleared at every list build (shop_criteria.c:24, each BUY), read only by shop.c after that; nothing in the open list moves Pokémon or PC items and the Bag is asked every time; no stale answer across shops or save and load; the Frontier's exchanges do not use this code; 24 bytes of EWRAM. The diff only adds tests; 'Monotype: ' 191 of 191 in the builder's worktree. The showcase note stands (TLS-344).
- 2027-01-02, orchestrator: On the session branch as f2a9e95a and 29c124c5 (picked from 2a27c0c6 and 18e89d92).
