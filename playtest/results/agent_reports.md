# Agent reports, Dec 24 05:41

Unchecked claims by the agents unless FINDINGS.md says otherwise.

## Bugs (9)

### fire-average-1-sonnet (8 badges, done)
- **0:51 RustboroCity**: Rustboro rival fight with May: her line "What?! But I planned for everything!" is shown twice, once as her defeat speech in battle and again after the prize money back on the field, before she talks about Mr. Briney. The post-battle message seems to repeat the defeat text.
- **1:03 GraniteCave_StevensRoom**: Steven's thank-you TM in Granite Cave prints as "Obtained the TM027!" / "put away the TM027", while the bag calls it TM27 (Fire Fang). The number has a stray leading zero and the move name is not shown.
- **7:05 SeafloorCavern_Room9**: The item pickup in Seafloor Cavern reads "found one TM086 Earthquake!" with a three-digit number, while the Mart and bag call it TM86. The number should be printed the same way everywhere.

### normal-average-1-sonnet (8 badges, done)
- **3:55 Route111**: Picking up the Sandstorm item ball on the way from Lavaridge to Petalburg said "Aaa found one TM049 Sandstorm!", while the Fallarbor Mart and the Bag call TMs by two digits ("TM49 Sandstorm"). The pickup message pads the number to three digits.

