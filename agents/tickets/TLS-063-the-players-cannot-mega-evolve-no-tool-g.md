---
id: TLS-063
team: tools
title: The players cannot Mega Evolve: no tool gives a Mega Stone to hold or picks Mega in battle
status: open
needs_owner: no
size: normal
seen: 51
found_by: orchestrator
evidence: agents/mcp/play/battles.py (no Mega among battle's actions), agents/mcp/play/team.py (use_item does not give an item to hold), journals of the r2x54 games (37 name the Mega Ring, none a Mega of their own)
tokens: 0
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
