# Part 1's balance tables: Brandon's team, his TM, and the levels after Gym 5

*By the Balance lead, Jan 2, 2027, 02:03 UTC, for the owner, who decides balance. The lead reported by reply; the
orchestrator stored the report as it came. It serves the tickets BAL-055 (the new trainers and their teams), BAL-054
(everyone after Gym 5 is raised), BUG-029 and TXT-050 (`campaign-piece-1-final.md`). Nothing is approved by this
paper.*

Read only. Nothing was built, simulated or changed. Species levels, moves and types were checked by script against the game's own files.

**Tell the owner first:**
- **Golurk and Flygon are not legal at Lv. 41.** In this hack Golett evolves at 43 and Vibrava at 45. I use Runerigus (Ghost/Ground, from 34) and Vibrava (from 35). Golurk and Flygon fit a later rematch.
- Leaders 4 and 6 send five Pokémon, so Brandon does too, not six. The ladder comes out the same.

## 1. Brandon

As for Norman: one Hyper Potion, AI Basic Trainer, IVs 20, one held item, on the ace.

**(a) Usual practice: one team for all types.** It is also the base team of (b).

|Slot|Pokémon|Lv.|Moves|
|-|-|-|-|
|1|Hippowdon (Sand Stream)|40|Dig, Crunch, Rock Slide, Yawn|
|2|Krookodile|40|Dig, Crunch, Brick Break, Scary Face|
|3|Runerigus|38|Shadow Claw, Will-O-Wisp, Rock Tomb, Protect|
|4|Vibrava|38|Earth Power, Dragon Breath, Bug Buzz, Screech|
|5, ace|Claydol @ Sitrus Berry|41|Earthquake, Extrasensory, Ancient Power, Cosmic Power|

**(b) Best fit: slots 1 and 2, and the ace's moves, change by type.** In the file the pairs stand after the five in this order, then the spare.

|Swap|For|Pokémon|
|-|-|-|
|Pair 1, hard|Water|Toedscruel @ Miracle Seed 40 (Energy Ball, Mud Shot, Hex, Stun Spore); Torterra 40 (Seed Bomb, Crunch, Rock Slide, Synthesis)|
|Pair 2, soft|Fire, Rock, Steel, Poison, Ghost, Psychic|Krokorok 37 (Crunch, Foul Play, Sand Tomb, Scary Face); Golett 37 (Shadow Punch, Mega Punch, Night Shade, Defense Curl)|
|Pair 3, hard|Grass, Ice|Camerupt @ Charcoal 40 (Lava Plume, Earth Power, Rock Slide, Yawn); Excadrill 40 (Iron Head, Dig, Rock Slide, Hone Claws)|
|Pair 4|Electric|Cofagrigus 38 (Hex, Will-O-Wisp, Protect, Shadow Claw); Sigilyph 38 (Air Slash, Psybeam, Cosmic Power, Whirlwind)|
|Spare 0|Fire, Rock, Steel, Poison, Electric|Claydol @ Sitrus Berry 41 without a Ground move: Extrasensory, Ice Beam, Shadow Ball, Cosmic Power|

```
{TRAINER_BRANDON_1, TRAINER_NONE, {T(WATER), T(FIRE) | T(ROCK) | T(STEEL) | T(POISON) | T(GHOST) | T(PSYCHIC), T(GRASS) | T(ICE), T(ELECTRIC)}},
{TRAINER_BRANDON_1, 4, 0, T(FIRE) | T(ROCK) | T(STEEL) | T(POISON) | T(ELECTRIC)},
```

Level shifts start at zero; the first simulation sets them.

Electric meets three Ground types. Cofagrigus and Sigilyph would be the first Pokémon outside a Gym's type. No Ground type can be hit by Electric, so nothing inside the type helps.

**What each type meets.** The score uses the advice script's damage formula: the type's six best catches at Lv. 39 against the team, 50 = even, higher = easier for the player. Flannery and Norman today average 62 (49 to 72).

|Type|Meets|(a)|(b)|Reading of (b)|
|-|-|-|-|-|
|Normal|base|65|65|easy|
|Fighting|base|62|62|even|
|Flying|base|58|58|hard: Hippowdon, Krookodile|
|Poison|soft, spare|53|64|even; 4 of its 6 take double from Ground|
|Ground|base|57|57|hard|
|Rock|soft, spare|51|64|even; all 6 take double|
|Bug|base|58|58|hard: Hippowdon's Rock Slide|
|Ghost|soft|51|60|even; Crunch hurts|
|Steel|soft, spare|51|68|easy; the spare may be too kind|
|Fire|soft, spare|46|62|even; 5 of 6 take double|
|Water|Toedscruel, Torterra|68|61|even|
|Grass|Camerupt, Excadrill|72|63|even|
|Electric|Cofagrigus, Sigilyph, spare|43|59|hard; 5 of 6 take double|
|Psychic|soft|51|59|even|
|Ice|Camerupt, Excadrill|66|61|even|
|Dragon|base|58|58|hard|
|Dark|base|56|56|hard|
|Fairy|base|62|62|even|

