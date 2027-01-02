# Part 1 of The Fourteen: the sixteen drafts made final

*By the engineering lead, Jan 2, 2027, 01:34 UTC. The lead reported by reply, having no tool to write; the orchestrator
stored its report as it came. It takes in the owner's answers of Jan 1, 23:42 UTC to Jan 2 (`ledger.md`). The drafts it
starts from are in `campaign-piece-1.md`. No ticket below is filed or approved by this paper: each is filed
`needs_owner: yes` and approved only on recorded words that cover it.*

Read only: nothing built, started or changed. Two Python tools were run without writing: `raise_stretch.py` as a dry run, and a scratch copy of the ladder script. BAL-052, BAL-053 and TLS-320 were approved at 01:31 UTC while I read, and BUG-025 went to its builder. Both are taken in below.

## 1. The sixteen

"Nine" = the ledger's answers under "Yes to all nine". "Unseen" = the owner's words of Jan 1, about 18:00: "Yes build those tickets of campaign piece 1 that a player cannot see and that need no choice, art, map or words from you".

|CAMP|Answers change|Ticket|Wave; waits for|State with the owner|
|-|-|-|-|-|
|1 one list|nothing|BUG-025, with its builder|1|covered: Unseen|
|2 tower stands|question closed|file|1; nothing|covered: Nine (7) "The tower always stands and needs no bike"|
|3 level script|nothing|TLS-314, built, in review|done|covered: Unseen|
|4 tied to Leaders|nothing (see part 3)|BUG-026, approved|2; BUG-025|covered: Unseen|
|5 tools|nothing|TLS-313, approved|2; BUG-025|covered: Unseen|
|6 card|nothing; file the draft|file|2; BUG-025|**picture first**: three cards. Nine places or fourteen is picked with them|
|7 twenty trainers|nothing; file the draft|file|3; TLS-313|**open**, question 1|
|8 Underpass|wild list set|file|5; 7|covered: Nine (8) "The Underpass uses the wild lists of Norman's stretch for now". The five teams come with 7|
|9 Brandon's tower|when it falls; fossils|file|6; 2, 7, 8|**words first**: Brandon's. The fall is covered: Nine (5), and B "nothing the player carries is ever lost"|
|10 fifth Badge|four questions closed|file|7; BUG-026, TLS-313, BAL-053, 6, 9|**picture first**: the Badge and its name. Rest covered: Nine (2), (9); E; the door by "Yes to all the recommendations for the six story decisions"|
|11 levels|rise now|file|8; 10|**open**, question 2. Covered only: Nine (1) "All later levels are raised now for nine Badges", and Norman at 46|
|12 simulator|must measure the Lv. 40 sleeper|file|8; 10, TLS-320|covered: Unseen (it has no choice of its own). Each run needs its own dated yes|
|13 mentor|his two places|file|8; 10|covered: Nine (6)|
|14 first mark|stays, measured|file|9; 11, 12, 13|covered: Nine (3) "A legendary at Lv. 40 before Norman stays, and is measured". Tell the owner that Rock Smash must then be offered from Wattson's Badge: the ruin's inner wall asks for it|
|15 three Dig plans|small|file|1; nothing|covered to draw: Nine (4) "in part 1, small: one or two rooms"|
|16 Ember Dig|in part 1|file|10; 14, 15|**picture first**: one plan picked|

**Question 1 (CAMP-7): whose team does Brandon bring at Lv. 41?**
- **Usual:** one team for all types.
- **Best fit:** six with swaps by the player's type, as the other Leaders have. Start from Claydol, Golurk and Flygon, with three Ground at most against Electric. The Balance lead writes the table, the owner says yes to it.
- **Other:** his Battle Pyramid team, lowered.

**Question 2 (CAMP-11): where does the League stand?** Up to Juan the ladder is 41, 46, 53, 60, 65.
- **Usual:** today's distance kept, 75, 76, 79, 78, 80.
- **Best fit:** the model, 78, 79, 82, 81, 83. At the ace's level Sidney is already won 88 times in 100, the top of the band.
- **Other:** simulate both, then choose.

My rerun gives the same aces from Brandon to Juan. Sidney comes out at 79 when all eight rematches are fought and about 70 without them. That gap is why this stays a question.

## 2. The changed tickets

GAME = the four of the game: `make -j4`, `make check -j4`, `uv run tests/play/smoke.py`, `uv run tests/play/story_check.py -j 4`. Replace GAME and the CAMP names when filing. CAMP-6 and CAMP-7 are filed from the draft. All are `needs_owner: yes`.

