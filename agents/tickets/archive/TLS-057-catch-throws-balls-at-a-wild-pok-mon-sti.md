---
id: TLS-057
team: tools
owner_team: engineering
title: `catch` throws Balls at a wild Pokémon still over half HP instead of stopping first
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 48
found_by: tools lead
evidence: 366 catch calls in r2x54 ended with "Not weakened" and no catch, 785 Balls thrown, all 48 games (19% of 1914 catch calls); wild.py catch; TLS-029 Log "Open"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 28752
---

## What
When `catch` cannot weaken safely (lead under half HP, every attack might knock out, lead far over it) it now says why (TLS-029), but only after throwing all the Balls it was given. The reason was known before the first throw. Players spend their money, and the advice (send in another one) arrives when the Balls are gone. Round 1 had no such message, so the two rounds cannot be compared.

## Proposed change
With a reason not to weaken, stop before the first Ball and give the reason; throw at full HP only when asked (a word such as `weaken=false`) or with a Master Ball. Test: extend check_weaken in check_play.py.

## Log
- tools lead, r2x54: counted over the 48 games' session replies (both rounds); code read, nothing run in the game.
- coder: `catch` now throws no Ball where it cannot weaken: it says why and leaves the battle on. New argument `weaken=false` throws at it as it is (the Master Ball needs no asking). check_weaken and check_bag follow.
- coder: checks on t/TLS-053: check_play.py, check_server.py, check_harness.py, docs_check.py all passed.
