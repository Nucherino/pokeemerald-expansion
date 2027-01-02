---
id: STY-001
team: story
owner_team: player-experience
title: The first seal mark opens the Desert Ruins
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes to all nine
size: hard
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: app/data/maps/Route111/scripts.inc, line 9; app/src/party_menu.c, line 3196
depends_on: BUG-029, BAL-054, TLS-321, TXT-050
paths: app/src/party_menu.c, app/include/constants/flags.h, app/src/monotype/data/legendary_spots.h, app/src/monotype/quest_log.c, app/src/monotype/mentor.c, app/src/monotype/monotype.c, app/src/data/trainers.party, app/data/maps/Route111, app/data/maps/DesertRuins, app/data/maps/MirageTower_4F, tests/unit/monotype/story.c, tests/unit/monotype/screens.c, tests/play/story_check.py, docs/STORY.md, docs/DESIGN.md, agents/mcp/play/story.py
assignee: -
reviewer: -
tests: make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
The three ruins open together after Juan, by a puzzle under the sea. The Desert Ruins' sleeper is Lv. 51.

## Expected outcome
Brandon gives the mark with the Badge. Only the Desert Ruins open, and the sleeper there is Lv. 40. It counts for the League, caught or beaten.

## Proposed change
A flag of its own for this door. Rock Smash is offered in the party menu from Wattson's Badge; Dig stays late. The two Magma grunts go to 39 with words that fit this point. The sleeper's Lv. 40 and the grunts' 39 are the table's (agents/work/ideas-1/part-1-balance-tables.md). The two grunts' new words, and any other new line, are in the builder's report line by line, old beside new, and are shown to the owner before this reaches dev.

## Accepted when
Unit tests: with the mark alone this door is open and the other two are shut; Rock Smash is offered with Badge 3 and Dig is not. A story-check stop goes from the tower to the sleeper. All fail today.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'BUG-029, BAL-054, TLS-321, TXT-050' (it was '-').
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes to all nine"
- 2027-01-02, orchestrator: proposed to approved. The owner, Jan 1, 2027, 23:45 UTC, answer 3 of part 1's nine: a legendary at Lv. 40 before Norman stays, and is measured; the levels are the table's, which the owner approved on Jan 2 (BAL-054).