### normal-average-2-sonnet (8 badges, done)
- **1:01 RusturfTunnel**: Battle healthbox shows the wrong level for Castform: it reads "Castform♂ Lv3" while Castform is Lv13 (party screen and state say 13; the foe's "Lv11" draws fine). The "1" seems to be lost or overdrawn by the long name plus gender sign; seen in the Rusturf Tunnel Aqua grunt fight with mist, FIGHT menu open.
- **3:43 PetalburgCity_WallysHouse**: Norman's reward message reads "Obtained the TM034!" / "Aaa put away the TM034", but the bag lists the same item as TM34 (and others as TM02, TM06). The obtain text seems to print a three-digit TM number.

### normal-novice-1-sonnet (1 badges, playing)
- **1:13 RustboroCity**: In battle the level in the healthbox loses its "1" for some levels: with Smoliv Lv17 and May's Makuhita Lv13 at the move prompt the boxes read "Lv7" and "Lv3" (same earlier with Herdier Lv17 showing "Lv7"), while Lv11, Lv15 and Lv16 showed correctly.

### water-average-1-sonnet (8 badges, done)
- **8:44 SootopolisCity_Gym_1F**: Juan's reward text reads "Obtained the TM095!" and "put away the TM095" with a leading zero, while the Mart and Bag call it TM95 (Hydro Pump).

### water-average-2-sonnet (3 badges, playing)
- **1:09 GraniteCave_B2F**: In battle, my Psyduck's health box reads "Lv7" though it is level 17: the "1" is hidden, apparently by the gender symbol after the long name. Seen twice (vs Surskit and vs Tympole), with the foe's box showing "Lv15" correctly.

## Issues (13)

### fire-average-1-sonnet (8 badges, done)
- **0:06 LittlerootTown_BrendansHouse_1F**: FIRE run: the very first rival fight (May, Route 103) is a Lv5 Rock Nacli against my Lv5 Cyndaquil, which has only Tackle and Leer and no way to heal or catch anything first; I lost in 6 turns with average play. The opening rival should not counter the player's type this hard at level 5.
- **0:41 RustboroCity_PokemonCenter_1F**: My mentor gave me TM06 Rock Tomb just before the Rustboro Gym, then Roxanne gave the very same TM as her reward, so the bag shows "TM06 Rock Tomb x2" although TMs are reusable and the second copy is useless. The mentor should give a different TM (or Roxanne should, when the mentor already has).
- **4:06 FortreeCity_Mart**: NINETALES is shown as FIRE/FAIRY here, but at L37 it has no Fairy move and using TM76 Dazzling Gleam on it says "not compatible". A Fairy-type that can't learn the basic Fairy TM feels broken; let it learn the Fairy TMs (and a Fairy move by level).
- **6:48 MossdeepCity_Mart**: Ninetales is FIRE/FAIRY here (L47), yet it cannot learn Dazzling Gleam (TM76), Alluring Voice (TM77) or Draining Kiss (TM20), and it has learned no Fairy move by level-up, so its second type never gets an attack. Let it learn these TMs, or give it a Fairy move in its level-up list.
- **7:47 SootopolisCity**: Ninetales is Fire/Fairy here but has no Fairy move at Lv50 and is "not compatible" with all three Fairy TMs I own (TM76 Dazzling Gleam, TM77 Alluring Voice, TM20 Draining Kiss), so its second type does nothing on offence. Give Ninetales compatibility with these TMs or a Fairy level-up move.
- **9:03 LavaridgeTown_PokemonCenter_1F**: Ninetales is FIRE/FAIRY here but has no Fairy move at Lv58 and refuses all three Fairy TMs I own (TM76 Dazzling Gleam, TM77 Alluring Voice, TM20 Draining Kiss: "not compatible"). Its new type gives only the weaknesses/resists with no Fairy STAB; let it learn these TMs or give it a Fairy move by level.
- **9:41 EverGrandeCity_PokemonLeague_1F**: Ninetales is FIRE/FAIRY in this game but has no Fairy attack in its set (L63), and TM76 Dazzling Gleam, TM20 Draining Kiss and TM77 Alluring Voice all say "not compatible". Its second type is useless for attacking, which feels like an oversight; let it learn at least one Fairy TM.

### normal-average-1-sonnet (8 badges, done)
- **8:13 MossdeepCity**: The three guardian trials are far too easy by the time they open (after Badge 7): Furfrou is Lv25, Kangaskhan Lv36, Farigiraf Lv46 against my L54 team, each gone in 1-2 turns. They read as a big "trial" gate for the Sky Pillar but give no challenge; scale them to about L52-55.
- **10:25 PetalburgCity_Gym**: Norman rematch (Tauros, Kangaskhan, Blissey, Kecleon, Zangoose 56, Slaking 58) was a fair, tense fight for a mono-Normal team at L57-67: two of my six fainted and a third ended at 11 HP. It felt like a good finale to the four rematches.

### normal-average-2-sonnet (8 badges, done)
- **9:27 MauvilleCity_PokemonCenter_1F**: NORMAL run: the third "legend" in Terra Cave is a wild Lv54 Slaking (after two real legendaries, Meloetta and Terapagos), and it counts as 'Legends faced: 3 of 3'. It feels like a letdown after the Maxie fight, and a player may spend a Master Ball on it expecting a legendary; Regigigas, Arceus or Silvally would fit the slot.
- **10:17 EverGrandeCity_HallOfFame**: The League was a walkover: my mono-Normal team was Lv64-73 against Elite Four at 57-65 and Wallace at 58-64, after 58-ish Gym rematches, and May before the door was only 51-53; every fight fell to the default best-attack policy with none of the 30 Full Restores used. Raise the League (and May) by about 8-10 levels, or scale it to the post-rematch, post-legend levels players will have.

### water-average-1-sonnet (8 badges, done)
- **5:36 LilycoveCity**: May's Lilycove battle is far too easy: her team was Lv31-33 after Badge 6 (Winona's ace was Lv42, my team Lv39-44), and it fell in 6 turns on auto despite her boast about drilling my weaknesses. Her levels should be around 41-44.
- **8:45 SootopolisCity_PokemonCenter_1F**: After Badge 8 the quest log says "The LEAGUE asks more than BADGES. Legends faced: 0 of 3. GYM LEADERS beaten again: 0 of 4." but gives no hint which legends, where they are, or which leaders can be rematched or how. A player needs a pointer to a person or a list of places.

## Ideas (1)

### fire-average-1-sonnet (8 badges, done)
- **6:48 MossdeepCity_Mart**: The Mossdeep special clerk sells 100 TMs but nothing shows who in the party can learn one before paying; I bought two that nobody could use. Show party icons with ABLE/NOT ABLE while a TM or evolution item is highlighted in the shop.

## Reviews (40)

