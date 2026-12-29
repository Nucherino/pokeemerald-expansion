---
id: TLS-008
team: tools
owner_team: engineering
title: buy: say who can learn a TM, and do not promise Poké Balls that the Mart does not sell yet
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: players (normal, psychic, bug, ghost, rock, steel; night1)
evidence: bugs.md of normal-, psychic-, bug-, ghost-, rock- and steel-average-0-night1 (branches claude/night1-m1, m3, m4, m5)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 155105
---

## What
Two players bought a TM in Oldale that nobody in their party could learn (Swift for a Munchlax, Psybeam for an Abra) and reported that the shop gives no sign of who can learn it. The game's TM shop does show it (party icons, lit for those that can learn), but the players' buy tool reports the shop as text and leaves it out. Four players reported that Oldale's Mart sells no Poké Balls although the tool's hints said a Mart sells them: the Mart sells them only after the Pokédex.

## Proposed change
The buy tool's list of a TM shop says for each TM which party members can learn it (and that none can), as the screen does; buying a TM nobody can learn asks for a clear second call or warns in its reply. The hint about Poké Balls (agents/mcp/play/story.py or where it lives) says that Oldale's Mart has them only after the Pokédex. Steps in tests/play/check_play.py.

## Log

- What sent players to a Mart for Balls: `state`'s "Poké Balls: none (a Mart sells them)", the player brief's "`buy` Poké
  Balls early" and `catch`'s "buy some at a Mart". Oldale's Mart tests FLAG_ADVENTURE_STARTED, set in the lab when the
  Pokédex is handed over, together with 5 Poké Balls from the rival. All three now say so.
- `buy`: each TM in the list names who in the party can learn it ("all", "nobody"), decided as CanMonotypeLearnTm does,
  from the ROM's learnsets; buying a TM nobody can learn says so (the purchase goes through). No tool description changed.
- Checks: tests/play/check_play.py all steps ok (new steps: `state` before the Pokédex, the TM list, buying TM15),
  tests/play/check_server.py all checks passed, tests/docs_check.py 0 missing. A one-off script compared the TM moves
  (100) and four species' learnsets with the game's tables: they match.
- Not exercised in a run: the "all" wording (needs two party members) and `catch` with no Balls.
