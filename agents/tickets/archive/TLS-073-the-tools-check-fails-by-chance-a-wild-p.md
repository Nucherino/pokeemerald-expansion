---
id: TLS-073
team: tools
owner_team: engineering
title: The tools check fails by chance: a wild Pokémon walks into a trip that is meant to be undisturbed, or a wild fight ends early
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 4
found_by: the orchestrator
evidence: tests/play/check_play.py: check_long_text (Route 119, twice), check_replies' Sand Tomb part (once), check_mega's repeat=3 PP count (once), Dec 26
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 105434
---

## What
`uv run tests/play/check_play.py` failed four times on Dec 26 for reasons of chance, on builds where a second run passed: a walking wild Pokémon met the player on a trip the check means to be free of wild Pokémon (the Repel's steps do not stop it, see the bugs ticket of the same day), and two parts count on a wild fight lasting a set number of turns. Each false failure costs a rerun of about 25 minutes before a batch can go to master.

## Proposed change
Make those parts independent of chance: stop walking wild Pokémon from appearing in the check's trips (for example by clearing them and their spawn timer, or once the Repel fault is fixed by a lead far above the team), and let the fight parts cope with a fight that ends early.

## Log
- Dec 27, built on t/BUG-012 (only `tests/play/check_play.py`; the walking ones are stopped by BUG-012's debug switch).
  - Route 119: safe by the Repel fix and by the switch. The rematch part had only the Repel: it has the switch too.
  - `check_mega` `repeat=3`: reproduced the cause. A foe of 999 HP with a low Defense (a Loudred, about 40) was down to
    13 HP after three Iron Tails, so a good roll ended the fight early. The rigged foe now has Defense 999.
  - `check_replies` Sand Tomb: the foe has 999 HP.
  - Two more chance failures met while running it, both put right: `check_bag`'s Tackle knocked the wild one out (its
    HP is 999 for those three moves), and on a loaded machine a trip to Norman came back "call `go` again" (the parts
    that run the tools in the check's own process now have 1800 s a call; those that try the limit set their own).
  - Checks: `check_play.py` passed three times in a row, 12 to 22 minutes a run (a fourth, between the first and the
    second, was cut off by a restart of the machine).
  - Not put right: mGBA itself sometimes crashes (a segfault in its painter thread, in `dmesg`, as in TLS-029) and the
    run it happens in fails ("mGBA stopped" or a lost connection): twice in the runs here.
