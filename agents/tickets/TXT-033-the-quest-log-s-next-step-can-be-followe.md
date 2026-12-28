---
id: TXT-033
team: text
title: The quest log's Next Step can be followed step by step from the lab to the credits and the post-game: every story step has its own line that says where to go and how to get there
status: building
needs_owner: no
size: hard
seen: 1
found_by: the owner, playing 1.0, Dec 28
evidence: Owner: 'make sure the user can follow it step by step to the next part of the game until they beat it completely.' Today the Next Step entry (BufferMonotypeQuestEntry, QUEST_STORY, src/monotype/mentor.c) has a line per Badge (sStoryGoals: 'Earn your third BADGE. WATTSON's GYM is in MAUVILLE CITY.') and about 30 lines for steps the agents' runs lost time at; between them a step can go unsaid or give no way there (after Petalburg: nothing of Route 104 and Petalburg Woods; after Stern has the goods: nothing of Route 110; after Mt. Chimney, after Norman, after the Champion: to be audited against docs/STORY.md's 35 steps).
tokens: 0
---

## What


## Proposed change


## Log
- Dec 28, the orchestrator: what is to be built. An audit of every story step (docs/STORY.md, and Emerald's own steps
  it keeps: the Pokédex, Dad's Gym, the Devon errands, Mr. Briney, the bike is not needed, Surf after Norman, and so
  on) against the Next Step line shown there; a line for each step that has none, each saying the place and the way
  there from where the player stands (route, direction), in the game's style and within the panel (four lines of 220
  pixels); the post-game too (the League again, rematches, what is left). A test that fails on a gap: the story check
  reads the Next Step at each of its scenes and compares it with an ordered list. With it: `agents/mcp/play/story.py`,
  the lines `tests/play/check_play.py` expects, and docs/STORY.md (rule 6).
- Dec 28, the owner, added: "we should give the player hints of where to find the HMs in the houses in the town."
  Facts: a field move needs only its Badge (no HM, no Pokémon that knows it); the HMs are still handed over where
  Emerald has them, as moves to teach: Cut in the Cutter's house in Rustboro, Flash from the hiker in Granite Cave,
  Rock Smash in a house in Mauville, Strength in Rusturf Tunnel, Surf from Wally's father in Petalburg, Fly from the
  rival on Route 119, Dive from Steven in Mossdeep, Waterfall from Wallace in Sootopolis. To build, unless the owner
  says townspeople instead: a quest log entry "Field Moves" that says, for each, which Badge makes it work and where
  its HM is, the next one first.
- Dec 28, the owner: the quest log entry (not townspeople).
