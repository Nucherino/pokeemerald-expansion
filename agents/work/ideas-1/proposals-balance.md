# The balance lead, round ideas-1

## The League a team at level 100 meets: the owner picks one of three
team: balance
priority: high
size: hard
needs_owner: yes
evidence: agents/work/ideas-1/next-steps.md, lines 32 to 61 (4,140 fights, agents/results/rounds/league-above/round.json); app/src/monotype/data/bosses.h, lines 116 to 125 (the shifts by type); app/src/data/trainers.party (the five's tops: 67, 68, 71, 70, 72); app/src/battle_setup.c, line 2293 (the shift is added without a limit); agents/results/bosses_r5b.csv (53 League runs of agents, before Dec 29); agents/work/ideas-1/campaign-facts.md, lines 27 and 38; agents/work/ideas-1/audit/balance-2-bosses.md, parts 4 to 7; agents/work/ideas-1/research/balance-2-difficulty-hacks.md, parts 2, 3 and 7; agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md
paths: app/src/data/trainers.party, app/src/monotype/data/bosses.h, app/src/monotype/data/rivals.h, app/src/monotype/sim.c, app/src/battle_setup.c, agents/sim/calibration/targets.json

### What
The owner wants a League that a team at level 100 must still think about. Measured on Dec 31 with today's five teams against all 18 types (simulated players, no person; single fights at the first try): average hands win 85 of 100 at the aces' level, 94 four levels above and 98 eight above; weak hands (any move that is not useless) win 56 at level and 90 eight above. All five in a row were not fought; multiplied out, average hands get through in about 43, 75 and 89 of 100. So eight levels decide more than play, and at the aces' level play is worth 29 points.

The League's level is not one number. The game moves each member's levels by the player's type (from 4 down to 2 up), and the tops climb from room to room. Today a type meets aces between 63 and 74, and the aces a type meets lie on average 4 levels under the highest of them (0 to 11 by type and room; my arithmetic from the two files). The shift is added without a limit, and by the first review's reading of the code a level above 100 reads past the experience table (read, not run). So each League below is named by the highest level any type meets, and a team at 100 stands on average 4 levels above a League whose top is 100.

The types lie far apart. Four above, the multiplied run of five is 75 for all types but 28 for Normal, 33 for Fighting and 42 for Psychic (the first review's count, 6 fights a room, so rough). Normal and Fighting win 3 of 6 at Phoebe even eight above: their moves do nothing to a Ghost. Levels do not mend that.

Construction has room, but nobody measured what it is worth on today's game: 10 of the League's 30 Pokemon hold nothing, the trainer file sets no effort values (the research paper's reading), and all five carry a Full Restore. One older number: on the game before Dec 29, taking every held item away moved the League by 7 points at level, and sharper play by the bosses by about 0. Doubles are not new to a player: the trainer file marks 70 teams as doubles (Tate and Liza, pairs on the routes, Leaders' later teams); of the first teams of Gyms and League one is a double.

Other hacks (three hard Emerald hacks, their rules from one fan site, not looked up again): none lets a party stand ten levels above its League; their Leagues are held by construction; all three lock the bag for both sides, but only on their standard or hardest setting; after a loss two make levels free and one sells them cheaply. Here levels are not given, and candy as a reward is on the design's dropped list.

What a loss costs today: the team is healed after each room, a loss sends the player back to the first room, and the rooms fought again give experience. In 53 League runs of the last play round (agents, the League before Dec 29) 20 lost at least once and then fought a median of 4 League fights more; the longest run had 23. Most losses fell in the first room (17 of 39 in my count; the second review counts 20), where the way back is shortest. Whether this game lets a player save between the rooms was not checked.

### Expected outcome
The owner picks the League's shape before any direction's last chapter is written, and the pick is tested in the simulator before it is built. It is one rule for all 18 types: no legendary as a counter, no help for one type alone, nothing hidden, no ace above 100 for any type. It holds under A, B and C as the campaign brief describes them (their papers were not read): each ends in a League for a six near 100.

### Proposed change
Three Leagues. Each keeps today's five members, their order, the climb from room to room, the heal after each room and today's rule for a loss. In each the shifts by type are fitted again, and only downward from the top, so that no type meets an ace above the level named. The levels below use today's shifts as the worked example.

1. Top at 100 (today's League 26 levels higher). The highest ace any type meets, room by room: 94, 95, 99, 98, 100; the lowest: 89, 90, 93, 93, 94. A team at 100 stands on average 4 above the aces it meets. The stand-in for that: about 94 of 100 single fights and 75 of 100 runs for average hands; what weak hands do there is the number the next proposal asks for. A player at 95 stands about at the aces' level (85 and 43). After a loss: a team below 100 gains from the rooms fought again and from trainers it left out; a team at 100 has only play left: moves, items, order, or another member, who stands lower. With today's shifts two types (Poison and Grass) meet Wallace at 100 and can never stand above him; the others have 1 to 6 levels of room. Its cost: to stand at the aces a six must reach about 95, which is 94 to 133 more trainers than today against 72 to 105 for 90; how many of them cannot be walked past is the story's plan.
2. Top at 95 (21 levels higher), held by construction. Highest: 89, 90, 94, 93, 95; lowest: 84, 85, 88, 88, 89. A team at 100 stands on average 9 above, past the stand-in's eight, where average hands win 98 of 100 fights and weak hands 90. So construction must carry the whole wish: an item on every League Pokemon, effort values, and the five lose their Full Restore while the player's bag stays as it is. No rule changes at the League's door, so nothing new must be told there. What this is worth is not measured, and the one older number speaks against much. A player at 90 stands at the aces' level. After a loss every player can train up to ten levels further, if the story gives a place for it (wild levels end at 61 today).
3. Top at 90 (16 levels higher), construction as in 2, and Wallace as a double battle. Highest: 84, 85, 89, 88, 90. A team at 100 stands on average 14 above, beyond every stored number. It is the kindest to a player who arrives at 85 and asks the least climb of the story. After a loss a player trains, as today. The double is one researcher's reasoning; the few outside voices on a double as the last fight are split (second review).

Not offered: all five rooms at 100 for every type (nobody could stand above any room, and the shifts could ease no type); a bag locked for both sides (unmeasured, and a rule that changes at the last door); today's teams only made higher with no other change at 90 (measured, and it does not answer the wish).

I stay with 1, corrected, and name its price. The second review says an ace at 100 turns 'can reach 100' into 'must reach 100' and leaves a loser nothing to train toward. That holds in full for an ace at 100 for every type, which is no longer offered. With the shifts kept downward it holds for the two types at the top, and in a weaker form for all: this League asks for about 95, not 90. I keep it for three reasons. The owner chose on Dec 31 that the six get to 100 through the story, so a team near 100 is the usual arrival, and by every stored number a League nine or fourteen levels under such a team is won on levels. Nothing measured says construction makes that up. And everyone below 100 still has levels to train toward. I would change to 2 if the story's plan shows that a six which fights only what cannot be walked past arrives more than four levels under the aces of 1 (under about 92), or if the owner weighs training after a loss above the wish that a team at 100 must think.

Cost: the levels of 30 Pokemon, the 18 shifts of five bosses fitted again, the two weather-cave rows of the same table, the run-up (the rival, Wally, Victory Road), the simulator's own League levels, a limit at 100 where the shift is added, and the tests that write levels out. First: the story's plan for `level_curve.py --plan`, the owner's band for a team above the ace, a branch build with the changed teams, then the four `league-above` jobs on that build. Risks: shifts and swaps were fitted at 67 to 72; items on Glacia and Drake may move Ice and Dragon most; Normal and Fighting at Phoebe need more than levels.

### Accepted when
On a branch build the simulator's table for the picked League is fought at three stands of the player's team, for all 18 types and for weak, average and strong hands: the team at 100; the team at the level of the ace it meets; the team four levels under that ace. It shows each room's first-try rate with the median and the longest turns.
- At the ace's level and below it the 27 cells' bands judge as they stand.
- At 100 the numbers are reported and judged by the band the owner names for a team above the ace (none exists today; the run of five is multiplied out until five rooms can be fought in a row).
- At 100 weak and average hands lie apart by at least the step the owner names once the next proposal's number is in (today 29 points at the aces' level and 7 eight above).
- No type's multiplied run of five at 100 lies under a floor the owner names (the stand-in four above: 28, 33 and 42 for the three lowest types).
- For 1: the story's plan, put through `level_curve.py --plan`, brings a six that fights only the forced trainers to within four levels of the aces it meets.
- A unit test finds no boss Pokemon above level 100 for any type, and `make check` passes with the levels written anew.

## What play is worth four levels above the League's aces: the one number the pick lacks that needs no build
team: balance
priority: high
size: small
needs_owner: yes
evidence: agents/work/ideas-1/next-steps.md, lines 39 to 47 (the column four above has 'not run' for weak and strong hands); agents/results/rounds/league-above/jobs/league-above-weak/record-try1.json (the line the queue ran: 720 fights in 14.1 minutes); app/src/monotype/sim.c, lines 233 to 234, and agents/sim/README.md, line 128 (`boss_items=0` empties every held item, the Mega Stones too); agents/results/bosses_r5b.csv; agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md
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

### Accepted when
The table of next-steps.md, 'Measured already', has no 'not run' left in its column four above, each new figure stands with its fights and its median turns, the played games' League counts stand beside it, and the round's record names the build that fought them.

## Strong, neutral and weak are read again from the game as it is
team: balance
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/balance-2-bosses.md, line 70 and findings row 8; agents/sim/calibration/matchup.py, line 76 (`SAVED_WITH = 150`); agents/sim/calibration/matchups_measured.csv; agents/results/sim_bal034.csv.gz; agents/tickets/archive/BAL-028-read-strong-neutral-and-weak-from-the-co.md and BAL-031-strong-neutral-and-weak-the-owner-s-choi.md (the rule and its first reading); agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md
paths: agents/sim/calibration/matchups_measured.csv, agents/results/

### What
Which band judges a type at a boss depends on its class there: strong, neutral or weak, read from fights without advice. The classes in use were read before the bosses were rebuilt on Dec 29. Read from today's stored fights by the same 10-point rule, 85 of 360 cells change class by the audit's count and 92 by the first review's, in all directions. Part of that is chance: the store holds 60 fights without advice for a boss and type.

The stored fights cannot be saved as the new classes. The save tool reads a boss from measured fights only when every type has 150 fights there; with 60 it would write the old grid of 50-fight tables over all 21 bosses (the first review ran it in memory and wrote nothing). More fights for the cells near an edge alone do not help either: a boss with one type short keeps the grid.

The classes come from simulated fights alone, and on the older bosses the simulator's order of types did not match real games.

### Expected outcome
The bands judge today's bosses by today's matchups. The rule (10 points apart, fights without advice, the owner's choice) does not change; only its stored result is made new, for all 18 types alike. It holds under A, B and C: each keeps the 27 cells.

### Proposed change
1. No cost, nothing saved: `uv run agents/sim/calibration/report.py agents/results/sim_bal034.csv.gz --matchups none --matchup-fights 60 --out` a scratch folder (the first review's call; `none` is one of the four ways the tool knows; I did not run it). From it a list of every cell that changes: type, boss, old and new class, old and new verdict, which type's game is then judged differently, a mark where the boss is eased for that type today (a level off, a swap), and a mark where the next play round can confirm the class.
2. A simulator job on the owner's dated yes: fights without advice until every boss and type has 150, as the tool asks. That is 90 to 120 more for each of about 370 pairs, about 32,000 to 45,000 fights (the lower figure is the first review's). The planner cannot plan one advice alone, so its `--first` pass would fight three times as many; the lines are written by hand in the planner's form with `--advice none` and go into the files that hold the earlier fights. By the planner's own rate (2.5 fights a second) that is 4 to 5 hours on four cores; at the pace the League jobs really had (51 to 60 fights a minute) up to 9 to 13; so one night, no tokens.
3. The owner's yes for the new file, with the list of step 1 made again from the 150 fights, since it changes what a check says.

The hold of 5 points that the first form had is taken out: it changed the rule that the same text said stays. One loop the owner should see before the yes: today's bosses were fitted against the old classes, so a type that was eased at a boss can rise a class and then be held to a higher band; the list marks those cells. Better than leaving it: a change that eases a boss for a type that is no longer weak there would go the wrong way. Risk: a class that still flips on chance at 150 fights when it lies at the edge; the list shows how near each is.

### Accepted when
The save tool reports no boss kept from the old grid; `report.py` on the stored fights with the new classes prints the count of cells inside, above and below beside the old count; the list of changed cells is stored with the report; the calibration tests pass.

## The mentor's advice stays as strong as it is from Gym 4; its two weaker forms are measured only if the owner wants one
team: balance
priority: normal
size: small
needs_owner: yes
evidence: agents/work/ideas-1/checks.md, lines 37 to 38 and 217 to 221; agents/work/ideas-1/audit/balance-1-rosters-and-growth.md, lines 53 to 74 and findings rows 4 to 6; agents/work/ideas-1/research/balance-level-and-league.md, part 5; agents/results/bosses_r5b.csv; agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md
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

### Accepted when
The owner has chosen. For 2 or 3: in the what-if's table the types with three or fewer answers at Gyms 4, 6 and 8, pooled to at least 250 fights a pool, do not fall under their band, the cells below level stay inside theirs, and no single type is judged on fewer than 60 fights.

## Two wild picks of three types cannot reach their last form: Galarian Slowpoke and the counterfeit Poltchageist
team: balance
priority: normal
size: small
needs_owner: yes
evidence: app/src/monotype/data/wild_lists.h, lines 94 (Ghost), 138 (Grass) and 160 (Psychic); app/src/data/pokemon/species_info/gen_1_families.h, lines 10867 and 10869, and gen_9_families.h, line 7585 (the evolutions by item); app/src/shop_criteria.c, `GetEvoItemShopBadges` (none of the three); app/src/monotype/data/gym_advice.h, line 152; agents/work/ideas-1/audit/balance-1-rosters-and-growth.md, line 51 and findings row 11; agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md
paths: app/src/shop_criteria.c, app/data/scripts/tm_shop.inc, tests/unit/monotype.c

### What
Galarian Slowpoke evolves with a Galarica Cuff or Wreath, the counterfeit Poltchageist with an Unremarkable Teacup. In the game's code and data the three items stand only in the item table, the icon table and those evolution lines: no shop list, no map, no script, no held item of a wild Pokemon and no pickup table names them (my search and both reviews'; nobody tried it in the game). The two lines are wild picks of three types, Ghost, Grass and Psychic, and stand in the exchange lists too. The mentor advises Galarian Slowpoke to Psychic with the Dig TM, so a player who follows him raises a Pokemon that stays in its first form. Ghost, Grass and Psychic are three of the four types that lost most first tries in the last play round.

The first review's scan of 42 evolution items found two more with no shop, map or script: the Prism Scale (Feebas) and the Oval Stone (Happiny). The files show other ways for both: Feebas also evolves at high beauty, and the Oval Stone is a held item of the wild Chansey line and stands in the mining game's tables. Whether a player can use any of these ways in this game was not checked.

### Expected outcome
Every Pokemon a type can catch or be given can reach its last form with what the game gives. Three types gain a last form; no other type changes. It holds under A, B and C.

### Proposed change
The clerk who sells evolution items by Badge sells the three items from the Badge at which the lines are caught. For the Prism Scale and the Oval Stone one look in the game first: if no other way works, the clerk sells them too. Cost: three to five rows of a list and a test. Risk: none seen; the last forms come no earlier than other evolutions by item. It is also the first cheap step for Grass, whose Sinistcha cannot be had today.

### Accepted when
A unit test finds, for every wild, starter, exchange and legendary pick whose evolution needs an item, that item in a shop list, on a map or in a script, or another way of the same evolution that the test names with its reason; it also fails on an evolution that needs another species or another type in the party; `python3 agents/sim/check_sets.py` stays clean.

## One type may be the weak side at most bosses: the report counts it for all 18 types, and the owner says how many is too many
team: balance
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/balance-2-bosses.md, table of part 3 and findings rows 4 and 5; agents/results/calibration_bal034/report.csv, type rows; agents/sim/calibration/targets.json, bands (weak, partial advice, at level: 60 to 75); app/src/monotype/data/bosses.h, line 29 (Winona's `.rematchPairsOnly`); agents/results/bosses_r5b.csv; agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md
paths: agents/sim/calibration/report.py, app/src/monotype/data/wild_lists.h

### What
Each cell judges one type at one boss against the band of its class. Nothing counts how often one type gets the weak band. By the stored classes Grass is the weak class at 13 of 20 bosses (the next type at 8); by the first review's reading of today's fights at 14. Those classes are out of date (the proposal on the classes), so this one waits for them.

Summed over the game at ace level with partial advice, Grass loses 5.9 bosses at the first try, Psychic 4.3, Electric 4.1, Rock 2.0 (400 simulated fights a type and step). That is the owner's weak band at work, not a fault of the cells: a type that is weak at 13 bosses and sits in the middle of every band loses about 5.2 by design, and the band's edges give 5 to 8 for a type weak everywhere. So the question is how often one type may get the weak band. Where single cells are outside their band (Grass at Winona, 10 wins in 60 at level; Wally in Mauville), tickets exist and are named as seen again.

The played games point the same way on few cases: Grass is among the three types with most first tries lost (26 over all rows of the table in my count, after Ghost and Fire; the second review counts 22, second after Ghost; 3 games a type, agents, before Dec 29). Outside (the reviews' own reading): the unmodified game is hard for Grass at Flannery and Winona too; two voices among players of one type call a hard type a difficulty one chooses.

### Expected outcome
The pillar that every type can win is read over the whole game, not only cell by cell, and the owner decides whether a type may be the hard road. Whatever is chosen applies to all 18 types by one rule. It holds under A, B and C: each keeps 18 types and today's Gyms.

### Proposed change
First, under every choice and after the classes are read again: the calibration report prints for each of the 18 types at how many bosses it is the weak class and its expected first-try losses at ace level with partial advice.

Then three choices for the owner.
1. Leave it and tell it, for all 18 types: where the type is chosen the player learns how hard each type's road is, as a rating made from that one count. Either in the story's voice (a line at the choice; the text team writes it) or on the type screen, which is a drawn screen and so comes to the owner as three pictures first.
2. A limit beside the bands: no type is the weak class at more than a number of bosses the owner names after seeing the count. A type over it has its catches or moves widened first, by the same rule for any type, one lever family alone: `python3 agents/sim/calibration/plan.py --lever tm_moves=1 --first 20 --types GRASS` or `--lever catch=-1 --first 20 --types GRASS` (each printed today: 3,660 fights), with the base on the same build. Catches a Badge earlier moved all types by about one point before Dec 29, so I expect little.
3. Relief for Grass at single bosses (levels off), as was done twice before; it fell away when the bosses were rebuilt and must be fitted again after every change of a boss.

Not offered: a softer first pair for Grass at Winona. The owner ruled on Dec 29 that Winona sends her own first two against every type, and that switch would reverse it. Taken out: the count of which kinds of team won for Grass at Winona; the 10 wins are spread over as many level shapes, so it cannot answer.

I would pick 1 in the story's voice, with the count. The sum is the bands as the owner set them, a rating for all 18 keeps the one rule, and a hard type is a reason to play again. If the owner wants the types closer together: 2. Risk of 1: a rating read from the simulator alone; the next play round's first tries can confirm it.

### Accepted when
The report prints the two figures for each type and names the classes it counted with. For 1: every type's rating comes from that count by one rule, and the owner has seen the line or the three pictures. For 2: counted with the same stored classes before and after, the type that was over the limit stands at or under it and its cells stay inside their bands; the other types' counts are printed beside it.
