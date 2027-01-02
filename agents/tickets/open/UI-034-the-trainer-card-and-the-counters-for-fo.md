---
id: UI-034
team: ui
owner_team: art
title: The Trainer Card and the counters for fourteen Badges
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Option B3 for the badges, but add text for the seals / Go with recommended options for all those questions / Yes, as drawn (recommended).
size: hard
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-6; agents/work/ideas-1/trainer-card/
depends_on: BUG-025
paths: app/src/trainer_card.c, app/src/monotype/trainer_card.c, app/src/monotype/quest_log.c, app/src/menu.c, app/src/main_menu.c, app/graphics/trainer_card, app/dev_scripts/monotype_card_gfx.py, tests/unit/monotype/screens.c, docs/DESIGN.md
assignee: senior-coder-9
reviewer: -
tests: uv run --with pillow app/dev_scripts/monotype_card_gfx.py; make check -j4 TESTS="test/monotype/screens.c"; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Eight Badges fill the card's row. A ninth has no place, and a count of ten breaks three other screens.

## Expected outcome
The card shows as many places as the game has Gyms, from eight to fourteen, in drawing B3 of agents/work/ideas-1/trainer-card/ with a word for the seals added (the owner, Jan 2, 2027: 'Option B3 for the badges, but add text for the seals'): eight places above and the rest below, the title in the header, the ID number off the front. Counts read right at ten and more.

## Proposed change
Redraw the card's two sides by their script. The best-times side has one ink colour a Gym: nine fit, fourteen need shared inks (app/src/monotype/trainer_card.c). Widen the count on the Continue screen, in the save window and in the quest log. The layout is drawing B3 with the seals' word. Part 1 shows nine places; the card grows to fourteen with part 2 (the owner, Jan 2, 2027).

## Accepted when
A test in tests/unit/monotype/screens.c finds a place on the card for 8, 9 and 14 Badges, none outside the screen and none on another. A second writes counts of 9, 10 and 14. Both fail today. The card is drawing B3 with SEALS over the marks (agents/work/ideas-1/trainer-card/b3a-9.png, b3a-partly.png, b3a-14.png, b3a-long.png; the owner's yes of Jan 2, 2027): the title in the header, no ID number on the front, earned marks filling from the left, nine places in part 1. Pictures of the built card at 8, 9 and 14, and with a long name, were compared with those drawings by an inspector; the back and the link card were looked at too.

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, art.art-director: Three options drawn as pictures in agents/work/ideas-1/trainer-card/ (A two rows of seven; B eight and six with the seal marks beside the second row; C two pages) and the side question (nine places or fourteen in part 1). An inspector looked twice: all fit to show after one fix round; B the best card. The draft was wrong on one point: the card has no best-times side with inks; the colours are the front's type chips, and the fullest row needs 11 of 15 colours, so nothing is shared. Not checked: the real screen, the taller card's turn, palette 6, the link card.
- 2027-01-02, art.art-director: Three roomier drawings of option B in agents/work/ideas-1/trainer-card/ (b1-, b2-, b3-, each at nine, partly, fourteen and with a long name): B1 fills the screen's height and keeps every word; B2 drops the words and the count; B3 moves the title into the header and takes the ID number off the front. An inspector found no overlap, cut text or crooked row in the twelve pictures and ranks B3, B1, B2. Known and not yet fixed: at nine Badges the single seal mark of B2 and B3 stands far from its Badge; B1's title sits 3 px over MONEY. Nothing was built or run.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, orchestrator: The owner, Jan 2, 2027: 'Option B makes the most sense but give me 3 new art choices for option B currently it's too cramped', then 'Option B3 for the badges, but add text for the seals'. Still open: whether part 1 shows nine places or fourteen. B3 is drawn once more with the word and shown before this is approved.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, orchestrator: The owner, Jan 2, 2027, to 'How many places does the Trainer Card show in part 1?': 'Go with recommended options for all those questions' (nine; it grows to fourteen with part 2).
- 2027-01-02, art.art-director: B3 drawn with the word SEALS over the marks (agents/work/ideas-1/trainer-card/b3a-*; BADGES now 2 px over its row; earned marks fill from the left; at nine the single mark stands beside Brandon's Badge). An inspector: readable, no overlap or cut text, nearly as roomy as B3, ready after the fill-from-the-left fix, which was then made. Known: no count beside SEALS (60 px needed, 48 free); the trainer's circle is trimmed by 5 px, which shows only as a slightly flat bottom. Nothing was built or run.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Option B3 for the badges, but add text for the seals / Go with recommended options for all those questions / Yes, as drawn (recommended)."
- 2027-01-02, orchestrator: proposed to approved. The owner, Jan 2, 2027: the drawing (b3a), nine places in part 1, and 'Yes, as drawn (recommended).' to the pictures with the word SEALS.
- 2027-01-02, the orchestrator: assignee set to 'senior-coder-9' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
