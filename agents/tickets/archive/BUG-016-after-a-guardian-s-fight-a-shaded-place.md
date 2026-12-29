---
id: BUG-016
team: bugs
owner_team: engineering
title: After a guardian's fight a shaded place stays twice as dark
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: senior coder, UI-031
evidence: app/data/scripts/monotype_trials.inc:70-73,173-184 use a plain fadescreen; the den's same fault was seen and fixed in UI-031; trial places with shade: Petalburg Woods, Abandoned Ship rooms
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 151822
---

## What
In the Totem Den a plain `fadescreen` around the totem's fight left the shaded map twice as dark until the player left it (seen and fixed in UI-031 with `fadescreenswapbuffers`). The trial guardians' script and the practice fight after a trial use the same plain fade, and some trial places are shaded (Petalburg Woods, the Abandoned Ship's rooms) or foggy (Mt. Pyre's summit). Not yet seen on screen there.

## Proposed change
See it first (a picture before and after a guardian's fight in Petalburg Woods). If it shows, use the fade that keeps the weather's shade in those scripts, and add a story-check step as the den has.

## Log
- Seen in Petalburg Woods (BUG's first guardian): darker after the fight. No change seen in fog (Rusturf Tunnel, Mt. Pyre) or on Route 119 by day; the Abandoned Ship's guardians stand on the deck, which has no weather. The mentor's own fades run only in Pokémon Centers (no weather): left.
- Fixed: the guardian's and the practice fight's fades are `fadescreenswapbuffers`. The story check's trial scene now compares a shaded place's colours after the fight with a fresh visit (failed before the fix). Not seen: a rainy or night-time route.
