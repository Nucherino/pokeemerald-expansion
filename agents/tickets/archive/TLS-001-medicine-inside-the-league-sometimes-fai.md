---
id: TLS-001
team: tools
owner_team: engineering
title: Medicine inside the League sometimes fails for the players' tool
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: the orchestrator
evidence: docs/HANDOFF.md
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 218088
---

## What
`use_item` fails now and then between the Elite Four's rooms.

## Proposed change
Reproduce with agents/players/lab.py on a saved game at the League.

## Log

- Cause: `use_item` with a Rare Candy while more are left stays on the party screen with two pages of stats and no
  text. The six B presses of the way out ran out and left the START menu open, in the League's rooms as elsewhere
  (the runs' talk in history at 79a0751049 shows it). Medicine itself worked in Sidney's and Phoebe's rooms.
- Fixed in `play/team.py`: the stat pages are pressed through with A, a START menu is closed too, and the reply says
  on whom the item had no effect (full HP, or fainted: REVIVE), when nothing was used, and refuses a party number
  that isn't there. An open question (Ether's "Restore which move?") is no longer called "not used up".
- Also found and fixed, outside the ticket: `fly` failed for every party ("No Pokémon's menu offered FLY"), because
  the party menu's struct grew two bytes (`play/services.py` now counts them from the source).
- Checks: `check_play.py` ok, with a new step for both that fails without each fix; `check_server.py` ok;
  `docs_check.py` ok. The first `check_play.py` run failed only because uv had not yet fetched `mcp_server.py`'s
  packages (`uv sync --script agents/mcp/mcp_server.py`).
- Not seen: a new move offered during a Rare Candy's stats.
