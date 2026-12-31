# The balance lead, round ideas-1

## The League a team at level 100 meets: the owner picks one of three
team: balance
priority: high
size: hard
needs_owner: yes
evidence: agents/work/ideas-1/next-steps.md, lines 32 to 61 (4,140 fights, agents/results/rounds/league-above/round.json); agents/work/ideas-1/audit/balance-2-bosses.md, parts 4, 5 and 7; agents/work/ideas-1/research/balance-2-difficulty-hacks.md, parts 2, 3 and 7; agents/tickets/archive/BAL-008-juan-and-the-league-harder-levels-and-te.md, Log, first line
paths: app/src/data/trainers.party, app/src/monotype/data/bosses.h, agents/sim/calibration/targets.json

### What
The owner wants a League that a team at level 100 must still think about. Higher levels alone do not give it. Measured on Dec 31 with today's five teams against all 18 types (simulated players, no person): average hands win a single fight at the first try in 85 of 100 at the aces' level, 94 four above (as 100 to 95) and 98 eight above (as 100 to 90). Eight above, hands that take any move that is not useless win 90. At the aces' level the step from weak to average hands is 29 points. All five in a row were not fought; multiplied out, average hands get through in about 43, 75 and 89 of 100.

Construction has room: 10 of the League's 30 Pokémon hold nothing (Glacia 5, Drake 4, Sidney 1), the trainer file has no effort values (the research paper's reading), all five members carry a Full Restore while the player's bag is open, and one fight of the game is a double. Phoebe splits the types most: too easy for neutral types, settled too hard for weak ones (Psychic 30% of 60 at level), and Normal and Fighting stay stuck even eight above (6 and 7 of 12).

Other hacks (three hard Emerald hacks, their teams from one fan site, not yet checked by a second agent): none lets a party stand ten levels above its League; all three give every League Pokémon an item and lock the bag for both sides. What players call a tax there (single voices): legendaries only the foe may have, evasion, sleep and explosions as a plan. None of that is proposed.

No band judges a team above the ace. The owner's own earlier aim for the League was that about half of average players clear it on the first run.

### Expected outcome
The owner picks the League's shape before any direction's last chapter is written, and the pick is tested in the simulator before it is built. It is one rule for all 18 types: no legendary as a counter, no help for one type, nothing hidden. It holds under A, B and C: each ends in a League for a six at 100.

### Proposed change
Three whole Leagues. Each keeps today's five members, their order and the heal after each room.

1. A ladder that ends at 100. The five aces stand at 95, 96, 98, 99 and 100. A team at 100 is five above Sidney and level with Wallace, so the rooms get harder and the Champion is fought where play counts most. Measured bracket with today's teams: single fights between 85 and 94 of 100, the run of five between 43 and 75, not fought. Wallace is judged by the band that exists; no new band for him. Its cost: nobody stands above Wallace, and a player who arrives at 90 is ten under him, outside every measured cell.
2. All five aces at 95, held by construction. Every League Pokémon holds an item, effort values are set, and neither side heals from a bag in the five rooms. Levels alone give 94 of 100 a fight there; what construction takes off is not known and needs a build. A player at 95 is at level.
3. All five aces at 90, construction as in 2, and Wallace as a double battle. Kindest to a player who arrives at 85 to 90. Levels alone give 98 of 100, so construction must make up eight levels; a double against one type's shared weakness is one researcher's reasoning, unmeasured.

Not offered: today's teams only made higher, at 90 or 95. It is measured and does not answer the wish.

I would pick 1. It is the only League whose last fight stands inside the owner's bands and inside numbers that exist, it needs the least that is unmeasured, and construction can still be added one family at a time. It stands only if the story brings a six that fights about three quarters of the optional trainers to within four levels of 100; if not, 2.

Cost: 30 Pokémon's levels, the 18 shifts by type of five bosses, the tables of campaign-facts part 6, and the tests that write levels out. First: the story's plan for `level_curve.py --plan`, the owner's band for a team above the ace, a branch build with the changed teams, then the four `league-above` jobs on that build. Risks: shifts and swaps were fitted at 67 to 72; items on Glacia and Drake may move Ice and Dragon matchups most.

### Accepted when
On a branch build the simulator's table for the picked League shows, for all 18 types and for weak, average and strong hands, the first-try rate of each room and the median and longest turns beside it; the run of five for average hands lies where the owner's band puts it; weak and average hands differ by at least what they differ today at the aces' level; no type is under its band at more than one room; `make check` passes with the levels written anew.