### fire-average-1-sonnet (8 badges, done)
- **0:40 RustboroCity_Gym**: 4/5. Roxanne was the worry for a Fire team, but the aide's Paldean Tauros with Double Kick swept all three of her Pokemon in a few turns, which was fun to set up but too easy once you had it (and the mentor's Rock Tomb did nothing I needed, since Rock resists Rock). Her line "Against ROCK? Then today's lesson is how you plan to win at all" was a nice touch; the early loss to May's rival fight as a lone starter felt harsh.
- **1:13 DewfordTown_Gym**: Badge 2: Brawly was a good fight for a mono-Fire team; his Hawlucha and Meditite with Rock Tomb took out four of my five, so I had to switch and think. The line "All FIRE types, huh? I dig a TRAINER who commits" is a nice touch that makes the monotype feel noticed.
- **1:51 MauvilleCity_Gym**: Score 4/5: Wally showing up at the Gym door and Wattson's "setup for a good joke" about an all-FIRE team were highlights, and Numel (Fire/Ground, immune to Electric) made a type-themed plan feel clever. The mono-Fire team feels varied thanks to Paldean Tauros, Rotom-Heat and Numel; the Mart selling every TM and stone this early is fun but takes away some of the hunt. Wattson was fair: Numel did nearly all the work and only fell near the end.
- **2:57 LavaridgeTown_Gym_1F**: Badge 4: a Fire team against the Fire Gym is a slugfest where STAB Fire moves are resisted, and it left me with two Pokémon standing out of six, which felt tense but fair thanks to coverage like Dig, Rock Tomb and Thunderbolt. I like that the monotype run makes you hunt for off-type moves; Tauros-Paldea and Rotom-Heat make the team interesting.
- **3:08 PetalburgCity_WallysHouse**: 4/5. Norman was the best fight yet: Slaking's Truant and Kecleon's Color Change made me switch and plan (Fire Fang to turn Kecleon Fire, then Numel's Earth Power), and his line about my all-Fire team was a lovely touch. Petalburg's door rooms add a little dull walking, and Double Kick on Tauros made the opener easy, but the type felt well supported.
- **4:16 FortreeCity_Gym**: Winona was a satisfying but easy 6th Badge: Heat Rotom swept Dodrio, Pelipper, Swellow and Skarmory in a few turns, so having an Electric/Fire ghost makes the Flying gym a formality for a Fire run. I liked her line about becoming one with bird Pokémon the way I fly with one kind; it makes the monotype feel part of the story.
- **6:34 MossdeepCity_Gym**: 4/5. Tate and Liza with six Pokémon, up to Lv50 against my 43-48, was a real fight: focusing targets mattered, Rotom went down and Arcanine's confusion nearly did too, and the leaders' heals added tension. The Fire team (Arcanine's Bite, Rotom's Hex) felt good, though Solrock using Sunny Day against an all-Fire team was an own goal that helped me, and the long gym walk with warp panels and many trainers dragged a bit.
- **7:54 SootopolisCity_Gym_1F**: Badge 8 (Juan) fell in 10 turns: a level 55 Rotom-Heat with Thunderbolt swept a Water gym, so the mono-Fire "problem gym" never felt like a problem once Rotom was on the team. Wallace and Steven waiting by the Gym door with Waterfall was a nice moment, and Juan's "FIRE types, in my hall of water?" line landed well.
- **9:56 EverGrandeCity_HallOfFame**: Beat the League with mono FIRE and it went down first try on auto: Sidney, Phoebe, Glacia, Drake and Wallace never made me use one of the 30 Full Restores, so for a FIRE run (the Water champion included) the finale felt too easy, with my Pokémon several levels above theirs. I liked that each Elite Four member comments on your single type (Glacia's "someone who can truly threaten my ICE" was a nice line), and Rotom-Heat as an answer to Water was a fun piece of team building.

### fire-average-2-sonnet (3 badges, playing)
- **0:46 RustboroCity_Gym**: 3/5 so far. Catching Fire types early (Vulpix, Snubbull, heat Rotom) and the Rustboro TM clerk selling Low Sweep made a Fire run against Rock feel planned, and Roxanne's line about winning against ROCK was nice. But with that ¥1000 TM, Combusken swept her in two moves with no damage taken, so the Gym itself was too easy.
- **1:32 DewfordTown_Gym**: Badge 2 as Fire: the choice of catches (Litleo in Granite Cave, Rotom-Heat, Litwick) makes mono-Fire feel like a real team rather than a chore, and May's "try to burn a rock" line was a nice jab. Brawly was a fair fight that cost me three of six even with Aerial Ace on Combusken and a Ghost in reserve.
- **2:01 MauvilleCity_Gym**: Badge 3 as a FIRE player: fun and brisk, and Wally with a FIRE team at the Gym door was a nice surprise. Wattson was easy though: the Dig TM sold a few steps away hits all his team super effectively (4x on Magneton), and a Dusk Stone for a level 23 Chandelure is on the same counter, so I never felt at risk. His 'nothing but FIRE types' joke line is a good touch.

### normal-average-1-sonnet (8 badges, done)
- **0:54 RustboroCity_Gym**: First Badge as a Normal team: catching on Route 116 was fun and Low Sweep on Buneary gave me a clear answer to rocks. Roxanne herself was too easy: her Anorith and Dwebble were Lv8 and Nosepass Lv13 against my Lv14-17, and a single Buneary beat all three.
- **1:29 DewfordTown_Gym**: Score 4/5. Brawly was the best fight so far: Normal into Fighting felt scary, he acknowledged it with a nice line, and it came down to my last two with Retaliate after a faint, while Force Palm hit very hard. The free field moves, Mr. Briney and Exp. Share keep it brisk; finding a Taillow took a lot of pacing in the grass, and my Flying answer fell to one Force Palm after a Fake Out.
- **2:38 MauvilleCity_Gym**: 4/5. Good stretch: Route 117/118 wilds gave fresh Normal types and Diggersby and Bewear evolved just in time, so the Normal team felt varied and strong; the Wally battle outside the Gym was a nice beat. Wattson was too easy for a Normal player: one Diggersby with Bulldoze swept all four Pokémon without risk.
- **3:45 LavaridgeTown_Gym_1F**: Badge 4 (Normal run): catching has been the fun part, with a new Normal-type on nearly every route (Drampa in Fiery Path was a great moment) and Maxie's "a child with a principle" line lands well. But the Gyms are too soft: Flannery fell in 9 turns to plain auto-battling and Wattson went down within a minute, so the second half of the team never had to be thought about.
- **4:06 PetalburgCity_WallysHouse**: Norman was a fair fight for a level 33-35 team (18 turns, one faint, Slaking 34), and Dad's line about bringing only Normal types to his Gym was a nice touch. Most road battles so far end in a few turns, so the Gyms are where the game gets interesting.
- **5:01 FortreeCity_Gym**: Winona went down in 8 turns at level 38-42 with nobody fainting, so this Gym felt easy for a Normal team that can buy Thunderbolt, Ice Fang and Rock Slide cheaply at Fortree's own Mart right beforehand. Her line about flying with one kind of Pokémon alone, matching my own Normal-only run, was a good moment.
- **7:13 MossdeepCity_Gym**: 4/5. Tate & Liza were the first real fight in a while (23 turns, three of my six fainted), and the type-aware lines landed well ("Mine is larger", "So we win by one!"). NORMAL feels great to play: Drampa, Bewear, Lopunny and Diggersby give real coverage, though ordinary trainers with one or two Pokemon folded in a turn or two and the Magma Hideout into Harbor into Aqua Hideout stretch with no badge dragged a bit.
- **8:27 SootopolisCity_Gym_1F**: Score 4/5. Since badge 7: Sky Pillar, Archie and Maxie's after-the-storm lines and Juan's "a single theme, played to the very end" were nice. Juan was fair but easy at level parity: Thunderbolt Drampa did most of it and nothing threatened the team. The Normal type feels strong and varied; the PC is full of catches that never get used because they stay far below the team's level.
- **11:47 EverGrandeCity_HallOfFame**: Hall of Fame with NORMAL: the team (Drampa, Bewear, Lopunny, Diggersby, Braviary, Meloetta) was fun and varied, and the Elite Four's one-type remarks were a nice touch. The League was far too easy: levels 57-65 against my 59-72, all five fights won first try on auto with no items used (9-17 turns each), and I ended holding 28 Revives and 31 Full Restores I never needed there.

### normal-average-2-sonnet (8 badges, done)
- **0:57 RustboroCity_Gym**: 3/5 up to the Stone Badge: the aide trade is the highlight, since sending three off-type catches for a Castform turned a loss to Roxanne into a win, and her line "A team of nothing but NORMAL types? There is no chapter on that" was nice. The drag was that a Normal team has almost nothing against Rock early on (only Buneary's Low Sweep, which Teddiursa can't learn), so the first try was a wall; the rematch with Water Gun was close but fair.
- **1:25 DewfordTown_Gym**: Badge 2 as Normal type: the PROFESSOR's aide trade is the best idea here, turning stray catches into Indeedee just before a Fighting Gym felt like real team building. Brawly's "NORMAL types against FIGHTING types? Respect!" was a nice touch, and with a wild Starly in Granite Cave plus Steven's Hyper Voice the fight was tense (two fainted) but never unfair.
- **2:00 MauvilleCity_Gym**: Badge 3 felt good: Wattson was a real fight (four of my six fainted over 23 turns) and his "NOTHING but NORMAL types? Here comes the punch line!" greeting made the run feel noticed. Wally waiting at the Gym door was a nice beat too, with a Normal team of his own.
- **2:57 LavaridgeTown_Gym_1F**: Badge 4 was brisk: Ursaring, fresh off its evolution with Rock Tomb, helped end Flannery's five in 9 turns, much easier than Wattson. Her "That takes spirit! Hot spirit!" greeting and Maxie's line about my principle versus his larger one were highlights.
- **3:43 PetalburgCity_WallysHouse**: 4/5 after Badge 5. Norman was the one fight that bit: a loss first, then a real turn-by-turn win with Spinda's confusion, Slaking's Truant window and a switch mattering. His line about coming all this way with nothing but NORMAL types, "stubborn, but I know where you get it", was lovely. Normal type feels solid thanks to Fighting coverage (Brick Break, Close Combat), which also makes his mono-Normal gym very answerable once you have it.
- **4:28 FortreeCity_Gym**: Winona (badge 6) was a long 18-turn fight that I won with two fainted, which felt about right for a mono-Normal team facing a Skarmory. The Devon Scope beat with Steven is quick and clear, and the quest log line always told me where to go next.
- **6:03 MossdeepCity_Gym**: Badge 7: Tate & Liza was a real fight, with three of my six fainted and one left at 1 HP, and Lopunny and Indeedee left to clean up, so the double battle felt tense but fair for a Normal team. Their Hyper Potion on a nearly dead Lunatone was a nice bit of drama.
- **7:46 SootopolisCity_Gym_1F**: 8th Badge: Juan was brisk and his line "A single theme, played to the very end. That is elegance" was a nice nod to the monotype run. The fight itself was too soft: my L60 Indeedee led with Hyper Voice against L50-55 foes and the team never felt in danger. The new quest line right after (3 Legends, 4 Gym rematches) is a surprise with no hint of where to go.
- **10:17 EverGrandeCity_HallOfFame**: Finished to the Hall of Fame with mono-Normal: the Gym rematches and the three legend hunts gave the late game a nice sense of a last lap, and the Elite Four's lines that notice my one-type team ("That takes a virtuous heart, and a stubborn one") were a lovely touch. The League itself was flat because I out-levelled everyone, so the finale felt like a formality rather than a test.

### normal-novice-1-sonnet (1 badges, playing)
- **1:00 RustboroCity_Gym**: 4/5: catching a full Normal team early was fun, and Roxanne's line about a team of nothing but Normal types was a nice touch. The fight itself was very easy: her Lv8 Anorith and Dwebble fell to a Lv15-16 Smoliv (Grass/Normal) in a couple of Razor Leafs, while the gym trainers had Lv8-10 Geodudes; only the earlier Lv8 Geodude pair loss to Devan felt like a wall.

### water-average-1-sonnet (8 badges, done)
- **0:57 RustboroCity_Gym**: Score 4/5: a Water start with a wide catch list before Badge 1 (Wingull, Poliwag, Psyduck, Lapras) made team-building fun, and Roxanne's line about the matchup on paper was a nice touch. My first try (top level 14) lost even with type advantage, because Lileep takes neutral Water damage and Confuse Ray drags; with Totodile at 17 and Bite the rematch was comfortable.
- **1:22 DewfordTown_Gym**: 4/5. Brawly was a tense, fair fight: Wingull's Flying moves mattered, then Rock Tomb punished it and I needed Hypnosis and Psyduck's Confusion to scrape through with one Pokémon to spare besides Lapras. The Water team has real variety (Flying, Psychic, Ground, sleep) and I liked that; Lapras felt weak with only Water Gun, Sing and support moves.
- **2:17 MauvilleCity_PokemonCenter_1F**: Three badges in and the mono-Water run is fun: the aide trade is the highlight, since sending three off-type catches for a Wooper right before Wattson felt like a plan I made myself, and Wattson's line about Water types in an Electric gym was a nice touch. With six members all sharing experience, levels climb fast (my team was well above Wattson's Lv19-24), so Gym 3 fell on the first try without much thought and could use one more level or two for players who fight every trainer.
- **3:31 LavaridgeTown_Gym_1F**: Score 4/5. Flannery was the best fight so far: drought plus Solar Beam on Torkoal and Turtonator wiped my Water team once, and winning with Rain Dance, Rock Tomb on Drednaw and Ground moves felt earned; the new water catches (Frogadier, Drednaw) make team building fun. What dragged was the long trainer chain between Mauville and Mt. Chimney, and the whole Lavaridge Gym looks so washed out that it is hard to see.
- **3:56 PetalburgCity_WallysHouse**: 4/5. Norman was a good fight: Slaking's Truant turns made switching and healing a real decision, Spinda's Teeter Dance and Yawn kept putting my team to sleep, and Kecleon turning Water after my Water Pulse was a fun surprise. Water felt strong but not automatic, and Dad's line about me coming with nothing but Water types was the best moment. The only drag was Yawn chaining so that several of my team were drowsy at once, though it was still fair.
- **5:00 FortreeCity_Gym**: Badge 6 (Water team): Winona was a good 15-turn fight where Ice Beam and Rock moves mattered and Golduck fell, and her "you fly with one kind alone" line was a nice nod to the monotype run. The road there (Steven, Devon Scope, invisible Kecleon) was quick and clear; route trainers are mostly easy with six Water types and Exp. Share.
- **8:44 SootopolisCity_Gym_1F**: 4/5. Juan's fight was the good kind of hard for a mono-Water team: Lanturn knocked out my L55 Feraligatr, so buying Thunderbolt for Lapras and bringing Rotom-Wash really mattered, and the huge TM shop made that planning fun. Kingdra stacking Double Team, Rest and Chesto dragged: several turns of just missing with no real answer for a Water team except to keep clicking.

### water-average-2-sonnet (3 badges, playing)
- **0:23 RustboroCity_Gym**: 4/5. Brisk and friendly: May's line about the Champion's seat and Roxanne's "On paper, I lose. Show me whether the book is right" were nice touches, and auto-healing pace made the opening fly. Water with Mudkip into Rock felt like a walkover (Rock Throw and Rock Smash arriving before the first Gym add even more), though Lileep's Grass typing and Potion gave a small scare; Poliwag from Route 102 was a welcome early second.
- **1:13 DewfordTown_Gym**: Score 4: Brawly beat me once, then a trip through Granite Cave earned Liquidation from Steven and the rematch felt like a real payoff, which was the best moment. His "All WATER types, huh? I dig a TRAINER who commits" line was nice. The Water team feels strong and varied (Marshtomp carried, Psyduck answers Croagunk), though Lapras joining far under-levelled makes it mostly a passenger; nothing dragged.

## Screens and menus (25)

### fire-average-1-sonnet (8 badges, done)
- **0:41 RustboroCity_PokemonCenter_1F**: PC Pokemon Storage box screen: it keeps the old vanilla grey and green look (PKMN DATA panel, leaf wallpaper), unlike the white-card, dark-text style elsewhere, and nothing shows which Pokemon are usable for your type or how full the box is. Restyle it with white cards and the type's accent colour, and add an "n/30" count plus a marker or dimming on Pokemon not of your type (the aide's trade fodder).
- **1:17 GraniteCave_1F**: Pokédex page shown after a catch (e.g. Geodude): the "Weak to: Waterx4 Grassx4 Fighting / Ground Steel Ice" text is tiny, wraps to two lines and is squeezed against the description box. Show weaknesses as small type icons with a "×4" mark, in their own row.
- **1:51 MauvilleCity_Gym**: PokéNav Hoenn Map: towns and routes are unlabelled dots, only the cursor's place gets a name, and nothing shows where the story goes next. Mark the quest log's next destination with a blinking flag in the type colour and put its name in the bottom card beside the current location.
- **3:08 PetalburgCity_WallysHouse**: START menu: clean and readable, but the "SELECT QUESTS" box in the opposite corner looks detached and the menu gives no at-a-glance status (Badges, money, time). One change: add a small card under the quest hint showing Badges and money so it uses the empty left side.
- **6:34 MossdeepCity_Gym**: Summary screen, BATTLE MOVES page: power, accuracy and physical/special are hidden until you press A, which then swaps the header to 'SWITCH' and covers the Pokémon's name line and level. Show power, accuracy and the category icon in the lower-left panel as soon as the page is open (the first move selected by default); the rest of the screen reads well.
- **6:40 MossdeepCity_SpaceCenter_2F**: Party choose screen before the Steven tag battle: when the cursor is on CONFIRM, the only sign is that its Poké Ball icon turns pale while CANCEL stays bright, so it reads as if CANCEL were selected. Highlight the selected button with the same orange frame the party rows use.
- **8:21 TerraCave_End**: Pokédex page shown after a catch (seen for Heatran and Entei): the "Weak to: Groundx4 Fighting Water" line is squeezed between the sprite/HT-WT box and the description box, touching its border, and "Groundx4" reads as one word. Show weaknesses as type icons/badges on their own row with a space before "×4".

