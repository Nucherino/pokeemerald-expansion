# Campaign direction C: The Long Weather

*Round `ideas-1`, seat player-experience.lead, Dec 31, 2026. Nothing was built, played or simulated. **F** = `campaign-facts.md` (its part), **A1** = the plot audit, **R1** to **R4** = the story research papers, **B2** = the second balance research, **OWN** = the owner's paper, **LC** = `agents/orchestrator/level_curve.py` on the two plan files beside this paper, a model. R4 and B2 had one reader each. Beside it: `map-sketch-c.png`, `sample-dialogue-c.md` (also: who changes and why), `plan-c-new-only.txt`, `plan-c-with-raised.txt`.*

## Premise

Hoenn's land and sea were stilled once by keepers who each gave everything to one kind of Pokémon, because Groudon and Kyogre yield only to what is as wholly one thing as they are; the Gyms kept the teaching, the League kept the title, and the keeping was forgotten. Maxie and Archie wake the two at the middle of the game, the player comes too late to prevent it, and the type's legendary can part them but not put them to sleep, because the lock is broken: the Orbs are gone from `MtPyre_Summit`, and the cave under `SootopolisCity` was "made to keep something from getting out" (F4). The second half is played in a Hoenn that keeps the marks, where the player, the mentor, the Leaders and the two men who caused it do the old keeping again; Juan gives the last Badge when his city is safe, and the League decides who keeps the door.

**Themes:** one kind held to the end; a cure that costs those it was for; mending is slower than breaking; Drake's "a virtuous heart" against Maxie's "arithmetic".

**Written for this hack:** the one-type rule explains the Gyms, the guardians, the type's legendary, the League's wish for legends and the Champion's seat, all open threads today (F4, A1). Hoenn changes on screen, and its people stay who they are (OWN 1.3).

## Keeps, changes, adds

- **Keeps:** eight Badges, no new Gym, Badges 1 to 7 where they are, field moves by Badge, the trial places by type, the six legendary spots, the League's five, New Game+, every rule of F9.
- **Changes:** (1) Kyogre wakes while Matt holds the player in `AquaHideout_B2F`; today Archie waits a whole Gym. (2) The clash is the midpoint and ends in a truce. (3) Juan's Gym stays shut until the weather is settled, as today; that now takes the second half, so Badge 8 comes last. (4) The League's gate (3 spots, 4 rematches) becomes story. (5) Levels from Norman up.
- **Adds:** 179 trainers with 567 Pokémon; 8 new named fights without a Badge; about 60 existing maps the story does not use today; four second layouts and three doors from today's tiles; a second count of progress, the Posts.

## Chapters

**A camp that heals stands before each boss** (the person named); the game saves anywhere. **After a loss** the mentor in the last Center offers the way straight back to the boss's door, as after a lost Gym today (`docs/STORY.md`, step 8): beaten trainers stay beaten, the scene plays in one box, no money is lost, nothing is walked or fought again. Hours are round 4's agent hours (about 58 trainers an hour, F1); a person's are not known. Last column, for LC: trainers x Pokémon @ level : share needed.

