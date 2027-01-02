---
id: BUG-029
team: bugs
owner_team: engineering
title: The fifth Badge counts
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Earthquake. / C, the hourglass (recommended): the clearest shape, and it fits Brandon's line that the sand is running out.
size: hard
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: app/src/monotype/monotype.c, lines 312, 890 and 1087; agents/work/ideas-1/campaign-piece-1.md, CAMP-10
depends_on: BUG-025, BUG-026, TLS-313, BAL-053, UI-034, MAP-003, BUG-031, BUG-033
paths: app/src/event_data.c, app/include/constants/flags.h, app/src/monotype/, app/src/shop_criteria.c, app/src/battle_script_commands.c, app/graphics/trainer_card, app/data/maps/MirageTower_4F, app/data/maps/LavaridgeTown_Gym_1F, app/data/maps/PetalburgCity_Gym, app/data/maps/FortreeCity_Gym, app/data/maps/SootopolisCity, app/data/maps/EverGrandeCity, app/data/text/match_call.inc, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_card_gfx.py, app/dev_scripts/monotype_boss_text.py, tests/unit/monotype/, tests/play/story_check.py, docs/STORY.md, docs/DESIGN.md, agents/mcp/play/story.py
assignee: -
reviewer: -
tests: python3 app/dev_scripts/monotype_gym_tms.py; uv run tests/play/check_play.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Brandon's fight gives nothing, and the game counts eight Badges.

## Expected outcome
Brandon gives the fifth Badge, the MIRAGE BADGE, and TM Earthquake (the owner, Jan 2, 2027: 'Earthquake'). The Badge's picture is C, the hourglass, of agents/work/ideas-1/mirage-badge/ (badge-c.png; the owner, Jan 2, 2027). Norman is Gym 6 and his doors open at five Badges, so Brandon comes first. Everything counts nine. The League's door asks for all nine, and as today three legends and four rematches. The aura grows after Wattson and Winona, as today.

## Proposed change
- One row in the Badge table and in each table the build then asks for. TMs on sale: 22, 33, 50, 77, 85, 85, 90, 98, 100, 100, so each of today's Leaders meets today's shelf. Evolution items keep their counts.
- The step for Norman's doors moves from Flannery's win to Brandon's. Until the variety work sets a list, the new stretch has Norman's.
- Exchanges stay one at the start and one a Badge: ten, inside the owner's placeholder. Their number is written with one digit today and must take two.
- "All rematches won" goes by the eight Leaders who have one.
- Correct the lines that say four or eight Badges, and those that send the player from Flannery to Petalburg. BAL-052's story-check stop moves from Ever Grande to Sootopolis.

## Accepted when
Unit tests: the new Badge alone counts as one everywhere; no empty row at nine; ten exchanges read '10'; the aura changes at Wattson and Winona; Next Step names the tower, then Norman; the League's door is shut when any one Badge is missing; eight rematches give the Gold Bottle Cap; New Game+ starts with no Badge; Brandon's win gives TM Earthquake once. Story check: Norman's doors are shut at four Badges and open at five. The Badge's picture is badge-c.png, drawn in by the card's script and looked at on the card by an inspector. What lies in the Seafloor Cavern, where an Earthquake TM lies today, is not this ticket's.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'BUG-025, BUG-026, TLS-313, BAL-053, UI-034, MAP-003' (it was 'BUG-025, BUG-026, TLS-313, BAL-053').
- 2027-01-02, orchestrator: The owner, Jan 2, 2027: the fifth Badge is the MIRAGE BADGE (with Brandon's words, version B). Its picture is still to be shown.
- 2027-01-02, art.sprite-artist: Three pictures of the Mirage Badge drawn in agents/work/ideas-1/mirage-badge/ (A a stepped sand tower with a doorway; B a fossil claw; C an hourglass with its sand run out), silver like the eight, no new colour. An inspector looked three times: all three may be shown, in the order C, B, A; none says 'mirage' by itself. Not checked on the real screen.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Earthquake. / C, the hourglass (recommended): the clearest shape, and it fits Brandon's line that the sand is running out."
- 2027-01-02, orchestrator: proposed to approved. The owner, Jan 2, 2027: the TM and the Badge's picture (today's words), the Badge's name (with 'Brandon's words option 1 (B)'), and 'Yes to all nine' for Brandon before Norman and the aura; the shelf's counts are the late gifts' calendar ('Yes as in the calendar'); the exchange count is the owner's placeholder of nine to ten.
- 2027-01-02, orchestrator: Found by MAP-001's builder, to be corrected with this ticket's lines (app/dev_scripts/monotype_boss_text.py is in its paths): May's and Brendan's Match Call lines (MatchCall_Text_May6, MatchCall_Text_Brendan6) still say of the Mirage Tower 'It comes and goes in the desert, they say.', which MAP-001 made untrue. Old and new go into the report for the owner.
- 2027-01-02, the orchestrator: depends_on set to 'BUG-025, BUG-026, TLS-313, BAL-053, UI-034, MAP-003, BUG-031' (it was 'BUG-025, BUG-026, TLS-313, BAL-053, UI-034, MAP-003').
- 2027-01-02, bugs.analyst: For the builder's brief (bugs.analyst, Jan 2): gym_advice.h is indexed by the road's place (mentor.c:275, 344) and its script (monotype_gym_advice.py:48, 301-305: eight Gyms) is outside this ticket's paths, with TXT-050 after it: with eight rows Brandon would read Norman's advice, each later Gym the next Leader's, and Juan's row would be empty. Until TXT-050 the quest log would say the mentor waits before Brandon (mentor.c:616-620) with nobody there. story.py:154 reads the advice-heard bits by road place; the game stores them by Leader. BUG-033 comes before this ticket.
- 2027-01-02, the orchestrator: depends_on set to 'BUG-025, BUG-026, TLS-313, BAL-053, UI-034, MAP-003, BUG-031, BUG-033' (it was 'BUG-025, BUG-026, TLS-313, BAL-053, UI-034, MAP-003, BUG-031').
