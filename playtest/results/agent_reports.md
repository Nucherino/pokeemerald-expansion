# Agent reports, Dec 24 05:11

Unchecked claims by the agents unless FINDINGS.md says otherwise.

## Bugs (10)

### electric-average-1-sonnet (7 badges, playing)
- **0:19 OldaleTown_PokemonCenter_1F**: PROFESSOR's aide dialogue says "isn't a ELECTRIC type" and "raise a ELECTRIC type" (Electric run, Oldale Pokemon Center); it should be "an ELECTRIC type". The article should depend on the type name.
- **0:55 Route116**: When a caught off-type Pokémon is sent to the PC the message reads "Ekans isn't a Electric type, so it was sent to someone's PC" — it should be "an Electric type" (seen catching Ekans on Route 116).
- **0:58 RustboroCity**: In battle the player's health box shows my Lv17 Luxio as "Lv7": the leading 1 of the level is missing, while the foe's box shows "Lv14" correctly (rival May fight on Route 104, female Luxio; `state` says L17).
- **1:19 DewfordTown_PokemonCenter_1F**: Grammar: the PROFESSOR's aide in a Pokémon Center says "isn't a ELECTRIC type" and "choose a ELECTRIC type in return". With ELECTRIC (and ICE) it should be "an".
- **2:19 MauvilleCity_PokemonCenter_1F**: The PROFESSOR's aide in Mauville's Pokémon Center says "isn't a ELECTRIC type" and "choose a ELECTRIC type": it should be "an ELECTRIC type".
- **8:00 SeafloorCavern_Room1**: On the Pokédex page shown after catching Pikachu, the type label reads "ELECTR": the word ELECTRIC is cut off in its box.

### grass-average-1-sonnet (7 badges, playing)
- **7:12 MossdeepCity_SpaceCenter_1F**: In Mossdeep, standing around the Mart (start: the Gym right after Badge 7), travel to the Space Center / Maxie / tile 45,19 failed with "going round in a loop" and left me inside the Mart; flying to Mossdeep (Pokémon Center) and travelling again worked at once.

### grass-average-2-sonnet (7 badges, playing)
- **2:11 MauvilleCity_Gym**: Wally before the Mauville Gym says "If I combine forces with BUDEW, we can beat anyone!", but his team is Sinistcha, Skiddo and Roserade with no Budew. The line should name the Pokemon he actually has (Roserade, or his lead).
- **3:29 Route112**: After beating Flannery the message says "Obtained the TM099!" / "Aaa put away the TM099", while the bag and the other TMs use two digits (TM03, TM06, TM99). Print it as TM99.

### ice-average-1-sonnet (7 badges, playing)
- **3:04 Route111**: TM messages print a three-digit number with a stray leading zero: "Obtained the TM099!" (Flannery) and "found one TM049 Sandstorm!" (Route 111), while other places call them TM99/TM49 style (TM05, TM48).

## Issues (15)

### electric-average-1-sonnet (7 badges, playing)
- **2:18 MauvilleCity_Gym**: After beating Wattson, he says "You should take this, too!" and Lt. Surge's phone call cuts in before the TM is handed over, so the gift and the call get tangled. The message also reads "Obtained the TM041!" while the bag lists TMs with two digits (TM06, TM14); play the call after the TM speech and match the numbering.
- **3:42 LavaridgeTown**: Rotom-Wash obtained directly in this form (L14-31) has no Water move at all (Volt Switch, Astonish, Thunder Shock, Shock Wave), so it brings no Water attack against Flannery though it looks like the counter. It would be good if the Wash form came with Water Pulse or learned Hydro Pump as in the official games.
- **3:50 LavaridgeTown_Gym_1F**: Correction to my Badge 4 review: Flannery was not easy after all, since auto-battle won but 4 of my 6 Pokémon fainted (Kilowattrel, Manectric, Luxray, Pawmo). The difficulty there felt fair.