(a) runs from 43 to 72, (b) from 56 to 68.

This is a rough reading. Against the measured win rates of Gyms 3 to 8 the score agrees only weakly (correlation 0.35; 0.92 for Winona, 0.08 for Juan). It also leaves out the sandstorm.

**The other trainers.** Three Pokémon each, because the ladder needs it: with two each the player meets Brandon at 39 and Norman at 44. Moves are the last four by level, but Golem's and Weezing's are written out so that none knows Self-Destruct.

|Where|Class|Team|
|-|-|-|
|Floors, 37|Ruin Maniac|Sandslash, Donphan, Solrock|
||Camper|Cacturne, Fearow, Dugtrio|
||Picnicker|Lunatone, Roselia, Swellow|
||Black Belt|Hariyama, Medicham, Breloom|
|Underpass, 37|Ruin Maniac|Marowak, Lairon, Nosepass|
||Hiker|Onix, Donphan, Torkoal|
||Pokémaniac|Lileep, Anorith, Kabuto|
||Hex Maniac|Dusclops, Banette, Sableye|
||Collector|Seviper, Zangoose, Mawile|
|Gym, 39|Ruin Maniac|Sandslash, Donphan, Sigilyph|
||Hiker|Golem, Quagsire, Skarmory|
||Cooltrainer M|Camerupt, Gabite, Cacturne|
||Cooltrainer F|Whiscash, Nidoqueen, Solrock|
|Dig, 38, unavoidable|Magma Grunt 1|Mightyena, Camerupt, Golbat|
||Grunt 2|Houndoom, Sandslash, Weezing|
||Grunt 3|Torkoal, Golbat, Mightyena|
||Grunt 4|Magcargo, Weezing, Houndoom|
||Grunt 5|Camerupt, Torkoal, Mightyena|
|Dig|Tabitha (Magma Admin), one Super Potion|Mightyena, Golbat, Weezing, Cacturne 41; ace Camerupt @ Sitrus Berry 42; moves of his Magma Hideout team|

## 2. The TM

Shelf at 0 to 9 Badges: 22, 33, 50, 77, 85, 85, 90, 98, 100, 100. No option changes these counts.

|Option|Shelf|Norman next|
|-|-|-|
|**Earthquake** (usual and best fit, heavily recommended)|Comes one Badge before the shop sells it (3,000). At Badge 6 four TMs are new instead of five.|Little: only 0 to 3 catches of a type gain a tenth or more. Ground is the exception (15 of 21, up to 1.8 times).|
|**Earth Power**|On sale since Badge 4, so many own it. Ground has it from Steven.|Almost nothing|
|**Sandstorm**|On sale since Badge 2, and lies on Route 111|Nothing|

- Every type has at least two catches that learn Earthquake (136 of 449 by then).
- Winona's Flying types and the Levitate Pokémon at Mossdeep are immune to it, so it does not run away with the next Gyms.
- His ace shows the move, as Flannery's shows Overheat.
- One follow-up: the Earthquake lying in Seafloor Cavern, Room 9, becomes a copy. Put Stone Edge there.
- With another TM, Claydol gets Earth Power.

## 3. The levels

**The lead's arithmetic is right.** I reran the ladder through `level_curve.py`. Someone who fights every trainer reaches Brandon at 41, Norman 46, Winona 53, Tate and Liza 61, Juan 66. Skipping the optional Dig means meeting Norman at 43.

