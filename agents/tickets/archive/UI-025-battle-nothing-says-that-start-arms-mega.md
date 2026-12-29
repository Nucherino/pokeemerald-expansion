---
id: UI-025
team: ui
owner_team: art
title: Battle: nothing says that START arms Mega Evolution, and the trigger has no label
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 1
found_by: ui-lead
evidence: screens of grass-average-0-r3x54 (move menu with Venusaurite held); app/data/scripts/monotype_trials.inc Common_Text_TrialDone2
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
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
- Dec 26: built, option A (branch t/UI-019). A START MEGA tab shows with the Mega trigger and slides and bobs with it
  (app/src/monotype/mega_tab.c; its picture from app/dev_scripts/monotype_mega_tab_gfx.py, made of the L MOVE INFO tab as
  on the sheet). It shares that tab's palette, so app/src/battle_interface.c frees the palette only when all of them are
  gone. One departure from the sheet, for room: for a double battle's second Pokemon the tab stands to the LEFT of the
  mark, not on it, because the partner's health box is there and covered it. Test: "Monotype: START MEGA stands on the
  trigger only while a Mega Evolution is possible" (passes). Pictures looked at: before and after START, no stone, the
  move description open, sliding in and out, TATE and LIZA with the Mega on the left and on the right.
  Not seen: a tag battle with a partner trainer, and the tab beside the Mega animation of the other branch.
  Checks on the branch with all three: make -j4 ok; make check 5753 passed of 6191, 0 failed (18 known failing, 18 assumptions failed, 393 to do, 9 expected failing); smoke.py 55/55; check_play.py passed; docs_check.py 0 missing.
