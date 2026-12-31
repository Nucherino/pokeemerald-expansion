# Campaign direction C: The Long Weather (final text)

<!-- The final text, stored as the writer handed it in on Dec 31, 2026 after the five answers; the first text is this file's earlier state in the repository's history. Its plan is stored as `campaign/final-plan-c.txt` (plan-c-final.txt); the writer's sketch and sample lines of the first text (`campaign/writer-sketch-c.png`, `campaign/writer-sample-c.md`) were not redone and show places the final text has cut. -->

*Round `ideas-1`, seat player-experience.lead, Dec 31, 2026. Nothing built, played or simulated. **F** = `campaign-facts.md` (its part); **BAL**, **ENG**, **MAPS**, **TEXT**, **LOOK** = the five answers; **MT** = `agents/orchestrator/map_table.py`; **LC** = `level_curve.py` on `plan-c-final.txt` beside this paper, a lower bound.*

## Premise

Hoenn's land and sea were stilled once by keepers, Trainers who each gave a life to one kind of Pokémon; each kind's legendary answered its keepers, and together they held Groudon and Kyogre asleep. The Gyms kept the teaching and the League the title; the legend is still told in every region, as a story, and the post stood empty. Maxie and Archie wake the two at the middle of the game, the player's legendary can part them but not put them to sleep, and the second half is played in a Hoenn that keeps the marks, until the lock is mended, Juan gives the last Badge and the League decides who keeps the door.

**Themes:** one kind held to the end; a cure that costs those it was for; mending is slower than breaking; the type or the Trainer.

**Written for this hack:** the one-type rule explains the Gyms, the guardians, the type's legendary and the Champion's seat (F4). The premise says whom a legendary answered, never what it is, so it holds for HO-OH, KYUREM (TEXT) and all 18.

## Keeps, changes, adds

- **Keeps:** eight Badges, no new Gym, Badges 1 to 7 and every field move where they are, the trial places, the six legendary spots behind Badge 8 with the gate of three, New Game+, the rules of F9.
- **Changes:** (1) Kyogre wakes while Matt holds the player in `AquaHideout_B2F`. (2) The clash is the midpoint and ends in a truce. (3) Juan's Gym stays shut until the weather is settled: Badge 8 is last. (4) The gate's four rematches become the Watch, before Badge 8. (5) Levels from Norman up.
- **Adds:** 132 trainer ids, 423 Pokémon (limit 996, my sum; 864 today, ENG); 7 named fights without a Badge and a fourth trial; two second layouts; one door; a stage key beside the Badges; nothing drawn.

## Chapters

**A camp that heals stands before each boss** (the person named); the game saves anywhere. **After a loss** the mentor in the last Center offers the way back to the boss's door, as after a lost Gym today (`docs/STORY.md`, step 8): no money lost, nothing walked or fought again. Hours are agents' (58 trainers an hour, F1); a person's are not known. LC: trainers x Pokémon @ level : share required.