### grass-average-1-sonnet (7 badges, playing)
- **2:31 MauvilleCity_Gym**: The Slateport/Mauville special clerk sells every evolution stone, apple and the Linking Cord right after Badge 2, so five of my six were fully evolved around level 23-26, before Badge 3. Consider gating the strongest items (Linking Cord, Shiny/Sun stones) behind more Badges, or raising Gym levels to match.
- **5:50 LilycoveCity**: May's Lilycove battle is absurdly weak: after "This team has had every one of your weaknesses drilled into it", she sends Ariados, Ledian, Beedrill, Ninjask (all Lv27) and Whirlipede Lv29 with no starter, against my Lv41-44 team (and the Lv41 top of the previous Gym), and it ended in 5 turns. It looks like a wrong or much earlier level table.
- **7:54 SootopolisCity_PokemonCenter_1F**: After Wallace, the quest log says only "Pass the THREE TRIALS first", and neither Wallace, Steven nor my mentor says what the trials are or where (I needed an outside hint to learn a guardian Breloom waits in Petalburg Woods). The log or Wallace should name the places, or at least who to ask.
- **8:20 Route119**: The Three Trials guardian on Route 119 is a Lv36 Venusaur, met after 7 badges with a team at Lv50-56; it fell to one hit, so the "trial" tests nothing. Scale the guardians to about Lv52-55, or give them a boosted aura that actually lasts.
- **8:22 Route120**: The quest log says only "Pass the THREE TRIALS first" with no word on where they are or who to ask; I had to ask a friend to learn they are guardian Pokémon on Route 119 and Route 120. Name the routes in the log (and show how many of the three are done).

