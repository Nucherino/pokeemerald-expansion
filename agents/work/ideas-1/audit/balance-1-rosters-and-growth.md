# Audit, balance, part 1 of 2: what each type can own, how fast it grows, and what level 90 or 100 asks

*Paper of the round `ideas-1`, audit, seat `balance.encounter-analyst`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Paper of the round `ideas-1`, seat `balance.encounter-analyst`. Audit only: nothing here is a proposal.*

## Method and its limits

Own read-only scripts over the game's files and `agents/results/calibration_bal034/report.csv`. No build, emulator or simulation. The scripts are in a scratch folder, not in the repository.

- "At Gym k" means everything reachable with k-1 Badges.
- **Families**: a line with a member of the type. Counted: one starter (the other two from Gym 6), wild picks, Hoenn's own wild tables, Mr. Stone's Egg (from Gym 3), guardians (Gyms 4, 6, 8), legendary (Gym 8), six spots (League). Exchange aides are not counted unless said.
- **Levels** for evolutions: round 4's median highest party level at each Gym (14, 19, 26, 32, 35, 42, 51, 58; League 71). Round 4 was played before the Dec 29 boss changes.
- **Check**: the wild-only count gives a mean of 39, from 30 (Ice, Dragon) to 60 (Water), as `docs/DESIGN.md` says.
- **Answer**: a family with a damaging move (power 40 or more) by level or TM in reach that is super effective on the Gym's type, and that is not weak to that type. This is crude: no stats, no real Leader team, no money, no encounter rates.
- Which stretch a map outside `places.h` belongs to, and when each rod opens, are my assumptions.

## The inventory

| Type | Families at Gym 1/3/5/8/League | In last form at Gym 3/5/8 | Answers at Gym 1/2/3/4/5/6/7/8 | Off-type attack types per family, Gym 4 / League | Slow share | Six, 67 to 90 / 100 (M exp) | Roster | Roster to 100 (M exp) |
|---|---|---|---|---|---|---|---|---|
| Normal | 8/21/33/49/55 | 14/29/49 | 6/3/16/22/14/26/40/36 | 7.0 / 8.3 | 22% | 2.6 / 4.3 | 55 | 44 |
| Fighting | 3/13/21/37/47 | 9/18/37 | 3/3/10/14/21/2/5/16 | 5.7 / 6.7 | 32% | 2.9 / 4.7 | 47 | 41 |
| Flying | 5/19/30/45/53 | 13/25/45 | 1/13/0/7/5/17/40/19 | 3.6 / 4.5 | 32% | 2.8 / 4.5 | 53 | 45 |
| Poison | 3/16/26/37/44 | 7/22/37 | 3/4/7/11/10/17/6/23 | 4.9 / 5.5 | 25% | 2.8 / 4.7 | 44 | 38 |
| Ground | 4/10/23/40/47 | 5/18/40 | 4/4/10/11/10/27/28/3 | 4.9 / 6.4 | 23% | 2.7 / 4.5 | 47 | 40 |
| Rock | 3/12/23/38/47 | 5/15/38 | 2/0/8/20/9/30/21/2 | 4.0 / 5.2 | 32% | 2.7 / 4.4 | 47 | 39 |
| Bug | 5/20/28/39/44 | 17/27/39 | 1/9/4/3/9/6/30/27 | 4.9 / 5.3 | 18% | 2.6 / 4.2 | 44 | 35 |
| Ghost | 3/13/18/35/45 | 6/13/34 | 0/3/5/4/4/17/28/24 | 4.6 / 5.8 | 24% | 2.7 / 4.4 | 45 | 38 |
| Steel | 3/11/18/30/41 | 3/12/30 | 2/3/4/3/6/20/23/11 | 4.3 / 5.8 | 29% | 2.7 / 4.5 | 41 | 35 |
| Fire | 5/11/19/37/44 | 4/15/37 | 1/4/7/13/4/15/23/2 | 3.9 / 5.2 | 30% | 2.8 / 4.6 | 44 | 38 |
| Water | 6/22/36/62/69 | 12/26/61 | 5/6/2/32/11/43/44/18 | 4.9 / 5.7 | 33% | 2.8 / 4.6 | 69 | 59 |
| Grass | 6/18/30/48/56 | 10/25/47 | 6/6/6/2/12/2/34/48 | 3.2 / 4.5 | 21% | 2.8 / 4.5 | 56 | 48 |
| Electric | 3/16/26/36/43 | 12/24/36 | 0/1/5/6/6/30/26/34 | 3.3 / 4.3 | 28% | 2.7 / 4.5 | 43 | 36 |
| Psychic | 4/16/28/46/54 | 7/23/45 | 2/10/3/12/8/25/40/31 | 6.2 / 6.8 | 30% | 2.7 / 4.4 | 54 | 45 |
| Ice | 4/11/17/33/39 | 5/13/33 | 0/1/2/1/6/21/24/13 | 4.7 / 5.6 | 38% | 2.8 / 4.6 | 39 | 34 |
| Dragon | 4/8/14/30/38 | 4/9/30 | 2/4/3/10/4/19/19/20 | 6.2 / 6.9 | 53% | 2.9 / 4.6 | 38 | 33 |
| Dark | 4/14/25/40/49 | 9/20/40 | 1/2/9/14/11/23/35/19 | 5.7 / 6.4 | 31% | 2.9 / 4.7 | 49 | 43 |
| Fairy | 6/17/24/36/45 | 12/22/36 | 5/11/4/8/14/17/26/24 | 5.4 / 5.3 | 24% | 2.6 / 4.3 | 45 | 36 |

