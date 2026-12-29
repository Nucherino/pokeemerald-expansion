---
id: UI-001
team: ui
owner_team: art
title: Show EXP and the held item in the party
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 14
found_by: players, fourth look
evidence: the players' reports of Dec 24 (agents/results/agent_reports.md)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 57051
---

## What
14 runs asked for the EXP bar and the held item on the party's cards.

## Proposed change
Three layouts for the owner to pick from.

## Log

Three layouts drawn as pictures for the owner (one redesign with UI-006; nothing in the game changed, nothing built
or tried in the emulator). Costs are read from `app/src/party_menu.c` and `data/party_menu.h`.

- **A, six rows:** windows 24 to 22 tiles wide and two tiles right; new icon and part positions; EXP bar in one unused row colour; item icons replace the small marker (six 16-tile sprites, up to six palettes: exactly the six then free, no spare). Battle and choose screens follow (same rows), cursor and switching unchanged. Risks: busy look, the item shown by picture only. Smallest.
- **B, two columns of three:** new card tiles in `monotype_party_gfx.py`; six windows six tiles high (about 500 tiles for 288 now, so the screen's tile numbers need reshuffling: they reach 0x3D3 of 0x3FF); item named in words (no new sprite or palette). Battle and choose follow (a double's lead pair is the top row); partner battles keep their own layout. Needs: grid cursor, switch slide by column, the message at the top for both bottom cards. Medium.
- **C, lead card and five rows:** two card shapes and their windows (about 310 tiles); compact rows in the small font; item icons as in A; icons cut to 24 rows there (41% of species lose some rows, 17% more than 3). Cursor works as now (left and right already go to the lead); the message window stops covering cards. Double battles need a rule for the second Pokémon out. Largest.
- **Would build B:** whole icons, the item's name readable, EXP on every card, no sprite limit.
- The owner picked layout B (two columns of three cards). Built together with UI-006 and UI-011: one redesign.
- Built as layout B. New `app/src/monotype/party_grid.c` (card, item name, EXP bar, cursor); card tiles in `monotype_party_gfx.py`; windows, sprites and messages in `party_menu.c`. BG2 has its own tile block now, so the window tiles fit. The players' tools (`party_cursor`), `check_play.py`, `screens.py` and the unit tests follow the grid.
- Differs from the drawing: chips 3 pixels apart, not 2; for a card of the right column the menus open at the left; ABLE, FIRST and so on replace HP and EXP.
- Pictures looked at: six, three and one Pokémon, every state, battles, a forced switch, choosing three, the tag battle, items, a TM, the switch's slide. Not seen: Day Care, move tutor, trade and Union Room choices, a real full-team partner battle (its screen was forced in the field).
- Checks: `make -j4` no warnings; `make check` 69 of 69 (`test/monotype.c`) and 3 of 3 (the party menu's); smoke 55 of 55; docs check clean. `check_play.py` run six times: four passes, the last two in a row. One run ended when mGBA stopped (its log was overwritten; the emulator's painter thread crashed on this machine about then). One met a wild Wynaut, whose Shadow Tag stopped a switch: `uncatchable` now clears the foe's Ability. Not run: `story_check.py`.