### grass-average-2-sonnet (7 badges, playing)
- **0:59 Route104_MrBrineysHouse**: In Mr. Briney's house my follower Pokémon stands in the path of his chase with Peeko and stalls them, and pressing A often talks to the follower instead, so getting to talk to him took many tries. Consider hiding the follower in this room or making Briney stop when the player enters.
- **3:28 LavaridgeTown_Gym_1F**: Flannery's fight opens with "Mist swirls around the battlefield!" (Misty Terrain, halving my Flapple's Dragon moves) with no source or explanation, and nobody in the Gym warned me that I noticed. Have the line name who or what set it, or have Flannery or a Gym trainer mention it beforehand.
- **6:27 MagmaHideout_4F**: Maxie at the Magma Hideout greets a GRASS run with "GRASS types. You have calculated your advantage well." but his team is bad for Grass (Camerupt's Fire STAB hits Grass for double, Crobat resists Grass), so the line reads as a mistake; it should be worded per matchup or not claim an advantage.

### ice-average-1-sonnet (7 badges, playing)
- **0:53 RustboroCity_PokemonCenter_1F**: The PROFESSOR's aide's ICE type list includes Minun and Sentret, which are Electric and Normal as far as any player knows, with nothing on screen to say why. If the hack retypes them to ICE, show the types next to the sprite in this list; if not, they shouldn't be offered.
- **1:11 DewfordTown_Gym**: Brawly is much too easy: Meditite, Mienfoo and Machop at Lv12 plus Makuhita Lv15, barely above Roxanne's Lv11-14, while my team was Lv13-18 with no grinding beyond the road. Even with a type weakness (ICE vs FIGHTING) auto-battle won in 8 turns without a switch mattering; raise his levels by about 4.
- **2:10 FallarborTown**: TM15 Psybeam shows NOT ABLE for Smoochum (Ice/Psychic), and TM70 Ice Spinner is refused by both Swinub and Cubchoo, so on a mono-Ice team the TMs found or bought often fit nobody. Please check the compatibility lists for these species.
- **7:07 LilycoveCity**: The Lilycove rival fight (MAY, after badge 6 and the Aqua Hideout) is far too easy: her Steel team is Lv32-34 while Winona was Lv38-42 and Matt Lv37-39, and my team was Lv42-48, so auto-battle won in 8 turns. Her line about having drilled every one of my weaknesses sets up a real threat that doesn't arrive; suggest raising her to about Lv40-43.

## Ideas (0)

## Reviews (26)

### electric-average-1-sonnet (7 badges, playing)
- **0:43 RustboroCity_Gym**: 4/5. Brisk and fun to Badge 1: the aide trade is a great idea (three throwaway catches got me Wash Rotom at Lv5) and May opening with a Ground-type Drilbur set a nice tone. Electric felt good but not free: Geodude forced me to lean on Joltik's Absorb, and Roxanne had real bite; May's first fight was over in moments despite the type disadvantage, and the walking stretches were painless.
- **1:19 DewfordTown_Gym**: Electric run at Badge 2: the Pawmi and Emolga in Granite Cave gave me a full team early and Brawly's "All ELECTRIC types, huh? I dig a TRAINER who commits" was a nice touch. Brawly went down without any real thought once Wattrel had Pluck (Lv17 against Lv15-18), so it felt a bit easy; the Exp. Share and auto-beaten gym trainers keep the pace brisk. The aide making me wait a Badge for the next trade is clear and fair.
- **2:18 MauvilleCity_Gym**: Score 4/5. Wattson's electric mirror match was the best fight yet: Chinchou's Volt Absorb and Confuse Ray left my Pawmo on 1 HP and made me switch, and the Exp. Share plus six Electric types makes the team feel alive. Electric mirrors do drag a bit (lots of resisted hits), and Wally's fight at the door was very easy. Lt. Surge's trial call gave a clear side goal (the Rotom on Route 110), which I liked.
- **3:50 LavaridgeTown_Gym_1F**: Electric run through Badge 4: fun and brisk, and evolving Manectric and Luxray on the road felt great, with plenty of Electric species to catch early. It has been easy though: Maxie and Flannery fell in 5 and 13 turns with auto-battling and no items, despite Camerupt being immune to my main type. Pawmo's Dig made the fire Gym a nice payoff.
- **4:15 PetalburgCity_WallysHouse**: Badge 5: Dad's opening line about going all this way with only Electric types ("but I know where you get it") was a lovely touch. The fight took 19 turns, a solid step up with Slaking at 34 against my low-to-mid 30s, and the Gym's room trainers were quick. Flying without an HM and the auto-healing on long trips keep the pace good.
- **5:20 FortreeCity_Gym**: 4/5. Winona was the best fight of this stretch: Gligar's Ground typing, Tropius's Sun/Synthesis/Solar Beam and a fast Swellow took down four of my six, and Galvantula at 26 HP finishing with Sucker Punch and then deleting Pelipper felt earned. Tropius's repeated Synthesis dragged a little. I took over this run at the gym, so I can only judge the fight itself; an Electric team feels good when its off-type moves (Hex, Dark moves, Bug typing) matter against the Ground answers.
- **7:34 MossdeepCity_Gym**: 4/5. Tate and Liza was the best Gym fight so far for tension: Confuse Ray, sleep, Light Screen and two full heals on Gardevoir made me lose Rotom and switch with purpose, and Luxray's Bite and Galvantula's Bug Bite gave a mono-Electric team real answers. The warp maze dragged a bit, and Lt. Surge's call right after the badge lands before the twins have finished their TM talk, so it breaks the moment. The team feels strong and varied, with Exp. Share keeping the bench close behind.

### grass-average-1-sonnet (7 badges, playing)
- **0:34 RustboroCity_Gym**: Badge 1 came quickly (34 minutes) and Roxanne's line about having studied the matchup "on paper, I lose" was a nice touch, as was Scott noticing my all-Grass team. With Grass the Gym was a formality (6 turns, no items), and the early Lost battles (rival's Venipede, a wild Oddish) were a sharper challenge than the boss.
- **1:49 DewfordTown_Gym**: 4/5. The loss to Brawly was fair and pushed me to fun choices: Steven's Seed Bomb TM and trading three spare catches for Cottonee, whose Fairy typing really paid off. Grass felt good with the Exp. Share catching a level 5 up to 18 in minutes; the only drag was wild grinding in Granite Cave with several 4x-weak moments and heal trips.
- **2:31 MauvilleCity_Gym**: Badge 3 felt easy: by Mauville my Grass team had Vileplume, Roserade, Trevenant, Whimsicott and Dipplin, and auto-play beat Wattson's four in 10 turns with one faint. Building the team at the Slateport special counter was the fun highlight, and Wattson's "Nothing but GRASS types? That's the setup for a good joke!" line was a nice touch.
- **3:32 LavaridgeTown_Gym_1F**: Score 4/5 (I took the save over mid-Flannery, so this is mostly that fight). Her Torkoal was a real boss for a Grass team: sun, Lava Plume, Overheat and a heal took down three of my six, and finding answers in Dig, Dipplin's Dragon typing and Roserade's Sludge Bomb was the fun part. It felt tense but fair; the sun-boosted Overheat one-shotting even a resist-neutral Dipplin is the sharpest spike.
- **3:56 PetalburgCity_WallysHouse**: Score 4/5. Norman was the best fight so far for a Grass team: it took 25 turns and four of my six fainted, so it felt earned, and his line "You came all this way with nothing but GRASS types. I'd call that stubborn, but I know where you get it" was a lovely touch. The room-by-room gym is mostly walking and Yes/No prompts between single trainers, which drags a little, and with six evolved Grass/dual types I never felt the need to add anyone new.
- **5:29 FortreeCity_Gym**: 4/5. Winona was a real fight for a Grass team (Flying everywhere): Swellow's repeated Roost ran my Dipplin's Dragon Pulse out of PP and Trevenant went down, which felt tense but fair thanks to Sceptile's Rock Slide and Roserade's Sludge Bomb. The team has good variety through dual types, and the travel tools made the Route 119 stretch quick.
- **7:04 MossdeepCity_Gym**: 4/5. The Tate & Liza double was the best fight here: Solrock's Flamethrower and a Hyper Potion on Gardevoir cost me two Pokémon, so Grass felt threatened but had answers (Dark, Ghost, Dragon typing). The team has real variety, though late catches like Meowscarada (Lv40 against Lv50 aces) lag and go down in one hit. I took the run over at this gym, so I can't fairly judge what dragged on the road from Badge 6.

