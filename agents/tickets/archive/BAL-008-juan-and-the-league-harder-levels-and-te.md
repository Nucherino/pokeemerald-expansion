---
id: BAL-008
team: balance
owner_team: balance
title: Juan and the League harder: levels and teams, to the design's win targets
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: owner
evidence: 18 night games: Juan won first try by 17 of 18 (target 70/55/40), every Elite Four fight by 18 of 18, Wallace by 16 of 18 (target 86% a fight)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 620494
---

## What


## Proposed change


## Log
- The owner's answers: harder by both levels and better teams (held items, stronger move sets, six Pokémon each). The goal for an average player: about half clear the League on the first run, so each of its five fights is won about 85 to 90 times in 100 (the design's 86%); Juan to the design's Gym 8 targets (70 / 55 / 40 for a good, even, bad matchup). In the night's games the players' teams averaged the League aces' level and their best was 4 above: simulate at those levels, not at the aces'.
- The owner's targets after the first runs: each Elite Four fight about 80, Wallace 70 to 75.
- Built: teams in `app/src/data/trainers.party` (Juan's first fight, the Elite Four, Wallace); shifts, Drake's ace swap (slot 4 to 5) and Sidney's second swap against Psychic (Houndoom to Skuntank) in `app/src/monotype/data/bosses.h`; team sizes in `agents/sim/sim.py`. Juan is two levels up, Wallace one. No shift is past four down.
- The wild-level rule counts Juan as 57, not 55: wild Pokémon before him go up to 49, not 47.
- Glacia keeps her five, their moves and levels, and gets Lapras as the sixth (no item); a level down against Poison.
- The built ROM fields the simulated target in 107 of 108 cells; the last, Sidney against Psychic, has the new swap instead. All 108 shifts are equal.
- Not changed: the Leaders' rematches (own teams; they share only the pair types), the simulator's player levels, the totem den's and legendary spots' levels, the showcase.
- Checks on the final teams: `make` no compiler warnings; `make check` 5745 passed, none failed; `monotype.c` 72 of 72; `check_sets.py` clean; smoke 55 of 55; `docs_check.py` 0 missing. Story check of the six fights: Fire failed the first time in the script's own setup (the type menu was missed, so it had a Lv5 Lillipup); run again, Fire alone and then all four types were clean. It makes every foe fall to one hit, so it checks the scenes, not the difficulty.
- Simulated at the levels the night's players arrived with (player wins of fights, all 18 types): Juan 56% of 284 (today 85%); Sidney 77% of 151 (96%); Phoebe 76% of 306 (94%); Glacia 82% of 108 (87%); Drake 78% of 308 (94%); Wallace 75% of 108 at one level up (93%). Psychic against Sidney with the Skuntank swap, on the built ROM: 14 of 30 (about 1 in 5 before). The whole League first try: about 28% in the simulator, 69% today; the night's real players did better than the simulator says for today's game (16 of 18).
- How it was found: a balance lead ran ten rounds of patched test ROMs and was stopped on the owner's word when it overran; the proposal was pieced together from its 3,000 fights, then confirmed in three more runs. Its tokens were not reported; the senior coder's are in the ticket's count.
