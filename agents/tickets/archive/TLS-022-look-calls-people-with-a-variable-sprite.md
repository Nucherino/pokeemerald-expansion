---
id: TLS-022
team: tools
owner_team: engineering
title: look calls people with a variable sprite 'var 1', 'var 5'
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 3
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/looking.py:79; notes of grass and ice (Sky Pillar top), ghost (Shoal Cave guardian)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 242132
---

## What
A legendary or guardian whose picture is chosen at run time is listed as 'var 1' or 'var 5', so players did not know what stood in front of them.

## Proposed change
Name it from the species in the matching variable, or call it 'a Pokemon'.

## Log

- Night 1 bugs round: read in the code.
- Reproduced: a blocked road by Lilycove's Department Store named "VAR at (27, 7)"; `go(to="Skarmory")` on Mt. Chimney looked
  for a wild one while the guardian stood there. Cause: `look`, `go` and `blocked_by` took the name from the map file's
  `OBJ_EVENT_GFX_VAR_n` (the blocked road also cut "_0" off it).
- Change: `story.shows` names such a picture from what is on screen (on the current map, else the variable; on another map
  from the map's script and the save). `go` also takes a standing Pokémon's name when no wild one of it is in view.
- Where the story maps use one, and what the tools call it now:
  - VAR_5, the 20 trial maps: `SKARMORY, your type's guardian: go(to="guardian")`.
  - VAR_6, Route 118's den: `<species>, today's totem`.
  - VAR_0 in TerraCave_End, MarineCave_End: `<species>, a storm's legendary`; in DesertRuins, IslandCave, AncientTomb,
    CaveOfOrigin_B1F: `<species>, a legendary of your type`; VAR_0/VAR_1 on SkyPillar_Top and VAR_1 in SootopolisCity:
    `<species>, your type's own legendary`. From another map the species is "a Pokémon".
  - VAR_4, the mentors in the Centers, the den, Littleroot and Sootopolis: `your mentor`.
  - VAR_0 and VAR_3 (on the bike), the rival: `your rival MAY` or `your rival BRENDAN`. The same variable as the
    player's own picture in cutscenes (Route 111, Southern Island): `someone who looks like you`.
  - VAR_0 and VAR_1 on Route 117: `<species>, yours, at the Day Care`.
  - Lilycove's Center (the lady, her Pokémon) and Mauville's (the old man): the kind of person or the species.
  - The two bedrooms' dolls and decorations (VAR_0 to VAR_B): their own name, e.g. "pichu doll"; unset: `someone`.
  - Outside the story (Frontier, Trainer Hill, Union Room, contests): the kind of person the variable holds.
- Seen in a game (from `saves/cable-car.sav`, memory written): the guardian, the mentor in Fortree, the rival in Lilycove
  (`look`, `go`, blocked road), `go(to="landorus")` in Terra Cave. From the code only: the other legendaries, the totem,
  the Day Care, the decorations, Lilycove's lady, Mauville's old man, BRENDAN (the save is a boy's).
