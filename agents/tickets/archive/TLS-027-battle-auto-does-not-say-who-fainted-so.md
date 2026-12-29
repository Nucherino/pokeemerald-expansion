---
id: TLS-027
team: tools
owner_team: engineering
title: `battle` auto does not say who fainted, so a won fight reads as a display bug
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 5
found_by: players, round all54 (first pass)
evidence: agents/mcp/play/battles.py auto_battle (returns 'Beat X (...) in N turns.'); psychic-average-2, electric-average-0, electric-average-1, rock-average-1, grass-average-0
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 131483
---

## What
After an automatic fight the reply is one line. Later `state` shows party members at 0 HP and players report a wrong HP readout or a party that was 'not healed'. The faints were real.

## Proposed change
Add the fainted party members to auto_battle's line ('... 25 turns. Fainted: Pikachu, Joltik.'), as `catch` already does (wild.py `fainted`).

## Log
- Read in the code; the faints themselves not replayed.
- Fixed in `play/battles.py`: `auto_battle`'s line ends with `Fainted: A, B.`, naming those who had HP when it began
  and have none at its end; not on a loss or draw (all were down, and the game has healed them). On a trip, `tell`
  adds the names to the "N wild battles on the way." line and no longer cuts them off a long trainer line.
- `check_play.py` (check_faint) covers it: fails on the old `battles.py`, passes now. `check_play.py` and
  `check_server.py` passed. `make` not run (no game code).
- Not changed: `train` drops auto_battle's line, so its reply names no one (its "Team:" shows the HP). A faint in
  turns played by hand before `auto` is told only by those turns' own replies.
