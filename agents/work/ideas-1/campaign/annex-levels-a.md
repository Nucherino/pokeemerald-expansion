# Direction A, annex: the whole ladder

*Round `ideas-1`, seat player-experience.lead, Dec 31, 2026. Belongs to `final2-campaign-a.md`. Nothing was built, played or simulated.*

## 1. Whose figures these are

- **Today's levels** are the game's: `app/src/data/trainers.party`, `app/src/monotype/data/rivals.h` (lines 45 to 59), `app/src/monotype/data/legendary_spots.h` (line 32), `app/src/monotype/trials.c` (lines 37 and 257), `app/src/monotype/monotype.c` (line 312), `docs/STORY.md` (points 28 to 30).
- **A's levels** are proposals. Nobody has built or measured them.
- **The party's level at each rung** is from my own scratch model, `ladder_a.py`, in my scratch folder beside this file. It is not the project's tool and nobody has checked it. It uses the tool's formula, growth tables and lists of trainers (it imports `agents/orchestrator/level_curve.py` and reads only) and adds the two things the tool cannot do: give today's trainers new levels, and walk the fights after Juan in the order below.
- **One check of the model:** with no new level and no new fight (`ladder_a.py --today`) it gives the tool's own nine arrival levels exactly: 14, 17, 26, 32, 34, 42, 50, 57, 71 fighting everything and 6, 8, 14, 21, 23, 28, 34, 41, 56 fighting only what is required.
- **The stand-in for re-levelling** is the one the balance seat and the evidence reviewer used: a trainer's top goes to his stretch's boss less 3 and the rest of his team keeps its distance. Named fights get the levels of the table.
- **Not in the model:** levels that climb map by map, evolved species (experience yields stay today's), wild battles, the legendaries of the spots, fights lost and fought again, and trainers who block a road without being required by the story. Inside a stretch the model walks from the lowest team up, so a party level at a rung between two Gyms is rough; at the Gyms and after Juan it is as firm as the model is.
- **The four columns:** a team of six medium-fast Pokémon that fights only what the story requires, half of the optional trainers, three quarters, or all. The round's 126 games by AI players beat a median of 369 of 491 trainers (75%), so three quarters is the team A is built for.

## 2. Every rung, today and in A

Level of a rung: its ace, or a rival's or Wally's lead. "new" marks a fight A adds.

| Rung | Where | Today | A | Required only | Half | Three quarters | All | Slow six, three quarters / all |
|---|---|---|---|---|---|---|---|---|
| Rival | `Route103` | 5 | 5 | | | | | |
| Rival | `RustboroCity` | 15 | 15 | | | | | |
| Roxanne | Gym 1 | 11 | 11 | 6 | 12 | 13 | 14 | 12 / 13 |
| Brawly | Gym 2 | 16 | 16 | 8 | 15 | 16 | 17 | 15 / 16 |
| Rival | `Route110` | 20 | 20 | 10 | 16 | 17 | 18 | 16 / 17 |
| Wally | `MauvilleCity` | 21 | 21 | 12 | 16 | 18 | 19 | 17 / 18 |
| Wattson | Gym 3 | 25 | 27 | 15 | 25 | 28 | 30 | 26 / 28 |
| Tabitha | `MtChimney` | 26 | 31 | 17 | 26 | 28 | 30 | 27 / 28 |
| Maxie | `MtChimney` | 28 | 33 | 20 | 27 | 29 | 31 | 27 / 29 |
| Flannery | Gym 4 | 33 | 37 | 23 | 34 | 37 | 40 | 35 / 38 |
| Magma's dig, 10 trainers (new) | `Route111`, `MirageTower_1F` to `4F` | | 37 | 24 | 35 | 38 | 40 | 36 / 38 |
| Tabitha (new) | `MirageTower_4F` | | 39 | 24 | 38 | 41 | 44 | 39 / 41 |
| Norman | Gym 5 | 34 | 41 | 24 | 39 | 42 | 45 | 40 / 43 |
| Aqua's salvage, 7 trainers (new) | `Route108`, `AbandonedShip_*` | | 44 | 27 | 40 | 43 | 46 | 41 / 43 |
| Matt (new) | `AbandonedShip_CaptainsOffice` | | 46 | 27 | 42 | 45 | 48 | 43 / 46 |
| Shelly | `Route119_WeatherInstitute_2F` | 31 | 48 | 27 | 42 | 46 | 49 | 44 / 46 |
| Rival | `Route119` | 32 | 51 | 29 | 43 | 46 | 49 | 44 / 47 |
| Winona | Gym 6 | 42 | 54 | 32 | 51 | 55 | 59 | 52 / 56 |
| Tabitha | `MagmaHideout_*` | 38 | 57 | 35 | 51 | 56 | 59 | 53 / 56 |
| Rival | `LilycoveCity` | 42 | 60 | 37 | 52 | 56 | 60 | 53 / 56 |
| Matt | `AquaHideout_*` | 39 | 59 | 37 | 52 | 57 | 60 | 54 / 57 |
| Maxie | `MagmaHideout_*` | 40 | 60 | 39 | 53 | 57 | 60 | 54 / 57 |
| Tate and Liza | Gym 7 | 50 | 64 | 41 | 60 | 65 | 69 | 62 / 65 |
| Tabitha | `MossdeepCity_SpaceCenter_*` | 40 | 64 | 43 | 61 | 66 | 70 | 63 / 66 |
| Shelly | `SeafloorCavern_*` | 44 | 66 | 44 | 61 | 66 | 70 | 63 / 67 |
| Archie | `SeafloorCavern_Room9` | 50 | 70 | 46 | 62 | 67 | 71 | 63 / 67 |
| Maxie | `MossdeepCity_SpaceCenter_*` | 52 | 69 | 47 | 63 | 68 | 71 | 64 / 68 |
| The type's legendary, which joins | the storm | 50 | 65 | not walked | | | | |
| Juan | Gym 8 | 59 | 74 | 50 | 69 | 74 | 78 | 70 / 74 |
| Grunts of the six spots, two a spot | the six spots | 48 to 54 | 72 to 78 | 52 | 70 | 75 | 79 | 71 / 75 |
| The legendaries of the spots | the six spots | 50 to 55 | 74 to 79 | not walked | | | | |
| Maxie | `TerraCave_End` | 53 | 77 | 59 | 74 | 79 | 83 | 75 / 78 |
| Archie | `MarineCave_End` | 55 | 79 | 59 | 74 | 79 | 83 | 75 / 79 |
| Sidney's place, 12 trainers (new) | `DesertUnderpass` | | 79 | 59 | 75 | 80 | 84 | 75 / 79 |
| Phoebe's place, 10 trainers (new) | `MtPyre_Exterior` | | 81 | 63 | 78 | 83 | 87 | 78 / 82 |
| Glacia's place, 12 trainers (new) | `ShoalCave_LowTideEntranceRoom`, `ShoalCave_LowTideInnerRoom` | | 83 | 67 | 81 | 85 | 89 | 81 / 85 |
| Drake's place, 12 trainers (new) | `MeteorFalls_B1F_1R`, `MeteorFalls_B1F_2R` | | 85 | 70 | 84 | 88 | 92 | 84 / 88 |
| Gym Leaders again, 4 of 8 | the eight Gyms | 62 | 87 | 73 | 87 | 91 | 95 | 86 / 90 |
| Victory Road's trainers | `VictoryRoad_1F`, `B1F`, `B2F` | 54 to 57 | 84 to 88 | 77 | 90 | 94 | 98 | 89 / 93 |
| Wally | `VictoryRoad_1F` | 64 | 89 | 77 | 91 | 96 | 100 | 91 / 95 |
| Rival | `EverGrandeCity` | 66 | 91 | 78 | 91 | 96 | 100 | 91 / 95 |
| Sidney | the League | 67 | 92 | 78 | 92 | 97 | 100 | 91 / 95 |
| Phoebe | the League | 68 | 93 | 79 | 92 | 97 | 100 | 92 / 96 |
| Glacia | the League | 71 | 95 | 80 | 93 | 97 | 100 | 92 / 96 |
| Drake | the League | 70 | 94 | 80 | 93 | 98 | 100 | 93 / 96 |
| Wallace | the Champion | 72 | 96 | 81 | 94 | 98 | 100 | 93 / 97 |
| Steven, after the credits | `MeteorFalls_StevensCave` | 77 to 78 | 99 to 100 | | | | | |

How to read it:

- **The order after Juan is the player's.** The gate asks its deeds in any order before Victory Road opens. Each rung has one fixed level, so the levels say which is easiest: spots at 72 to 79, the places at 79, 81, 83 and 85, the Leaders at 87. No level is set by a variable, so nothing scales.
- **Nothing after Juan stands still.** Today the rungs between Juan (59) and the rival (66) lie at 48 to 64, most of them under Juan. In A the rungs climb from 72 to 91 and Sidney follows at 92.
- **Wally and the rival stand above every required place before them** (89 and 91 over 79 to 87).
- **Rival and Wally before Wattson stay:** the owner lowered `Route110` by hand (`rivals.h`, line 64).
- **The rival in `LilycoveCity`** stands 4 under the next ace (today 8), where a team at three quarters arrives.
- **Required only, places:** the column takes the average over the choice of two places. Choosing the two lowest gives 77 at Sidney, the two highest 79, all four 86, and with no place required (the gate as today) 67.

## 3. What else follows the ladder

| What | Today | A | Rule |
|---|---|---|---|
| Route trainers, about 750 teams | 6 to 20 under the party (audit) | a top at most 3 under the stretch's boss, climbing map by map | written by the script |
| Vs. Seeker's later teams (64 trainers, 4 each) | top out at 28 to 46 | by the same script | not set here |
| Wild levels' ceiling by Badges (`sNextAces`) | 13, 18, 25, 33, 34, 42, 50, 57, 63 | 13, 18, 27, 37, 41, 54, 64, 72, 88 | today's distance to each ace kept |
| Guardians' least levels (they meet the party's average) | 25, 36, 46 | 27, 43, 60 | today's plus the rise of that Badge's ace |
| Totem Den by Badges 1 to 8, then after the League | 15, 19, 24, 29, 31, 33, 42, 46; 66 | 15, 19, 27, 35, 40, 42, 53, 63; 90 | the same share of the next ace as today |
| The legendaries of the spots (`sSpotLevels`) | 54, 55, 51, 52, 53, 50 | 78, 79, 75, 76, 77, 74 | each 24 higher |
| League's ceiling before the type shifts | | 99 for Sidney and Phoebe, 98 for Glacia, Drake and Wallace (balance seat; `bosses.h`) | A's 92 to 96 lie under it |