Over all 860 type-family entries the growth rates are: medium fast 357, slow 236, medium slow 177, fast 52, erratic 25, fluctuating 13.

The exchange aides widen rosters unevenly. At the League they still offer Normal 18 lines the roster lacks, Water 14, Flying 11, and none or one to Poison, Ground, Fire, Psychic, Ice, Dragon, Fairy and Ghost (0 to 1). Each exchange costs three off-type Pokémon, nine at most. So the aides help least where the roster is small (Dragon, Ice) or closed.

## How different the types are

- **Size**: Water has 1.8 times Dragon's roster at the League (69 to 38), and 2.6 times at Gym 5 (36 to 14).
- **Speed**: Dragon and Steel are slow to get last forms (9 and 12 at Gym 5); Normal and Bug are fast (29 and 27).
- **From Gym 4** every type has at least six families in their last form. Six exist; whether they make a good team is not shown.
- **Moves**: off-type attack types per family rise from a mean of 2.5 at Gym 1 to 4.9 at Gym 4 and 5.8 at the end. Grass, Electric and Flying stay narrowest (4.3 to 4.5). As a whole roster, nearly every type reaches 15 or 16 attack types by Gym 4 or 5.
- **Small faults seen**: Galarian Slowpoke and the counterfeit Poltchageist need items (Galarica Cuff or Wreath, Unremarkable Teacup) that no shop list, map or hack code gives. Not checked in game.

## The mentor's advice: from which Badge could it count for less?

**By the roster.** Types with six or more answers at Gyms 1 to 8: 2, 6, 8, **13**, 14, 16, 17, 15. Gym 4 is the first Gym where most types have a team's worth. Three or fewer remain at: Gym 4 Bug, Steel, Grass, Ice; Gym 6 Fighting, Grass (Flying Leader); Gym 8 Ground, Rock, Fire (Water Leader).

**By the simulator.** Full advice minus none, in points, all types:

| Boss | At level | 1-2 below | 3-4 below | Neutral types at level: full / partial / none |
|---|---|---|---|---|
| Roxanne | 32 | 36 | 28 | 99 / 82 / 68 |
| Brawly | 20 | 28 | 27 | 98 / 89 / 83 |
| Wattson | 12 | 21 | 25 | 95 / 89 / 82 |
| Flannery | 9 | 18 | 23 | 91 / 91 / 89 |
| Norman | 8 | 19 | 17 | 93 / 84 / 86 |
| Winona | 14 | 20 | 28 | 97 / 91 / 83 |
| Tate and Liza | 11 | 16 | 21 | 92 / 88 / 85 |
| Juan | 14 | 18 | 20 | 92 / 88 / 76 |

- At level, the advice's weight does fall after Gym 2 or 3. Below level it stays at 16 to 28 points up to Juan.
- `DESIGN.md` says "6 to 9 from Flannery to Juan". This report gives more. I do not know which measurement that sentence used.
- **The roster count does not explain the gap**: correlation -0.19 over 144 cells (with the no-advice win rate, +0.44). More catchable answers go with winning without advice, but hardly with the advice mattering less. So "the roster has grown" is not enough to say the advice could count for less.
- **The League is unmeasured.** The advice table holds eight Gyms. The League rows carry Juan's advice (gap at level: Sidney 0, Phoebe -1, Glacia 1, Drake 2, Wallace 8).
- A single type's gap rests on 60 fights and is rough; the boss rows rest on about 1,080 per advice.

