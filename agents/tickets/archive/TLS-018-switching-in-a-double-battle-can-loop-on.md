---
id: TLS-018
team: tools
owner_team: engineering
title: Switching in a double battle can loop on the party screen
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 4
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/battles.py:66-75 (no check that the Pokemon is already out); notes of fire (Cave of Origin), ghost (Victory Road), poison, steel (Space Center)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 328328
---

## What
In a double or tag battle `switch N` can leave 'Choose a POKeMON' coming back again and again. The tool refuses only fainted Pokemon, not the one already out beside you, which the game turns down. A steel player was asked for a replacement with nobody listed as able to fight. A poison player sent in the wrong Pokemon because the numbers did not match the screen.

## Proposed change
Refuse a Pokemon that is already out and say so; after a refused pick press B and report. Check the forced switch in a double and in Steven's tag battle on a save.

## Log

- Night 1 bugs round: the missing check read in the code; the loop, the empty list and the numbers not reproduced.
- Reproduced on a save (the twins on Route 104, STEVEN's tag battle). A pick of the one already out, of the other's
  pick this turn, or one the game turned down left the party screen up with no reason, again and again. In the tag
  battle the party screen puts your partner's Pokemon between yours: `switch 2` picked METANG and looped, `switch 3`
  sent in number 2, and the list left out a bench Pokemon ("Able to fight: ." with one left: the steel report). In a
  double battle a faint on the right read "keeps X in" though B could not leave.
- Not reproduced: a wrong Pokemon sent in outside a tag battle (in singles and doubles the numbers held after switches
  and faints). The poison player's wrong send-in in the Gym fits the screen's order, not proven: the screen lists the
  ones out first, the numbers are the party's order at the battle's start (BEEDRILL first in that fight).
- Changed: `bench` (pokemon.py) says who can come in, for `switch`, the list and the automatic battler; `send_in`
  (menus.py) presses B after a refused pick and reports the game's words; the tag battle's rows; a line when no one is
  left. Numbers stay `state`'s.
- Checks: `check_play.py` three times, all 12 lines ok (about 6.5 minutes a run); its new step `check_switch` fails
  without the change. `check_server.py` passed, `docs_check.py` 0 missing. Not checked: a trapped Pokemon (Shadow Tag
  and the like; the same path as a refused pick), and the numbers on a party screen found open by a resumed session.