|Who|Today|New|
|-|-|-|
|Brandon|none|41|
|Norman; his trainers|34; 30|46; 42|
|Rival, Route 119 (lead)|30 (32)|41 (43)|
|Winona; her stretch|42; 14 to 39|53; 25 to 50|
|Rival, Lilycove (lead)|40 (42)|50 (52)|
|Maxie, Tabitha, Magma Hideout|40, 38|50, 48|
|Tate and Liza; their stretch|50; 25 to 45|60; 35 to 55|
|Maxie, Tabitha, Mossdeep|52, 40|**62, 50** (the ticket's +6 gives 58, 46)|
|Archie, Shelly, Seafloor|50, 44|**60, 54** (the ticket: 56, 50)|
|Type's legendary, Sky Pillar|50|**56** (missing in the ticket)|
|Juan; his stretch|59; 15 to 52|65; 21 to 58|
|Trials 2 and 3, at least|36, 46|47, 52 (the party's average counts if higher)|
|Sleepers: Desert, Island, Ancient Tomb, Terra, Marine, Origin|51, 52, 53, 54, 55, 50|40, 58, 59, 60, 61, 56|
|Leaders' rematches|60, ace 62|66, ace 68|
|Totem Den at 0 to 9 Badges|0, 15, 19, 24, 29, 31, 33, 42, 46|0, 15, 19, 24, 29, 41, 42, 43, 48, 57|
|Wild ceiling (sNextAces)|13, 18, 25, 33, 34, 42, 50, 57, 63|13, 18, 25, 33, 41, 46, 53, 60, 63, 74|

Why the bold ones: with +6, Tabitha in Mossdeep would stand below his own Hideout fight. All 16 villain fights in Mossdeep and the Seafloor take +10. The ladder does not move.

**The two Leagues**

|Who|Today|Distance kept (+8)|Model (+11)|
|-|-|-|-|
|Sidney, Phoebe, Glacia, Drake, Wallace|67, 68, 71, 70, 72|75, 76, 79, 78, 80|78, 79, 82, 81, 83|
|Victory Road|54 to 57|62 to 65|65 to 68|
|Wally (lead)|62 (64)|70 (72)|73 (75)|
|Rival, Ever Grande (lead)|64 (66)|72 (74)|75 (77)|
|Maxie, Archie in the caves|53, 55|61, 63|64, 66|
|Spot grunts (Desert pair 39)|48 to 54|56 to 62|59 to 65|
|Den at 9 Badges; as Champion (missing in the ticket)|46; 66|54; 74|57; 77|
|Last wild ceiling|63|71|74|
|**Every trainer, all 8 rematches: at Sidney, at Wallace**|71, 73|78, 80|79, 81|
|Three quarters of the optional ones|68, 71|75, 77|76, 78|
|Every road trainer, but only the 4 rematches the door asks|68, 70|75, 77|75, 78|

"Distance kept" means distance to the player's team (Sidney 4 under it), not to Juan.

**For a player who fights every trainer and no wild Pokémon:**
- **Distance kept:** 3 above Sidney, level with Wallace. That is close to today, where single League fights four above the ace are won 94 times in 100.
- **Model:** 1 above Sidney, 2 under Wallace. At the ace's level 85 in 100 were won, inside the band.
- **Model with only four rematches:** 3 to 6 under. At 3 to 4 under, today's League is won about 63 to 70 in 100. The other four rematches close most of that gap, and the mentor should say so.
- **Wild Pokémon** under the new rule stand at 61 for a Lv. 79 team, in both forms.

**I recommend the model.** The other form keeps today's easy League for whoever fights everything.

**Queue jobs**, after BAL-054, BAL-055 and TLS-321. The planner does not know Brandon or Tabitha yet.
1. `python3 agents/sim/calibration/plan.py --first 60 --bosses BRANDON_1`: about 9,700 fights, 1.1 hours. Tabitha the same way.
2. `... --first 60 --bosses NORMAN_1 WINONA_1 TATE_AND_LIZA_1 JUAN_1`: 38,880 fights, 4.3 hours. The same call with `--lever first_sleeper=1` and without Juan measures the early sleeper.
3. `... --first 60 --bosses SIDNEY PHOEBE GLACIA DRAKE WALLACE`: 48,600 fights, 5.4 hours. One build answers both Leagues, since the distance to the ace decides. The steps above the ace need BAL-035's `sim.py --delta` line.

## For the tickets

- SEEN AGAIN: BAL-055 | The teams above. Name the entry `TRAINER_BRANDON_1`: the advice script looks for `_1`. One Pokémon fewer per new trainer costs two levels at Brandon.
- SEEN AGAIN: BAL-054 | Add the Sky Pillar legendary (`monotype.c`, line 837), `DEN_CHAMPION_LEVEL` (`trials.c`, line 259), +10 for the 16 villain fights by hand, and the rival's and Wally's `simLevel` with the same rise.
- SEEN AGAIN: TXT-050 | The advice script needs BRANDON, GROUND, arrival level 39 and the TM in its lists, before Norman.
- SEEN AGAIN: BUG-029 | The TM's name, and the Seafloor Cavern ball.

**Not checked:** all win rates here are of today's teams; none is of Brandon or the raised levels. The slow growth rate arrives about 3 lower. The ladder leaves out wild battles.

## The three questions for the owner

**1. Which team does Brandon bring?**
1. Usual practice: one team for all types (Hippowdon, Krookodile, Runerigus, Vibrava, Claydol). Electric, Fire and Rock would find him far harder than Grass and Water.
2. Best fit (recommended): the same five, with two Pokémon and the ace's moves changed by your type, as the other Leaders do. Electric meets only three Ground types.
3. Other: his Battle Pyramid team, lowered. Those are legendaries and not a Ground team, so it breaks two of your rules.

**2. Which TM does he give?**
1. Earthquake (usual practice and best fit, heavily recommended): one Badge before the shop sells it, and every type has someone who learns it.
2. Earth Power: already on sale, so nothing gets stronger early.
3. Sandstorm: fits the desert, but it is cheap, already found on Route 111, and few will use it.

**3. May everyone after Gym 5 be raised as in the table, and where does the League stand?**
1. Usual practice: today's distance, 75, 76, 79, 78, 80. Whoever fights everything wins it about as easily as now.
2. Best fit (recommended): 78, 79, 82, 81, 83. Whoever fights everything arrives about level with it; whoever does only four rematches arrives 3 to 6 under. Measured afterwards.
3. Other: raise everyone up to Juan now, simulate the League in both forms, then you choose.
