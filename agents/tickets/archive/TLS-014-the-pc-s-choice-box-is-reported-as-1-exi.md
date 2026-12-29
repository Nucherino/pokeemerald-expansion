---
id: TLS-014
team: tools
owner_team: engineering
title: The PC's choice box is reported as '1. EXIT' only
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: players, night 1 (18 fresh games)
evidence: agents/mcp/play/pokemon.py:183-200 (choices); app/src/script_menu.c:751 (CreatePCMultichoice draws its own lines); note of fairy (bug-10)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 217721
---

## What
At a Pokémon Center PC the screen shows SOMEONE'S PC / the player's PC / LOG OFF, but the tool's report lists only '1. EXIT', so a player cannot tell what to pick. The PC menu is not one of the game's fixed lists, so reading the list by its id gives the wrong one.

## Proposed change
Recognise the PC menu in choices() and give its real lines (they depend on FLAG_SYS_PC_LANETTE and FLAG_SYS_GAME_CLEAR). A step in tests/play/check_play.py.

## Log

- Night 1 bugs round: cause found by reading the code; not reproduced.
- Reproduced at a Center's PC ("1. EXIT"). The spray's box (a repel wears off, two kinds in the bag) had the same fault:
  it was reported as PETALBURG / SLATEPORT / EXIT. Cause: `choices` named the list by the box's number, but the PC, the
  ferry and the spray write their own lines into it.
- Changed: a choice box is now read off its window's pixels (`window_line` in `screen.py`), not from a list by number. A
  box it cannot read in full is not given as a list: the report shows the lines with # and says to use `keys`. The PC's
  box and storage menu point to the `pc` tool. Step `check_boxes` in `tests/play/check_play.py` (fails without the change).
- Matches the screen: the PC (also with Lanette and the champion's Hall of Fame), spray, ferry, the PokéNAV lesson's
  START menu, the exchange aide's list, and the fixed lists drawn one by one (except small-font prize and vending lists
  that no map uses: reported as unreadable).
- Give no list, only the menu's name and "use `keys`" (unchanged): the player's PC, its item storage, the scrolling
  lists of `ShowScrollableMultichoice`, the storage screen. Not reached: grid boxes, the trials' stat list (same path as
  the aide's).
- Checks: check_play three times, all ok; check_server ok; docs_check 0 missing.
