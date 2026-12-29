---
id: TLS-051
team: tools
owner_team: engineering
title: A refused switch gives no reason: the battle reply never says your Pokemon is trapped
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: tools lead
evidence: dragon-2 6:17, wild Gabite: "(Not switched ...: Cyclizar can't be switched out!)" and a bug report; agents/mcp/play/pokemon.py battle_text
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
The reply repeats the game's refusal, but the battle report never shows that the Pokemon is held (Sand Tomb and the like, or a trapping ability), so it reads as a bug. A person would have seen the trapping move's animation and message.

## Proposed change
Mark your own battler "trapped (Sand Tomb)" in the battle report while the game holds it, from the battle's own status.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- coder: cause. The battle report never read the volatile bits that hold a Pokémon in.
- coder: done. Your line says "trapped (Sand Tomb)" and the like, "rooted (Ingrain)", or "trapped (can't switch or run)" (bit places measured from `struct Volatiles`; Sand Tomb checked in check_play.py, the other two not). Trapping Abilities are named by the game's own refusal.
