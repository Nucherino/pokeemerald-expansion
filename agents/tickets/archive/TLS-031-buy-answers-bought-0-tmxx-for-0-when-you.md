---
id: TLS-031
team: tools
owner_team: engineering
title: `buy` answers 'Bought 0 TMxx for 0' when you already own the TM
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 11
found_by: players, round all54 (first pass)
evidence: agents/mcp/play/services.py buy (the `Bought {got}` line); fire-average-0, ice-average-1 (two reports)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
A TM can be bought only once (it is reusable). Asking for one already in the bag, or two of one, gets 'Bought 0 TM12 for 0' with no reason, and players think the TM clerk cannot be used.

## Proposed change
Before buying, say 'You already have TM12 (TMs are reusable)'; with quantity over 1 for a TM, say one was bought.

## Log
- Read in the code; not run.
- tools lead, all54: 'Bought 0' appears 27 times in 11 of the 52 runs' replies.
- Cause: the shop will not sell a TM that is owned, and `buy` reported the bag's difference, 0.
- Fix: a TM already in the bag is refused with the reason before anything is pressed; a quantity over 1 buys one and says so; any other sale of 0 says the shop would not sell it; the money refusal names price and money.
- Step in check_play.py `check_tools`. Not exercised: a TM that is only in the PC (the "would not sell" line).