|#|After; where|What happens. *Gives what the one before did not*|Boss; camp|Cost; hours|LC|
|--|--|--|--|--|--|
|1 The harm first|start; `SlateportCity`, `FallarborTown`|Lines only: a market seller, a farmer. Birch first asks his question. *A reason, and the question*|none|3 flags; 0.1|none|
|2 The Dry Post|Badge 4; `Route111`, `MirageTower_1F`|Magma measures the desert a titan made; the mentor tells the legend. No upper floor (2F needs the Mach Bike, MAPS); a script holds the tower. *A place Emerald never used*|Tabitha 35; mentor|11 ids, 4 flags; 0.4|10x3@32:0.5 1x5@35:1|
|3 The Wreck|Badge 5; `AbandonedShip_*` above water (below needs Dive, MAPS)|Matt's crew strips it for the submarine; Shelly, who read the Weather Institute's numbers, stays away. *An admin with a reason*|Matt 44 in `AbandonedShip_CaptainsOffice`; a sailor (the Deck is three types' trial, MAPS)|7 ids, 3 flags; 0.3|6x3@41:0.5 1x5@44:1|
|4 Two wakings|Badge 6; `MtPyre_Exterior`, `MtPyre_Summit`, `MagmaHideout_4F`, `AquaHideout_B2F`|Archie fights for the Orb. Groudon wakes and ignores Maxie. Kyogre wakes while Matt holds the player. *What the player cannot stop*|Archie 50, Maxie 51, Matt 52; Shelly|11 ids, 6 flags; 0.5|10x3@48:0.6 1x6@50:1|
|5 The clash|Badge 7, won in the rain; `SeafloorCavern_Room9`, `SootopolisCity`, `SkyPillar_Top`|Tabitha takes the fuel when Maxie will not. Rival and Wally work on the shore. The legendary parts the two. *The turn; every friend in one place*|Tabitha and a second, 58, with Steven; Wallace|2 ids, 5 flags; 0.3|2x6@58:1|
|6 Marked Hoenn|the clash; `SlateportCity`, `FallarborTown`, `Route110`, `Route113`|Water round the market's stalls, ash on Fallarbor; seller and farmer met again. Norman leads the relief, Maxie digs, Archie ferries. Storm crews hold both roads. *A Hoenn that remembers*|none; Norman|12 ids, 8 flags, 2 layouts; 0.6|12x3@60:0.5|
|7 The Watch|chapter 6; `MeteorFalls_1F_1R`, `GraniteCave_B2F`, `NewMauville_Inside`, `FieryPath`, `PetalburgWoods`, `Route119`, `MossdeepCity`|Each Leader holds a post and tests the player: four of seven. *A free order*|a Leader, ace 62 to 70 by Posts held, said aloud; an aide|35 ids, 9 flags; 1.4|35x3@65:0.4|
|8 The Trench|the Watch; `SeafloorCavern_*`, in air; nobody stands under water|Matt hunts Kyogre to give Archie his sea back; Archie comes along. *An enemy who loves his friend*|Matt 76; Shelly's boat|23 ids, 6 flags; 0.9|22x3@73:0.5 1x6@76:1|
|9 The Furnace|the Trench (rain first, or the furnace floods); `MagmaHideout_*`|Tabitha drills for Groudon: one must win, or Hoenn keeps two skies. Maxie comes along. *The villains' own argument*|Tabitha 81; mentor|23 ids, 6 flags; 0.9|22x3@77:0.5 1x6@81:1|
|10 The keepers' hall|both Orbs; `Route132` to `Route134`, `Underwater_SealedChamber`, `SealedChamber_OuterRoom`|Names cut into the wall, a row a kind. The mentor asks to be shown it was the player. The ruins stay shut. *The mentor's answer*|the type's three guardians, a fourth trial, 85; mentor|no id: the routes' 24 trainers (MT) raised in place; 4 flags; 0.5|stand-ins 16x3@82:0.5 1x6@85:1|
|11 The lock|chapter 10; `MtPyre_Summit`, `CaveOfOrigin_UnusedRubySapphireMap1` to `3`, `SootopolisCity_Gym_1F`|The Orbs go home, the cave is shut, Juan opens his Gym. *Badge 8 as the story's close*|Juan 90, **Badge 8**; Wallace|8 ids, 6 flags, 1 door; 0.5|8x4@87:0.75|
|12 Ever Grande|Badge 8; `SealedChamber_InnerRoom`, `DesertRuins`, `IslandCave`, `AncientTomb`, `TerraCave_End`, `MarineCave_End`, `VictoryRoad_1F`, the League|The Badge opens the three ruins, as today; the two sleep in their caves; three of six spots. Wally; the rival. *The end*|Wally 91, rival 92, League 93 to 97; the Center|as today|today's, raised|

About 6.4 agent hours on today's 11 (F1); 60 of 278 free flags (ENG).

## Levels

Roxanne to Flannery stay at 11, 16, 25, 33.

|Stretch|Top today (F1, F6)|Proposed|Full six over the boss (BAL, first paper)|
|--|--|--|--|
|Norman; Winona; Tate & Liza|34; 42; 50|38; 46; 55|+1; +2; +3|
|the clash|Maxie 52, Archie 50|58|no fault|
|the Watch|rematches 62|62 to 70|not given|
|Trench; Furnace|Archie 55, Maxie 53|76; 81|the second +13 at 76|
|the hall|none|85|+10 at 83|
|Juan|59|90|+10|
|League|67, 68, 71, 70, 72|93, 94, 96, 95, 97|Sidney +6 at 94|

- **The way to 100.** BAL's model of the first paper, at the League door: medium-fast 100 with about 333 of 468 optional fights, slow 98 with all; without the islands, cut here, 100 and 94 with all. The ship's nine are cut too: not modelled. In LC the cut costs 3 levels (medium-fast, all fought, 99 to 96). So a medium-fast six reaches 100 with nearly all fought; a slow six does not, in any direction (BAL). To win the 3 back, the 57 trainers of `Route124` to `Route131` (MT) can be raised in place: not fitted.
- **The forced team** stands 6 to 8 under every boss from Norman to Juan (BAL; today 8 to 15), Wreck Matt 8 and the clash 7 among them. I keep both: no level cures both ends, and six bound for 100 must pass Juan's 90 early. The camp and the way back are C's answer.
- **The others.** With seven Badges the wild cap follows Juan's ace less 8 to 10, about 80, while the six stand at 90 to 100 (BAL): a late catch joins 10 to 20 under; 48 taking turns reach about 62 (today 43). C does not cure this.

## The people

- **Villains.** Five people, no stranger. Maxie and Archie break at the midpoint and work until the credits. Tabitha still believes the sum; Matt wants to give Archie his sea back; Shelly read the numbers. Their nine pre-fight laughs (TEXT) are rewritten. Darker by what is lost, never by a death.
- **Rival and Wally.** The rival's doubt on the shore is answered at the League's door: somebody must be able to stop the keeper. Wally's parents see him in the storm.
- **Mentor.** Told the legend at home as a story, hoped it was the type, and asks one thing: "Show me it was you" (TEXT's scene). Does not fight.
- **Guardians and Totem.** The three guard the type's old post and return in the hall.
- **Legendaries.** The one that answered this kind's keepers, one passage a type; it waits on `SkyPillar_Top`.
- **Ending.** Wallace keeps the door. Birch is answered before the credits; New Game+ asks again.

## The League

Aces 93, 94, 96, 95, 97. With the shifts by type the ceilings are 99 for Sidney and Phoebe and 98 for the others (BAL); the first paper's Wallace stood at 100 against Grass and Poison. Now the highest is 99, a six at 100 stands 1 to 11 above every ace, and "Champion 100" is withdrawn. Five rooms in a row at the first try, six at 100, read across the three measured points (sound, says BAL, but no measurement; no shifts): Champion 95, average hands about 85%, weak about 44; 97, about 76 and 27; 98, about 70 and 20. Phoebe, the hardest room already, gets no added length (BAL).

## What it touches

- **The storm.** Its state stands in 29 files (ENG). C rewrites it as one state table; ENG calls that possible, read and not tested.
- **Stage key** (ENG, hard): wild cap, shops, `TotemDen`, mentor scenes, rematches and Next Step follow it; Waterfall still refuses before Juan.
- **Layouts.** A neighbour draws a town from its fixed header (ENG): both layouts keep today's edge strip.
- **Bosses for 18 types:** 7 named, 7 Watch Leaders on today's rematch ids (as ENG says of B's tiers), the fourth trial; all from Norman up again. Uncut: about 32 bosses, 518,000 fights, 39 to 66 hours (ENG, arithmetic).
- **Text:** 2,000 to 3,100 boxes uncut (ENG). **Next Step:** about 32 new rows, the 14 of Badge 7 to 8 reordered (ENG). **Work:** about 65 coder tickets, 17 hard, uncut (ENG). **Saves:** a new game.

## The 18 types

A type's journey comes from its trial places, its mentor (TEXT's hall scene, without its box 8), its passage of the legend, the posts it picks and rewards by type. The fourth trial sets a type against its own: 9 resist themselves, 7 are neutral, Dragon and Ghost hit hard both ways (TEXT); no line leans on it.

