---
id: TLS-063
team: tools
owner_team: engineering
title: The players cannot Mega Evolve: no tool gives a Mega Stone to hold or picks Mega in battle
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 51
found_by: orchestrator
evidence: agents/mcp/play/battles.py (no Mega among battle's actions), agents/mcp/play/team.py (use_item does not give an item to hold), journals of the r2x54 games (37 name the Mega Ring, none a Mega of their own)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 327419
---

## What


## Proposed change


## Log

## What is wrong

The second trial gives every player a Mega Ring and their type's Mega Stone. The players' tools have no way to use
them: `use_item` only uses an item, it does not give one to hold, and `battle` has no Mega. The word "Mega" is in no
tool's description. So in both rounds of 54 games the bosses of the last Gyms and the League Mega Evolved and the
players never did. The win rates against Juan, the Elite Four and Wallace are those of a player without their
strongest tool, and "did your team feel powerful" was asked of players who never saw their own Mega.

## What to build

1. `use_item(item="GARCHOMPITE", pokemon=3)` (or a `hold` argument): give a held item to a party Pokémon from the
   bag, and take one back. Refuse with the reason when the Pokémon holds something or cannot use that stone.
2. `battle("fight 2 mega")`: Mega Evolve with that move (START on the move menu, then the move). The battle report
   says when it is possible ("can Mega Evolve"), and when it happened.
3. `auto` Mega Evolves on the first turn it can, as an average player would.
4. After the second trial, `state`'s next step says once: give the stone to hold and Mega Evolve in boss fights.
5. A part in `tests/play/check_play.py` that fails without it: a save with the ring and a stone, the stone given,
   a fight in which the report shows the Mega.

## Log
- Dec 26: found by the ideas agent ("no mention of Mega in the players' tools") and checked: `grep -ri mega
  agents/mcp` finds nothing; 37 journals of round 2 name the Mega Ring as a reward, none a Mega of their own.
  A tool fault, so it is built without asking. It changes what the late win rates mean: rounds 1 and 2 are players
  without Mega. Round 3's machines take it mid-run if it is ready before their players reach the second trial.
- Dec 26, built on t/TLS-063 (tools only: `agents/mcp/play/`; no ROM change, no new tool name, so a running fleet
  takes it at its next session):
  - `use_item(item, pokemon, hold=True)` gives a held item through START, POKéMON, ITEM, GIVE; a Mega Stone needs no
    `hold`. `item="take"` takes it back. Refused: a stone on another species, a Pokémon that holds something, an Egg,
    Key Items, TMs, mail.
  - `battle("fight N mega")` (with `foe 2` as before): START on the move list, checked against the game's own Mega
    symbol before the move is picked. The report says "(can Mega Evolve: fight N mega)" after your Pokémon's line.
  - "auto" (and so every fight `go` and `train` play) Mega Evolves at the first turn it can.
  - Once a run, with the ring and the stone in the bag, any reply says how to give it and Mega Evolve
    (`status.json`: `mega_told`). Games already past the second trial are told at their next call.
  - `check_play.py` `check_mega`, on `saves/league.sav` (it has the ring, STEELIXITE and a STEELIX in the PC; nothing
    written into the save): fails without the change at the one-time line.
  - Checks: `check_play.py` (all parts), `check_server.py`, `docs_check.py` passed. After them the double battle's
    offer was narrowed to the Pokémon that is choosing; `check_mega` and `check_switch` run again, passed.
  - Tried by hand: a Mega in a double battle (with `foe 2`). Not tried: a tag battle, and a give the game itself
    turns down ("It wouldn't match your type!").
  - Seen, not looked into: a line of garbled letters among the lines at the start of some battles.
