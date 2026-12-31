# Audit, balance, part 2 of 2: the bosses against the owner's bands

*Paper of the round `ideas-1`, audit, seat `balance.experiment-analyst`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Round `ideas-1`, seat `balance.experiment-analyst`, Dec 31, 2026. Audit only: nothing here is a proposal.*

**Source.** `agents/results/calibration_bal034/`: the game since BAL-034, one configuration (`af438588a9c8`), 64,948 simulator fights, 21 bosses, 20 fights for each boss, type, advice and level step. The metric is the first-try win rate. The player is the simulator's "average" hand with teams shaped like round 5's. It is not a person. Round 4's and 5's players met the older bosses.

## 1. How much is settled

542 cells (boss x matchup class x advice x level step) have a band. "Settled" means the whole 95% interval is above, below or inside it.

| Level step (party median against the ace) | point above / inside / below | settled above / inside / below | cells |
|---|---|---|---|
| at the ace | 71 / 89 / 22 | 17 / 2 / 3 | 182 |
| 1-2 below | 59 / 95 / 26 | 19 / 2 / 6 | 180 |
| 3-4 below | 55 / 77 / 48 | 25 / 1 / 15 | 180 |
| **all** | **185 / 261 / 96** | **61 / 5 / 24** | **542** |

"Point" counts include the settled ones. 452 cells are not known: at 60 to 240 fights an interval is about as wide as a band.

Partial advice alone (the band that judges 18 of the 21 bosses; 60 cells a step): at the ace 22 above, 32 inside, 6 below (1 settled, above).

## 2. Each boss

Each entry is three letters: **at ace / 1-2 below / 3-4 below**. `E` settled too easy, `H` settled too hard, `I` settled inside. Lower case is the point estimate only (not known): `e` above, `i` inside, `h` below. `-` means the cell does not exist. F, P, N are full, partial, no advice. n is fights per cell for strong / neutral / weak.

Flannery onwards and every rival and Wally fight are judged by the partial band for all three rows. There, full advice leans easy and no advice leans hard by construction.

| Boss | n S/N/W | strong F P N | neutral F P N | weak F P N |
|---|---|---|---|---|
| Rival Route 103 | 60/80/- | - - H-- | - - e-- | - - - |
| Roxanne | 80/160/120 | Iii Eih EeE | EiH iHH Iii | Eei iii iii |
| Rival Rustboro | 180/80/100 | iih iih iii | eee ehh ihh | EEE eii iii |
| Brawly | 100/160/100 | iiH iii EEe | eiH eiH Eii | Eii ehh iii |
| Rival Route 110 | 80/180/100 | eii iii iih | iih iiH eiH | eii iih iih |
| Wally Mauville | 180/80/100 | iiH eiH eeh | eih eeh iih | hhh hhH hHH |
| Wattson | 160/120/80 | iiH eih Eei | iih eiH eei | eii iih iii |
| Flannery | 100/180/80 | eEe eei iih | eei eeh eih | EEe eii ihh |
| Norman | 80/220/60 | eei iii iih | Eii ihH iHH | eei ihh ihh |
| Rival Route 119 | 80/200/80 | iii iii iee | ihi ihh ihh | Eee eii iii |
| Winona | 140/140/80 | EEE eee iii | EEE eee iih | iie hii HHh |
| Rival Lilycove | 60/220/80 | eee iEE eEe | iIi iii ihh | iii hih hhh |
| Tate and Liza | 60/240/60 | eee eei eie | EEE eei iiI | EEE iee hHi |
| Juan | 80/220/60 | eeE eii eii | eEE iIi hhi | eEe iii hii |
| Wally Victory Road | 140/100/120 | eeE iee iie | iii iii ihi | hii iii hie |
| Rival Ever Grande | 120/120/120 | hii iei iei | hii hhi ihi | ieE iee hii |
| Sidney | 120/180/60 | iii iii iie | iie iii iie | iie iii iie |
| Phoebe | 140/140/80 | iii eie eie | eeE iEE eEE | Hhi hHh hhi |
| Glacia | 80/220/60 | eee eeE ieE | ieE eee eii | iEE iei iei |
| Drake | 140/100/114 | EEE eEE eEE | hii hii iii | eeE iie iii |
| Wallace | 120/140/100 | eeE iee iii | ieE iii iii | eEE iii iii |

**Too hard, and for whom.** Neutral types that arrive under-levelled at Roxanne, Brawly, the Route 110 rival and Norman; every weak type at Wally Mauville; weak types at Winona without advice and at Phoebe; strong types at Route 103 (63% against 88-95, n=60, 3 types).

