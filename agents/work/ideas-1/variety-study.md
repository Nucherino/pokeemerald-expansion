# The study of variety

*`ideas-1`, balance.encounter-analyst, Dec 31, 2026. Counted by `count_families.py`. Nothing changed, played or simulated.*

*Checked by a second agent ([`variety-study-check.md`](variety-study-check.md)): the 18 counts, the 16 families and the 38 of 40 regional lines hold. What the check corrects, and this page does not yet: all 16 families can be had today through the exchange aides, so none is out of reach, only not catchable as the type's own; Water catches no Basculin (Ghost has the white line, as Basculegion); Mega Absol Z is Dark and Ghost, so Absol cannot keep Ice through that Mega; seven moves marked L stand only on an evolved form; of the 123 legendary species and forms left out only 26 are given to no type; 36 of the 50 retypes have fewer than two damaging level-up moves of the new type; the round's research holds no precedent for any proposed retype.*

## Result first

- The game has almost run out of species: only 16 non-legendary families are caught by nobody.
- So thin types grow mainly if species get a second type.
- "Under 45" depends on what is counted. Catch count: 14 types, 125 families short. Catch or given: 7 types, 22 short.
- I propose 54 additions: 4 without a retype, 9 retypes of species nobody catches, 41 second types on species another type catches. The last group goes beyond the brief's rule.

## 1. The count

"Catch" is DESIGN's measure: starters, early kinds, stretch kinds, rares and Hoenn's own wild tables. Each family counts once, at its first source. My mean is 39.3, lowest 30, highest 60. That matches `docs/DESIGN.md` and `showcase/data.js`. One catch: Grass's Sunkern is only in maps that open after the credits. A regional line counts apart from its common one.

"All" adds Hoenn's gifts, the Egg, guardians, legendary and six spots. The exchange aides (three off-type Pokémon for one) stand apart.

| Type | Start | Early | Stretch | Rare | Hoenn | **Catch** | Gift | Egg | Guard | Leg | **All** | Aides list |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|Normal|3|2|32|0|11|**48**|1|1|1|5|**56**|68|
|Fighting|3|2|30|0|3|**38**|0|0|2|7|**47**|43|
|Flying|3|2|31|0|9|**45**|0|1|0|7|**53**|56|
|Poison|3|2|23|0|8|**36**|0|0|1|7|**44**|36|
|Ground|3|2|24|1|8|**38**|0|1|1|7|**47**|41|
|Rock|3|2|24|1|8|**38**|0|1|1|7|**47**|41|
|Bug|3|2|27|0|6|**38**|1|0|1|4|**44**|41|
|Ghost|3|2|28|1|1|**35**|0|1|2|7|**45**|38|
|Steel|3|2|24|1|3|**33**|0|1|0|7|**41**|35|
|Fire|3|4|21|5|1|**34**|0|1|2|7|**44**|36|
|Water|3|2|32|5|18|**60**|0|1|1|7|**69**|76|
|Grass|3|2|32|5|7|**49**|0|1|0|7|**57**|53|
|Electric|3|2|23|0|7|**35**|0|1|0|7|**43**|40|
|Psychic|3|2|30|1|8|**44**|0|1|2|7|**54**|47|
|Ice|3|3|22|2|0|**30**|0|1|2|6|**39**|32|
|Dragon|3|3|18|5|1|**30**|0|0|1|7|**38**|30|
|Dark|3|2|28|1|6|**40**|0|0|2|7|**49**|43|
|Fairy|3|3|24|0|6|**36**|0|0|2|7|**45**|38|

- **Under 40, catch:** Fighting, Poison, Ground, Rock, Bug, Ghost, Steel, Fire, Electric, Ice, Dragon, Fairy.
- **Under 45, catch:** those 12, Dark (40) and Psychic (44).
- **Under 40, all:** Ice (39), Dragon (38).
- **Under 45, all:** Poison, Bug, Steel, Fire, Electric, Ice, Dragon.

### Stretches today

Each cell: kinds in the list / most of the type's species on one map (with earlier picks and rares). The most anywhere is 8.