### grass-average-2-sonnet (7 badges, playing)
- **1:32 DewfordTown_Gym**: 4/5. Catching Grass friends in Granite Cave and coming back with a fuller team made the Brawly rematch feel earned; Skiploom's Sleep Powder plus Bullet Seed carried it. The first loss to Brawly was a sharp wall for mono-Grass (Croagunk's Venoshock hits Grass hard), but the fix was findable and nothing confused me.
- **2:11 MauvilleCity_Gym**: Badge 3: Wally's all-Grass team outside the Gym was the best fight so far; losing it, then buying Aerial Ace and a Tart Apple for Flapple and winning cleanly felt great. Wattson by contrast was easy for a Grass team, though his "Nothing but GRASS types? That's the setup for a good joke!" line was a nice touch.
- **3:28 LavaridgeTown_Gym_1F**: 4/5. Flannery as a pure Grass team was the best fight so far: her Torkoal under sun with Overheat and White Herb took three of mine, and I won with Vileplume and Roserade left and Tsareena sacrificed to chip Numel, so the Flying and Dragon coverage mattered. Stone evolutions right before the Gym felt great; the walk from Mauville to Lavaridge was short with few decisions.
- **3:52 PetalburgCity_WallysHouse**: Badge 5: Norman's team (Spinda to Slaking, L30-34) was a fair, longer fight that my L29-35 Grass team won but with four of six fainted, which felt like a real boss. His line about coming all this way with nothing but Grass types ("I know where you get it") was a lovely touch.
- **7:18 MossdeepCity_Gym**: 4/5. The twins were a good fight: two Psychic leaders against a Grass team, but Meowscarada's Night Slash carried it and felt like a smart pick paying off. The Aqua Hideout was short and easy (grunts fall in one turn, Matt included), so the stretch had little tension before the Gym; Erika's trial call after the Badge is a nice hook.

