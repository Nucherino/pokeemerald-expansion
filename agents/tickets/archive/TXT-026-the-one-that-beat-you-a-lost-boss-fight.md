---
id: TXT-026
team: text
owner_team: player-experience
title: The one that beat you: a lost boss fight leaves nothing behind on the next try
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the ideas pass after round 3
evidence: the three-round report, Ideas
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 344091
---

## What
A third or more of first tries at mid-game Gyms are lost, and the second try plays exactly as if the first had not happened.

## Proposed change
Idea I13: the game remembers which of the boss's Pokémon felled the most of the player's. On the next try, when it comes out: 'TORKOAL. The one that beat you.' When it falls: a short fanfare, 'REVENGE!', and a line from the boss. Once per boss. No balance change. Built after the boss lines (I1) and with the mentor's corner (I4).

## Log
- Dec 26, the owner's picks from the three-round report: yes to I13.
- Dec 27, built on `t/TXT-026` (from `t/TXT-024`): `app/src/monotype/revenge.c`, lines in `REVENGE`
  (`app/dev_scripts/monotype_boss_text.py`, 16: one a boss). The eight Leaders' first fights, and also the rival (after
  Route 103), Maxie's three fights, Archie, the Elite Four and Wallace: the others cost one unused variable (0x40FF, now
  `VAR_MONOTYPE_BEATEN_BY_OTHER`: who and which species), so only the last of them to beat the player is remembered.
- Choices: named after the send-out line and after the boss's last-Pokémon line; the super effective line is dropped when
  that hit is the one that fells it; `MUS_SLOTS_WIN` for the fanfare (not listened to); the name in capitals as the idea
  wrote it (battle messages print "Torkoal"); "once" is once per memory: a loss after the revenge makes a new one.