| Type | S1 | S2 | S3 | S4 | S5 | S6 | S7 | S8 |
|---|---|---|---|---|---|---|---|---|
|Normal|5/4|5/6|5/5|5/8|4/7|4/7|2/6|2/6|
|Fighting|4/4|4/5|4/5|3/6|4/7|3/7|4/7|4/7|
|Flying|6/4|5/6|6/5|4/6|4/7|3/7|1/6|2/6|
|Poison|4/4|4/5|4/5|3/6|3/6|2/6|2/6|1/6|
|Ground|2/3|2/4|4/5|5/8|4/8|4/8|3/8|1/7|
|Rock|3/4|4/5|4/5|3/6|3/7|1/7|3/8|3/8|
|Bug|6/4|6/6|5/5|2/5|2/6|2/6|2/6|2/6|
|Ghost|3/4|4/5|3/5|1/4|3/7|5/8|5/8|4/8|
|Steel|3/4|3/5|3/5|2/5|3/8|3/8|2/7|5/8|
|Fire|2/4|3/5|4/5|3/6|3/8|3/8|2/7|1/7|
|Water|6/4|6/5|6/5|4/5|4/7|4/7|1/7|1/7|
|Grass|5/4|6/6|6/5|4/7|3/8|4/8|2/7|2/7|
|Electric|4/4|5/6|4/5|3/6|2/6|1/6|2/6|2/6|
|Psychic|5/4|5/6|4/5|4/6|4/8|3/8|3/8|2/7|
|Ice|2/4|4/5|3/5|2/5|3/7|3/8|4/7|1/7|
|Dragon|1/3|2/4|2/4|3/5|3/8|2/7|3/7|2/7|
|Dark|4/4|4/5|4/5|3/6|3/7|4/8|3/8|3/8|
|Fairy|4/5|4/5|4/5|2/5|3/7|2/6|2/6|3/7|

## 2. Candidates

**a. Regional forms.** The build holds 40 regional lines. 38 are caught by some type.

- Uncaught: Paldean Aqua Tauros (Fighting, Water) and Galarian Articuno (Flying, Psychic; a legendary, left out).
- Caught, but one of its types misses it: Alolan Rattata (Normal), Hisuian Sneasel (Fighting), Hisuian Samurott (Water), Hisuian Sliggoo (Steel), Galarian Zapdos and Moltres (Flying, legendaries).

Adding regional variants is nearly done already.

**b. Uncaught families, no retype.** 16 by my count.

| Type | Families nobody catches |
|---|---|
| Normal | Bidoof, Chatot, Patrat, Rattata, Yungoos |
| Water | Alomomola, Basculin, Bibarel, Finneon, Panpour, Pyukumuku, Aqua Tauros, Wishiwashi |
| Grass | Cherubi, Gossifleur, Pansage |
| Psychic | Unown |
| Fighting, Flying | Aqua Tauros; Chatot |

None has a thin type except Aqua Tauros and Psychic's Unown (BST 336). For thin types the only other free additions are Flamigo and Hisuian Sneasel (Fighting) and Hisuian Sliggoo (Steel).

Larvitar (Ground), Onix (Rock) and Skorupi (Bug) leave the type when they evolve, so the tests bar them. Rotom forms are one family with Electric's first guardian.

123 legendary, mythical, Ultra Beast and Paradox species or forms are left out (`candidates.txt`). None needs to fit: each type has a Sky Pillar legendary and six spots.

**c. Retypes.** The brief's rule (only species nobody catches) gives 9 useful ones. With the free additions, under-45 types stay under: Fighting 43, Dark 43, Fairy 39, Steel 34, Ice 31, Dragon 30 by catch.

The wider pool is 112 single-type lines with final BST 450 or more that no type is given. My picks use 48, plus Patrat and Yungoos with a raise. Precedent was not looked up. DESIGN's last six retypes had precedent or fan demand.

## 3. Proposed additions

Marks:

- **Kind:** F has the type already; U second type, nobody catches it; C second type, another type catches it.
- **Moves:** L by level today; + not in its lists (my guess); unmarked by TM, tutor or egg.
- **Where:** "wild n": already in Hoenn's tables, first met in stretch n, no list slot. "E" early list. "Sn" list of stretch n.
- **B** a boss uses the species, so that fight changes. **M** its Mega must keep the type.

