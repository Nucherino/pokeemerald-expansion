---
id: UI-025
team: ui
title: Battle: nothing says that START arms Mega Evolution, and the trigger has no label
status: approved
needs_owner: yes
size: small
seen: 1
found_by: ui-lead
evidence: screens of grass-average-0-r3x54 (move menu with Venusaurite held); app/data/scripts/monotype_trials.inc Common_Text_TrialDone2
tokens: 245644
---

## What
In the move menu a Pokemon holding its Mega Stone shows a small DNA-shaped mark left of its HP box, pale when off and coloured once START is pressed. It carries no label, unlike 'L MOVE INFO' and the R ball beside it, and the trial's line ('in battle, VENUSAUR can Mega Evolve') does not name the button, so a player can finish the game without Mega Evolving. The party shows the stone only as the held item's name, which is clear enough. Found from the screens: the players could not tell us, their tool picks Mega for them.


## Proposed change
Three options to draw: (A) a small START tab on the trigger, in the style of the 'L MOVE INFO' tab; (B) one sentence after the trial's line and in the quest log: 'Press START while choosing a move.'; (C) both, and a MEGA chip in the move box once it is armed. Suggested: C, or B alone as the cheapest.


## Log

- Dec 26: filed (round 3).
- Dec 26: options drawn (sheet UI-025.png from app/dev_scripts/monotype_ui_options.py), on the move menu of
  grass-average-0-r3x54's VENUSAUR holding its stone. A: a START MEGA tab, made of the L MOVE INFO tab, standing on the
  DNA mark. B: the tab, and once armed a bright MEGA chip on the rim of the PP and type box. C: the tab, and once armed
  the move box's rim and ground in the stone's pink with a MEGA EVOLUTION READY plate on the rim. The words (the trial's
  line, the quest log: "Press START while choosing a move.") can be added to any of them.
  Two departures from the brief, for room: B's chip is not beside the type (a long type name leaves no space, and on the
  PP line it would hide the effectiveness arrow); C's words are on the rim above "PP", as they are 78 pixels in the
  narrowest font and the box is 72.
  Suggested: C. It is the only one that makes arming feel like a moment, which is the owner's aim; B is the cheaper one.
  Not checked: doubles; whether the two colours C changes are used elsewhere in the battle's text box; C's plate
  covers part of the EXP bar.
  Build, roughly: A, a new tab sprite (new graphic in app/graphics/battle_interface/) shown with the trigger, in
  app/src/battle_interface.c and battle_gimmick.c, about 50 lines. B, A plus a chip sprite, about 30 more. C, A plus
  the plate sprite, the box's colours in battle_controller_player.c and a colour per Mega Stone (from its item icon's
  palette), about 100 lines. Words: app/data/scripts/monotype_trials.inc and the quest log, about 10.
- Dec 26, the owner's picks from the three-round report: U10 option A: a START MEGA tab stands on the mark (part of idea I8, which the owner also said yes to).