### fire-average-2-sonnet (3 badges, playing)
- **0:46 RustboroCity_Gym**: Party screen with the action menu: rows are clean, but they show no types, and the prompt "Do what with this PKMN?" uses the old stacked PKMN glyph, floating bare at the bottom with the menu box running to the screen edge. Add small type badges to each row and write the prompt as "Do what with Combusken?" in a white card like the others.
- **2:01 MauvilleCity_Gym**: Party screen: a Pokémon with a status condition (here Combusken, paralyzed) loses its level, because the PAR tag takes the place of 'Lv27'. Please show the level and the status side by side (there is room between the gender sign and the HP bar).

### normal-average-1-sonnet (8 badges, done)
- **0:56 RustboroCity_PokemonCenter_1F**: Party screen: a fainted or statused Pokemon's level is replaced by the FNT tag (seen with Buneary 0/42), so you can't compare levels right after a fight. Keep "Lv14" and put the status tag beside it, and add a small EXP bar so it's clear who is close to levelling.
- **2:38 Route117**: DexNav (Pokédex > R): the cursor is only a thin red ring drawn behind the icon, so on a filled slot (Cyclizar, first LAND slot) it is almost fully hidden and I could not tell what SPECIES on the right referred to; the narrow font also makes "Cyclizar" read like "Cyolizar". Draw a clear type-coloured highlight tile around the selected slot, and show which of these are NORMAL types (e.g. a small dot), which is what a monotype player is looking for.
- **5:01 FortreeCity_Gym**: Party screen when teaching a TM ("Teach which POKéMON?"): it shows only ABLE!/NOT ABLE!, not which move is being taught or its type, power and PP. Put a small header or footer with the move name, type icon, power/accuracy/PP, and grey out the NOT ABLE rows.
- **8:27 SootopolisCity_Gym_1F**: START menu: a clean white card, but it is a plain text list in the old style with no type colour, and the 'SELECT) QUESTS' hint floats in a separate box far from the list. Add an icon per row and a type-colour highlight bar on the selected line, with QUESTS as a row in the list.