**Fighting** catch 38 to 45, all 47 to 54

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Flamigo|F|Double Kick L, Low Kick L|S14|
|Hisuian Sneasel|F|Brick Break L, Rock Smash L|S14|
|Aqua Tauros|F|Close Combat L, Double Kick L|S11|
|Panpour|U monkey|Brick Break, Low Sweep|S9|
|Pansage|U monkey|Brick Break, Low Sweep|S12|
|Zangoose B|C claw duellist|Close Combat L, Double Kick L|wild 5|
|Cubchoo B|C Beartic's strength|Superpower L, Brick Break|E|

**Poison** catch 36 to 39, all 44 to 47

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Tangela|C spore vines|Poison Jab, Sludge Bomb|wild 7|
|Shelmet|C Accelgor's toxins|Acid L, Acid Spray L|wild 6|
|Goomy B|C slime|Poison Tail L, Acid Spray L|wild 7|

**Ground** catch 38 to 43, all 47 to 52

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Cufant|C digs|Dig L, High Horsepower L|wild 3|
|Orthworm|C earthworm|Dig L, Bulldoze L|wild 7|
|Roggenrola B|C clod of ore|Mud Slap L, Earth Power|wild (Rusturf)|
|Klawf|C cliff dweller|High Horsepower L, Dig|wild 1|
|Bouffalant|C charging bull|Earthquake, Mud Shot|S6|

**Rock** catch 38 to 41, all 47 to 50

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Torkoal B|C coal shell|Rock Slide, Rock Tomb|wild 3|
|Galarian Corsola|C dead coral|Power Gem L, Ancient Power L|wild 7|
|Bergmite|C ice boulder|Rock Slide, Rock Tomb|S2|

**Bug** catch 38 to 40, all 44 to 46

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Fomantis|C a mantis|X-Scissor L, Fury Cutter L|wild 2|
|Carnivine|C insect eater|Leech Life, Bug Bite|S4|

**Ghost** catch 35 to 39, all 45 to 49

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Gothita|C gothic watcher|Shadow Ball, Hex +|wild 1|
|Drowzee B|C night visitor|Shadow Ball, Hex|wild 0|
|Kecleon B|C unseen lurker|Shadow Claw L, Shadow Sneak L|wild 2|
|Munna|C dream mist|Shadow Ball, Hex +|S2|

**Steel** catch 33 to 38, all 41 to 46

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Hisuian Sliggoo|F|Iron Head L, Iron Tail L|S6|
|Clauncher|C launcher claw|Flash Cannon, Metal Claw +|S4|
|Falinks M|C armoured ranks|Iron Head, Smart Strike|S2|
|Phanpy|C plated hide|Iron Head, Smart Strike|wild 6|
|Voltorb B|C metal shell|Gyro Ball L, Flash Cannon +|wild 3|

**Fire** catch 34 to 36, all 44 to 46

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Koffing B|C burning gas|Heat Wave L, Flamethrower|wild 3|
|Duskull B|C will-o'-wisp|Fire Punch L, Flame Wheel +|wild 3|

**Electric** catch 35 to 38, all 43 to 46

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Klink|C gear dynamo|Discharge L, Charge Beam L|wild (Rusturf)|
|Wooloo|C static fleece|Wild Charge, Spark +|E|
|Elgyem|C strange signals|Thunderbolt, Shock Wave|wild 5|

**Psychic** catch 44 to 45, all 54 to 55

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Komala|C lives in a dream|Zen Headbutt, Psychic +|S5|

**Ice** catch 30 to 33, all 39 to 42

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Wailmer B|C polar whale|Ice Beam, Icy Wind|wild 0|
|Absol B M|C snow-peak omen|Ice Beam, Icy Wind|wild 5|
|Finneon|U deep cold water (weak)|Ice Beam, Icy Wind|S8|

**Dragon** catch 30 to 33, all 38 to 41

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Ekans|C serpent|Breaking Swipe, Dragon Tail +|wild 0|
|Silicobra|C sand serpent|Outrage, Dragon Rush|wild 3|
|Dondozo|C sea serpent, Tatsugiri's partner|Order Up L, Outrage|S6|

