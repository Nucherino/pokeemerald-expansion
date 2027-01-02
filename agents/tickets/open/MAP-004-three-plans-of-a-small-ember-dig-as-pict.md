---
id: MAP-004
team: maps
owner_team: art
title: Three plans of a small Ember Dig, as pictures
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes to all nine [the owner's own words, Jan 1, 2027, 23:45 UTC, to part 1's nine questions; answer 4: the Ember Dig is in part 1, small: one or two rooms; the owner listed the Ember Dig's map (three plans) among the things to be shown as pictures first. This ticket draws pictures only.]
size: small
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: agents/work/ideas-1/ledger.md, Jan 1, 23:45 UTC, answer 4
depends_on: -
paths: agents/work/ideas-1/ember-dig/
assignee: art.environment-artist
reviewer: maps.inspector-3
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
The Magma dig under the fallen tower has no map.

## Expected outcome
Three plans of one or two rooms, each room about a tower floor, for five grunts and Tabitha.

## Proposed change
Draw them with map_sketch.py from tiles the game has. Each says who stands where, whether wild Pokémon live there (none recommended), and where the pit is. The pit needs a square the standing tower covers, such as (19,57) on Route 111: (19,58) is the tower's own door.

## Accepted when
Each plan passes the map check's rules, the pictures were looked at, and the owner picked one.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes to all nine [the owner's own words, Jan 1, 2027, 23:45 UTC, to part 1's nine questions; answer 4: the Ember Dig is in part 1, small: one or two rooms; the owner listed the Ember Dig's map (three plans) among the things to be shown as pictures first. This ticket draws pictures only.]"
- 2027-01-02, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: assignee set to 'art.environment-artist' (it was '-').
- 2027-01-02, the orchestrator: approved to implementing.
- 2027-01-02, art.environment-artist: Drawn: three plans in agents/work/ideas-1/ember-dig/ (A one Magma room 22x17; B two sandstone rooms 16x11 and 15x9 with a braille seal; C an open trench 15x24) and the pit's place on Route 111, from the game's own tiles. The map check's code run on each sketch: 0 faults; every door and person reachable. Two fix rounds after the inspector's first look. Not done: nothing built or walked in the game; the pit's tile is new art, drawn after the owner's pick.
- 2027-01-02, the orchestrator: implementing to testing.
- 2027-01-02, the orchestrator: reviewer set to 'maps.inspector-3' (it was '-').
- 2027-01-02, maps.inspector-3: verdict accept for commit 6466b6d9ceaca656270b9325fa51269e479f8568: Looked at all four pictures twice. After the fixes: A, B and C fit to show, B the clearest; the Route 111 picture now marks the pit with an outline, not tiles. Left: C's ripple patches look pasted, its door is small; B's ladder rails rise above the wall top (may be the game's own).
- 2027-01-02, the orchestrator: testing to review.
- 2027-01-02, orchestrator: The owner, Jan 2, 2027: 'Ember Dig option 1 (B), but make the grunts unavoidable battles'. Plan B is picked; MAP-005 holds it.