### normal-average-2-sonnet (8 badges, done)
- **1:01 RusturfTunnel**: Battle FIGHT menu: the four moves are plain text, so I only learn a move's type by moving the cursor to it, and nothing says whether it is super effective on the foe. Give each move a small type-colour chip and an effectiveness mark (e.g. up or down arrow) so all four can be compared at a glance.
- **3:44 PetalburgCity_PokemonCenter_1F**: PC storage box screen: the PKMN DATA panel is still vanilla grey, prints the name twice ("Wooloo" over "/Wooloo") and shows no types, so in a monotype game I can't see which boxed Pokémon I may use. Make it a white card with dark text and type badges under the name (drop the repeated species line), and dim box icons that aren't of my type.
- **4:50 MtPyre_Summit**: Party screen: a status like PSN replaces the level, and the rows show neither types nor held item names, so picking who to send out or heal means opening each summary. Please show the status next to the level instead of over it, and add small type icons on each row.

### normal-novice-1-sonnet (1 badges, playing)
- **1:00 RustboroCity_Gym**: START menu: it is clean and readable, but the card is plain black text with no type colour, the trainer entry is just the player's name ("Aaa"), and the rest of the screen says nothing. Add a small status card (location, Badges, money, next quest line) under the QUESTS hint and put a type-coloured bar beside the selected row.

