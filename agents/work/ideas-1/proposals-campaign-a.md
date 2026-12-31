# Campaign direction A: the same Hoenn, at full weight

*Round `ideas-1`, seat player-experience.lead, Dec 31, 2026. Nothing was built, played or simulated. FACTS = `campaign-facts.md`, CHK = `checks.md`, ANS = the answer papers, LC = `agents/orchestrator/level_curve.py`. **Fit** = my scratch script `relevel_fit.py` beside this paper: it is not the project's tool, and every number it gives is marked. Beside it: `plan-a.txt`, `map-sketch-a.png`, `sample-dialogue-a.md`.*

## Premise and themes

Hoenn keeps its eight Gyms, their order and its great events, and what changes is that nothing in it is weightless any more. Every trainer who already stands on its roads is raised to the level of the stretch he stands in, so the road itself carries a team of six to a League at 90, and four chapters stand where the audit found the game thin or an errand. The villains' plans cost a town that stays marked, the admins and the legendary get a reason, and the League's own people come down into Hoenn before anyone climbs to them.

Themes: what a promise costs those who believed it; one kind for a whole life (Birch's question, answered before the credits); mending is slower than breaking.

## Keeps, changes, adds

- **Keeps:** 8 Badges in order, field moves by Badge, the trials at Badges 3, 5 and 7 on their 20 maps, the Sky Pillar, the gate of 3 spots and 4 Leaders, the League's five with healing between rooms, New Game+.
- **Changes:** every level from Wattson on; today's 491 trainers, re-levelled by a script to at most 3 under the level their stretch expects; 13 scenes and about 98 text boxes at the least (ANS-lines, a judgement), and the 23 boxes on a green Pokémon that 17 types still read (CHK).
- **Adds:** 4 chapters, the gate retold and one optional road, all in places that exist; 63 new trainers; 2 named fights without a Badge and Steven moved before the League; no Gym, no new map, 3 second layouts from tiles that exist.

Why this way. The audit's finding of high weight is that route trainers fall 6 to 20 levels behind the party (A-shape, about 300 trainers), and by the game's own formula a foe 17 under pays about a third of one at level (LC `--gives 3x3x30 --at 47`). The one maker found who claims level 100 from fights alone raised the whole curve and added no chapter (Dio Vento, two 3DS hacks; a maker's claim, no player's measurement). Players' complaints about grinding name weak wild Pokémon and the bench, not strong trainers (a handful of forum extracts).

## Chapters

Saving works everywhere and a lost named fight costs no money, as today. Hours are agents' game hours (today 11.0 in all, r4; with A about 15.5 if a fight took as long as today, which it will not); a person's hours are not known.

| # | After | Where (map folders) | What happens | Boss | Ids, flags, maps | Hours | LC plan: trainers, each, level, share required |
|---|---|---|---|---|---|---|---|
| 1 Ash | Mt. Chimney, before Badge 4 | `FallarborTown`, `Route113` | Maxie's machine ran for a minute. Fallarbor lies under ash for the rest of the game; a family the player met on the way in is gone. Tabitha stays to carry sacks. | none | 0, 2, 1 second layout | 0.1 | none |
| 2 The tower in the sand | Badge 4 | `Route111`, `MirageTower_1F` to `4F`, door steady | Magma digs for the land's guardian. The mentor climbs too and reads the old rule from the top wall: why trials, why a legend of this kind. | Tabitha, ace 39, no Badge | 10, 3, 0 | 0.6 | 10, 3, 37, 0.5 |
| 3 The salvage | Badge 5 | `Route108`, `AbandonedShip_Deck` and its 8 rooms above water | Aqua strips the wreck for its submarine. The ship's log shows what the sea took from Archie's first crew. | Matt, ace 46, no Badge | 7, 2, 0 | 0.5 | 7, 3, 44, 0.5 |
| 4 The storm's bill | the storm, before Juan | `SootopolisCity`, `LilycoveCity`, `PacifidlogTown`, `PetalburgCity_WallysHouse` | Pacifidlog stays half under water. The rival held Lilycove's shore with Shelly's grunts; Wally carried word through Rusturf Tunnel. Nobody forgives Maxie and Archie on the spot. | none | 0, 4, 2 second layouts | 0.3 | none |
| 5 The League comes down | Juan | the six spots, eight Gyms, `VictoryRoad_1F` | The gate's two counts stay. Wallace shuts Victory Road until three woken legends are settled where people live. Matt refuses Archie's letter in `MarineCave_End`. | Maxie 81, Matt 82 (in Archie's place), 4 of 8 Leaders at 82, Wally 85, rival 86 | 0, 3, 0 | as today, 2.9 with the League | none new; today's 40 at 71 to 84 |
| 6 The long way round, optional | Juan | `MtPyre_3F` to `6F`, `ShoalCave_*`, `DesertUnderpass`, `MeteorFalls_StevensCave` | Phoebe, Glacia, Sidney and Drake each stand at the end of one place. They do not fight. Each heals the party and says what their room asks. | Steven, ace 94, optional | 46, 5, 0 | 3 | 46, 4, 89, 0; Steven 1, 6, 94, 0 |

| # | Gives what the chapter before did not | Heal before the boss | Walked again after a loss |
|---|---|---|---|
| 1 | the first harm that is seen, and stays | Fallarbor's Center | nothing; no fight |
| 2 | a dungeon in the thinnest stretch; the legend's reason | `Route111_OldLadysRestStop` at the desert's edge; Fly | four small floors; beaten trainers stay beaten |
| 3 | a reason to surf south; Aqua's reason before Archie's speech | a cabin bed by Matt's door (new, one script) | the deck and one corridor |
| 4 | consequences; the rival and Wally with a task | Sootopolis's Center | nothing; no fight |
| 5 | a want behind the gate | the Centers of today; Fly | as today |
| 6 | the League's four as people, their rooms' demands, the levels to 100 | the member at each place's end, before its last trainer | one place of at most 7 maps |

The plan file is `plan-a.txt` beside this paper.

## Levels

| Stretch's top | Today | A | Party at the boss: three in four optional trainers fought, all fought (fit) | Why |
|---|---|---|---|---|
| Roxanne, Brawly | 11, 16 | 11, 16 | 14, 17 and 15, 18 | the opening stays as measured |
| Wattson | 25 | 27 | 27, 29 | routes rise with the party |
| Flannery | 33 | 37 | 34, 37 | Maxie 28 to 32 |
| Norman | 34 | 41 | 40, 43 | chapter 2 fills one step and seven trainers |
| Winona | 42 | 51 | 51, 55 | chapter 3; Shelly 31 to 44 |
| Tate and Liza | 50 | 62 | 61, 65 | hideouts 38 to 40 become 55 to 56 |
| Juan | 59 | 74 | 71, 75 | Maxie 66, Archie 68; the legendary 70 |
| Sidney to Wallace | 67 to 72 | 86, 87, 89, 88, 90 | 84 and 88 without chapter 6; 95 and 100 with it | the climb after Juan is 16 (today 13) |

- **What is the tool's and what is mine.** LC, today: six reach 71 at Sidney. LC with `plan-a.txt` on today's levels: 91, and 86 for six slow growers. The fit (made on LC's nine points, and within a level of LC's own run at three quarters), with re-levelling alone: 88. Both together: 100; six slow growers 95, and near 100 with friendship from early on (not run together). LC cannot re-level a trainer, so every figure of the fit waits for a `--relevel` option.
- **Cost of the way to 100:** 63 new trainers, against 117 to 162 on today's levels (FACTS, part 2). Only 30 ids are free, so the trainer limit rises; the next version starts as a new game (O132).
- **The others of the type** join at the wild limit, which keeps its offsets on the new ladder: 84 after Badge 8, six under Wallace.
- **Villains** stand at the level the party has where it meets them; in r4 they lost 94 to 99 of 100 first fights (older teams).

## The people

**Villains.** Harm is seen before the speech: ash for Magma, the log and Lilycove's shut cove for Aqua. Tabitha's people were driven out by Mt. Chimney's ash long ago, and Maxie promised them land; Shelly reads the Weather Institute's data and objects in `SeafloorCavern_Room9`; Matt believes longest. Maxie's Space Center line stops promising an eruption, and Archie's "Fufufu" goes. Afterwards Maxie works in Fallarbor's ash and Aqua's boats ferry Pacifidlog; neither town is whole at the credits.

**Rival and Wally.** After the storm the rival meets the player in Lilycove without a fight and answers "…I'll think about it.": the counter type was fear, not a plan. Wally's parents get his letter if the player carries it; he says at Victory Road that they believe him.

**Mentor.** One shared arc in three steps, with 18 short passages each: the want (they stopped trusting one type after their own League), the doubt (in the storm the legend answers the player, not them), the answer in Ever Grande. A seventh scene, on the tower.

**Guardians and Totem.** Places and Badges stay. The tower gives the reason before the second trial: a guardian tests whether a life given to one kind is real. The Totem Den is where the mentor trained when young; its levels follow the ladder.

**Legendaries.** The role first: when land and sea quarrel, a third comes, and it has no shape of its own; it takes the kind of whoever stands between them. One passage for each type; Mewtwo, Genesect, Yveltal and Eternatus get a line that admits they are odd. The green lines go.

**The League and the ending.** Each room states one demand that chapter 6 already told: Sidney the opening turn, Phoebe patience (the hardest today, 94 of 100 eight levels above), Glacia a screen to break, Drake a sweeper to stop, Wallace all four. All 30 Pokémon hold an item (of the bosses' 69 first-team Pokémon 36 hold none today; one paper's count). A loser keeps the rooms' experience (32,300 a member at level 90 on today's levels), has eight Leaders once a day at 82, and the rest of chapter 6. In the Champion's room Birch answers his own question and the mentor speaks last; nothing required follows.

## What it touches

Badges and field moves: nothing. Wild levels: `sNextAces` on the new ladder. Quests: about 9 more Next Step rows; the log names the level a stretch expects. Boss bands: the 27 targets stay, but every boss is measured again at its new level, and Tabitha, Matt and Steven are measured new (about 16,200 fights each). Every file of FACTS part 6 moves once. Flags: about 19 of 279. Text: my estimate is 300 boxes new or rewritten of 1,511, with 54 mentor passages and 18 for the legend. Saves: a new game.

## Eighteen journeys

Levels follow one table for all types. Beside the six mentor scenes, 3 story lines of 56 are written for the type today (A-plot); A adds the legend's passage and three of the mentor's. Guardians, trial places and wild lists stay. The growth rate counts more than the type (factor 1.18): Dragon, with 20 slow families of 38, needs friendship to reach 100 (fit).

## Left out on purpose

New Gyms (three named fights carry the steps a Gym would, and a ninth Badge is named in 69 files), a second act, a new villain, the closed islands and unused rooms (scripts untested, doors to make), level caps, candies, scaling foes, a locked bag, a League in doubles, moved trials, new tiles, new wild lists.

## Risks

1. **The central number is a fit.** First step: LC learns to re-level; no cost in tokens. Then the level tests of `tests/unit/monotype.c`, and the simulator after a build, on the owner's dated yes.
2. **All bosses move at once.** Shifts and swaps were fitted at today's levels; no win rate exists at the new ones.
3. **Roads get harder.** Some 109 to 116 fights cannot be walked past, 22 in a row at the longest. So a trainer who blocks stands 5 under, not 3 (not in the fit). Fight length and hours: not known; a play round settles it.
4. **Six slow growers** reach Juan 7 under his top in the fit; today's figure was not computed.
5. **Whether people like it** is not known. One question for players: Which trainers have you chosen to fight so far, which have you walked past, and why?
6. **For the owner: where does the League stand against a team that can reach 100?** Eight levels above today's teams, average hands win 98 of 100 single fights.
   - *Usual in hard hacks* (three, one fan site): the League at the player's ceiling, 96 to 100. About 45 to 55 more trainers of three on everybody's road (my arithmetic).
   - *Best fit here:* 86 to 90 with the items and demands above. Whether that holds needs one simulator job after a build.
   - *Between:* 91 to 95, and two of chapter 6's four places become required.

## Three sentences for the owner

Hoenn already holds the trainers a League at 90 needs; they stand too low, so A raises them and adds 63 trainers where the game is thin, not a second story. It is the cheapest road to your goals in maps and text and the dearest in balance, because every boss is measured again. Its central figure is my own fit and not yet the project's tool, so the first step is a free one: let the level model re-level a trainer and print the curve.