## The level questions

### What it asks

**Goal A, a team of six.** From 67, an average six needs 2.6 to 2.9M experience to 90 and 4.2 to 4.7M to 100. Types are close. The choice of six matters more: from the fastest-growing to the slowest-growing six of a type, 1.7 to 3.6M to 90 and 2.5 to 6.0M to 100.

**Goal B, the whole roster.** 33M (Dragon) to 59M (Water), mean 40M: 7 to 13 times goal A, or about 3,700 par-level foe Pokémon against about 400. This uses best-case join levels (wild and guardians 61, legendary 50, spots 52, Egg 5) and leaves out the exchange aides, which would add more. Only the party gets experience. Goal B therefore differs most between types: it punishes a wide roster.

"Essentially the entire obtainable roster" needs a definition before it can be tested: wild only (39), with gifts (48), or with exchanges (up to 57).

### Against what the game gives (`story-2-shape.md` checked)

The formula in the code matches the Story paper's: yield times level over 5, no trainer bonus, full to the one sent out and half to the others, scaled by level. My recount, from level 67:

| Growth | Par foes to 90 / 100 | Foes 10 under, to 100 | Wild at 61, to 100 | Days of 8 Gym rematches, to 100 |
|---|---|---|---|---|
| Fast | 204 / 311 | 412 | 620 | 13 |
| Medium fast | 254 / 388 | 515 | 776 | 17 |
| Medium slow | 274 / 421 | 559 | 844 | 18 |
| Slow | 318 / 485 | 644 | 969 | 21 |

Where I agree: the distance, the foe counts and the rematch days are right within about 15% (their wild count, 885, is higher than mine).

Where I differ:
1. **Goal B's roster is 48 on average, not 39.** 39 is wild families only. With gifts it is about 40M and 9 times goal A, not 30M and 7 times.
2. **Multipliers are missing**: friendship from 220 (x1.2; `DESIGN.md` says nearly every game has such a Pokémon), traded Pokémon (x1.5, in-game trades), past-evolution-level (x1.2). With friendship, medium fast to 100 takes about 323 par foes instead of 388.
3. **Foe yield is the hidden input**: trainers of level 45 and up average 184 (248 Pokémon), all trainers 117. New early-style trainers would pay far less than the table assumes.

### What the other sources add
- **Wild**: capped at 61; a source, but 600 to 970 battles from 67 to 100.
- **Totem Den**: one level-46 Pokémon a day; near 80 it gives a member about 500 experience, so about 1,400 days. It adds nothing that matters.
- **Gym rematches**: about 51,000 experience a member per round of eight at level 75, 40,000 at 90. Once a day.
- **Exchanges**: no experience; they add Pokémon to raise.
- **Rare Candies**: about 17 spots before the League (from map files; reachability not checked). No Lucky Egg or Exp. Charm gift found.

## Weak points a proposal would have to answer

1. Which goal, and which roster definition? A and B differ by a factor of 7 to 13, and B differs by 1.8 times between types.
2. How does new content serve Dragon, Ice and Steel (small, slow to evolve; Dragon half slow-growing) and Water (very wide) under one rule?
3. If advice is to count for less from Gym 4, what protects the types with three or fewer answers at Gyms 4, 6 and 8, and the below-level player for whom advice is still worth about 20 points?
4. What is the League advice meant to be? None is measured.
5. A level-90 League puts the fights far outside every measured cell.

## Not known, and how to find it out

- Win rates at League aces 90 and 95, and a party far above: simulator, on the owner's dated yes; 5,400 fights per level setting for five League bosses, 18 types, 60 fights each.
- Advice in weaker forms than "partial": a simulator what-if.
- What humans catch, raise and follow: players only.
- Vs. Seeker experience, candy reachability, exchange-aide effect on answers: scripts.

## Questions for the researcher

