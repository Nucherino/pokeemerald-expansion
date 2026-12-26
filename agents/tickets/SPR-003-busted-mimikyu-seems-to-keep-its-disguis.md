---
id: SPR-003
team: sprites
title: Busted Mimikyu seems to keep its disguised picture in battle
status: open
needs_owner: no
size: normal
seen: 1
found_by: sprites lead
evidence: album54/ghost/back-01.png cell 11 (HP 129/147, one bust taken); front-10.png cells 2 and 16
tokens: 0
---

## What
Mimikyu has two battle pictures. When its Disguise breaks, the picture should change to the busted one (head drooping). In the players' pictures the player's Mimikyu still shows the upright, disguised back after it has taken the bust damage (cell 11: HP 129/147, exactly one eighth gone; the sheet's label, read from the game, says MIMIKYU_BUSTED). The two back pictures differ clearly (`app/graphics/pokemon/mimikyu/back.png` and `.../busted/back.png`). Not yet reproduced, so the sheet could be misleading. The opponent's side has not been checked.

## Proposed change
Reproduce first: bust a Mimikyu's Disguise in a battle and look at the picture at the next turn's menu, on both sides. If it stays disguised, start at `gBattleAnimGeneral_FormChangeDisguise` (`app/data/battle_anim_scripts.s:29139`) and `BattleScript_BattlerFormChangeDisguise` (`app/data/battle_scripts_1.s:2689`), and check that the hack's rim hook (`app/src/monotype/rim.c`) does not reload the old picture. If it changes correctly, drop the ticket.


## Log
