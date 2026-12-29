---
id: SPR-003
team: sprites
owner_team: art
title: Busted Mimikyu seems to keep its disguised picture in battle
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: sprites lead
evidence: album54/ghost/back-01.png cell 11 (HP 129/147, one bust taken); front-10.png cells 2 and 16
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Mimikyu has two battle pictures. When its Disguise breaks, the picture should change to the busted one (head drooping). In the players' pictures the player's Mimikyu still shows the upright, disguised back after it has taken the bust damage (cell 11: HP 129/147, exactly one eighth gone; the sheet's label, read from the game, says MIMIKYU_BUSTED). The two back pictures differ clearly (`app/graphics/pokemon/mimikyu/back.png` and `.../busted/back.png`). Not yet reproduced, so the sheet could be misleading. The opponent's side has not been checked.

## Proposed change
Reproduce first: bust a Mimikyu's Disguise in a battle and look at the picture at the next turn's menu, on both sides. If it stays disguised, start at `gBattleAnimGeneral_FormChangeDisguise` (`app/data/battle_anim_scripts.s:29139`) and `BattleScript_BattlerFormChangeDisguise` (`app/data/battle_scripts_1.s:2689`), and check that the hack's rim hook (`app/src/monotype/rim.c`) does not reload the old picture. If it changes correctly, drop the ticket.


## Log
- Reproduced in a wild battle with BATTLE SCENE off (the players' saves): after the bust the game holds the busted species,
  but the picture stays disguised on both sides until the battle screen is drawn again (the party menu and back).
- Cause: `PlayAnimation` (`app/src/battle_script_commands.c`) skips animations when BATTLE SCENE is off, and
  `B_ANIM_FORM_CHANGE_DISGUISE`, which loads the new picture, was not among the form changes it always plays. The rim
  hook is not involved.
- Change: that animation is now always played (the shake and the change of picture, with their two sounds).
- Test: "Monotype: a busted Disguise changes the picture with BATTLE SCENE off" in `tests/unit/battle/ability/disguise.c`
  (there because it needs the battle test macros); it failed before the fix (Unmatched ANIMATION) and passes with it.
- Looked at before and after, both sides: the busted picture is there at the next turn's menu, rim included.