```
# The engineering lead, campaign piece 1, final

## The Mirage Tower always stands, and can be climbed on foot
team: maps
owner_team: art
size: normal
needs_owner: yes
evidence: app/src/mirage_tower.c, line 310; agents/work/ideas-1/campaign-piece-1.md, CAMP-2
paths: app/src/mirage_tower.c, app/data/layouts/MirageTower_2F, app/data/maps/MirageTower_2F, app/data/maps/Route111, tests/unit/monotype/story.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
tests: python3 agents/orchestrator/map_check.py MirageTower_2F MirageTower_3F; GAME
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
depends_on: CAMP-7
paths: app/data/maps/Route114_FossilManiacsTunnel, app/data/maps/DesertUnderpass, app/data/scripts/hall_of_fame.inc, app/src/monotype/data/places.h, tests/unit/monotype/wild.c, tests/play/story_check.py, docs/STORY.md, docs/DESIGN.md, agents/mcp/play/story.py
tests: python3 agents/orchestrator/map_check.py DesertUnderpass Route114_FossilManiacsTunnel; GAME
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
depends_on: CAMP-2, CAMP-7, CAMP-8
paths: app/data/maps/MirageTower_1F, app/data/maps/MirageTower_2F, app/data/maps/MirageTower_3F, app/data/maps/MirageTower_4F, app/data/maps/Route111, app/data/maps/DesertUnderpass, app/data/maps/BattleFrontier_BattlePyramidTop, app/src/monotype/lines.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
tests: python3 agents/orchestrator/map_check.py MirageTower_4F; GAME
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
depends_on: BUG-025, BUG-026, TLS-313, BAL-053, CAMP-6, CAMP-9
paths: app/src/event_data.c, app/include/constants/flags.h, app/src/monotype/, app/src/shop_criteria.c, app/src/battle_script_commands.c, app/graphics/trainer_card, app/data/maps/MirageTower_4F, app/data/maps/LavaridgeTown_Gym_1F, app/data/maps/PetalburgCity_Gym, app/data/maps/FortreeCity_Gym, app/data/maps/SootopolisCity, app/data/maps/EverGrandeCity, app/data/text/match_call.inc, app/dev_scripts/monotype_gym_tms.py, app/dev_scripts/monotype_card_gfx.py, app/dev_scripts/monotype_boss_text.py, tests/unit/monotype/, tests/play/story_check.py, docs/STORY.md, docs/DESIGN.md, agents/mcp/play/story.py
tests: python3 app/dev_scripts/monotype_gym_tms.py; uv run tests/play/check_play.py; GAME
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
depends_on: TLS-314, CAMP-10
paths: app/src/data/trainers.party, app/src/monotype/monotype.c, app/src/monotype/data/bosses.h, app/src/monotype/data/rivals.h, app/src/monotype/data/legendary_spots.h, app/src/monotype/trials.c, tests/unit/monotype/bosses.c, tests/unit/monotype/wild.c, docs/DESIGN.md
tests: python3 agents/orchestrator/level_curve.py; python3 agents/sim/check_sets.py; GAME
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
depends_on: CAMP-10, TLS-320
paths: app/src/monotype/teams.c, app/src/monotype/sim.c, app/include/monotype_sim.h, agents/sim/, tests/unit/monotype/sim.c, tests/unit/monotype/sim_levers.c
tests: the sim unit tests (`TESTS="test/monotype/sim.c"`), the simulator's own tests under agents/sim/tests, python3 tests/evidence_check.py; GAME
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
depends_on: CAMP-10
paths: app/dev_scripts/monotype_gym_advice.py, app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/gym_advice.h, app/src/monotype/data/mentor_text.h, app/src/monotype/mentor.c, app/src/monotype/loss.c, app/data/scripts/monotype_mentor.inc, app/data/maps/Route111, tests/unit/monotype/mentor.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
tests: python3 app/dev_scripts/monotype_gym_advice.py; GAME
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
depends_on: CAMP-10, CAMP-11, CAMP-12, CAMP-13
paths: app/src/party_menu.c, app/include/constants/flags.h, app/src/monotype/data/legendary_spots.h, app/src/monotype/quest_log.c, app/src/monotype/mentor.c, app/src/monotype/monotype.c, app/src/data/trainers.party, app/data/maps/Route111, app/data/maps/DesertRuins, app/data/maps/MirageTower_4F, tests/unit/monotype/story.c, tests/unit/monotype/screens.c, tests/play/story_check.py, docs/STORY.md, docs/DESIGN.md, agents/mcp/play/story.py
tests: GAME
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
depends_on: CAMP-7, CAMP-9, CAMP-14, CAMP-15
paths: app/data/maps/map_groups.json, app/data/layouts/layouts.json, app/data/layouts/EmberDig, app/data/layouts/Route111_NoMirageTower, app/src/mirage_tower.c, app/data/maps/Route111, app/data/maps/EmberDig, app/src/monotype/mentor.c, app/src/monotype/data/places.h, app/src/monotype/data/quests.h, app/dev_scripts/monotype_boss_text.py, app/src/monotype/data/boss_text.h, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
tests: python3 agents/orchestrator/map_check.py EmberDig; uv run tests/play/check_harness.py; uv run tests/play/check_double_ko.py; GAME
### What
Nothing explains the tower's fall, and Magma is not seen between the volcano and the hideouts.
### Expected outcome
Where the tower stood there is a pit. Below, five grunts and Tabitha (Lv. 42) dig for the seal and fail. Beaten, they leave. It is optional. The mentor waits by the pit until Tabitha is beaten, and says that Norman is next.
### Proposed change
Build the picked plan as a new map at the end of its group. The pit shows in the fallen layout and in the fall's last picture. Tabitha's words fit a player with and without the sleeper.
### Accepted when
A story-check stop cannot enter before the fall, enters after it, meets the mentor, beats Tabitha and finds the cave empty. Pictures were looked at.
```