### water-average-1-sonnet (8 badges, done)
- **0:57 RustboroCity_Gym**: Pokédex entry (Croconaw): the CRY page's lower half is a dense dark blue/green striped block that reads as a glitch beside the white-card style (SIZE has a similar box laid over another frame, STATS an empty blue-headed card at the bottom). Put the cry waveform in a white card with one type-coloured line and hide empty cards; also give INFO's "Weak to:" line its own row with type badges, as it is squeezed against the description box.
- **1:22 DewfordTown_Gym**: Quest log (START > SELECT, QUESTS): it is a bare list of five labels with no title, no hint of which entry has something new, and no progress shown, so I must open each to learn anything. Put a "QUESTS" header on the card and a short status beside each row (e.g. Water Pokédex 4/42, Three Trials 0/3, and the current Next Step as one line underneath).
- **2:17 MauvilleCity_PokemonCenter_1F**: The aide's WATER list is a single scrolling column of 66 names with no types, sprites or stats, so choosing means knowing every species by heart and scrolling a long way. Show the highlighted Pokémon's sprite and types (e.g. WOOPER: WATER/GROUND) beside the list, with a filter or sort by second type.
- **3:57 PetalburgCity_Mart**: Mart buy list: it doesn't show how many of the highlighted item I already have in the bag until I pick it, so when restocking I can't tell what I'm short of. Add a small "In bag: 3" line in the description box for the highlighted item; the list itself is clean and readable.
- **5:00 FortreeCity_Gym**: Party screen: a fainted or status-afflicted Pokémon shows the FNT badge in place of its level, so I can't see Golduck's level while choosing who to revive or lead. Keep "Lv" always visible and put the status badge beside it.
- **8:44 SootopolisCity_Gym_1F**: START menu (with the SELECT) QUESTS card): clean and easy to read, and the quest shortcut is a nice touch. One small change: show the current "Next" goal as one line under the QUESTS card, so checking where to go needs no extra screen.

