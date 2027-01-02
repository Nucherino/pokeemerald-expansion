# The engineering lead, campaign piece 1, final

## The Mirage Tower always stands, and can be climbed on foot
team: maps
owner_team: art
size: normal
needs_owner: yes
evidence: app/src/mirage_tower.c, line 310; agents/work/ideas-1/campaign-piece-1.md, CAMP-2
paths: app/src/mirage_tower.c, app/data/layouts/MirageTower_2F, app/data/maps/MirageTower_2F, app/data/maps/Route111, tests/unit/monotype/story.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
tests: python3 agents/orchestrator/map_check.py MirageTower_2F MirageTower_3F; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
### What
A coin toss decides whether the tower in Route 111's desert is there. Its second floor cracks under anyone without the Mach Bike.
### Expected outcome
Whoever can enter the desert finds the tower until it falls, and can walk all four floors. The third still needs Rock Smash.
### Proposed change
Drop the coin toss. Put solid floor on the second floor's path. Correct the hiker's line about a tower that comes and goes.
### Accepted when
A unit test asks 20 times: the tower stands each time, and is gone after the fall. A story-check stop walks from the door to the fossils without the bike. A picture of the floor was looked at.

## The Desert Underpass opens after Flannery
team: maps
owner_team: art
size: normal
needs_owner: yes
evidence: app/data/maps/Route114_FossilManiacsTunnel/scripts.inc, lines 7 and 16
paths: app/data/maps/Route114_FossilManiacsTunnel, app/data/maps/DesertUnderpass, app/data/scripts/hall_of_fame.inc, app/src/monotype/data/places.h, tests/unit/monotype/wild.c, tests/play/story_check.py, docs/STORY.md, docs/DESIGN.md, agents/mcp/play/story.py
tests: python3 agents/orchestrator/map_check.py DesertUnderpass Route114_FossilManiacsTunnel; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
### What
The tunnel under the desert opens after Juan, when nobody needs it.
### Expected outcome
With Flannery's Badge the Fossil Maniac lets the player in. Five trainers stand inside. Its wild Pokémon are those of Norman's stretch (Route 111's desert) until the variety work sets a list.
### Proposed change
Ask for Badge 4 in both checks. Place the five trainers. Give the map a row in places.h. Give the maniac a line for a player who comes before the tower fell. Correct the hint after the credits and DESIGN.md, line 518.
### Accepted when
A story-check stop is stopped with three Badges, enters with four and meets the five. A unit test finds the stretch's picks there for all 18 types. Both fail today.

## Brandon leads Gym 5 in the Mirage Tower, and the tower falls when the player leaves
team: maps
owner_team: art
size: hard
needs_owner: yes
evidence: app/data/maps/MirageTower_4F/scripts.inc; agents/work/ideas-1/ledger.md, Jan 1, 23:42 and 23:45 UTC
paths: app/data/maps/MirageTower_1F, app/data/maps/MirageTower_2F, app/data/maps/MirageTower_3F, app/data/maps/MirageTower_4F, app/data/maps/Route111, app/data/maps/DesertUnderpass, app/data/maps/BattleFrontier_BattlePyramidTop, app/src/monotype/lines.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
tests: python3 agents/orchestrator/map_check.py MirageTower_4F; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
### What
The tower is empty but for two fossils, and falls when one is taken.
### Expected outcome
Four trainers on the floors, four of the Gym, and Brandon before the fossils. Once he is beaten, the tower falls when the player leaves. He says so first, and the door asks once more. Only the tower is lost: a fossil left behind lies in the Underpass. This ticket gives no Badge yet.
### Proposed change
- Brandon stands at (6,6) on the top floor, the only way into the fossils' room, and steps aside when beaten.
- Taking a fossil no longer starts the fall, and its text no longer says so. One can be taken, as today. If none was, the Underpass gives both.
- The door (after a yes), Escape Rope and Dig all lead to (19,59) on Route 111, where today's scene plays. Its line fits one or both fossils left.
- After a blackout the tower stands until the next time the player leaves it, so the warning always comes first.
- VS screen and music as for other Leaders. A second greeting at the Battle Pyramid for a player who beat him.
### Accepted when
Story-check stops: no way to the fossils before the fight; a no at the door keeps the tower; leaving by the door and by Escape Rope makes it fall; with no fossil taken, both are had in the Underpass; a blackout leaves it standing. They fail today. Pictures of each floor and the VS screen were looked at. The owner said yes to Brandon's words.

## The fifth Badge counts
team: bugs
owner_team: engineering
size: hard
needs_owner: yes
evidence: app/src/monotype/monotype.c, lines 312, 890 and 1087; agents/work/ideas-1/campaign-piece-1.md, CAMP-10
depends_on: BUG-025, BUG-026, TLS-313, BAL-053
paths: app/src/event_data.c, app/include/constants/flags.h, app/src/monotype/, app/src/shop_criteria.c, app/src/battle_script_commands.c, app/graphics/trainer_card, app/data/maps/MirageTower_4F, app/data/maps/LavaridgeTown_Gym_1F, app/data/maps/PetalburgCity_Gym, app/data/maps/FortreeCity_Gym, app/data/maps/SootopolisCity, app/data/maps/EverGrandeCity, app/data/text/match_call.inc, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_card_gfx.py, app/dev_scripts/monotype_boss_text.py, tests/unit/monotype/, tests/play/story_check.py, docs/STORY.md, docs/DESIGN.md, agents/mcp/play/story.py
tests: python3 app/dev_scripts/monotype_gym_tms.py; uv run tests/play/check_play.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
### What
Brandon's fight gives nothing, and the game counts eight Badges.
### Expected outcome
Brandon gives the fifth Badge and a TM. Norman is Gym 6 and his doors open at five Badges, so Brandon comes first. Everything counts nine. The League's door asks for all nine, and as today three legends and four rematches. The aura grows after Wattson and Winona, as today.
### Proposed change
- One row in the Badge table and in each table the build then asks for. TMs on sale: 22, 33, 50, 77, 85, 85, 90, 98, 100, 100, so each of today's Leaders meets today's shelf. Evolution items keep their counts.
- The step for Norman's doors moves from Flannery's win to Brandon's. Until the variety work sets a list, the new stretch has Norman's.
- Exchanges stay one at the start and one a Badge: ten, inside the owner's placeholder. Their number is written with one digit today and must take two.
- "All rematches won" goes by the eight Leaders who have one.
- Correct the lines that say four or eight Badges, and those that send the player from Flannery to Petalburg. BAL-052's story-check stop moves from Ever Grande to Sootopolis.
### Accepted when
Unit tests: the new Badge alone counts as one everywhere; no empty row at nine; ten exchanges read "10"; the aura changes at Wattson and Winona; Next Step names the tower, then Norman; the League's door is shut when any one Badge is missing; eight rematches give the Gold Bottle Cap; New Game+ starts with no Badge. Story check: Norman's doors are shut at four Badges and open at five. The Badge's picture has the owner's yes.

## Everyone after Gym 5 is raised
team: balance
owner_team: balance
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-11; agents/orchestrator/raise_stretch.py
depends_on: TLS-314
paths: app/src/data/trainers.party, app/src/monotype/monotype.c, app/src/monotype/data/bosses.h, app/src/monotype/data/rivals.h, app/src/monotype/data/legendary_spots.h, app/src/monotype/trials.c, tests/unit/monotype/bosses.c, tests/unit/monotype/wild.c, docs/DESIGN.md
tests: python3 agents/orchestrator/level_curve.py; python3 agents/sim/check_sets.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
### What
With 20 more fights a team of six reaches Norman at about Lv. 46. He stands at 34.
### Expected outcome
Each Gym is above the last: Brandon 41, Norman 46, Winona 53, Tate and Liza 60, Juan 65, then the League as the owner picks (78, 79, 82, 81, 83 recommended).
### Proposed change
- raise_stretch.py, one run a stretch: NORMAN_1 +12, WINONA_1 +11, TATE_AND_LIZA_1 +10, JUAN_1 +6 with the eight rematches named, SIDNEY +11 with the other four of the League and the other ten grunts at the legendary spots named.
- By hand, with the same rise as their stretch: the rival's and Wally's later fights and their Badge counts, Maxie at Mossdeep, trials 2 and 3, the other five sleepers (+6), and the Totem Den (0, 15, 19, 24, 29, 41, 42, 43, 48, 57). The owner sees these in one table first.
- The wild ceiling sNextAces: 13, 18, 25, 33, 41, 46, 53, 60, 63, 74. The gap of 2 a Badge is not touched.
### Accepted when
A unit test: each Leader's ace is above the last, and each rematch is above Juan. A second: with nine Badges and a Lv. 78 team, wild Pokémon stand at 60 or more. Both fail before.

## The simulator knows nine Badges, Brandon, Tabitha and the first sleeper
team: tools
owner_team: engineering
size: normal
needs_owner: yes
evidence: app/src/monotype/teams.c, lines 30, 111 and 115; agents/sim/sim.py, line 144
depends_on: TLS-320
paths: app/src/monotype/teams.c, app/src/monotype/sim.c, app/include/monotype_sim.h, agents/sim/, tests/unit/monotype/sim.c, tests/unit/monotype/sim_levers.c
tests: make check -j4 TESTS="test/monotype/sim.c"; python3 -m unittest discover -s agents/sim/tests; python3 tests/evidence_check.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
### What
The simulator gives the sleepers only after the last Badge and does not know Brandon. So the Lv. 40 legendary before Norman cannot be measured.
### Expected outcome
Brandon and Tabitha can be fought, and every later boss meets a nine-Badge team, with or without the Desert Ruins' sleeper.
### Proposed change
Tie Surf, the legendary, guardians and sleepers to Leaders. Add both bosses to sim.py and the planner. A new switch first_sleeper: 0 none, 1 surely on the team, from Tabitha on.
### Accepted when
A unit test builds teams before Brandon, Tabitha, Norman and Winona and finds guardians and sleeper where the road gives them. Both settings are tested, and 0 changes no other team. plan.py prints lines for Brandon and for first_sleeper=1. No run is started.

## The mentor at Gym 5
team: text
owner_team: player-experience
size: normal
needs_owner: yes
evidence: app/src/monotype/mentor.c, line 619; agents/work/ideas-1/ledger.md, Jan 1, 23:45 UTC
paths: app/dev_scripts/monotype_gym_advice.py, app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/mentor_text.h, app/src/monotype/mentor.c, app/src/monotype/loss.c, app/data/scripts/monotype_mentor.inc, app/data/maps/Route111, tests/unit/monotype/mentor.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
tests: python3 app/dev_scripts/monotype_gym_advice.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
### What
Before each Gym from the second on the mentor names Pokémon and TMs and helps after a loss. Gym 5 has none of it, and no town.
### Expected outcome
After Flannery the mentor waits outdoors at Route 111's desert entrance, before the sand, with advice against Brandon for all 18 types. After a loss they give the TM and the way back. When the tower has fallen they are gone from there. The place by the Dig comes with the Dig.
### Proposed change
A Gym 5 row in the advice script; other rows the script would change stay as they are. Electric gets a TM of another type and a catch that helps. The quest log names the desert entrance, not a POKéMON CENTER.
### Accepted when
The tests that hold for every Gym (catchable and on sale by then, learnable, fits the box) run over Gym 5 with no empty row. A story-check stop meets the mentor there before Brandon, and not after the fall.

## The first seal mark opens the Desert Ruins
team: story
owner_team: player-experience
size: hard
needs_owner: yes
evidence: app/data/maps/Route111/scripts.inc, line 9; app/src/party_menu.c, line 3196
paths: app/src/party_menu.c, app/include/constants/flags.h, app/src/monotype/data/legendary_spots.h, app/src/monotype/quest_log.c, app/src/monotype/mentor.c, app/src/monotype/monotype.c, app/src/data/trainers.party, app/data/maps/Route111, app/data/maps/DesertRuins, app/data/maps/MirageTower_4F, tests/unit/monotype/story.c, tests/unit/monotype/screens.c, tests/play/story_check.py, docs/STORY.md, docs/DESIGN.md, agents/mcp/play/story.py
tests: make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
### What
The three ruins open together after Juan, by a puzzle under the sea. The Desert Ruins' sleeper is Lv. 51.
### Expected outcome
Brandon gives the mark with the Badge. Only the Desert Ruins open, and the sleeper there is Lv. 40. It counts for the League, caught or beaten.
### Proposed change
A flag of its own for this door. Rock Smash is offered in the party menu from Wattson's Badge; Dig stays late. The two Magma grunts go to 39 with words that fit this point.
### Accepted when
Unit tests: with the mark alone this door is open and the other two are shut; Rock Smash is offered with Badge 3 and Dig is not. A story-check stop goes from the tower to the sleeper. All fail today.

## Three plans of a small Ember Dig, as pictures
team: maps
owner_team: art
size: small
needs_owner: yes
evidence: agents/work/ideas-1/ledger.md, Jan 1, 23:45 UTC, answer 4
paths: agents/work/ideas-1/ember-dig/
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
### What
The Magma dig under the fallen tower has no map.
### Expected outcome
Three plans of one or two rooms, each room about a tower floor, for five grunts and Tabitha.
### Proposed change
Draw them with map_sketch.py from tiles the game has. Each says who stands where, whether wild Pokémon live there (none recommended), and where the pit is. The pit needs a square the standing tower covers, such as (19,57) on Route 111: (19,58) is the tower's own door.
### Accepted when
Each plan passes the map check's rules, the pictures were looked at, and the owner picked one.

## The Ember Dig, and Tabitha
team: maps
owner_team: art
size: hard
needs_owner: yes
evidence: agents/work/ideas-1/story-1-campaign-v4.md, "The locks"
paths: app/data/maps/map_groups.json, app/data/layouts/layouts.json, app/data/layouts/EmberDig, app/data/layouts/Route111_NoMirageTower, app/src/mirage_tower.c, app/data/maps/Route111, app/data/maps/EmberDig, app/src/monotype/mentor.c, app/src/monotype/data/places.h, app/src/monotype/data/quests.h, app/dev_scripts/monotype_boss_text.py, app/src/monotype/data/boss_text.h, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
tests: python3 agents/orchestrator/map_check.py EmberDig; uv run tests/play/check_harness.py; uv run tests/play/check_double_ko.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
### What
Nothing explains the tower's fall, and Magma is not seen between the volcano and the hideouts.
### Expected outcome
Where the tower stood there is a pit. Below, five grunts and Tabitha (Lv. 42) dig for the seal and fail. Beaten, they leave. It is optional. The mentor waits by the pit until Tabitha is beaten, and says that Norman is next.
### Proposed change
Build the picked plan as a new map at the end of its group. The pit shows in the fallen layout and in the fall's last picture. Tabitha's words fit a player with and without the sleeper.
### Accepted when
A story-check stop cannot enter before the fall, enters after it, meets the mentor, beats Tabitha and finds the cave empty. Pictures were looked at.

## The Trainer Card and the counters for fourteen Badges
team: ui
owner_team: art
size: hard
needs_owner: yes
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-6; agents/work/ideas-1/trainer-card/
depends_on: BUG-025
paths: app/src/trainer_card.c, app/src/monotype/trainer_card.c, app/src/monotype/quest_log.c, app/src/menu.c, app/src/main_menu.c, app/graphics/trainer_card, app/dev_scripts/monotype_card_gfx.py, tests/unit/monotype/screens.c, docs/DESIGN.md
tests: uv run --with pillow app/dev_scripts/monotype_card_gfx.py; make check -j4 TESTS="test/monotype/screens.c"; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
### What
Eight Badges fill the card's row. A ninth has no place, and a count of ten breaks three other screens.
### Expected outcome
The card shows as many places as the game has Gyms, from eight to fourteen, in the layout the owner picks from three pictures. Counts read right at ten and more.
### Proposed change
Redraw the card's two sides by their script. The best-times side has one ink colour a Gym: nine fit, fourteen need shared inks (app/src/monotype/trainer_card.c). Widen the count on the Continue screen, in the save window and in the quest log. The layout, and whether part 1 shows nine places or fourteen with five empty, are the owner's pick.
### Accepted when
A test in tests/unit/monotype/screens.c finds a place on the card for 8, 9 and 14 Badges, none outside the screen and none on another. A second writes counts of 9, 10 and 14. Both fail today. Pictures of the card at 8, 9 and 14 were looked at by an inspector. The owner picked the layout.

## Room for the new trainers, and their teams
team: balance
owner_team: balance
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-7; agents/work/ideas-1/campaign-piece-1-final.md, question 1
depends_on: TLS-313
paths: app/include/constants/opponents.h, app/src/data/trainers.party, app/src/monotype/data/bosses.h, tests/unit/monotype/bosses.c
tests: make check -j4 TESTS="test/monotype/bosses.c"; python3 agents/sim/check_sets.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
### What
All 864 trainer places are taken. Part 1 needs 20, the whole road 107 (the plan, "The ladder").
### Expected outcome
20 new trainers stand ready in the files, not yet placed: 5 in the Underpass, 4 on the tower's floors, 4 of the Gym, Brandon, 5 in the Ember Dig, Tabitha.
### Proposed change
Raise the limit once, for the whole campaign (a save from before does not load rightly after it; docs/DESIGN.md allows that). Levels by the plan's model: Underpass and floors 37, Gym trainers 39, Brandon's ace 41, Dig 38, Tabitha 42. Brandon gets a new entry as a Leader; the one he has is the Battle Frontier's. His team, and whether it changes with the player's type, is the owner's pick from the Balance lead's table.
### Accepted when
A test in tests/unit/monotype/bosses.c finds all 20 with legal teams and the levels above, and Brandon with the class of a Leader and the team the owner picked. It fails without them.
