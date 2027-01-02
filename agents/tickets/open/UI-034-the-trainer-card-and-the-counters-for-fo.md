---
id: UI-034
team: ui
owner_team: art
title: The Trainer Card and the counters for fourteen Badges
status: review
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
reviewer: ui.reviewer-1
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
- 2027-01-02, senior-coder-9: Built in a worktree (1b44e6d9, branch ui-034-card). At eight Badges today's card stays (seven old and new screenshots are byte-identical); nine and fourteen follow drawing B3a, ten to thirteen the same rule; the back and a friend's card get the taller frame; the Continue screen, the save window, the quest log and the card share one helper for the count. Three new tests in screens.c; with the old formulas put in all three fail (a place ends at column 30 with the limit 28; row 15, not 13; wrong text at ten). make passes; Monotype tests 195 of 195; smoke 55 of 55; docs clean; the card's script changes only its own files. Not a pass: the evidence check says 11 changed or missing (all are landing 17's files on the newer dev, none of the ticket); gfx_check did not run in the shallow worktree (0 of 4 files compared differ). Pictures in the session's scratch folder ui034 (eight, nine, fourteen, a friend's card, 3x copies); nine-all, fourteen-all and fourteen-partly match the drawings pixel for pixel except name, money, Pokédex and time; fourteen-long has the gold four-star palette, the drawing has not. Open, for the owner's paper: from nine Badges the ID number has no place on the back and shows only on a friend's card; the new Badges are the drawing's numbered discs until BUG-029 brings Brandon's; one seal is held per second-row Badge (right at nine; part 2 must count real seals); at 10 to 13 the seal places are Gyms minus eight. Follow-up: GetMonotypeCardPlace and BufferMonotypeBadgeCount belong in monotype.h (the file was outside the ticket's paths). Not done: real link play, May's card, the whole make check, the story check.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, the orchestrator: reviewer set to 'ui.reviewer-1' (it was '-').
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, inspector-4: The pictures (scratch folder ui034, 3x copies) against the drawings b3a: no rendering fault (no clipped or overlapping text, no misplaced Badge or seal, no garbage tiles, no frame gap, no misspelling). nine-all, fourteen-all and fourteen-partly match their drawings except name, money, Pokédex, time and a yellow star right of the name (the saved game's); fourteen-long matches b3a-long, gold palette included (the builder's note was wrong: the drawing is gold too). The eight pictures show no difference from their twins of before. The counts fit on the Continue screen, in the save window and in the quest log (no nine-continue picture was taken). To decide, not a rendering fault: from nine Badges IDNo. is shown nowhere on the player's own card (the drawings have none either); a friend's card shows ID, name, money, Pokédex, time and phrase, no Badges, seals or title, and its back only the Hall of Fame line.
- 2027-01-02, ui.reviewer-1: verdict fix for commit 1b44e6d9521f91276967da8792eddfcb8a96fb2c: Fix at 1b44e6d9. Must fix: from nine Gyms the player's own card shows the ID number nowhere (app/src/trainer_card.c:1100); the drawings' README says the ID number leaves the front and needs a place on the back, so the build dropped something the drawing keeps; the back header's left side is empty (row 5 of the back belongs to the Battle Tower): put it there, look at the picture with the longest name, update DESIGN. Not must-fix: no placement case for 10 to 13 in screens.c (the code reads correct for them); the save-window assert at 8 passes without the change, and no test covers the three callers past 8; for BUG-029 or part 2 a ninth picture needs more than badges.png (picture < 8 at trainer_card.c:1628, DrawDisc); seals count second-row Badges (monotype/trainer_card.c:178), which docs/DESIGN.md:505 (held ones) does not say. Held: at eight Gyms the code gives the same positions, tiles and colours; a friend's card reads no Badge data or count from the friend; nothing overlaps or runs outside, no ink is shared, 14 fits every box; the pictures match B3a; screens.c 13 of 13 in the builder's worktree; the 11 evidence entries are landing 17's files; the base's edits are small and commented. For the merge: gfx_check must run on a full clone (the card script reproduced every file in a scratch copy); the doubled prototypes go into monotype.h. Not checked: real link play, May's card, a build with nine or more Gyms, the whole make check, the story check.
- 2027-01-02, senior-coder-9: Fix round (49e908af on 1b44e6d9): from nine Gyms IDNo. and the number stand at the left of the back's header, in the name's font, colours and shadow; with the widest seven-letter name about 20 px stay clear between them; at eight Gyms back and fronts are byte-identical to before; the placement test covers every count from 8 to 14; docs/DESIGN.md says where the ID stands and that a seal is counted per second-row Badge held. make passes; Monotype tests 195 of 195; docs clean; the smoke test was not repeated. No automated test covers the ID's place: the pictures show it (nine-all-back, fourteen-all-back, fourteen-long-back, eight-all-back, nine-friend-all-back; the fourteen backs have the gold palette of the scratch build's four stars). A friend's card keeps its ID on the front.
- 2027-01-02, inspector-5: The five back pictures after the fix round: no fault. nine-all-back, fourteen-all-back and fourteen-long-back show IDNo. with its number at the header's left and the name at its right, same font, grey, shadow and baseline; with the widest name about 20 game pixels stay clear and the frame is not touched; eight-all-back and a friend's back have no ID, as meant; nothing cut off, no garbage tiles, no frame gap. A friend's back has no TYPES FINISHED row (taken as meant for a friend's card).
