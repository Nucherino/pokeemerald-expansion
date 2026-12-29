---
id: TLS-013
team: tools
owner_team: engineering
title: Lines said after a battle are dropped: a guardian's joining was never shown
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: players, night 1 (18 fresh games)
evidence: agents/mcp/play/battles.py:302 (keeps lines of 24+ characters) and tell() at battles.py:285-294 (keeps the last 3 spoken lines); notes of grass (bug-7) and steel (bug-7)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 233108
---

## What
Grass beat the Petalburg Woods guardian with battle 'auto' and saw no message and no catch; a Master Ball appeared and the player thought the Breloom was gone. The game does say '... joined' and, with a full party, 'went to the PC' (app/data/scripts/monotype_trials.inc, TrialGuardianJoins), but the tool keeps only the last 3 spoken lines and drops those under 24 characters ('BRELOOM joined Aaa!' is 19). Steel's Devon Goods vanished from the bag with no word of who took them, which may be the same loss (unverified).

## Proposed change
After a battle, report every line a script says (or at least those about something received, joined or sent to the PC), with no length floor for them. A step in tests/play/check_play.py: beat a guardian with 'auto' and find 'joined' in the reply.

## Log

- Night 1 bugs round: cause found by reading the code; not reproduced.
- Reproduced on the cable car save (Flying's guardian, full party): `battle` "auto" answered "Beat a wild SKARMORY
  (Lv36) in 1 turns. You can move." while the game had sent it to the PC and handed out the Sky Plate and a Master Ball.
  The cause is mostly not the length rule: the automatic battler reads on through the whole script after a battle and
  drops all of it. The Devon Goods are not taken silently (the game says "handed over the DEVON PARTS"): the same loss,
  by the last-lines rule (read in the scripts; shown with Steven's letter, not at the museum).
- Fix: `advance` keeps each line that is news (screen.is_news) and every player tool adds what its reply lacks
  (replies.with_news), plus key items that came or went without a word, and the money won or lost as one sum.
- Checks: check_play 4 runs, 3 all ok, 1 failed in check_bag (its wild Electrike paralysed Cyndaquil, so "used
  Tackle" never came: that step leaves the wild Pokémon to chance, not changed here); check_server ok; docs_check
  0 missing. Not checked: the Badge, evolution and full-Bag lines in a real game; the line for a key item taken
  silently (no test reaches it).
