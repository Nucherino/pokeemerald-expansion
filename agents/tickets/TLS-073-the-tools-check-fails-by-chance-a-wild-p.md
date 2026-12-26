---
id: TLS-073
team: tools
title: The tools check fails by chance: a wild Pokémon walks into a trip that is meant to be undisturbed, or a wild fight ends early
status: approved
needs_owner: no
size: small
seen: 4
found_by: the orchestrator
evidence: tests/play/check_play.py: check_long_text (Route 119, twice), check_replies' Sand Tomb part (once), check_mega's repeat=3 PP count (once), Dec 26
tokens: 0
---

## What
`uv run tests/play/check_play.py` failed four times on Dec 26 for reasons of chance, on builds where a second run passed: a walking wild Pokémon met the player on a trip the check means to be free of wild Pokémon (the Repel's steps do not stop it, see the bugs ticket of the same day), and two parts count on a wild fight lasting a set number of turns. Each false failure costs a rerun of about 25 minutes before a batch can go to master.

## Proposed change
Make those parts independent of chance: stop walking wild Pokémon from appearing in the check's trips (for example by clearing them and their spawn timer, or once the Repel fault is fixed by a lead far above the team), and let the fight parts cope with a fight that ends early.

## Log
