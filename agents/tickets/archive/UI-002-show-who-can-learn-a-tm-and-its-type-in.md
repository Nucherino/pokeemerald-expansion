---
id: UI-002
team: ui
owner_team: art
title: Show who can learn a TM, and its type, in the Bag
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 10
found_by: players, fourth look
evidence: the players' reports of Dec 24 (agents/results/agent_reports.md)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 285395
---

## What
10 runs asked for a TM's type and the party members that can learn it, in the Bag's TM pocket.

## Proposed change
As the TM shop shows it.

## Log
- Built: the Bag's TM pocket shows the whole party as icons (in colour: can learn; washed out: can't or knows it) where
  the bag picture and the disc were, and the move's type in the shop's coloured box. The shop's can-learn rule and type
  box moved to `app/src/monotype/tm_facts.c`, used by both. Power and accuracy shrink to a narrower font when the type's
  name is long. Tile 74 added to `menu.png` by `monotype_bag_gfx.py` (the card's corner without the disc's frame).
- Checks: `make -j4` ok; `make check` of test/monotype.c 58/58 (new: every TM's text fits the three lines);
  `smoke.py` 54/54; pictures of the TM pocket, the other pockets, the TM shop and teaching looked at.
- Checked after review, nothing to fix: a new game with a party of one, two, three and with an egg; the Bag in a wild
  and a trainer battle, closed, then a Ball thrown; GIVE from the party menu and from the Bag; all TMs down and up and
  repeated pocket switches (same sprites and palettes after).
- Not checked: full `make check`, `story_check.py`.
- For the owner: the bag's picture is gone while a TM is under the cursor (there was no room for both). It is back
  on CLOSE BAG and in the other pockets.
