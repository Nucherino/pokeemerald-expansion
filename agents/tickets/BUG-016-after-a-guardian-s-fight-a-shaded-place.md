---
id: BUG-016
team: bugs
title: After a guardian's fight a shaded place stays twice as dark
status: approved
needs_owner: no
size: small
seen: 1
found_by: senior coder, UI-031
evidence: app/data/scripts/monotype_trials.inc:70-73,173-184 use a plain fadescreen; the den's same fault was seen and fixed in UI-031; trial places with shade: Petalburg Woods, Abandoned Ship rooms
tokens: 0
---

## What
In the Totem Den a plain `fadescreen` around the totem's fight left the shaded map twice as dark until the player left it (seen and fixed in UI-031 with `fadescreenswapbuffers`). The trial guardians' script and the practice fight after a trial use the same plain fade, and some trial places are shaded (Petalburg Woods, the Abandoned Ship's rooms) or foggy (Mt. Pyre's summit). Not yet seen on screen there.

## Proposed change
See it first (a picture before and after a guardian's fight in Petalburg Woods). If it shows, use the fade that keeps the weather's shade in those scripts, and add a story-check step as the den has.

## Log
