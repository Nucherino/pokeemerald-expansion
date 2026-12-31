# The balance lead, round ideas-1

## What play is worth four levels above the League's aces: the one number the pick lacks that needs no build
team: balance
priority: high
size: small
needs_owner: yes
evidence: agents/results/ideas-1/next-steps.md, lines 39 to 47 (the column four above has 'not run' for weak and strong hands); agents/results/rounds/league-above/jobs/league-above-weak/record-try1.json (the line the queue ran: 720 fights in 14.1 minutes); app/src/monotype/sim.c, lines 233 to 234, and agents/sim/README.md, line 128 (`boss_items=0` empties every held item, the Mega Stones too); agents/results/bosses_r5b.csv; agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md; agents/results/ideas-1/qa-balance-and-engineering.md
paths: agents/results/rounds/

### What
Four levels above the aces only average hands were fought: 94 of 100. A team at 100 stands on average four above a League whose top is 100 (the proposal before this one), so this is the number that says whether such a League asks for decisions: how far weak and average hands lie apart there. At the aces' level they lie 29 points apart, eight above 7.

A second number was asked for in the first form of this proposal and is taken out: what the League's held items are worth. The switch that takes them away takes the five Mega Stones too, so it would measure the Megas together with the berries and orbs and could not say what an item on the ten empty Pokemon adds. It cannot be had without a tool change; the tools team is asked for a value of the switch that leaves the Mega Stones.

### Expected outcome
The owner sees, before picking a League, what play adds four levels above the aces, beside what a loss in the League made players repeat. Nothing of the game changes; all 18 types are fought.

### Proposed change
One simulator job of two lines on the build that `dev` has, on the owner's dated yes, never beside a build. The lines have the form of the stored job `league-above-weak`, with one step in place of two:

`uv run agents/sim/sim.py -j 4 --mode controlled --bosses SIDNEY PHOEBE GLACIA DRAKE WALLACE --types NORMAL FIGHTING FLYING POISON GROUND ROCK BUG GHOST STEEL FIRE WATER GRASS ELECTRIC PSYCHIC ICE DRAGON DARK FAIRY --advice partial --delta 4 --skill weak -n 4`

and the same with `--skill strong`; the queue adds `--out` and `--summary` in the job's folder. That is 360 fights a line (5 bosses, 18 types, 4 teams), 720 in all, about 13 to 15 minutes on four cores by the stored jobs' own records, no tokens. The planner prints no such line: it has no argument for the hands or for a step above the ace (the first review ran the call of the first form and got 4,860 fights at and below the ace). The base is the stored row of average hands four above with partial advice (540 fights); if the build is no longer the one of round.json, it is fought again with `--delta 4 -n 6` and no `--skill`, about 9 minutes.

Beside the job's table, at no cost: the League counts of the played games (53 runs, 20 lost at least once, a median of 4 fights more, losses by room), marked as agents on the League before Dec 29.

Not in it: five rooms in a row, which the simulator has not fought so far, and the items number named above.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Both review must-fix points are put right (the item switch is dropped; the sim.py call is written out). The call matches the stored job league-above-weak with one level step: 360 fights a line, 720 in all; the planner has no argument for hands or a step above the ace. needs_owner yes. Should-fix before the yes: Accepted when edits agents/work/ideas-1/next-steps.md, which paths (agents/results/rounds/) do not hold. The number is fought again if the base is moved; it is cheap.

### Accepted when
The table of next-steps.md, 'Measured already', has no 'not run' left in its column four above, each new figure stands with its fights and its median turns, the played games' League counts stand beside it, and the round's record names the build that fought them.

## The mentor's advice stays as strong as it is from Gym 4; its two weaker forms are measured only if the owner wants one
team: balance
priority: normal
size: small
needs_owner: yes
evidence: agents/results/ideas-1/checks.md, lines 37 to 38 and 217 to 221; agents/results/ideas-1/audit/balance-1-rosters-and-growth.md, lines 53 to 74 and findings rows 4 to 6; agents/results/ideas-1/research/balance-level-and-league.md, part 5; agents/results/bosses_r5b.csv; agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md; agents/results/ideas-1/qa-balance-and-engineering.md
paths: app/dev_scripts/monotype_gym_advice.py, app/src/monotype/data/gym_advice.h

### What
The owner asked whether advice should count for less from about Gym 4, as rosters grow. The evidence does not support it. Full advice against none is worth 8 to 14 points at level from Flannery to Juan and 16 to 28 points to a team that is behind (about 1,080 fights a boss and advice; the first review recomputed both). From Gym 4 most types have six or more answers of their own, but the number of answers does not explain what advice is worth (one audit's script, not stored, so it cannot be run again). Four types still have three answers or fewer at Gym 4, two at Gym 6, three at Gym 8.

The played games give a second reason: from Gym 4 on most players are the player who is behind. At the first try the party stood three or more levels under Flannery's ace in 48 of 54 games and under Winona's in 41 of 54 by the second review's count (44 and 38 by mine, with the party's median level); agents, before Dec 29, and those aces have changed since.

No hack was found that fades its help (none of about ten read). What players describe (a handful of posts, partly on official games): little before the first try, more after a loss, which the game does. The League's own advice was never measured: there is none.

