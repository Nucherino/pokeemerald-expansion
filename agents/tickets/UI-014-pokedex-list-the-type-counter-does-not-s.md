---
id: UI-014
team: ui
title: Pokedex list: the type counter does not say what it counts
status: open
needs_owner: yes
size: small
seen: 3
found_by: players, night 1 (18 fresh games), second half
evidence: notes of water, ghost, flying ('Water 12/155', 'Ghost 14/67' in the header)
tokens: 95368
---

## What
The list's header shows the type's name and two numbers. Players could not tell whether it counts species seen or caught, or why other types are listed below it.

## Proposed change
Label it, e.g. 'GHOST caught 14/67' (owner picks from a picture).

## Log

- Night 1 bugs round: filed from the notes; the screen was not looked at.
- Sketch (branch t/LOOKS2): `LOOK_DEX_COUNT` in `app/include/monotype_looks2.h`, code in `MonotypeDexListHeader`
  (`app/src/pokedex_plus_hgss.c`). A (0) today 'Seen 210  Own 20  Ground 18/78'. B (1) 'Ground caught 18/78'. C (2)
  'Ground own 18 of 78'. D (3) the list's caught ball before '18/78'. Where the longer line would run into 'SEARCH
  RESULTS' it is printed in the narrower font (looked at on a results page).
- Pick: B. A plain word that needs no learning; D is the tidiest but relies on knowing the ball.
- The real change: keep one branch of the switch; a picture from `screens.py OUT dex`. No generated graphics change.