## 4. At the League's door, by growth rate

Party level on reaching Sidney (92), my model:

| Growth | Required only | Half | Three quarters | All | Least share of the optional fights for 100 |
|---|---|---|---|---|---|
| Erratic | 87 | 100 | 100 | 100 | 0.25 |
| Fast | 83 | 97 | 100 | 100 | 0.64 |
| Medium-fast | 78 | 92 | 97 | 100 | 0.93 |
| Medium-slow | 77 | 90 | 95 | 99 | not reached |
| Slow | 74 | 87 | 91 | 95 | not reached |
| Fluctuating | 72 | 83 | 87 | 90 | not reached |

- The model counts 479 optional fights in A and 77 required by the story (today 54 by the same count; Gym Leaders and the League's five are in neither). 0.93 of 479 is about 445 fights.
- With the friendship bonus (1.2) from the first fight, an upper bound: six slow growers reach 100, six fluctuating ones 93.
- The evidence reviewer's figures for the ladder of my second text (100, 100, 95, 82 medium-fast; 99, 95, 90, 78 slow) came from a scratch model of the same kind. They differ from these because the ladder changed: the places stand at 79 to 85, not 92, and chapters 2 and 3 are no longer required.
- The tool itself, on today's levels with only the new fights (`python3 agents/orchestrator/level_curve.py --plan final2-plan-a.txt --share 0`, then `0.75`, then `1`): 72, 85 and 89 at Sidney. That is what the new fights add alone.

## 5. Counts

| What | Count | Source |
|---|---|---|
| New trainers | 65: 10 and Tabitha, 7 and Matt, 46 in the four places | this annex; the evidence reviewer's sum |
| Limit of trainer ids | 929, or lower by the 6 ids that are unused | the engineering answer gave 927 for 63; the reviewer corrected the sum |
| Flags | about 17 of 278 free | 2, 3, 2, 3, 3, 4 by chapter |
| Second layouts | 3: `FallarborTown`, `MirageTower_2F`, `SootopolisCity` | my reading; no layout was tried |
| Fights that cannot be walked past | today 109 to 116 (balance seat); A adds 23, half of the 46: 132 to 139 | addition |
| Hours | today 11.0; chapters 0.1, 0.6, 0.5, 0.3, as today, 3.0: 15.5 in all; on the road 12.8 (chapter 4 and two places) | my estimate, agents' game hours |
| Trainers in the two tides of Shoal Cave | one set of 12: high tide is a second layout of the same two maps, so each stands on a square that is land in both | the evidence reviewer; not placed |
| `MtPyre_Exterior` | 38 by 51, no trainer today; replaces `MtPyre_3F` to `6F` (13 by 13 each, 7 trainers today) | `map.json` and `layouts.json`, read Dec 31 |
| `MeteorFalls_B1F_1R` | 29 by 38, no trainer today; behind Surf and Waterfall, so after Badge 8 | the same; the evidence reviewer |
| `DesertUnderpass` | 139 by 23, no trainer today; shut until Badge 8 | the same; the evidence reviewer |

## 6. The reviewers' smaller points, one by one

1. **Which door waits on chapters 1 to 4.** None on 1 to 3: a Next Step row points to each and they can be left. Chapter 4 plays on the way to Juan's door, which the storm already shuts (`app/data/maps/SootopolisCity/scripts.inc`, line 10). The owner's question 1 offers a door for the tower.
2. **Chapter 1 and the meteorite.** The side quest "Cozmo's Meteorite" exists (`app/src/monotype/data/quests.h`, lines 276 to 279) and the meteorite is in hand after Mt. Chimney. Chapter 1 is that quest's last step with a scene in front of Cozmo's door. Fly works from Badge 3 (`docs/DESIGN.md`, line 47).
3. **Two sums of measuring, each for its purpose.** One pass over a built boss: 3,240 fights, about 61,600 for A's 19 bosses, Steven not among them (balance seat). A first fitting: 16,200 a team (engineering); its 632,000 for 39 teams counted Steven, and the sum without him is not worked out. The 27 targets stay as they are.
4. **The job that settles the League:** see the paper, "The League". A unit test holds the ceiling of 100, because `battle_setup.c` adds the type shift with no cap (the evidence reviewer).
5. **The maker's claim, with its link.** Dio Vento, the maker of Rutile Ruby & Star Sapphire and of Supernova Sun & Penumbra Moon (the two pages cited; the orchestrator's correction after QA, Dec 31: the writer named two other games that no stored source gives this maker): the player is expected at 100 around the eighth Badge, the Elite Four are all at 100 with six, the game is balanced around the Exp. Share, and "If you skip fights, you'll probably be underleveled!" (https://diovento.wordpress.com/snspum/ and https://diovento.wordpress.com/rrss/). Players' view, from one forum thread found by search (`research/story-1-long-campaigns.md`): hard but fair, and a Pokémon caught at a low level is very hard to raise.
6. **The other view** (the balance research lead's own research, one forum voice each): raising levels makes a game longer, not harder; and a good curve lets a player walk past about 30% of trainers. By that yardstick A passes for the team at three quarters and fails for level 100 itself, which asks 93% of the optional fights.
7. **What each League choice costs.** In work all three cost the same: one table, the same measuring. They differ in who can win; see the paper, question 2.
8. **Marks after the credits.** Both towns are half mended: Fallarbor's first row is green, Sootopolis's water is down to the lowest step. One flag each, the first layout again. In Sootopolis the doors of the Gym, the Pokémon Center, the Mart and the Cave of Origin stay dry throughout.
9. **Files that move once with the ladder** (`campaign-facts.md`, part 6): the Gyms' advice and its arrival levels, the Gym TMs' power bands, shop goods, the exchange's caps, the mentor's side quest at Lv40, the simulator's arrival levels. Prize money grows with a trainer's level, so the shops' prices are looked at once. Moves learned by level arrive earlier in the story.
10. **17 of today's 21 bosses are built again, not only measured:** their teams evolve and their moves follow the level.
11. **Route trainers 3 under the boss, against `docs/DESIGN.md`, "route trainers easier".** They stay easier by team size, items and moves, not by level. No band exists for a route trainer; A proposes none and says so.
12. **The run of 22 required fights without a scene** (Stern's museum to the meteorite; audit): A leaves it.
13. **Dragon.** 20 of its 38 families grow slowly, and the chance of a slow or fluctuating member runs from 72% (Bug) to 99% (Dragon). A slow six at three quarters meets Sidney 1 under, at half 5 under. A does not change growth rates.
14. **Tabitha and Matt on the map** look like grunts today (the look seat). A keeps that: a sprite of their own is new art and the owner's to grant. Emerald Legacy gives its admins their own map sprites (the balance research lead's research).
15. **Tabitha and Matt have five Pokémon each** in the new fights, their largest teams today (4 to 5 and 5), not six.
16. **For whom A is built, and where a player trains after a loss:** see the paper, "Levels". Every trainer of a place stands in the way, as in a Gym.
17. **The 23 boxes on a green Pokémon** are TXT-034's, in review; they are not part of A.
18. **A rule to compare in the re-level writer:** a randomizer evolves a trainer's Pokémon at one level threshold, simpler than evolving each species at its own level (the balance research lead's research).