**What measures the Lv. 40 legendary:** jobs of the kind `sim-share`, queued after CAMP-14:
`python3 agents/sim/calibration/plan.py --first 60 --bosses NORMAN_1 WINONA_1 TATE_AND_LIZA_1 --lever first_sleeper=1`, piped into `sim_jobs.py`, and the same line without the lever on the same build. That is about 58,000 fights, 6.5 hours at the planner's assumed speed. The standing yes ends on Jan 7.

## 3. What the newer decisions touch

- **Wild rule.** The gap counts Badges, so it is right at nine (18) without new code. Only the ceiling needs a tenth entry. BUG-026 names the wild rule but is older than BAL-051: tell its builder that the gap stays a count and only the "8 under" exception moves with the Leaders.
- **Late gifts.** They count Badges, so in part 1 alone Badge 8 is Tate and Liza. Stone 1 and trial 3 then come together, against the calendar's spreading rule. Part 2 ends that, since Winona becomes the eighth. The Assault Vest is on sale before part 1's League, and that is unmeasured.
- **Exchanges.** The calendar's column would give eight at nine Badges, fewer than today. I followed the owner's E.
- **Walls.** Grass and Fairy in Koga's no-Bag Gym (part 2) and Fire in Mote's rain (part 5) stand only in `story-points-for-later.md`, risk 3. Add both to "Walls" in `story-1-campaign-v4.md`.

## 4. Waves

|Wave|Side by side|On `dev` first|
|-|-|-|
|1, now|BUG-025, CAMP-2, CAMP-15; card and Badge pictures, Brandon's words, the two balance tables|nothing|
|2|BUG-026, TLS-313, CAMP-6|wave 1|
|3|BAL-052, CAMP-7|BUG-026, TLS-313, CAMP-6|
|4|BAL-053|BAL-052|
|5|CAMP-8, TLS-320|CAMP-7, BAL-053|
|6|CAMP-9|CAMP-2, 8|
|7|CAMP-10|CAMP-6, 9|
|8|CAMP-11, 12, 13|CAMP-10, TLS-320|
|9|CAMP-14|wave 8|
|10|CAMP-16|CAMP-14|

CAMP-7 to CAMP-16 reach `master` together.

Then simulate Brandon and the sleeper question, then play-test from start to credits. I propose six players: Electric, Fire, Rock, Steel and Poison (weak to Ground), and Flying. That needs the owner's yes; I have no basis for its cost.

## 5. Not checked

- Nothing was built or walked. Brandon's square, the door and the pit's square are read from the layouts.
- The ladder leaves out wild battles and counts six fights in the Dig. With no Dig, Norman would be 44.
- Whether the Underpass as a fourth place shifts the desert's wild mix.
- Whether the save has room for the higher trainer limit.
- The levels I derived for the Den, trials and sleepers are arithmetic, not measured.

## The tickets as filed (the orchestrator, Jan 2, 2027)

The drafts' names against the tickets' ids: CAMP-1 BUG-025, CAMP-2 MAP-001, CAMP-3 TLS-314, CAMP-4 BUG-026, CAMP-5
TLS-313, CAMP-6 UI-034, CAMP-7 BAL-055, CAMP-8 MAP-002, CAMP-9 MAP-003, CAMP-10 BUG-029, CAMP-11 BAL-054, CAMP-12
TLS-321, CAMP-13 TXT-050, CAMP-14 STY-001, CAMP-15 MAP-004, CAMP-16 MAP-005. All twelve new ones are `proposed` and
`needs_owner: yes`; the file they were taken from is `agents/tickets/proposals/ideas-1-campaign-part-1.md`.
