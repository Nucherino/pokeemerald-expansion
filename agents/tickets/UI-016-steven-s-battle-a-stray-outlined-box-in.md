---
id: UI-016
team: ui
title: Steven's battle: a stray outlined box in the party screen's empty slot
status: open
needs_owner: no
size: small
seen: 1
found_by: ui lead
evidence: agents/results/album54/normal/screen-02.png cell 9 (normal-average-0-all54, MossdeepCity_SpaceCenter_2F)
tokens: 0
---

## What
In the two-trainer party screen (your Pokemon on the left, Steven's on the right) an empty partner slot under the first partner card shows a box outlined in yellow and dark olive that matches nothing else on the screen. This layout keeps the base's screen (app/src/monotype/party_grid.c, MonotypePartyGridLayout), so the redrawn party art or palette is the likely cause; compare with the original art first.

## Proposed change
Draw the empty slot like the page behind it, or like an empty card, in app/dev_scripts/monotype_party_gfx.py. Look at the screen before and after.

## Log