1. Which monotype or challenge hacks reduce or shift preparation help as the game goes on, and what do players say?
2. Which hacks expect the whole box to be raised, what do they give for it, and what is called grinding?
3. How do hacks ending near 90 to 100 treat slow growers and late catches?
4. How do comparable monotype hacks widen thin types?

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | Roster size and growth differ strongly by type. Families ownable before the League (starter, wild, Egg, guardians, legendary, six spots; exchange aides not counted): 38 Dragon to 69 Water, mean 47.8. Wild-only: 30 to 60, mean 39. At Gym 1: 3 to 8 families. At Gym 5: Dragon 14, Water 36, mean 24. | app/src/monotype/data/{starters,wild_lists,places}.h, legendary_spots.h, trials.c, app/src/data/wild_encounters.json | Own script over the files. Its wild-only count reproduces docs/DESIGN.md (mean 39, 30 Ice and Dragon, 60 Water). | 18 types, 9 points each; map-to-stretch for maps not in places.h and fishing-rod gates are my assumption | high |
| 2 | Last forms arrive late for some types. In their last form at Gym 3: 3 (Steel) to 17 (Bug), mean 8.6; at Gym 5: Dragon 9, Steel 12, Ice and Ghost 13, against Normal 29. Twelve types have six or more at Gym 3, all 18 from Gym 4. | species evolutions, app/src/shop_criteria.c (evolution items by Badge) | Evolution reachable at the round-4 median highest level for that Gym (14,19,26,32,35,42,51,58,71), with items the TM clerk sells by then; friendship assumed from Gym 3. | 18 types; levels from 126 games played before the Dec 29 boss changes | normal |
| 3 | Good answers in a type's own roster are thin at specific Gyms even late. Answer = a family with a damaging move (power 40+) by level or TM in reach that is super effective on the Gym's type, and not weak to it. Types with six or more at Gyms 1-8: 2,6,8,13,14,16,17,15. Three or fewer from Gym 4 on: Gym 4 Bug, Steel, Grass, Ice; Gym 6 Fighting, Grass; Gym 8 Ground, Rock, Fire. | own script; types of GYMS as app/dev_scripts/monotype_gym_tms.py | Median over the three starter choices. Crude: ignores stats, the Leader's real team and second types, TM money, encounter rates. | 144 type-by-Gym cells | high |
| 4 | Full mentor advice is still worth much after Gym 4, and more below level. Full minus none, all types pooled, at level / 1-2 below / 3-4 below: Roxanne 32/36/28, Brawly 20/28/27, Wattson 12/21/25, Flannery 9/18/23, Norman 8/19/17, Winona 14/20/28, Tate and Liza 11/16/21, Juan 14/18/20. DESIGN.md's '6 to 9 from Flannery to Juan' does not reproduce from this report. | agents/results/calibration_bal034/report.csv; docs/DESIGN.md 'Win targets' | Script over measured rows with advice full and none, types only. Neutral types at level, full/partial/none: Flannery 91/91/89, Norman 93/84/86, Winona 97/91/83, Tate and Liza 92/88/85, Juan 92/88/76. | about 1,080 fights per boss per advice (18 types, 3 level steps); a single type's gap rests on 60 fights and is rough | high |
| 5 | The count of catchable answers does not predict what the advice is worth. Correlation of answers with the full-none gap is -0.19; with the no-advice win rate +0.44. Mean gap by answers 0-2 / 3-5 / 6-11 / 12-23 / 24+: 29, 22, 18, 18, 16 points. From Gym 4 on there is no clear step (19, 20, 15, 17 for 0-2, 3-5, 6-11, 12+). | join of own counts and calibration_bal034/report.csv | Script over Gym cells. | 144 cells | high |
| 6 | The worth of advice at the League is not measured. gym_advice.h holds the eight Gyms only, and the report carries the last Gym's advice to later bosses, so the near-zero League gap (Sidney 0, Phoebe -1, Glacia 1, Drake 2, Wallace 8 at level) says what Juan's advice does there. | agents/results/calibration_bal034/REPORT.md ('the advice is carried'), app/src/monotype/data/gym_advice.h | Report header and agents/sim/README.md 'Carried advice'. | 5 League bosses | normal |
| 7 | Goal A: an average six from level 67 needs 2.6-2.9M experience to 90 and 4.2-4.7M to 100 across types. Within a type the choice of six ranges more: 1.7-3.6M to 90, 2.5-6.0M to 100. Slow or fluctuating families: 18% (Bug) to 53% (Dragon). | growthRate in species_info, over each type's pre-League roster | Script with the growth formulas; 860 type-family entries: 357 medium fast, 236 slow, 177 medium slow, 52 fast, 25 erratic, 13 fluctuating. | 18 types | normal |
| 8 | Goal B needs 33M (Dragon) to 59M (Water) experience to 100, mean 40M: 7.2 to 12.9 times goal A, about 3,700 par-level foe Pokemon against about 400 for six. It excludes up to nine exchange-aide Pokemon, which join at Lv5 or evolution level. | own script | Best-case join levels: wild and guardians 61, starter 67, legendary 50, spots 52, Egg 5. Only the party gets experience. | 18 types; foe yield 184 (248 trainer Pokemon of level 45+) | high |
| 9 | The Story paper's experience model is right within about 15%, but goal B undercounts the roster (39 wild families; 48 with gifts, so about 40M and 9 times, not 30M and 7 times). It also leaves out friendship 220+ (x1.2; a friendly Pokemon in 121 of 126 games per DESIGN) and traded Pokemon (x1.5). | agents/work/ideas-1/audit/story-2-shape.md; app/src/battle_script_commands.c calculatedExp and ApplyExperienceMultipliers | Formula confirmed in code. Recomputed, medium fast from 67: par foes 254 to 90 and 388 to 100 (theirs 260, 400); foes 10 under 515 (530); wild at 61 776 (885); days of 8 rematches 17 (17). Slow 485 (500). Fast 311. | model, not measured | high |
| 10 | Repeatable sources do not close the distance: wild Pokemon stop at 61 (about 780 battles from 67 to 100, medium fast), eight Gym rematches once a day (17 days; 48 Pokemon, mean level 60), Totem Den one Lv46 fight a day (about 1,400 visits). Exchanges add no experience. About 17 Rare Candy spots before the League; no Lucky Egg or Exp. Charm gift found. | monotype.c sNextAces; trials.c sDenLevels; bosses.h; maps | Code reading and the model; candies from grep of map files, not checked as reachable. | code | normal |
| 11 | Two wild picks seem unable to reach their last form: Galarian Slowpoke (needs Galarica Cuff or Wreath) and the counterfeit Poltchageist (needs Unremarkable Teacup). The mentor advises Galarian Slowpoke in one cell. | wild_lists.h, gym_advice.h line 152, app/data/scripts/tm_shop.inc | Items not found in the clerk's list, map.json, map scripts or app/src/monotype. Pickup and wild held items not checked; not tried in game. | 2 families | low |