### ice-average-1-sonnet (7 badges, playing)
- **0:33 RustboroCity_Gym**: Badge 1: a brisk, fun start, with Cubchoo and Snover right on Route 103 and the aide trade letting me take Lapras within 16 minutes. Roxanne was a pushover (4 turns, Lapras Water Pulse from a ¥1000 TM) despite her nice "only ICE types against ROCK?" line, so the first Gym asked nothing of a mono-Ice team.
- **1:11 DewfordTown_Gym**: The mono-ICE run is fun so far: Steven's "You raise a team of one type... I can see the care in it" and Brawly's "paddling out in a storm, dude" make the game feel like it noticed my choice. Brawly was far too easy for a type that should fear him, and Steven's TM Ice Spinner fit only my two Snovers (Cubchoo and Swinub couldn't learn it), which took some of the shine off the gift. The trade aide and wild Ice finds like Vanillite in Granite Cave keep team building lively.
- **1:49 MauvilleCity_Gym**: Badge 3 as mono-Ice: Wally at the door and Wattson's "that's the setup for a good joke" line were nice, and the Gym went well with Swinub's Ground moves as the clear answer to plan around. The fights still went down to the wire (Swinub and Lapras fainted), which felt fair rather than cheap; all the training came from trainers, no grinding needed. Fly-free travel and auto Exp. Share keep the pace brisk.
- **2:54 LavaridgeTown_Gym_1F**: Score 3/5 (I took the run over at this fight, so earlier stretches are from the run notes). Flannery was the good part: the first try lost to Torkoal's sun and Lava Plume, and buying Rain Dance for Lapras turned it into a satisfying, planned win. Mono-Ice feels fragile against Fire, so Lapras carries the team; nothing was confusing at the Gym itself.
- **4:22 PetalburgCity_WallysHouse**: Score 4/5. Norman was a real wall for my ICE team (two losses, won on try 3): catching Alolan Sandshrew, whose Steel type resists Normal and who has Brick Break, was the fix, and building around that felt great. What dragged was the detour to Meteor Falls and training between tries; the team is otherwise fun and varied (Lapras, Jynx, Sandslash), with Slaking's Truant giving a nice rhythm to play around.
- **5:22 FortreeCity_Gym**: 4/5. I liked Winona's line about ICE types bringing a storm, the Devon Scope hand-off from Steven, and an Ice team with enough variety (Lapras, Jynx, Sandslash) to plan around Hawlucha. Norman took three tries and was the real wall of this stretch, while Winona is a good fight whose Hawlucha with two Hyper Potions on the last sliver of HP dragged a little.
- **7:38 MossdeepCity_Gym**: Badge 7: 4/5. The twins were the best fight in a while (their "All ICE types? / We're two minds, one type. / So we win by one!" lines are great, Lapras went down to Solrock and confusion kept it tense), and the Mossdeep TM clerk selling everything made it fun to rebuild moves. The warp-pad gym and long sea crossing dragged a bit, and Pryce's Glaceon call during the reward text is a lovely hook for an Ice team that feels well supported (Weavile, Mamoswine line, Lapras).

## Screens and menus (20)