**Too easy.** Drake for strong types at every step; Winona, Tate and Liza, Phoebe for most non-weak types, mainly under-levelled.

**Pooled by stretch, partial advice** (rate at ace / 1-2 / 3-4 below):

| Class (band) | up to Wattson | Flannery to Tate and Liza | Juan on |
|---|---|---|---|
| strong (88-95 / 80-90 / 65-80) | 96 / 84 / 62 | 95 / 93 / 79 | 94 / 91 / 84 |
| neutral (78-88 / 68-80 / 50-65) | 88 / 69 / 36 | 86 / 74 / 52 | 85 / 77 / 63 |
| weak (60-75 / 45-60 / 25-40) | 71 / 49 / 23 | 68 / 53 / 31 | 64 / 55 / 39 |

440 to 1,220 fights a figure. The early Gyms fall off steeply with missing levels; the late game barely does.

**A caution on the report's own summary.** `REPORT.md` reads the "all bosses" rows for full and no advice against three bands. That is how `targets.py` is written, but those bands judge only Roxanne, Brawly and Wattson. Weighting each boss's own band by its fights (my calculation, not an owner's rule), strong/none/3-4 below is 73 against 60-75, not "+23"; weak/none/3-4 below is 24 against 21-35, not "+14". At the three bosses where the 0-10 corner applies, it holds (Roxanne 5, Brawly 7, Wattson 4).

**Classes are older than the bosses.** Strong, neutral and weak come from the run before BAL-034. Re-read from today's no-advice fights, 85 of 360 boss x type cells change class (n=60 each, so partly noise).

**Advice.** Full minus none at ace level: Roxanne 33 points, Brawly 20, Wattson 13, Flannery 9, Norman 8, Winona 13, Tate and Liza 12, Juan 14, League -1 to 8. It already fades around Gym 4, but Winona and Juan are above the "6 to 9" that `targets.json` gives as its reason for one band.

## 3. Types over the whole game, and what the bosses carry

Win rate is the mean over 20 bosses (Route 103 left out), partial advice, 400 fights a type and step. "Losses" is the expected number of bosses lost at the first try, at ace level. The coverage columns count Pokemon in the bosses' own first teams: with a super-effective damaging move / weak to the type / resisting it.

| Type | S/N/W bosses | at / 1-2 / 3-4 | losses | Gyms, 39 | League, 30 |
|---|---|---|---|---|---|
| Rock | 10/9/1 | 90/85/66 | 2.0 | 20/11/8 | 16/11/2 |
| Dark | 6/10/4 | 89/79/62 | 2.2 | 7/5/5 | 6/5/8 |
| Flying | 8/8/4 | 88/74/62 | 2.3 | 18/6/10 | 16/3/1 |
| Fighting | 8/8/4 | 88/76/61 | 2.3 | 17/11/8 | 6/11/13 |
| Normal | 8/9/3 | 87/78/55 | 2.6 | 6/0/7 | 1/0/8 |
| Dragon | 8/10/2 | 87/76/54 | 2.6 | 4/1/4 | 20/5/3 |
| Ground | 8/9/3 | 87/81/62 | 2.6 | 11/14/8 | 16/3/7 |
| Ice | 4/12/4 | 87/74/54 | 2.7 | 19/7/8 | 8/9/11 |
| Fairy | 5/11/4 | 85/74/56 | 3.0 | 1/6/7 | 2/12/1 |
| Poison | 7/7/6 | 85/71/50 | 3.0 | 14/4/11 | 7/5/10 |
| Ghost | 7/5/8 | 85/71/50 | 3.0 | 10/7/8 | 17/6/6 |
| Steel | 9/6/5 | 84/79/58 | 3.3 | 14/7/16 | 11/4/7 |
| Water | 3/11/6 | 81/70/47 | 3.7 | 10/11/7 | 8/2/17 |
| Bug | 5/10/5 | 81/72/50 | 3.8 | 20/6/14 | 9/6/12 |
| Fire | 3/12/5 | 80/70/51 | 3.9 | 17/3/14 | 14/3/13 |
| Electric | 6/9/5 | 80/68/53 | 4.1 | 5/9/9 | 6/10/7 |
| Psychic | 4/10/6 | 78/68/50 | 4.3 | 11/3/9 | 18/1/7 |
| Grass | 3/4/13 | 70/53/36 | 5.9 | 17/10/10 | 19/9/9 |

Coverage assumes a single-typed player Pokemon and ignores abilities and the swap pairs. It does not by itself explain the rates.

**Far-off single fights at ace level** (advice rows pooled, n=60): Psychic at Wally Mauville 13% (0% at 1-2 below), Grass at Winona 17%, Psychic at Phoebe 30%, Steel at rival Lilycove 30%, Grass at Wally Mauville 32%, all against 60-75. Flying at Roxanne 45% against 78-88 (n=20). The other way: Water at Flannery and Flying at the Route 110 rival, 90% against 60-75. With 360 cells tested a few settled ones are chance; gaps this large are not.

**How far to trust the types.** On the older bosses the simulator was 6 points from real first tries per boss on average (up to 29), but its type order did not match the games' (rank correlation -0.16), and those games could not rank types at all.

## 4. What the bosses are made of

| Boss | size, base levels | attack types | items on own team | AI beyond Basic Trainer |
|---|---|---|---|---|
| Roxanne | 3, 8-11 | 2 | 0 | |
| Brawly | 4, 13-16 | 6 | 1 | plain |
| Wattson | 4, 22-25 | 4 | 1 | |
| Flannery | 5, 33 | 6 | 1 | |
| Norman | 5, 31-34 | 5 | 1 | |
| Winona | 6, 42 | 5 | 1 | Risky |
| Tate and Liza | 6, 50, double | 7 | 2 | Smart Switching |
| Juan | 6, 59 | 10 | 6 | |
| Sidney | 6, 62-67 | 9 | 5, Mega Absol | setup first, ace last, sharp |
| Phoebe | 6, 67-68 | 7 | 6, Mega Banette | ace last |
| Glacia | 6, 70-71 | 6 | Mega Glalie only | ace last, sharp |
| Drake | 6, 67-70 | 9 | 2, Mega Salamence | ace last |
| Wallace | 6, 68-72 | 10 | 6, Mega Gyarados | ace last, Smart Switching |

Levels shift by the player's type (Gyms -4 to +3, League -4 to +2), and pairs trade the first two Pokemon. The rival and Wally are built in code; the last rival has a Mega.

## 5. A higher League, and level 100

**Numbers that exist.** The League today at ace level: Sidney 85, Phoebe 83, Glacia 87, Drake 82, Wallace 83 (all types and advice, n about 1,080 each); 4 levels under, 64 to 69. Fights last a median 12 to 18 turns, 90th percentile 17 to 25.

**Numbers that do not exist.** No stored fight has a team above the ace. None has a boss above today's League. No band covers "above the ace". So nothing is known of a League at 90, 95 or 100, or of a level-100 team against today's.

**Arithmetic only, not a measurement:** a level-100 Pokemon against a level-70 one of equal build does about twice the share of damage and takes about half. With win rates already above 80 at the ace, today's League would probably be little contest; how little is not known.

A League raised to 90 is not today's League with bigger numbers in any measured sense: the boss moves and items would be the same, the player's learnsets fuller, and per-type shifts and pairs were fitted at 67-72.

## 6. The levers that were tried

Run on the game **before** BAL-034; sizes need not hold today. Ace level, partial advice, win rate change by stretch (up to Wattson / Flannery to Juan / League).

| Switch (family) | Gyms 1-3 | Gyms 4-8 | League |
|---|---|---|---|
| plain AI (5) | +13 | +6 | +10 |
| sharp AI (5) | 0 | -1 | -1 |
| others 2 levels nearer the ace (4) | -19 | -5 | -5 |
| others 2 levels further down (4) | +10 | +3 | +4 |
| one Pokemon fewer (4) | +7 | +2 | +4 |
| no held items (4) | +1 | +2 | +7 |
| softer pair against all (4) | +13 | +3 | +1 |
| no relief by type (4) | +1 | 0 | -3 |
| one more TM move (3) | +6 | +1 | +1 |
| TMs or catches one Badge later or earlier (3, 1) | -1 to +2 | 0 | 0 |
| one advised Pokemon, or no advised TM (2) | -3 to -5 | -1 to -2 | 0 to -1 |

`combined_2`, a per-boss mix, went in as BAL-034: in-band pooled cells rose from 127 to 264 of 542. The levers are weak late in the game except AI, levels and items, and "sharp" AI added almost nothing: a raised League cannot count on it for difficulty.

## 7. The numbers the owner would need before choosing 90, 95 or higher

| # | Number | Fights to play | Cost in kind |
|---|---|---|---|
| M1 | League win rate by type and class at aces 90 and 95 (and 100), team at ace, 1-2, 3-4 below | Sidney, Phoebe, Glacia, Drake, Wallace x 18 types x 3 steps x 20 = 5,400 a variant (partial); 16,200 with three advice rows | a new simulator switch for the boss's level (tool work: none raises the ace), then about 36 minutes per 5,400 on 4 cores at the guide's 150 a minute |
| M2 | A level-100 team against the League, today's and raised: wins, turns, HP left | same five bosses, 18 types, 60 each = 5,400 | today's League: `--levels` in the played mode, no code by my reading; advice is then on or off, and teams are average, not optimised |
| M3 | The run-up: Juan, Wally Victory Road, the last rival (today 59, 62-64, 64-66) at whatever levels the longer story gives them | 1,080 a boss and variant | needs the Story and Maps plan first |
| M4 | Levels and teams players really arrive with | no sim; a player round | tokens, on the owner's yes |

Before M1 the owner or lead would have to say which band judges the raised League and a team above the ace.

## Against the Story papers

`story-2-shape.md` gives base levels that match mine (League 67-72) and is right that no win rate exists at 90 or 95. Two additions. Its round-4 "dips" at Winona and Tate and Liza are from older bosses: today they lean easy for most types, while Winona stays Grass's wall. And a level-100 party against today's League can likely be simulated now; a raised League cannot.

## Questions for the researcher

1. In hacks with a League at 80 to 100, what keeps a fight at or below the player's level hard: more Pokemon, items, doubles, competitive sets, no bag, gauntlets?
2. What do players say of an over-levelled League, and what do those hacks do about it without level caps?
3. Which monotype or challenge hacks publish win rates or difficulty targets by type, and how do they help their weakest types (Grass, Psychic here)?
4. What AI changes beyond smarter switching do players notice, and which do they call unfair?
5. How do hacks treat a boss that one type cannot beat: swap the boss's team, give the player a catch or a move, or leave it?

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | Most cells against the bands are not settled: of 542 measured boss x matchup x advice x level cells, 61 are settled too easy, 24 settled too hard, 5 settled inside, 452 unsettled (point estimate: 256 inside, 124 above, 72 below). | agents/results/calibration_bal034/report.csv, type=all rows, per boss | Scratch script over report.csv using the per-boss band columns (one_band applied). 80-240 fights a cell give intervals about as wide as the bands. | 542 cells; 64,948 fights | high |
| 2 | The pooled 'all bosses' lines for full and no advice are read against three-advice bands that judge only Roxanne, Brawly and Wattson; the other 18 bosses are judged by the partial band. So '+23' (strong, no advice, 3-4 below) and '+14' (weak, no advice, 3-4 below) overstate the excess. | calibration_bal034/REPORT.md and TABLES.md, 'All bosses'; agents/sim/calibration/targets.py band() | targets.py keeps three bands for 'all bosses' by design. Weighting each boss's own band by its fights (my calculation, not the owner's rule): strong none 3-4 below 73 against 60-75; weak none 3-4 below 24 against 21-35. | 27 pooled cells, 2,240 / 3,200 / 1,760 fights each | high |
| 3 | At Gyms 1 to 3, under-levelled teams are punished more than the bands ask; from Juan on they are punished less. At ace level, partial advice, the pooled rates are inside or within 1 point above the bands. | calibration_bal034/report.csv, pooled by stretch | Partial advice 3-4 below: neutral 36 (band 50-65) at the bosses up to Wattson, 63 (50-65) from Juan on; strong 62 (65-80) early against 84 late. | 600-1,220 fights per pooled figure | high |
| 4 | A few boss x type fights are far below band at ace level: Psychic at Wally Mauville 13%, Grass at Winona 17%, Psychic at Phoebe 30%, Steel at rival Lilycove 30%, Grass at Wally Mauville 32% (bands 60-75); Flying at Roxanne 45% (78-88, n=20). | calibration_bal034/report.csv boss x type rows | Three advice rows pooled where the boss has one band. Psychic at Wally Mauville 1-2 below is 0 of 60. | n=60 each (Flying at Roxanne n=20) | high |
| 5 | Over the whole game Grass is worst off (70% mean per boss at ace level, partial advice; weak class at 13 of 20 bosses), then Psychic 78, Electric 80, Fire 80. Rock is best off (90), then Dark 89, Flying 88, Fighting 88. | calibration_bal034/report.csv, type rows over 20 bosses | Sum of (1 - win rate) over 20 bosses: Rock 2.0, Grass 5.9 first-try losses at ace level; 6.8 against 12.7 at 3-4 below. The simulator's type order is not confirmed by real games (rank correlation -0.16 on r5b). | 400 fights a type and level | normal |
| 6 | The mentor's advice is worth much at Gym 1 and little in the League; after BAL-034 it is larger at Winona and Juan than targets.json's one_band rationale says (6 to 9 points from Flannery to Juan). | calibration_bal034/report.csv | Full minus none at ace level, all types: Roxanne 33, Brawly 20, Wattson 13, Flannery 9, Norman 8, Winona 13, Tate and Liza 12, Juan 14, League -1 to 8. Neutral types only: Winona 14, Juan 16. | about 1,080 fights per boss and level | normal |
| 7 | No number exists for a League far above today's: no stored fight has the team above the ace or a boss above today's League. The simulator has no switch that raises the ace's level; a level-100 team against today's League can be asked for in the 'played' mode with --levels. | agents/results/*.csv(.gz); agents/sim/sim.py options; app/src/monotype/sim.c around line 345 | Scan of stored result files: max delta 0, max team level 84. LEVERS holds boss_spread, which leaves the ace; controlled mode refuses --levels. Read from code, not run. | all stored sim result files | high |
| 8 | Matchup classes used for the bands come from the run before BAL-034; re-read from today's no-advice fights, 85 of 360 boss x type cells would change class (1 of them strong to weak). Part of that is noise at n=60. | agents/sim/calibration/matchups_measured.csv; sim_bal034.csv.gz | Same 10-point rule applied to today's no-advice fights, three level steps together. | 360 cells of 60 fights | normal |
| 9 | Boss construction: 36 of 69 Pokemon in the own first teams of Gyms and League hold nothing; Mega Evolution only in the League (5) and, by rivals.h, the last rival; one double battle (Tate and Liza); all run Basic Trainer, with sharp AI at Sidney, Glacia and Wally Victory Road and plain at Brawly and the Route 110 rival. | app/src/data/trainers.party; app/src/monotype/data/bosses.h sMonotypeBossAis | Scratch parser over party entries; type coverage counted without abilities, pairs or dual-typed player Pokemon. | 13 bosses, 69 Pokemon | normal |
| 10 | Lever run (against the game before BAL-034): boss AI (plain), pair and level spread move rates most; catch timing and TM timing barely move them. combined_2 went in as BAL-034 and took in-band pooled cells from 127 to 264 of 542. | agents/results/calibration_lev/, lever_*.json, agents/sim/README.md | Mean change in points over all cells: boss_plain +19, one_fewer +9, spread_near -9, spread_far +8, soft_pair +8, no_items +6, tm_move_more +4, advice_no_tm -4, catch -1/+1, tms_later 0, sharp -2. | 16 single switches, 20 fights a boss, type, advice and step | normal |

## Not known (as handed in)

- First-try win rate at a League of 90, 95 or 100 by type and matchup: simulator job on the owner's dated yes, about 5,400 fights per variant (5 bosses x 18 types x 3 level steps x 20, partial advice), after engineering adds a boss-level switch or a branch with edited teams.
- A level-100 team against today's League (win rate, turns, HP left): simulator job, about 5,400 fights (10,800 with advice on and off), 'played' mode with a --levels file; no code change by my reading, not tried.
- What levels and teams real players bring on today's game: no stored game was played on it; needs a player round (paid, on the owner's yes).
- How the simulator compares with human players: only AI players, on the old bosses (r5b mean gap 6 points per boss, up to 29).
- Today's villain, weather-cave, rematch and trial fights have no banded measurement in calibration_bal034; a script or simulator job would name which the simulator can fight.
- Rival and Wally team coverage, items and Mega: they are built in code; agents/sim/boss_teams.py prints them (only the orchestrator runs it).
- Which band, if any, judges a team above the ace or at level 100: a question for the owner; targets.json gives none.

## Not reached (as handed in)

- calibration_lev/ADJUSTMENTS.md and most of SENSITIVITY.md: only the run table and totals, plus my own by-stretch sums from levers.csv.
- The round-4 balance digest (r4-balance.txt) beyond counts and nine matching issue lines; gym_attempts.csv was not re-analysed.
- Coverage of the pair and spare Pokemon by player type, rematch teams, villain teams, abilities and EVs.
- The heatmap and difficulty pictures (no inspector).
- agents/results/bosses_r5b.md and teams_r5b.md.
