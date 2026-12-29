---
id: TXT-032
team: text
owner_team: player-experience
title: The mentor before a Gym gives advice, not a TM: a few Pokemon of your type to catch for that Gym and TMs for them that the Mart sells; the first meeting and Roxanne's are one
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: hard
seen: 1
found_by: the owner, playing 1.0, Dec 28
evidence: Owner: the mentor is involved too often (20 meetings; three before Badge 2, two of them about Roxanne). 'I would combine the introduction and before gym 1 parts. I would also say instead of him giving a TM he recommends a few pokemon to catch strong vs the gym and then a few TMs that go well with those pokemon vs the gym for the player to buy in the mart, like in the Roxanne advice.' Today: Oldale's scene has the Roxanne advice written by hand per type (monotype_mentor_text.py); Rustboro's Center repeats her type and hands a TM; Gyms 2 to 8 hand a TM picked by monotype_gym_tms.py; TMs are sold by Badge count (gTMsForSaleByBadges).
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 606060
---

## What


## Proposed change


## Log
- Dec 28, the orchestrator: what is to be built, as told to the owner. (1) No before-Gym visit in Rustboro: Oldale's
  scene is the introduction and Roxanne's advice in one, as it is today. (2) Before Gyms 2 to 8 the mentor hands over
  no TM: they name two or three Pokémon of the player's type that can be had by then and do well against that Gym, and
  for each a TM it learns that the Mart sells at that Badge count, by one rule for all 18 types (a generator in
  `app/dev_scripts/`). (3) Unchanged unless the owner says otherwise: the six story scenes' gifts, and the talk after a
  lost Gym fight, which still hands over that Gym's TM. (4) Balance: the Gym TM was free and now costs money; the coder
  reports each advised TM's price against what round 4's players had in hand there. Built after TXT-031 (same files).
- Dec 28, the owner, added: "make sure the mentor questline is point the user to all 17 interactions not just 'he will
  find you after the gym'." (5) The quest log's Mentor entry always names the next meeting: who, where, when and what
  for (a Center's advice before a Gym, a story scene after a Badge, a phone call for a trial, the practice fight, the
  shore at Sootopolis, the send-off, the goodbye), never only "will look for you again after BADGE number N"; a unit
  test walks every meeting in order and fails on a stage without its own line.
- Dec 28, the orchestrator: (6) the advice (per type and Gym: the Pokémon named and the TM for each) is written by its generator as a table in `app/src/monotype/data/` that the game's text and the simulator both read (BAL-023 builds the simulator's team from it).
- Dec 28, coder: built. Oldale's scene is the introduction and Roxanne's advice; Rustboro's Center has no visit before her
  Gym. Before Gyms 2 to 8 the mentor names two or three Pokémon of the type, where the grass has them and a TM each, sold
  by then, and hands over nothing. One rule in `app/dev_scripts/monotype_gym_advice.py`, table in
  `app/src/monotype/data/gym_advice.h` (`GetMonotypeGymAdvice` for BAL-023). Oldale's box stays hand-written;
  `monotype_mentor_text.py` stops if it names something else than the table; 17 of 18 boxes changed (Psychic's fitted).
  Five of the old ones (Normal, Ghost, Fire, Water, Electric) sent the player to Route 115's grass, which needs Surf.
  "Advice heard" and "TM handed over after a loss" are now separate bits of `VAR_MONOTYPE_GYM_TIPS`: a player who heard
  the advice still gets the TM after a loss. The Mentor entry names the next meeting at every stage (`GetMentorMeeting`).
  No cell with a super effective TM: Fighting for Norman, Ground and Grass for Wattson, Rock for Brawly, Electric for
  Roxanne; the mentor says so. Checks: make check TESTS=Monotype 129 of 129; story check FIRE FLYING FAIRY 3 of 3; smoke
  55 of 55; check_play, whole: every part ok (a first try died on a package download); docs check clean. Not pictured: Gyms 3 to 7 and
  the other 15 types on screen (a unit test measures all of them).