### water-average-2-sonnet (3 badges, playing)
- **0:39 RustboroCity**: Battle FIGHT screen: the red down arrow (not very effective, Mud Shot vs Grass/Fairy) sits right after "PP", so it reads as "PP going down", and the BATTLE STATUS tab slides half off the left edge showing only "TLE/TUS". Move the effectiveness mark onto the type chip with a word ("Weak"/"Super"), and either hide that tab fully or keep it whole while FIGHT is open.
- **1:13 DewfordTown_Gym**: Pokédex entry: INFO, STATS and EVO are clean white cards, but the AREA page shows only a map with blinking patches, with no species name, no list of place names, no method (grass, water, rod) or levels, so I can't tell where to go. Add a small card naming the species and the highlighted routes with how it appears there. Smaller: the EVO line "Nidoqueen: Moon Stone is used." would read better as "Use a Moon Stone".

## Lost, and asked for help (13)

### fire-average-1-sonnet (8 badges, done)
- **1:24 SlateportCity_SternsShipyard_1F**: Quest says ask DOCK in Stern's Shipyard where Capt. Stern is, but the only person on 1F talks about the sea and nobody is named DOCK; Aqua grunts block the Museum.
- **7:18 SootopolisCity**: Next says find WALLACE in the Cave of Origin in Sootopolis, but I can't reach the cave entrance at 31,16 and see no one to let me in.
- **7:55 SootopolisCity_PokemonCenter_1F**: After badge 8 the log says Legends faced 0 of 3 and Gym Leaders beaten again 0 of 4, but not where either are.
- **9:24 VictoryRoad_B2F**: Victory Road: go() says no way from B1F (8,3) to the Pokemon League; I don't know which ladder leads out.