### electric-average-1-sonnet (7 badges, playing)
- **0:43 RustboroCity_Gym**: Quest log (START > SELECT, QUESTS): it opens as a bare list of five names, so you can't see what is done, in progress or new without opening each one. Make it a full white card with a title and type-colour header, show the Next Step text right there, and give each quest a progress mark (e.g. "Electric Pokédex 3/28").
- **1:11 GraniteCave_StevensRoom**: Steven's gift in Granite Cave reads "Obtained the TM030!" and "put away the TM030": the Mart calls the same one TM30, and the move's name is never said. Show "TM30 Thunder Wave" (two digits plus the move) in the item-received messages.
- **2:19 MauvilleCity_PokemonCenter_1F**: PC box screen (Move Pokémon): the PKMN DATA panel shows name, nickname line, level and marking dots but no type, the one thing that matters in a Monotype run, and "Emolga /Emolga" repeats the name in two lines. Replace the repeated species line with type badges (and grey out or tag icons that aren't Electric), in the white-card style of the battle screens.
- **3:50 LavaridgeTown_Gym_1F**: Party screen: a status tag (FNT, BRN) replaces the level, so for five of my six Pokémon I can't see the level right after a Gym fight. Please show the level and the status side by side (there is room next to the gender symbol).
- **5:20 FortreeCity_Gym**: Trainer card: clean and readable, but nothing on it says this is an ELECTRIC monotype run (yellow could be any accent), and the earned badges are grey line icons that look almost like empty slots. Add a type icon or "ELECTRIC" label by the name, and draw earned badges in colour.
- **7:34 MossdeepCity_Gym**: START menu: it is clean and readable, but the "SELECT QUESTS" card only names the button and tells me nothing about where to go. Change: print the current quest line (e.g. "Earn your 7th Badge in Mossdeep") inside that top-left card.

### grass-average-1-sonnet (7 badges, playing)
- **3:50 PetalburgCity_Gym**: Battle screen with FIGHT open: nothing says Shadow Claw and Hex do nothing to Spinda (Normal), and only PP and type show for the highlighted move; the L "BATTLE STATUS" tab is also left half off-screen reading "TLE ATUS", and two type badges are clipped at the right edge. Add an effectiveness mark per move against the current foe (x0 greyed, super effective highlighted), and hide the side tab fully while the move box is open.
- **5:29 FortreeCity_Gym**: Quest log list (START > SELECT): seven bare titles with no sign of which is the main story step, which are done, new or optional, or where they happen, and the reward entry sits above "Next Step". Put the main story quest first with a type-colour marker and add a small status tag (Main / Side / Reward ready) with the place name on each line.
- **5:31 Route120**: Pokédex INFO page after catching Alolan Exeggutor: the "Weak to:" list is printed straight over the bottom of the Pokémon's sprite with no background, and "Ice x4" runs together as "Icex4", so it is hard to read. Give the weakness list its own box below the sprite and a space before x4.
- **7:05 Route124**: DexNav (Route 124): the LAND box is filled with 18 big X's when the route has no land wild Pokémon, which reads like errors and takes most of the screen, and nothing shows which water species are my type or already caught. Hide the empty X grid (show "No wild Pokémon on land") and use the space for larger icons with a caught ball and a type-colour mark on species of my type.

### grass-average-2-sonnet (7 badges, playing)
- **1:19 GraniteCave_B1F**: Pokédex page of a new catch (seen with Hoppip): the "Weak to: Icex4 Flying Poison Rock Fire" line is squeezed unboxed between the picture and the description box, and "Icex4" reads as one word. Show the weaknesses as type icons in their own row, with "x4" set apart.
- **1:32 DewfordTown_Gym**: Pokédex AREA page (Ekans, seen not caught): the habitat is only small blinking circles on the map, with no route names, legend or time/method, and RIGHT does nothing although STATS/EVO/CRY/SIZE are drawn as available. Add a bottom card listing the area names (e.g. "Route 110 - grass") and grey out tabs that are locked.
- **3:29 Route112**: DexNav (Route 112): the grid does not show which species are my type or already caught, so I have to move the cursor slot by slot to find a Grass one to hunt, and the five big X's in the WATER panel read like an error. Put a small green leaf/ball marker on Grass and owned entries and replace the X's with "No water here".
- **7:18 MossdeepCity_Gym**: PokéNav HOENN MAP: red and blue dots and capsules have no legend, and nothing marks the next story goal or which Gyms are beaten. Change: highlight the quest log's next destination with a marker (and show its name under the cursor box, with a Badge tick on beaten Gym towns).

### ice-average-1-sonnet (7 badges, playing)
- **1:00 GraniteCave_StevensRoom**: Steven's gift in Granite Cave reads "Obtained the TM070!" and "put away the TM070", while the bag calls it TM70 Ice Spinner. Drop the extra zero and name the move ("TM70 ICE SPINNER") so the player knows what they got.
- **2:55 LavaridgeTown_PokemonCenter_1F**: PC box screen (PKMN DATA panel): it prints the name twice ("Vanillite / Vanillite"), shows no types, and nothing marks which boxed Pokémon are of my type, so in a mono-type game Kecleon looks the same as my Ice catches. Change: replace the duplicate species line (when there is no nickname) with type badges, grey out off-type icons in the box, and restyle the grey panel and leaf wallpaper to the white-card, Ice-colour look.
- **4:23 PetalburgCity_Mart**: Mart buy list: it doesn't match the game's white-card style (peach/yellow striped rows, green frame, plain box for the description instead of white cards with my ICE colour), and it doesn't show how many of the highlighted item I already hold. Restyle it as a white card with a type-colour cursor bar and add an "In bag: N" line by the description.
- **5:22 FortreeCity_Gym**: PokéNav Hoenn Map (full view): the map marks towns only as red and blue dots with no legend and shows just the name under the player, with nothing about where the next story step or Gym is. Add a marker for the current quest target (from the "Next" line) and show a small card with the Gym/Badge status for the hovered town.
- **5:37 Route120**: Pokédex INFO page (seen for Glalie): the 'Weak to: Fightingx4 Steelx4 Ground Rock Water Grass' text is tiny, run together and squeezed between the sprite and the description box. Show weaknesses as coloured type badges with a separate 'x4' tag, in their own card.
- **7:38 MossdeepCity_Gym**: Trainer card: clean and readable, but it never shows the one thing that defines the run, your monotype, and the badges are small grey outlines with no names, so you can't tell which gym is which or that the 8th is still to come (the empty slot's "8" is nearly invisible). Add an "ICE" type chip in the type's colour beside the name and draw earned badges in that colour with a darker slot number for the missing one.