**Dark** catch 40 to 45, all 49 to 54

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Basculin (Water has the white form)|U piranha|Crunch L, Bite L|S8|
|Patrat (420 BST, raise)|U night lookout|Crunch L, Bite L|S9|
|Yungoos (418 BST, raise)|U vicious hunter|Crunch L, Bite L|S10|
|Arrokuda|C ambusher|Throat Chop L, Crunch L|S2|
|Glameow|C alley cat|Sucker Punch L, Knock Off|S2|

**Fairy** catch 36 to 44, all 45 to 53

|Add|Kind, why|Two moves|Where|
|---|---|---|---|
|Cherubi|U blossom|Dazzling Gleam, Play Rough|S9|
|Alomomola|U healer|Alluring Voice, Play Rough|S11|
|Gossifleur|U cotton flower|Fairy Wind +, Dazzling Gleam +|S12|
|Petilil|C flower maiden|Alluring Voice, Dazzling Gleam +|S2|
|Bounsweet|C fruit queen|Dazzling Gleam, Play Rough|S1|
|Happiny B|C kindness|Disarming Voice L, Alluring Voice|S7|
|Skitty B|C pink charm|Play Rough L, Disarming Voice L|wild 0|
|Minccino|C dainty charm|Alluring Voice, Dazzling Gleam|wild 2|

## 4. Where they stand

Stretch n is the road after Gym n in story 1 (my reading; the campaign paper decides). S1 to S7 keep today's lists. Today's S8 (Victory Road) becomes S14. S8 to S13 are new and empty.

| New stretch | Place | Additions that need it |
|---|---|---|
| S8 | wreck's lower floor (opened) | Finneon, Basculin |
| S9 | Canopy (new map) | Panpour, Cherubi, Patrat |
| S10 | Steven's cave (opened) | Yungoos |
| S11 | Wreckers' Cay (new map) | Aqua Tauros, Alomomola |
| S12 | Holdfast Isle (new map) | Pansage, Gossifleur |

By the script, no stretch passes six kinds and no map passes 8. No new route is needed.

**The additions do not fill the six new stretches.** A type gets at most one new kind in each. A test wants at least one kind per stretch. So old lists must spread over 13 stretches: 1.3 (Dragon) to 2.4 (Water) kinds each. Earlier picks and rares fill out each map.

No addition is of a family the type is given.

## What this does not show

- No fight was simulated. A second type changes weaknesses for every run that catches the species (Goomy is Dragon's early kind). 14 picks are in boss teams, Sidney's Mega Absol and Wallace among them.
- 27 of the 50 retypes have no level move of the new type today.
- Encounter rates and levels were not measured. "Why it fits" is my judgement.

## Proposals

**1. Add the four free kinds.** What: Flamigo, Hisuian Sneasel, Aqua Tauros (Fighting), Hisuian Sliggoo (Steel). Expected: Fighting 41, Steel 34 by catch. Accepted when: unit tests and story check pass and the count shows them. Evidence: section 2. Paths: `app/src/monotype/data/wild_lists.h`; its generated lists by script. Owner's yes: yes.

**2. Retype list by list.** What: the tables above. Expected: the catch figures shown. Accepted when: two level moves of the new type, finals 450 BST or more, Megas keep it, tests pass, changed boss fights measured. Evidence: `candidates.txt`, part C. Paths: `app/src/data/pokemon/`, `app/src/monotype/data/`, `tests/unit/monotype.c`. Owner's yes: yes.

**Question for the owner: how far?**

- **A, DESIGN's habit:** only retypes with precedent or fan demand. Look that up first; the list will shrink.
- **B, best fit (my pick):** all 54, type by type. Counting gifts, none ends under 40; Ice (42) and Dragon (41) stay under 45.
- **C, small:** only free and uncaught ones (13). Poison, Ground, Rock, Bug, Ghost, Fire, Electric, Psychic and Dragon gain nothing.

45 by catch alone takes 125 additions, more than the 112 lines in the pool. I advise against it.
