---
id: TXT-050
team: text
owner_team: player-experience
title: The mentor at Gym 5
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes to all nine
size: normal
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: app/src/monotype/mentor.c, line 619; agents/work/ideas-1/ledger.md, Jan 1, 23:45 UTC
depends_on: BUG-029
paths: app/dev_scripts/monotype_gym_advice.py, app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/mentor_text.h, app/src/monotype/mentor.c, app/src/monotype/loss.c, app/data/scripts/monotype_mentor.inc, app/data/maps/Route111, tests/unit/monotype/mentor.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
assignee: -
reviewer: -
tests: python3 app/dev_scripts/monotype_gym_advice.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Before each Gym from the second on the mentor names Pokémon and TMs and helps after a loss. Gym 5 has none of it, and no town.

## Expected outcome
After Flannery the mentor waits outdoors at Route 111's desert entrance, before the sand, with advice against Brandon for all 18 types. After a loss they give the TM and the way back. When the tower has fallen they are gone from there. The place by the Dig comes with the Dig.

## Proposed change
A Gym 5 row in the advice script; other rows the script would change stay as they are. Electric gets a TM of another type and a catch that helps. The quest log names the desert entrance, not a POKéMON CENTER. The row is made by the advice script from Brandon's team with its swaps by type (BAL-055) and TM Earthquake (BUG-029); the mentor's new lines at the desert entrance are in the builder's report line by line and are shown to the owner before this reaches dev.

## Accepted when
The tests that hold for every Gym (catchable and on sale by then, learnable, fits the box) run over Gym 5 with no empty row. A story-check stop meets the mentor there before Brandon, and not after the fall.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'BUG-029' (it was '-').
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes to all nine"
- 2027-01-02, orchestrator: proposed to approved. The owner, Jan 1, 2027, 23:45 UTC, answer 6 of part 1's nine: the mentor waits at Route 111's desert entrance, then by the Dig once the tower has fallen. Brandon's team and TM have the owner's picks of Jan 2.