## Lost, and asked for help (10)

### electric-average-1-sonnet (7 badges, playing)
- **2:22 Route110**: Lt. Surge said a guardian Rotom appeared on Route 110 as my trial, but I can't find it on the route and the quest log only mentions Team Magma north of Mauville.
- **8:21 SootopolisCity_PokemonCenter_1F**: "Next" says to pass the THREE TRIALS first, but I don't know what they are or where they are.
- **8:28 MauvilleCity_PokemonCenter_1F**: I passed the New Mauville trial (Eelektross); the game doesn't say where the other two trials are.

### grass-average-1-sonnet (7 badges, playing)
- **7:54 SootopolisCity_PokemonCenter_1F**: The quest log says "Pass the THREE TRIALS first" but nothing tells me what or where the Three Trials are (Wallace, Steven and the mentor don't mention them).
- **8:14 SootopolisCity_PokemonCenter_1F**: "Pass the THREE TRIALS first" - the quest log doesn't say where the three trials are.
- **8:20 Route119**: One trial done (guardian Venusaur); the quest log still doesn't say where the other two trials are.
- **8:22 Route120**: Two trials done; the quest log doesn't say where the third one is.

### grass-average-2-sonnet (7 badges, playing)
- **8:19 SkyPillar_Top**: "Pass the THREE TRIALS first": I don't know what or where the three trials are; the Sky Pillar top is empty.
- **8:32 PetalburgWoods**: Beat the Breloom guardian in Petalburg Woods; where is the second trial?
- **8:36 Route119**: Beat the Venusaur guardian on Route 119; where is the third trial?