### normal-average-1-sonnet (8 badges, done)
- **8:03 SkyPillar_Top**: The quest log says "Pass the THREE TRIALS first" but does not say what the trials are or where they are, and nothing on the Sky Pillar explains them.
- **8:27 SootopolisCity_Gym_1F**: After Badge 8 the League asks for 3 Legends and 4 Gym rematches: where exactly the legends are (the quest text is cut off) and how to start a Gym rematch.
- **8:43 Route119_WeatherInstitute_2F**: After 8 badges the quest log wants 2 more Legends faced and 4 Gym Leaders beaten again, but doesn't say where either are.
- **9:48 TerraCave_Entrance**: "Legends faced: 1 of 3" does not say which legends are meant or where they are, and after beating Maxie in Terra Cave I see no legend there.

### normal-average-2-sonnet (8 badges, done)
- **6:58 PacifidlogTown_PokemonCenter_1F**: Quest log says "Pass the THREE TRIALS first" after climbing Sky Pillar with Wallace, but doesn't say what or where the three trials are.
- **7:47 SootopolisCity_PokemonCenter_1F**: After Badge 8 the quest says "Legends faced: 0 of 3, Gym Leaders beaten again: 0 of 4" but doesn't say where the legends are or how to get rematches.

### water-average-1-sonnet (8 badges, done)
- **7:17 SootopolisCity**: The quest log says "Pass the THREE TRIALS first" but doesn't say what the three trials are or where to find them.
- **8:45 SootopolisCity_PokemonCenter_1F**: Which three legends and which four gym leaders does the League need, and where do I start?
- **11:20 VictoryRoad_B1F**: Victory Road: travel to the League loops; I can't find which stairs lead to the north exit from B1F/B2F.

