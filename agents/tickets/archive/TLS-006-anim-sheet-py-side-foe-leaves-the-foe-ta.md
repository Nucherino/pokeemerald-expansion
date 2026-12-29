---
id: TLS-006
team: tools
owner_team: engineering
title: anim_sheet.py --side foe leaves the foe targeting itself
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: the coder of ANI-004
evidence: tests/play/anim_sheet.py
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 151178
---

## What
With --side foe the foe's move is drawn as hitting the foe itself, so the hit lands on the user of the move and the sheet does not show what a player sees.

## Proposed change
Set the target to the player's Pokémon when the foe uses the move (a wrapper that does so was used for ANI-004's foe-side pictures).

## Log

Cause: at the action menu the wild Pokémon has already chosen Splash, aimed at itself. The tool swapped the move but
kept that target. The game redirects an ordinary single-target move aimed at its user, so those were drawn right
(Thunderbolt and Iron Head give byte-identical GIFs before and after). Spread moves hit nobody (Earthquake, Surf), and
Outrage and Stealth Rock landed on the foe's own side.

Change: the tool no longer writes gChosenMoveByBattler for the foe, so the game sees another move in the slot and
picks its target itself. Also: the printed line and sheet title name the frame the animation starts, and `--step N`.

Checked: Thunderbolt, Earthquake and Iron Head on both sides, sheets looked at (the hit lands on the other side and its
HP bar moves); a second run gave identical PNGs and GIFs. Foe side before and after: Outrage, Stealth Rock, Surf,
Swords Dance, Fly, Splash, Focus Punch. `--step` 1, 3 and 0. `tests/docs_check.py`.

To know: a foe-side damage roll can differ from older sheets (picking the target takes a random number). Focus Punch,
Beak Blast and Shell Trap show no set-up before the foe's announcement, which the sheet never included. A two-turn
move's sheet still shows the first turn only, on either side.