## Left out on purpose

- **Cut after the answers.** Navel Rock, the ferry and three islands (31 maps behind credits and tickets, old scripts, five flags the Hall of Fame clears; MAPS, ENG): loses the sea beyond the map and late families for thin types. The unused Aqua rooms (39 warp events, a door tile): a longer hideout. People under water (four sprites) and the mentor's fight (12 pictures, LOOK). Layouts for `LavaridgeTown` and `PacifidlogTown`; sunk stalls, drills. Trench or Furnace first. `DesertUnderpass` and the weather caves.
- **As before:** new towns, new tiles, caps, candies, a choice of side, deaths.

## Risks, and what only the owner can decide

- **Thirty-five levels, no Badge** between Tate & Liza and Juan; the Posts must carry it.
- **Required road.** Today 27 to 36 of 273 route trainers are forced; at one in ten the forced team meets C's League at 73. About 11 road fights stand in a row in Trench and Furnace (both BAL): a scene goes between.
- **First** (ENG): limit and saves; the stage key; chapters 4 and 5 as a state table; Fallarbor in ash, walked in from `Route113`, saved and loaded.

1. Juan's Badge: after the clash as today; last (C); after the Watch?
2. Champion's ace: 95; 97 (C); 98, the ceiling?
3. The hall's test: the guardians, nothing drawn (C); the mentor, a class picture for 13 kinds and five drawn (LOOK); twelve faces drawn?
4. Posts as a second count: in Next Step only; in the quest log (C); also on the Trainer Card?
5. The declined goal mark on the map (UI-021): declined (C); posts only; in full?
6. Bosses without a Badge (recorded: "The admins have none"): none (C); a VS row for the last three; VS rows and music?
7. The Watch's level by Posts held: said aloud (C); one level for all; by the Gyms' order?

