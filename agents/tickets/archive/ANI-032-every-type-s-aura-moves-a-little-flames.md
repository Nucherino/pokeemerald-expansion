---
id: ANI-032
team: animation
owner_team: art
title: Every type's aura moves a little: flames flicker, wings flap
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: owner
evidence: the owner, Dec 28: 'make all auras animated so it moves slightly for example the flames moving or the bugs flapping'
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 447661
---

## What
The owner asked (Dec 28) that every type's aura move slightly, as Fire's flames do: wings that flap, smoke that drifts, stones that bob. Some types' pieces stand still or only breathe with the rim.

## Proposed change
In `app/src/monotype/aura.c` (pictures from `app/dev_scripts/monotype_aura_gfx.py`): for each of the 18 types say what moves today, and give every type that stands still a small movement that suits it, within the frame's time (no frames lost at the action menu, singles and doubles). The shapes, colours and stages the owner approved stay; Dragon and Steel keep their original design. A looping clip of all 18 for the owner before it lands. Size: normal.

## Log
- Dec 28: the clip went to the owner: 13 of 18 types already moved; Flying, Poison, Rock, Water and Dark gained movement. Their word: "yes put all the aura movements into the game".
