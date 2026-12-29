---
id: TLS-075
team: tools
owner_team: engineering
title: The players' tools misread game text: stat padding, POKéBLOCK, ORANGE MAIL
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 11
found_by: the orchestrator
evidence: none
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 110000
---

## What
Text the game shows correctly reaches the players wrong, and they report it as a game fault. The screen pictures are
clean.

1. Summary, SKILLS page: the replies carry a line like "ラ19 ラ14 ラ21" (9 games of round 4). The game formats the stats in
   `gStringVar4` (`app/src/pokemon_summary_screen.c`, about line 4036) with the padding byte 0x77, which the tools
   decode as the Japanese letter and report as a new text box.
2. PokeNav match call: "I gave a オカキクケ to my Goldeen" (dark-average-0-r4s). The text is `{POKEBLOCK}`
   (`app/data/text/match_call.inc:1223`), bytes 55 to 59, which the latin font draws as "POKeBLOCK" (checked in
   `app/graphics/fonts/latin_normal.png`). The base game's, not a fault on screen.
3. Mart list: an item named "199" (psychic-average-1-r4f). It is ORANGE MAIL: `ITEM_ORANGE_MAIL = FIRST_MAIL_INDEX` in
   `app/include/constants/items.h:272` is not a number, so the tools' name map misses it.

## Proposed change
In `agents/mcp/play/common.py`: decode byte 0x77 as a space and bytes 55 to 59 as "POKéBLOCK" (as PK and MN are done
in `CHARS`), and give ITEM_NAMES the aliased entry. In `screen.py`, do not report the stats layout as a text box while
the summary screen is open. An assertion each in the tools' checks.

## Log
- Dec 27, text lead, round 4: filed.
- Dec 27, coder: fixed in `agents/mcp/play/` (`common.py`, `screen.py`, `game.py`). Byte 0x77 reads as a space, 55-59 as
  "POKéBLOCK"; ITEM_NAMES follows aliases (ORANGE MAIL and CHERI BERRY were numbers; no other item, move or graphic
  number is unnamed; species: only 1573, SPECIES_EGG's marker). Same kind, found on the way: `{LV}`, `{LV_2}` ("met at
  È6"), the other two-byte signs, the named arrows. A text of numbers alone is no text box (by its shape: the summary's
  memory stays allocated after it closes). The "$" in the Hall of Fame is the male sign on screen, not the tools'
  (added to `known_not_faults.md`). Check: `check_play.py`, check_reading. Not changed: `agents/sim` reads move and item
  names without aliases, so it prints a number for 8 moves, ORANGE MAIL and CHERI BERRY.
