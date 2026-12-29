---
id: UI-016
team: ui
owner_team: art
title: Steven's battle: a stray outlined box in the party screen's empty slot
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: ui lead
evidence: agents/results/album54/normal/screen-02.png cell 9 (normal-average-0-all54, MossdeepCity_SpaceCenter_2F)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 218807
---

## What
In the two-trainer party screen (your Pokemon on the left, Steven's on the right) an empty partner slot under the first partner card shows a box outlined in yellow and dark olive that matches nothing else on the screen. This layout keeps the base's screen (app/src/monotype/party_grid.c, MonotypePartyGridLayout), so the redrawn party art or palette is the likely cause; compare with the original art first.

## Proposed change
Draw the empty slot like the page behind it, or like an empty card, in app/dev_scripts/monotype_party_gfx.py. Look at the screen before and after.

## Log
- Cause: the tag screen keeps the base's layout, whose empty box draws its outline with two colours of the old art (ids 27 and
  28 of `graphics/party_menu/bg.png`: yellow and dark olive) that the flat redraw had not replaced.
- Change: `app/dev_scripts/monotype_party_gfx.py` gives both the pale edge of an empty card; `bg.png` rebuilt with it.
- Looked at before and after (Steven's battle with two of the player's three, the third cleared in memory): the yellow and
  olive box is now a pale outline like the cards' edges. No unit test: colours only.