## Two numbers the choice of the League's level still lacks, and no build is needed for them
team: balance
priority: high
size: small
needs_owner: yes
evidence: agents/work/ideas-1/next-steps.md, lines 39 to 61 (the row "4 above" has "not run" for weak and strong hands); agents/work/ideas-1/checks.md, lines 236 to 238 and 356 to 357; agents/sim/README.md, lines 126 to 131 (`boss_items`)
paths: agents/results/rounds/

### What
Four levels above the aces (as 100 to 95) only average hands were fought: 94 of 100. What play adds there is not known, and it is the number that says whether aces at 95 ask for decisions. Second: nobody knows what the items the League holds today are worth against a team above it. If taking them away changes little eight above, then giving items to the ten Pokémon that hold nothing will not hold a League at 90.

### Expected outcome
The owner sees, before picking a League, how far weak and average hands lie apart four above, and what held items are worth at level and eight above. Nothing of the game changes.

### Proposed change
A simulator job on the build that `dev` has, on the owner's dated yes, never beside a build:
- weak hands and strong hands four above, 360 fights each, as the jobs `league-above-weak` and `league-above-strong` were at eight above;
- average hands with `boss_items=0`, at level and eight above, 540 fights each, with the stored `league-above` rows as the base if the build is the same one, else the base again.
About 1,800 fights, about 15 minutes on four cores, no tokens. The lines go into a plan file written by hand, as the four jobs of Dec 31 did (a line with `--skill` or a level above the ace is not one the planner prints). The part at level can be printed: `python3 agents/sim/calibration/plan.py --lever boss_items=0 --first 6 --bosses SIDNEY PHOEBE GLACIA DRAKE WALLACE` (written from the planner's head, not run). Not in it: five rooms in a row, which the simulator has not fought so far.

### Accepted when
The table of `next-steps.md`, "Measured already", has no "not run" left in its column four above, a row for `boss_items=0` stands beside it with turns, and the round's record says which build fought them.

## Strong, neutral and weak are read again from the game as it is
team: balance
priority: high
size: small
needs_owner: yes
evidence: agents/work/ideas-1/audit/balance-2-bosses.md, line 70 and findings row 8; agents/sim/calibration/matchups_measured.csv; agents/results/sim_bal034.csv.gz
paths: agents/sim/calibration/matchups_measured.csv, agents/sim/calibration/targets.json

### What
Which band judges a type at a boss depends on its class there: strong, neutral or weak, read from fights without advice. The classes in use were read before the bosses were rebuilt on Dec 29. Read from today's fights by the same 10-point rule, 85 of 360 boss and type cells change class, one of them from strong to weak. Part of that is chance at 60 fights a cell. Every verdict of too hard or too easy on today's bosses, and every proposal below, reads through these classes.

### Expected outcome
The bands judge today's bosses by today's matchups. The rule itself (10 points apart, fights without advice, the owner's choice) does not change; only its stored result is made new. All 18 types are read by the same rule. It holds under A, B and C: each keeps the 27 cells.

### Proposed change
Step 1, no cost: read the classes from the stored fights of the game as it is and list the 85 cells that move, with the old and new verdict of each. Step 2, a simulator job on the owner's dated yes: more fights without advice only for the cells within a few points of an edge (the planner's `--matchup-fights`, read from its arguments, not tried). Step 3: the owner's yes for the new file, since it changes what a check says. Better than leaving it: a proposal that lowers a boss for a type that is no longer weak there would go the wrong way. Risk: a class that flips on chance; so no cell changes on 60 fights alone when it lies within 5 points of the edge.

### Accepted when
`report.py` on the stored fights with the new classes prints the count of cells inside, above and below beside the old count, the list of changed cells is stored with the report, and the calibration tests pass.

## Gyms 1 to 3 punish a team that is behind more than the bands ask
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/balance-2-bosses.md, lines 58 to 66 and findings row 3; agents/work/ideas-1/answers/forced-fights.md, table of part 2 (rows to Roxanne, to Brawly, to Wattson); agents/results/calibration_bal034/report.csv
paths: app/src/data/trainers.party, app/src/monotype/data/bosses.h

### What
With partial advice and a party 3 or 4 levels under the ace, neutral types win 36 of 100 first tries at the bosses up to Wattson, against a band of 50 to 65; strong types 62 against 65 to 80. From Juan on the same teams win 63 and 84. Settled too hard: neutral types below level at Roxanne, Brawly, the Route 110 rival and Wattson (440 to 1,220 fights a pooled figure).

How often a player is that far behind is the owner's first measure, experience on the way against what a boss asks, and the repository can count it today. A six that fights only what cannot be walked past stands at 7, 10 and 17 at Roxanne, Brawly and Wattson, whose tops are 11, 16 and 25: four, six and eight under. With every trainer beaten it stands at 14, 17 and 26. Both are a model without wild battles. The owner's paper names a boss above what the way gives as the first reason to stop a long hack (several reports in one forum thread, one of them on another Hoenn hack's first boss).

### Expected outcome
A player who skips trainers early meets a fight that is hard inside the band, not a wall; a player at level sees no change. One rule for all types. It holds under A, B and C as long as the first three Gyms keep their place and levels; a direction that moves them measures first.

### Proposed change
Step 1, no cost: `python3 agents/orchestrator/level_curve.py --share S` for S of 0, 0.25, 0.5, 0.75 and 1: the level of a six at each boss beside the boss's top, so the owner sees what share of the optional trainers puts a player 3 or 4 under. If half of them already bring a six to the ace, stop here. Step 2, one lever family alone (boss construction): the boss's other Pokémon two levels further under the ace, which keeps the ace and so the meaning of the level step: `python3 agents/sim/calibration/plan.py --lever boss_spread=-2 --first 20 --bosses ROXANNE_1 BRAWLY_1 WATTSON_1 BRENDAN_ROUTE_110_MUDKIP`, and its base on the same build; about 13,000 fights a run. Before Dec 29 this switch gave 10 points at Gyms 1 to 3; today's size is not known. Why not a lower ace: it would also ease the cells at level, which are inside their bands. Risk: the cells at level drift above their band.

### Accepted when
In the what-if's table the cells 3 to 4 below of neutral and strong types at these four bosses move into their bands and no cell at level leaves its band; then a unit test holds the new levels.

## Grass loses about six bosses at the first try where Rock loses two, and the 27 cells do not see it
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/balance-2-bosses.md, table of part 3 and findings rows 4 and 5; agents/results/calibration_bal034/report.csv, type rows; agents/work/ideas-1/research/balance-level-and-league.md, part 4
paths: app/src/monotype/data/wild_lists.h, app/src/monotype/data/bosses.h, agents/sim/calibration/report.py

### What
Each cell judges one type at one boss against the band of its class. A type that is the weak class nearly everywhere can sit inside every band and still have a much harder game. Grass is the weak class at 13 of 20 bosses (the next type at 8). Summed over the game at ace level with partial advice, Grass loses 5.9 bosses at the first try, Psychic 4.3, Electric 4.1, Rock 2.0; three or four levels under, Grass loses 12.7 against Rock's 6.8 (400 simulated fights a type and step). Single fights show it: Grass at Winona 17% of 60, at Wally in Mauville 32%.

Limits: on the older bosses the simulator's order of types did not match real games, so players must confirm it. Outside lists name Grass weak in three of four, but they measure other games.

The owner's second measure, how many kinds of team can win, can be counted in part today: every stored fight has `team`, `shape` and `pair`. Whether the few Grass wins at Winona come from one kind of team or several decides the lever, and nobody counted it.

### Expected outcome
The pillar that every type can win is checked over the whole game, not only cell by cell, and the owner decides whether a type may be the hard road. It touches the other 17 types only through one rule. It holds under A, B and C: each keeps 18 types and today's Gyms.

### Proposed change
Three choices for the owner.
1. Leave it and say it: the screen where the type is chosen tells the player that Grass is the hard road. Costs a line of text.
2. One count beside the bands: no type is the weak class at more than half of the bosses. Where one is, its catches or moves are widened first, measured alone. The bands stay as they are.
3. Relief for Grass at single bosses (levels off, a softer first pair), as was done twice before; it fell away when the bosses were rebuilt, so it must be fitted again after every change of a boss.

I would pick 2. Step 1, no cost: from the stored fights, count for Grass at Winona and at Wally in Mauville which kinds of team won. Step 2, simulator, one family alone: `python3 agents/sim/calibration/plan.py --lever boss_pair=2 --first 20 --types GRASS --bosses WINONA_1 WALLY_MAUVILLE` with its base (the planner may answer that Wally has no pair), or `--lever catch=-1 --first 20 --types GRASS` over all bosses; catches a Badge earlier moved all types by about one point before Dec 29, so I expect little from it. Risk: every fix for Grass must be offered to every type by the same rule.

### Accepted when
The calibration report prints, for each type, the bosses where it is the weak class and its expected first-try losses; after the change Grass is the weak class at 10 bosses or fewer or its losses at ace level fall under 5, and no other type's count rises.

## The mentor's advice stays as strong as it is from Gym 4; its two weaker forms are measured only if the owner wants one
team: balance
priority: normal
size: small
needs_owner: yes
evidence: agents/work/ideas-1/checks.md, lines 37 to 38 and 217 to 221; agents/work/ideas-1/audit/balance-1-rosters-and-growth.md, lines 53 to 74 and findings rows 4 to 6; agents/work/ideas-1/research/balance-level-and-league.md, part 5
paths: app/dev_scripts/monotype_gym_advice.py, app/src/monotype/data/gym_advice.h

### What
The owner asked whether advice should count for less from about Gym 4, as rosters grow. The evidence does not support it. Full advice against none is worth 8 to 14 points at level from Flannery to Juan and 16 to 28 points to a team that is behind (about 1,080 fights a boss and advice). From Gym 4 most types have six or more answers of their own, but the number of answers does not explain what advice is worth (one audit's script, not stored, so it cannot be run again). Four types still have three answers or fewer at Gym 4, two at Gym 6, three at Gym 8. No hack was found that fades its help (none of about ten read). What players describe (a handful of posts, partly on official games): little before the first try, more after a loss, which the game does. The League's own advice was never measured: there is none.

### Expected outcome
Advice keeps protecting the player who is behind and the types with few answers. It holds under A, B and C: each keeps the mentor.

### Proposed change
Three choices for the owner.
1. Keep it as it is. No cost.
2. From Flannery on the mentor names one Pokémon, not two or three.
3. From Flannery on he names Pokémon and no TM.

I would pick 1. If the owner wants 2 or 3, the simulator has both as switches and measures them first, one at a time: `python3 agents/sim/calibration/plan.py --lever advised=1 --first 20 --bosses FLANNERY_1 NORMAN_1 WINONA_1 TATE_AND_LIZA_1 JUAN_1`, the same with `--lever advised_tm=0`, and the base; about 16,000 fights a run. Before Dec 29 they cost 1 to 2 points at these Gyms. A fourth idea, one researcher's own: from Gym 4 he names the danger, not the answer; no switch measures it and it means about 90 new lines.

### Accepted when
The owner has chosen. For 2 or 3: the what-if's table shows no type with three or fewer answers at Gyms 4, 6 and 8 falling under its band, and the cells below level stay inside theirs.

## Two wild picks cannot reach their last form: Galarian Slowpoke and the counterfeit Poltchageist
team: balance
priority: low
size: small
needs_owner: yes
evidence: agents/work/ideas-1/audit/balance-1-rosters-and-growth.md, line 51 and findings row 11; app/src/monotype/data/gym_advice.h, line 152; app/data/scripts/tm_shop.inc
paths: app/src/shop_criteria.c, app/data/scripts/tm_shop.inc, tests/unit/monotype.c

### What
Galarian Slowpoke evolves with a Galarica Cuff or Wreath, the counterfeit Poltchageist with an Unremarkable Teacup. The audit found none of the three items in the TM clerk's list, on a map, in a map's script or in the hack's code. Pickup and items held by wild Pokémon were not checked, and nobody tried it in the game. The mentor advises Galarian Slowpoke in one cell, so a player who follows him can raise a Pokémon that stays in its first form.

### Expected outcome
Every Pokémon a type can catch can reach its last form with what the game gives, for the two types that have these lines. No other type changes. It holds under A, B and C.

### Proposed change
First a script or one look in the game says whether the items can be had. If not: the clerk who sells evolution items by Badge sells these three from the Badge at which the lines are caught. Cost: three rows of a list and a test. Risk: none seen; the last forms come no earlier than other item evolutions.

### Accepted when
A unit test finds, for every wild pick whose evolution needs an item, that item in a shop list, on a map or in a script; `python3 agents/sim/check_sets.py` stays clean.