|#|After; where|What happens. *Gives what the one before did not*|Boss; camp|Ids, flags, maps; hours|LC|
|--|--|--|--|--|--|
|1 The harm first|start; `SlateportCity`, `RustboroCity_DevonCorp_1F`, `FallarborTown`|Lines only: a market seller, a quarry man, a farmer, each met again. The player carries the submarine's parts. *A reason before any speech*|none|3 flags; 0.1|none|
|2 The Dry Post|Badge 4; `Route111`, `MirageTower_1F` to `4F`|Magma measures the desert a titan made. The mentor shows the type's empty post. *A place Emerald never used; the legend told early*|Tabitha 35; mentor|11 ids, 4 flags; 0.4|10x3@32:0.5 1x5@35:1|
|3 The Wreck|Badge 5; `AbandonedShip_*`|Matt's crew strips it for the submarine. Shelly, who read the Weather Institute's numbers, stays away. *An admin with a reason*|Matt 44; a sailor on `AbandonedShip_Deck`|7 ids, 3 flags; 0.3|6x3@41:0.5 1x5@44:1|
|4 Two wakings|Badge 6; `MtPyre_3F` to `MtPyre_Summit`, `MagmaHideout_4F`, `AquaHideout_UnusedRubyMap1` to `3`|Phoebe trains on Mt. Pyre. Archie fights for the Orb. Groudon wakes and ignores Maxie. Shelly opens the last door too late: rain. *What the player cannot stop; no won fight told as a loss*|Archie 50, Maxie 51, Matt 52; Shelly|11 ids, 6 flags, 2 doors and the pads' warps; 0.6|10x3@48:0.6 1x6@50:1|
|5 The clash|Badge 7, won in the rain; `MossdeepCity_SpaceCenter_2F`, `SeafloorCavern_Room9`, `SootopolisCity`, `SkyPillar_Top`|Tabitha takes the fuel when Maxie will not. Rival and Wally work on the shore. The legendary parts the two. *The turn; every friend in one place*|Tabitha and a second, 58, with Steven; Wallace|2 ids, 5 flags; 0.3|2x6@58:1|
|6 Marked Hoenn|the clash; `SlateportCity`, `FallarborTown`, `LavaridgeTown`, `PacifidlogTown`|Market under water, ash, machines, houses gone. Norman leads the relief; Maxie digs, Archie ferries. Storms hold the last crews. The rival talks and does not fight. *A Hoenn that remembers*|none; Norman|12 ids, 8 flags, 4 layouts; 0.6|12x3@60:0.5|
|7 The Watch|chapter 6; `MeteorFalls_1F_1R`, `GraniteCave_B2F`, `NewMauville_Inside`, `ScorchedSlab`, `SafariZone_South`, `Route119_WeatherInstitute_2F`, `ShoalCave_LowTideInnerRoom`|Each Leader holds a post and tests the player: four of seven, any order. *A free order*|a Leader, ace 62 to 70 by Posts held, said aloud; an aide|35 ids, 9 flags; 1.4|35x3@65:0.4|
|8 The Trench|the Watch; `Underwater_Route124` to `129`, `SeafloorCavern_*`, `MarineCave_End`|Matt hunts Kyogre to give Archie his sea back. Archie dives with the player. The spot's legend keeps the door. *A peopled sea floor*|Matt 76; Shelly's boat|23 ids, 6 flags; 0.9|22x3@73:0.5 1x6@76:1|
|9 The Furnace|the Watch, before or after 8; `MagmaHideout_*`, `DesertUnderpass`, `TerraCave_End`|Tabitha drills for Groudon: one must win or Hoenn has two skies for good. Maxie comes along. *The villains' argument, fought among themselves*|Tabitha 76; mentor|23 ids, 6 flags; 0.9|22x3@73:0.5 1x6@76:1|
|10 The outer sea|both Orbs; `SSTidalCorridor`, `NavelRock_*`; optional `FarawayIsland_*`, `SouthernIsland_*`, `BirthIsland_*`|In the keepers' hall the mentor asks to be shown it was the Trainer: the player's type against itself. *The sea beyond the map; the mentor's own answer*|mentor 83; the ferry|47 ids, 8 flags, 30 maps scripted; 1.0, optional 0.8|16x3@81:0.5 1x6@83:1 30x3@83:0|
|11 The lock|chapter 10; `MtPyre_Summit`, `CaveOfOrigin_UnusedRubySapphireMap1` to `3`, `SootopolisCity_Gym_1F`|The Orbs go home, the cave is shut, Juan opens his Gym. *Badge 8 as the story's close*|Juan 90, **Badge 8**; Wallace|8 ids, 6 flags, 1 door; 0.5|8x4@86:0.75|
|12 Ever Grande|Badge 8; `VictoryRoad_1F`, the League|Wally, the send-off, the rival at the door. *The end*|Wally 92, rival 93, League 94 to 98; the Center|as today|today's, raised|

About 7 agent hours on today's 11 (F1); 64 of 279 free flags; a trainer limit near 1,050 for 864 (F5).

## Levels

|Stretch|Top today (F1, F6)|Proposed|Six arrive (LC)|Why|
|--|--|--|--|--|
|Roxanne to Flannery|11, 16, 25, 33|same|as today|set by the owner, Dec 28|
|Norman|34|38|35 to 39|fills the one-step stretch|
|Winona; Tate & Liza|42; 50|46; 55|43 to 48; 52 to 57| |
|the clash|Maxie 52, Archie 50|58|54 to 59|villains lost 94 to 99% (F1)|
|the Watch|rematches 62|62 to 70|58 to 73|free order, then a step (R4)|
|Trench, Furnace|Archie 55, Maxie 53|76|72 to 84| |
|Navel Rock|none|83|80 to 88| |
|Juan|59|90|88 to 96|8 under the Champion; today 13|
|League|67, 68, 71, 70, 72|94, 95, 97, 96, 98|91 to 99|below|

"Six arrive" runs from a slow six that fights three quarters of the optional trainers to a medium-fast six that fights all; new trainers only, a lower bound. At Sidney: medium-fast 99 and 96, slow 94 and 91 (95 with friendship), fluctuating 89; with the raised fights entered again, an upper bound, 100, 100, 100 and 98. The shortest road ends at 76 to 88 (today 56 against a League of 67). Not in the model: 16 Rare Candies, wild battles. LC asked for 117 to 162 trainers at the team's level (F2); the plan has 179. **The others:** a catch joins at most 4 under the strongest; a roster of 48 taking turns stands near 60 (LC).

## The people