A question for players: Which person you have met so far would you miss most if they left the story, and why?

## Changed after the answers

1. Words: the legendary "answered" its keepers; the post lapsed, not the legend; the mentor asks one thing; nothing leans on type against itself; Birch asks in chapter 1.
2. Art: none drawn. Trench in air, guardians take the test, Slateport water alone.
3. Places: nothing shut before Badge 8 is used; islands and Aqua rooms cut; the tower's foot only; four posts moved; ruins in chapter 12.
4. Levels: fixed order, Tabitha 81, hall 85; wild cap corrected; forced gap kept, said.
5. League: 93 to 97; no ace passes 99 with its shift.
6. Engine: stage key, edge strips, the Watch's 7 bosses, ENG's counts.
7. Screens: questions 4 to 7.

## Not verified or reached

- Nothing walked, no trainer placed; sizes are MT's. The Sealed Chamber's gates are read from `braille_puzzles.c` and Emerald, not tried.
- Not known: the fourth trial's size; whether the simulator sees it or the double with Steven; whether the Cave of Origin door needs a new tile (then the lock moves to `CaveOfOrigin_B1F`).
- BAL's model is not stored: no figure for this plan comes from it. Tickets, boxes and simulator hours after the cut: not known.
- A person's hours; win rates of a changed League.

## Three sentences

C makes the one-type rule the oldest fact of Hoenn: Gyms, guardians, your legendary and the Champion's seat become one story, and the storm is its middle, not its end. It is now smaller and asks for no drawing: 132 new trainers in places that exist, a League at 93 to 97, and a medium-fast six that reaches 100 only if nearly everything is fought. It is still the dearest of the three, because it rewrites the storm's machine: choose it only if you want a Hoenn that remembers, and tell me first where Juan's Badge should stand.