### Expected outcome
Advice keeps protecting the player who is behind and the types with few answers. It holds under A, B and C: each keeps the mentor.

### Proposed change
Three choices for the owner.
1. Keep it as it is. No cost.
2. From Flannery on the mentor names one Pokemon, not two or three.
3. From Flannery on he names Pokemon and no TM.

I would pick 1. If the owner wants 2 or 3, the simulator has both as switches and measures them first, one at a time: `python3 agents/sim/calibration/plan.py --lever advised=1 --first 60 --bosses FLANNERY_1 NORMAN_1 WINONA_1 TATE_AND_LIZA_1 JUAN_1` (printed today: 48,600 fights, 5.4 hours by the planner's own rate), the same with `--lever advised_tm=0`, and the base on the same build. A first pass of 20 would give a type about 20 fights a level step, too few to judge it. Before Dec 29 these switches cost 1 to 2 points at these Gyms.

A fourth idea stays on the owner's list, unmeasured: from Gym 4 the mentor names the danger, not the answer. It is the only one that speaks to a reason players give for stopping a hack, one team or move forced on them; no switch measures it and it means about 90 new lines.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** The recommended choice builds nothing, and the review accepted it. Planner call re-run: 48,600 fights, 5.4 hours. The 44 and 38 of 54 recount exactly. Should-fix before a yes to choice 3 (no TM): app/src/monotype/mentor.c builds '<Pokemon> from <route> can learn <TM>' and 'the Mart sells that TM', so it and the advice tests in tests/unit/monotype.c would change, and neither is in paths. Choice 2 fits the paths.

### Accepted when
The owner has chosen. For 2 or 3: in the what-if's table the types with three or fewer answers at Gyms 4, 6 and 8, pooled to at least 250 fights a pool, do not fall under their band, the cells below level stay inside theirs, and no single type is judged on fewer than 60 fights.

## Two wild picks of three types cannot reach their last form: Galarian Slowpoke and the counterfeit Poltchageist
team: balance
priority: normal
size: small
needs_owner: yes
evidence: app/src/monotype/data/wild_lists.h, lines 94 (Ghost), 138 (Grass) and 160 (Psychic); app/src/data/pokemon/species_info/gen_1_families.h, lines 10867 and 10869, and gen_9_families.h, line 7585 (the evolutions by item); app/src/shop_criteria.c, `GetEvoItemShopBadges` (none of the three); app/src/monotype/data/gym_advice.h, line 152; agents/results/ideas-1/audit/balance-1-rosters-and-growth.md, line 51 and findings row 11; agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md; agents/results/ideas-1/qa-balance-and-engineering.md
paths: app/src/shop_criteria.c, app/data/scripts/tm_shop.inc, tests/unit/monotype.c

### What
Galarian Slowpoke evolves with a Galarica Cuff or Wreath, the counterfeit Poltchageist with an Unremarkable Teacup. In the game's code and data the three items stand only in the item table, the icon table and those evolution lines: no shop list, no map, no script, no held item of a wild Pokemon and no pickup table names them (my search and both reviews'; nobody tried it in the game). The two lines are wild picks of three types, Ghost, Grass and Psychic, and stand in the exchange lists too. The mentor advises Galarian Slowpoke to Psychic with the Dig TM, so a player who follows him raises a Pokemon that stays in its first form. Ghost, Grass and Psychic are three of the four types that lost most first tries in the last play round.

The first review's scan of 42 evolution items found two more with no shop, map or script: the Prism Scale (Feebas) and the Oval Stone (Happiny). The files show other ways for both: Feebas also evolves at high beauty, and the Oval Stone is a held item of the wild Chansey line and stands in the mining game's tables. Whether a player can use any of these ways in this game was not checked.

### Expected outcome
Every Pokemon a type can catch or be given can reach its last form with what the game gives. Three types gain a last form; no other type changes. It holds under A, B and C.

### Proposed change
The clerk who sells evolution items by Badge sells the three items from the Badge at which the lines are caught. For the Prism Scale and the Oval Stone one look in the game first: if no other way works, the clerk sells them too. Cost: three to five rows of a list and a test. Risk: none seen; the last forms come no earlier than other evolutions by item. It is also the first cheap step for Grass, whose Sinistcha cannot be had today.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Fault confirmed: the three items appear only in evolution lines and item tables; the clerk has none of them. Review should-fix points are put right. Should-fix before the yes: 'no other type changes' and 'Risk: none seen' are wrong. app/src/monotype/teams.c (Evolve, about lines 146 to 170) treats an item no shop sells as owned, so Wally, the rival and the simulator's player teams evolve these from Lv10 today; a Badge number for the three changes those teams, including a Psychic rival for a Poison player. Say so, as it is a boss change. Also, a test inside the game cannot search maps and scripts: name the shop list plus a written list of exceptions.

### Accepted when
A unit test finds, for every wild, starter, exchange and legendary pick whose evolution needs an item, that item in a shop list, on a map or in a script, or another way of the same evolution that the test names with its reason; it also fails on an evolution that needs another species or another type in the party; `python3 agents/sim/check_sets.py` stays clean.
