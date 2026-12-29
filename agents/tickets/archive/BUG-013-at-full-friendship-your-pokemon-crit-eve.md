---
id: BUG-013
team: bugs
owner_team: engineering
title: At full friendship your Pokemon crit every other hit, dodge and hang on at 1 HP
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 2
found_by: bug team lead, round 4
evidence: agents/saved_runs/fairy-average-2-r4s/states/bug-11.sav (Clefable L47, friendship 255, Badge 6)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Players report far too many critical hits: 7 of 10 damaging moves in one Winona fight (fairy-average-2-r4s, Clefable), about 10 of 14 against Tate and Liza (normal-average-0-r4s). Cause: `app/include/config/battle.h:395` `B_AFFECTION_MECHANICS TRUE` (the base's setting). At friendship 255 a Pokemon of yours gets +2 crit stages (`app/src/battle_util.c:8048`, 1 in 2); at high friendship it also dodges by chance and survives at 1 HP (`battle_util.c:8176`, `:10793`). Friendship read from the saves: that Clefable 255; Arboliva and Snorlax in normal-average-0-r4s 255; 121 of the round's 126 final saves have a Pokemon at 255 among their six highest. Emerald has none of these effects. The simulator's teams probably do not have them either (not checked), so bosses may be easier for players than measured.
Reproduce: load the state above, check the friendship of the party, fight Winona and count "A critical hit!".

## Proposed change
Set `B_AFFECTION_MECHANICS` to FALSE (one line; a test in `tests/unit/monotype.c` that a max-friendship Pokemon has no crit bonus). It changes how hard fights are, so the owner says yes first.

## Log
