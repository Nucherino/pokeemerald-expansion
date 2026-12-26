---
id: UI-010
team: ui
title: Grey out Fly and Flash in the party menu where they can't be used
status: approved
needs_owner: yes
size: small
seen: 5
found_by: the look after 18 finished games (Dec 24)
evidence: git history: IDEAS.md at e6375810e8
tokens: 168518
---

## What
Both are shown in blue without a reason, even where they don't work.

## Proposed change
Grey them out there.

## Log
- Dec 24: the owner did not pick it. Open it again if players keep asking.
- Dec 26, round 2 (48 games): 4 games asked again (ghost-0, psychic-2, rock-0, water-2), so it is open again, as the
  line above said. "the Pokémon action menu shows FLY and FLASH in blue above SWITCH, ITEM and CANCEL, for Aggron, which
  knows neither move. Blue reads as usable" (rock-0).
- Dec 26: options drawn (sheet UI-010.png), on ROUTE 101 with 5 Badges set in memory: FLY works there, FLASH does
  not. A: what can't be used here in a pale grey, paler than SWITCH and ITEM. B: left out of the list (a real picture:
  the list as the game draws it without FLASH), so the lines move from place to place. C: grey as in A, and choosing it
  says why instead of 'Can't use that here.' (example wordings). Every Pokemon is offered FLY and FLASH by design (HMs
  need only the Badge), so the grey is about the place, not the Pokemon. With 8 Badges DIG and ROCK SMASH are offered
  too: the same rule would cover them. Suggested: C, players said blue 'without a reason'. Guess of the build:
  app/src/party_menu.c, a colour and a test for 'can it be used here' that changes nothing (the SetUpFieldMove_*
  functions set callbacks, so they can't just be called), about 30 lines; B about 15; C about 30 more for the reasons.
- Dec 26, round 3 (tag r3x54, 51 games, 49 finished): 0 games asked.
- Dec 26, the owner's picks from the three-round report: U9 option A: what cannot be used here is pale grey.