## Not known (as handed in)

- Win rates at a League with aces of 90 or 95, and of a level-90 or level-100 party against today's League. Simulator, on the owner's dated yes. Purpose: choose an ace level. Cost in kind: 5 bosses x 18 types x each level setting x 60 fights = 5,400 fights a setting (the last calibration was 64,948 fights on 18 machines). Whether the switches can raise League levels and moves this far is not checked.
- What advice is worth above the boss's level: the matrix stops at level and targets.json names 'above the ace' for exploring only. Same simulator request with positive level steps.
- What a weaker advice (fewer Pokemon, no TM, or none from Gym 4) would do by type: 'partial' is measured, other forms are not. A simulator what-if, after someone defines the form.
- The worth of League advice: there is no League advice table to fight with.
- How much of the advice real players follow today. The sim README says older agent games had one of the mentor's Pokemon in 9 of 10 teams at Roxanne, 1 of 4 at Juan, and his TM almost never. Human players could differ: a player study, on the owner's yes.
- Levels and hours a person reaches on today's bosses; how many of a 48-family roster a player actually catches and wants to raise (goal B). Only players can say.
- Which routes' trainers can be fought again and their experience (Vs. Seeker), not recomputed. A script.
- Whether Galarian Slowpoke and counterfeit Poltchageist can evolve (pickup, held items). A script or one look in game.
- The showcase's family count includes Safari Zone North-east and South-east, which open at the Hall of Fame; dropping them moved the mean only from 39.28 to 39.22.
- Questions for the researcher: (1) which monotype or challenge hacks widen or narrow mentor or boss-prep help as the game goes on, and what players say; (2) which hacks expect the whole box to be raised, and what they give for it (box experience, training places, level services) and what players call grinding; (3) how hacks ending near 90-100 treat slow-growing Pokemon and late catches; (4) how thin types are widened in comparable monotype hacks without off-type help.

## Not reached (as handed in)

- Answers and coverage with exchange-aide choices included (only their number was counted).
- Move coverage weighed by power, stats and STAB; the Leader's real team per type and its second types; TM prices and money.
- The rival and Wally fights in the answers count and the advice gap.
- Per-type League answers beyond the script's print (in the paper only as a note).
- Vs. Seeker route rematch experience, the day care, and whether each Rare Candy is reachable.
- No web reading (not part of this audit).