- **Villains.** Five people, no stranger. Maxie and Archie break at the midpoint and are seen working until the credits. Tabitha still believes the sum; Matt wants to give Archie his sea back; Shelly read the numbers and acts on them. Darker by what is lost (a market, a town's houses), never by a death.
- **Rival and Wally.** A counter to the player is no answer to a storm: "…I'll think about it." is picked up on the shore and answered at the League's door: somebody must be able to stop the keeper. Wally's parents see him in the storm and believe him.
- **Mentor.** Wants to see the keeping done once, doubts after the clash, is answered on Navel Rock. Ten scenes for six.
- **Guardians and Totem.** The three guard the type's old post, said at the first trial; a keeper trained in `TotemDen`, whose level follows the Posts.
- **Legendaries.** The role is written first (R3: no model exists): the third voice, wholly one kind, with one passage a type that admits the odd ones. It waits on `SkyPillar_Top` and counters no boss. Water and Ground get their line when Kyogre and Groudon are stilled.
- **Ending.** Wallace keeps the door, and the seat is the keeping. Rival and Birch run in as today; Birch gets his answer before the credits. Nothing follows the Champion; New Game+ is the next keeper of another kind.

## The League

Aces 94, 95, 97, 96, 98: today's shape, 26 to 27 higher. For a six at 100, first try, five in a row, on today's teams moved up (arithmetic on the three measured points of F2, not a measurement):

|Champion's ace|90|95|**98**|100|
|--|--|--|--|--|
|average hands win|89 or more|about 85|about 70|about 57|
|weak hands win|58 or more|about 44|about 20|about 11|
|a six arriving at 92 stands|above all|3 under|6 under|8 under|

At 90 and 95 the levels decide; at 98 the hands do; at 100 nobody stands above the League, but everybody must arrive at 100. What each fight asks, to be built and measured (F8): Sidney punishes the turn spent setting up; Phoebe outlasts; Glacia opens under her own weather; Drake brings one boosted threat; Wallace is the even test. All 30 hold an item (of 69 first-team Pokémon 36 hold none today, B2). After a loss: no money lost, the mentor in the lobby names who felled the most and one answer, and the rooms pay experience (today 32,300 a member a run at 90, `answers/levels-by-type.md`).

## What it touches

Badges: eight; Waterfall comes with the last and Dig moves to Badge 7. Wild levels: the rule holds; the cap follows Juan's new ace. Shops, Vs. Seeker, Totem tiers, exchanges and `sStorySteps` count Posts beside Badges. Boss bands: 8 new bosses at about 16,200 fights each for a first measure (F5), every boss from Norman up measured again; the Watch's levels by Posts are a rule said in the game. Text: at least 72 scenes and 543 boxes, nearer 1,164 (F4), plus new chapters and 72 mentor texts. Against new Gyms: a ninth Badge touches 69 files (F5) and was dropped; these bosses are people the player knows. Saves: a new game. Work for every team: maps, text, balance, engine, the quest log.

## The 18 types

A type's own journey comes from its trial places, its mentor's ten scenes, its passage of the legend, the order it picks (four of seven posts, Trench or Furnace first), who speaks to it (Aqua to Water, Magma to Fire and Ground, R3) and rewards from one table by type. The outer islands' wild lists give thin types new families late (Electric has one at 6 Badges). The mentor's fight sets a type against itself: neutral or resisted for 16 types, super effective both ways for Dragon and Ghost.

## Left out on purpose

A new town or region, new tiles, caps, candies, foes that follow the party, a second difficulty, a choice of side, deaths, doubles in the League, the Battle Frontier in the story.

## Risks, and what only the owner can decide

- **Size.** Without chapters 1 to 5 it is a second arc on today's order.
- **Thirty-five levels between Badges 7 and 8.** Nobody knows how long players go without one; one hack climbs 10 levels over five named fights before its last Gym (R4, one fan guide).
- **The slow team.** A slow six that skips a quarter reaches Sidney at 91 to 98: up to 7 under Wallace.
- **Changed towns** may go unseen (R2 found no player's word). **Replays:** a longer shared story, 18 times, needs a short form of seen scenes (R3); cost not measured.
- **Not known:** a person's hours; win rates of a changed League.
- **First:** readers judge chapters 4 to 6 in writing; then the simulator on each new boss (the owner's dated yes).

1. Juan's Badge: after the clash as today, with over 30 levels and no Badge behind it; last, with Posts in the quest log (C); or after the Watch, near 72?
2. The Champion's ace: 95, 98 (C) or 100?
3. May the mentor be fought once, though "mentors as optional Leaders" was dropped: no fight, one required fight that ends the mentor's story (C), or an optional one?

A question for players: Which person you have met so far would you miss most if they left the story, and why?

## Three sentences

C makes the one-type rule the oldest fact of Hoenn: the Gyms, the guardians, your legendary and the Champion's seat become one story, and the storm is its middle, not its end. In the model six stand at 99 or 100 before the League by play alone, through 179 new trainers in places that already exist, and the League stands at 94 to 98 because at 90 the levels would decide, not the player. It is the dearest of the three and rewrites most of today's plot: choose it only if you want a Hoenn that remembers what happened to it, and tell me first where Juan's Badge should stand.
