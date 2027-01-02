---
id: BUG-029
team: bugs
owner_team: engineering
title: The fifth Badge counts
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: hard
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: app/src/monotype/monotype.c, lines 312, 890 and 1087; agents/work/ideas-1/campaign-piece-1.md, CAMP-10
depends_on: BUG-025, BUG-026, TLS-313, BAL-053, UI-034, MAP-003
paths: app/src/event_data.c, app/include/constants/flags.h, app/src/monotype/, app/src/shop_criteria.c, app/src/battle_script_commands.c, app/graphics/trainer_card, app/data/maps/MirageTower_4F, app/data/maps/LavaridgeTown_Gym_1F, app/data/maps/PetalburgCity_Gym, app/data/maps/FortreeCity_Gym, app/data/maps/SootopolisCity, app/data/maps/EverGrandeCity, app/data/text/match_call.inc, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_card_gfx.py, app/dev_scripts/monotype_boss_text.py, tests/unit/monotype/, tests/play/story_check.py, docs/STORY.md, docs/DESIGN.md, agents/mcp/play/story.py
assignee: -
reviewer: -
tests: python3 app/dev_scripts/monotype_gym_tms.py; uv run tests/play/check_play.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Brandon's fight gives nothing, and the game counts eight Badges.

## Expected outcome
Brandon gives the fifth Badge and a TM. Norman is Gym 6 and his doors open at five Badges, so Brandon comes first. Everything counts nine. The League's door asks for all nine, and as today three legends and four rematches. The aura grows after Wattson and Winona, as today.

## Proposed change
- One row in the Badge table and in each table the build then asks for. TMs on sale: 22, 33, 50, 77, 85, 85, 90, 98, 100, 100, so each of today's Leaders meets today's shelf. Evolution items keep their counts.
- The step for Norman's doors moves from Flannery's win to Brandon's. Until the variety work sets a list, the new stretch has Norman's.
- Exchanges stay one at the start and one a Badge: ten, inside the owner's placeholder. Their number is written with one digit today and must take two.
- "All rematches won" goes by the eight Leaders who have one.
- Correct the lines that say four or eight Badges, and those that send the player from Flannery to Petalburg. BAL-052's story-check stop moves from Ever Grande to Sootopolis.

## Accepted when
Unit tests: the new Badge alone counts as one everywhere; no empty row at nine; ten exchanges read "10"; the aura changes at Wattson and Winona; Next Step names the tower, then Norman; the League's door is shut when any one Badge is missing; eight rematches give the Gold Bottle Cap; New Game+ starts with no Badge. Story check: Norman's doors are shut at four Badges and open at five. The Badge's picture has the owner's yes.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'BUG-025, BUG-026, TLS-313, BAL-053, UI-034, MAP-003' (it was 'BUG-025, BUG-026, TLS-313, BAL-053').
- 2027-01-02, orchestrator: The owner, Jan 2, 2027: the fifth Badge is the MIRAGE BADGE (with Brandon's words, version B). Its picture is still to be shown.
