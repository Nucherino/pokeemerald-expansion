---
id: TLS-013
team: tools
title: Lines said after a battle are dropped: a guardian's joining was never shown
status: building
needs_owner: no
size: small
seen: 2
found_by: players, night 1 (18 fresh games)
evidence: agents/mcp/play/battles.py:302 (keeps lines of 24+ characters) and tell() at battles.py:285-294 (keeps the last 3 spoken lines); notes of grass (bug-7) and steel (bug-7)
tokens: 0
---

## What
Grass beat the Petalburg Woods guardian with battle 'auto' and saw no message and no catch; a Master Ball appeared and the player thought the Breloom was gone. The game does say '... joined' and, with a full party, 'went to the PC' (app/data/scripts/monotype_trials.inc, TrialGuardianJoins), but the tool keeps only the last 3 spoken lines and drops those under 24 characters ('BRELOOM joined Aaa!' is 19). Steel's Devon Goods vanished from the bag with no word of who took them, which may be the same loss (unverified).

## Proposed change
After a battle, report every line a script says (or at least those about something received, joined or sent to the PC), with no length floor for them. A step in tests/play/check_play.py: beat a guardian with 'auto' and find 'joined' in the reply.

## Log

- Night 1 bugs round: cause found by reading the code; not reproduced.
