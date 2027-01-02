---
id: BAL-054
team: balance
owner_team: balance
title: Everyone after Gym 5 is raised
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: The model (recommended): 78, 79, 82, 81, 83, measured afterwards.
size: normal
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-11; agents/orchestrator/raise_stretch.py
depends_on: TLS-314, BUG-029
paths: app/src/data/trainers.party, app/src/monotype/monotype.c, app/src/monotype/data/bosses.h, app/src/monotype/data/rivals.h, app/src/monotype/data/legendary_spots.h, app/src/monotype/trials.c, tests/unit/monotype/bosses.c, tests/unit/monotype/wild.c, docs/DESIGN.md
assignee: -
reviewer: -
tests: python3 agents/orchestrator/level_curve.py; python3 agents/sim/check_sets.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
With 20 more fights a team of six reaches Norman at about Lv. 46. He stands at 34.

## Expected outcome
Each Gym is above the last: Brandon 41, Norman 46, Winona 53, Tate and Liza 60, Juan 65, then the League at 78, 79, 82, 81, 83 (the owner's pick of Jan 2, 2027: 'The model (recommended): 78, 79, 82, 81, 83, measured afterwards'). Everyone else after Gym 5 stands as in the table of agents/work/ideas-1/part-1-balance-tables.md, 'The levels' and 'The two Leagues', column 'Model (+11)'.

## Proposed change
The table of agents/work/ideas-1/part-1-balance-tables.md is the measure; where this text and the table differ, the table holds.
- raise_stretch.py, one run a stretch: NORMAN_1 +12, WINONA_1 +11, TATE_AND_LIZA_1 +10, JUAN_1 +6 with the eight rematches named (60 and ace 62 become 66 and 68), SIDNEY +11 with the other four of the League, Victory Road (65 to 68), Wally (73, lead 75), the rival at Ever Grande (75, lead 77), Maxie and Archie in the caves (64, 66) and the grunts at the legendary spots (59 to 65; the Desert pair is STY-001's).
- By hand, with the same rise as their stretch: the rival on Route 119 (41, lead 43) and in Lilycove (50, lead 52), Maxie and Tabitha at the Magma Hideout (50, 48), all 16 villain fights in Mossdeep and the Seafloor Cavern +10 (Maxie 62, Tabitha 50, Archie 60, Shelly 54), trials 2 and 3 (47, 52), the type's legendary at Sky Pillar (56; monotype.c), the sleepers (Island 58, Ancient Tomb 59, Terra 60, Marine 61, Origin 56; the Desert Ruins' 40 is STY-001's), the Totem Den (0, 15, 19, 24, 29, 41, 42, 43, 48, 57, and 77 as Champion: DEN_CHAMPION_LEVEL in trials.c), and the rival's and Wally's simLevel with the same rise.
- The wild ceiling sNextAces: 13, 18, 25, 33, 41, 46, 53, 60, 63, 74. The gap of 2 a Badge is not touched.
- Measured afterwards, as jobs of the queue (the paper's three plan.py lines), once TLS-321 is built.

## Accepted when
A unit test: each Leader's ace is above the last, each rematch is above Juan, and the League's five aces are 78, 79, 82, 81, 83. A second: with nine Badges and a Lv. 78 team, wild Pokémon stand at 60 or more. A third reads the hand-set levels of the table (Sky Pillar 56, the Den's ten steps and 77, Tabitha at Mossdeep not under his Hideout fight). All fail before. check_sets.py finds every raised team legal.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: depends_on set to 'TLS-314, BUG-029' (it was 'TLS-314').
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "The model (recommended): 78, 79, 82, 81, 83, measured afterwards."
- 2027-01-02, orchestrator: proposed to approved. The owner's answer of Jan 2, 2027 to 'May everyone after Gym 5 be raised as in the table (Norman 46, Winona 53, Tate and Liza 60, Juan 65), and where does the League stand?'; the table is agents/work/ideas-1/part-1-balance-tables.md, which the owner was sent.
