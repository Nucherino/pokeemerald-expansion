# Agent reports, Dec 23 07:38

Unchecked claims by the agents unless FINDINGS.md says otherwise.

## Bugs (8)

### dragon-average-1-haiku (2 badges, done)
- **0:14 PetalburgCity**: In Petalburg City, walking west along row y=10 from x=15 keeps snapping the player back to (15,10) with the same 'Hiya! ... GYM sign' text, so Route 104 (the west exit) cannot be reached; go() loops too.
- **0:16 PetalburgCity**: In Petalburg City, walking west from the Pokémon Center area toward Route 104 keeps snapping the player back to (15,10) with the same gym-sign text ("Hiya! Are you maybe… A rookie TRAINER?"). Steps west from x=15 stop around x=9-10 and reappear at (15,10); go(Rustboro City) also loops to this spot. Possibly a scripted tutorial NPC/sign forces the player back.
- **0:42 Route104**: On Route 104 the battle screen showed a wild GOOMY, but catch(pokemon="") reported "MARILL Lv7: caught" and the Marill is not in the party; Goomy (pure Dragon, my type) was not caught. Possibly the wrong target or the catch went to the PC.

### fire-average-0-high (3 badges, playing)
- **0:43 PetalburgCity**: Petalburg City: any walk through the area around the gym sign (tiles ~13-15, 9-12) snaps the player back to (15,10) and replays the gym-sign guide text ("Hiya! Are you maybe… A rookie TRAINER?"), so Route 104 and Rustboro can't be reached on foot; go() loops on it. Walking into the gym via the door at (15,8) and then back out still pulls the player to the gym-entrance tile.

### grass-average-0-high (3 badges, playing)
- **0:06 OldaleTown**: Oldale Town: the Maniac at the west edge (just north of Route 101 entrance) sketching footprints keeps blocking the way to Route 102. Every step onto the Route 102 exit tile triggers 'Please don't come in here' and sends me back to (1,10); waiting and talking did not release him.

### normal-average-0-high (3 badges, playing)
- **2:31 Route104**: lead(pokemon=1) returned 'Give a party number from 2 to 6' when Munchlax was already lead (slot 1); lead(3) worked earlier. Setting slot 1 seems rejected, and the error text is misleading.

### water-average-0-high (3 badges, playing)
- **0:08 OldaleTown**: In Oldale Town, the maniac at the west edge (about 1,11) who is sketching footprints blocks the only exit to Route 102. Every step left gives his 'Please don't come in here... wait until I finish sketching' line and I stay put; waiting, talking to him again and repeated steps did not move him or open the way.
- **0:25 PetalburgCity**: In PetalburgCity, walking west from about x=9 (rows y=10 and y=13) toward Route 104 always triggers a scripted message ("Hiya! Are you maybe a rookie TRAINER... PETALBURG CITY's GYM") and the player is pushed back to (15,10). Route 104 can't be reached this way; the path to it is blocked by this loop.

## Issues (10)

### dragon-average-1-haiku (2 badges, done)
- **0:20 PetalburgCity_Gym**: The west road from Petalburg City to Route 104 and Rustboro is blocked by an invisible trigger around x=8 that pushes the player back to the spot by the Pokémon Center with the gym-sign text. Nothing says so; the fix was to enter the Petalburg Gym and watch Wally's catch tutorial first. The game should hint at that (or let the player pass).
- **0:54 RustboroCity_PokemonCenter_1F**: Monotype Dragon is hard early: Roxanne's rock/ground/grass team resists or neutralises Dragon moves, so only Bagon's Ember and Noibat's Gust help; the Dragon pool needs more early options (e.g. Goomy catch/Dragon coverage) or a boost.
- **1:35 RustboroCity_PokemonCenter_1F**: Roxanne's Lileep spams Confuse Ray; a Dragon-only team has no cure beyond Pokemon Center trips, and confusion self-hits keep killing Bagon. Grinding wild Route 104 at these levels is slow (heal every 1-3 fights).

### dragon-average-1-sonnet (2 badges, done)
- **2:10 DewfordTown_Gym**: Granite Cave 1F: wild Abra, Makuhita and Druddigon stay in view around x16-26, y3-5, but walking to them repeatedly fails (only 1 battle from several tries, automated walking went in circles). They may be spawning on tiles that are hard or impossible to reach from the player's level.

### fire-average-0-high (3 badges, playing)
- **2:21 DewfordTown_PokemonCenter_1F**: Brawly's Hawlucha (L18, Hone Claws) and Meditite's Rock Tomb hit Fire types 2x and one-shot a L24 Charmeleon at 28 HP and a 48 HP Vulpix; the Gym is very hard for an all-Fire team at L19-24 with no Water/Ground counter. Litleo listed as FIRE/NORMAL, so Fighting moves hit it super effectively, which contradicts the monotype.
- **2:32 DewfordTown_PokemonCenter_1F**: TM44 (Bulk Up) says "not compatible" for all five of my fire-type party members, though it is a normal TM in the bag. It is not clear which Pokémon can learn it, so the TM looks useless in this run.

### grass-average-0-high (3 badges, playing)
- **1:02 RustboroCity_PokemonCenter_1F**: Mentor ERIKA in the Rustboro Pokémon Center gives TM19 Thief "to evens the odds" against Roxanne's rock team, but Chikorita (Grass) can't learn it, so the gift is useless for this run. A Grass-appropriate TM (or a choice of TM) would fit the monotype premise better.
- **3:47 MauvilleCity_PokemonCenter_1F**: Wally (Mauville, Gym door): Sinistcha L19 wiped a L27 Bayleef and a L26 Gloom each in one Hex, and a L21 Shroomish in one Giga Drain, after Calm Mind. As a pure grass monotype there is no clean answer to Grass/Ghost (grass moves resist, Leech Seed and Stun Spore do nothing to grass). The Sinistcha feels far stronger than its level; a rival battle at this point may need a softer team or a warning.
- **4:24 MauvilleCity_Gym**: go(to='MauvilleCity_Gym') walked through the gym trainers at 0 HP on Gloom and left it fainted, after I had just healed at the Pokémon Center; the heal should be checked before entering trainer rows.

### normal-average-0-high (3 badges, playing)
- **4:13 MauvilleCity_PokemonCenter_1F**: Catch tool reported 15 Balls thrown on a wild Oinkologne at 42% HP without a capture, yet the bag still showed 14 Poke Balls afterwards, so either the count or the throw is off; the Oinkologne then fainted to my attack. Also the wild Oinkologne used Dig in a plain route battle, which seemed fine. Please check the catch result reporting.

## Ideas (0)

## Reviews (16)

### dragon-average-1-haiku (2 badges, done)
- **1:46 RustboroCity_Gym**: Score 3/5. Winning Roxanne took many tries: her Lileep's Confuse Ray and Acid kept confusing my Goomy into hurting itself, and Ancient Power hit Noibat for super-effective damage. The Dragon type is fun to raise, but it's thin early: Rock and Ground foes resist much of my normal/fire coverage, so I had to rely on Dragon Breath. Retraining on Route 104 was slow but worked, and the badge felt earned.
- **3:11 DewfordTown_Gym**: Score 3/5. Fun: Noibat's Flying moves were great vs Brawly's Fighting team, and Exp Share spread levels well. Dragged: Brawly took three attempts, and wild grinding on Route 104 was slow and tedious for a monotype team. Confusing: little said about which of my Pokémon resist Fighting. Dragon monotype felt fine, but the mid-game is thin on Dragon-friendly options.

### dragon-average-1-sonnet (2 badges, done)
- **1:07 RustboroCity_Gym**: Score 3/5. Catching a small Dragon team early (Noibat, Goomy, Dracovish) was fun, and Roxanne's line about having no chapter on an all-Dragon team was a nice touch. The drag was grinding after losing to her at Lv 8-12: Route 116 training stopped every few fights for a walk back to heal, because the team is frail and early moves are weak; once at Lv 12-16 with Water moves, she fell without trouble.
- **2:10 DewfordTown_Gym**: 3/5. Brawly was a tense, good fight: I lost my first try, then won with only Druddigon standing and Noibat's Flying moves doing the heavy lifting, though Fake Out from two of his four felt grating. Dragons are thin early on (Noibat carries, Goomy, Bagon and Druddigon hit softly), and grinding in Granite Cave dragged.

### fire-average-0-high (3 badges, playing)
- **1:38 RustboroCity_Gym**: Score 3/5. Fun to beat Roxanne with a single fire starter, and Dragon Breath carried the fight since Fire is so weak to Rock; the gym felt like a real puzzle. Dragged: the first Rustboro attempts were lost to wild Growlithe/Marill and to a lone Charmeleon, and the train tool keeps stopping at half HP, so I spent many trips to the Pokémon Center just to level up. Route 104 wild Pokémon (L13) became useless for training by L21, and the wild Vulpix fainted to Scratch before I could catch it, so fire-type catches are sparse. The fire monotype feels thin early: Dragon Breath is the only non-Fire answer I had, so a second Fire/Dragon option or an earlier Fire-type catch in Rock gyms would help.
- **2:32 DewfordTown_Gym**: Score 3/5. Fun in spots: Charmeleon's Aerial Ace is a real weapon against Brawly's Fighting team, and the Knuckle Badge fight came down to a close, satisfying tactical turn. Dragged: Brawly took three attempts and a lot of grinding, and Hawlucha's Rock Tomb plus Hone Claws sweeps felt punishing for a fire-only team with no fire resistance to rock. Wild Granite Cave encounters (Braixen, Klawf, Litleo) were a good source of XP and team variety. Confusing: Makuhita's Bulk Up and Super Potion mid-fight made Brawly feel like a stat-stacking wall with no warning. The fire monotype feels good with Aerial Ace, Flame Wheel and Psybeam, but Rock and Fighting coverage makes the early gyms a grind.
- **3:14 MauvilleCity_Gym**: Wattson's gym was fun: the rigged doors were a nice puzzle idea and the Wally story scene before it felt warm. Electric leaders are easy for an all-Fire team, which made the fight a bit of a relief after Brawly. The gym trainers near the entrance hit hard enough that I had to heal before reaching Wattson, which felt fair. Overall the pace is good; the Fire-only team is carrying well so far.

### grass-average-0-high (3 badges, playing)
- **1:06 RustboroCity_Gym**: Score 3. Fun to win the Stone Badge with a grass starter against rock types, since Razor Leaf and Magical Leaf hit hard. The early game dragged: Route 102 was blocked by the footprint Maniac, I lost twice to the rival MAY and once to a wild Electrike, and the Oldale Mart had no Poke Balls. Going into the gym I only had one Pokémon and Potions, so Rock Throw wore me down to 6 HP and I had to heal in battle. A second party member would have made the first stretch much less punishing.
- **3:09 DewfordTown_Gym**: Brawly was beatable with a grass-only team once I was around L25 and had a few mons: the Fighting-type gym is fair as long as you return with enough levels. Grinding on Route 104 and 102 for a few grass types felt a little slow, but it gave a satisfying sense of building a team around one type. The second badge fight itself was a clear, readable challenge.
- **4:24 MauvilleCity_Gym**: Mauville Gym: Wattson's door-trap puzzle is a nice touch, and his Chinchou/Emolga/Electrike/Manectric team is fine for grass. The Wally rematch was a real fight: his Roserade and Skiddo punished a team with no Poison/Fire answers, and Acid and Clear Smog from Foongus carried it. Grinding on Route 110 was slow and felt repetitive, and a team of grass types has almost no good coverage against Grass/Poison or Electric-type gyms. Auto battle worked but left most of the party fainted at the end of a 26-turn fight.

### normal-average-0-high (3 badges, playing)
- **1:31 RustboroCity_PokemonCenter_1F**: First badge (Roxanne) came after a rematch at L16-18 in a monotype-normal run; the rock gym felt hard because all Normal moves are weak vs rock and bug, and the auto battle took 29 turns with several party members fainting. Clear enough signposting that Normal is a disadvantage here, though it made me grind a lot. The Pokemon Center heal and Route 116 training loop worked well.
- **2:35 DewfordTown_Gym**: Score: 3 out of 5. The Brawly fight was fun once I played it by hand: Swellow's Flying moves wiped his whole Fighting team, so the type chart gave a clear payoff. The auto battle lost twice because it did not pick the super-effective moves, so the gym felt unwinnable until I stepped in. Training was tedious: the train tool stops after one or two battles whenever the lead drops low, which meant many heal trips to Petalburg. As a Normal-only player I had to lean hard on the Fairy and Flying moves I got from evolution and TMs, which felt like the only route to a gym win. The Taillow to Swellow and Whismur to Loudred evolutions landed nicely.
- **3:48 MauvilleCity_Gym**: Score 4/5. Fun: the Normal-only monotype makes each gym feel like a puzzle (Brawly fell to Flying, Wattson to Snorlax's Normal/Fighting coverage), and the rigged-door gym joke was charming. Dragged: the first Brawly attempts were lost in auto with a team that had no type answers, and the route trainers are sparse until Mauville. Confusing: `go` walked me through the whole Mauville gym and fought trainers, knocking Loudred out, without warning. Team: the type felt satisfying; Swellow was great early, but Electric hits Flying hard, so I rely on Snorlax, Dubwool and Lopunny for Wattson's team.

### water-average-0-high (3 badges, playing)
- **1:30 RustboroCity_Gym**: Water-only run so far is fun: Route 102 hands out Poliwag, Psyduck and Lotad quickly, and training there levels the team fast. Roxanne fell in one auto battle, which felt easy but fair for a first badge. Good: the Pokemon Center and Mart are close together, so healing is cheap. Irritation: trainer Gina refuses to battle a lone Pokemon, which is a nice touch but blocks the early route until you catch a second one.
- **2:42 DewfordTown_Gym**: Score 4/5. Fun to ride a single-type water team through Rustboro and Dewford; Roxanne and Brawly were fair fights once levels were up, and Zen Headbutt on Psyduck was a clear answer to the Fighting types. Dragging parts: the back-and-forth between Rustboro, Route 104 and Dewford needed Surf and rock smashing to reach, so the first stretch felt like waiting for field moves. Confusing: after losing to Brawly, the game put me on Route 116 with no clear note why, though healing and the boat worked. Team felt strong: water types with Psychic coverage from Psyduck and Exp. Share kept everyone close in level.
- **3:21 MauvilleCity_Gym**: Wattson's gym was fun: the trainers before him (Vivian, Kirk, Ben, Angelo) were a fair warm-up, and his Joltik/Charjabug/Electrike/Manectric fight was a real test that a water-only team could win by just grinding up a few levels. The rigged doors he brags about were a nice touch, though I walked past them without really noticing a puzzle. Mauville felt like a good stop; Wally's story battle right before the gym came at a reasonable moment.

## Lost, and asked for help (34)

### dragon-average-1-haiku (2 badges, done)
- **0:06 OldaleTown**: In Oldale Town a maniac stands at the west exit to Route 102 and sketches footprints; go keeps looping and I cannot get past. Where does the story go next?
- **0:19 PetalburgCity**: In Petalburg City, every walk west past x=8 on row y=10 (toward Route 104 and Rustboro) is pushed back to (15,10) with the gym-guide text; what must I do to get to Rustboro?
- **1:50 Route104_MrBrineysHouse**: After Roxanne's Stone Badge in Rustboro, the road to Dewford (Brawly) is closed; Mr. Briney's house on Route 104 is empty and Route 109 is blocked. How does the story get me to Dewford?

### fire-average-0-high (3 badges, playing)
- **0:06 OldaleTown**: In Oldale Town a maniac stands at the west exit to Route 102 and keeps saying 'Wait until I finish sketching the footprints', so Route 102 and the way to Petalburg and Rustboro never opens.
- **0:20 PetalburgCity**: In Petalburg City, every step near the gym sign (around 13-15,9-12) snaps the player back to tile (15,10) and repeats the gym-sign guide text, so Route 104 and Rustboro can't be reached on foot.
- **1:39 Route104_MrBrineysHouse**: Mr. Briney's boat to Dewford Town: the road is closed, and Briney is not in his house on Route 104. Where does the boat ride start now?
- **2:49 Route110**: Route 110 north toward Mauville is blocked: four Team Aqua grunts stand in the 4-wide corridor at (7-10,83) after their fights, and they say they can't talk about their activities. Is there a story step that moves them, or another way into Mauville City?
- **3:26 FieryPath**: How do I walk from Route 112 to Lavaridge Town (Flannery's gym); go keeps saying it is going round in a loop from Route 112 and Fiery Path.
- **3:37 FieryPath**: How do I get from Route 112 to Lavaridge Town on foot? The route planner says there is no way from Route 112 (ledges around 10-18, 43-50) to the west side; Fiery Path only loops back to Route 112; Lavaridge is not yet visited so I cannot fly there.
- **4:22 MtChimney_CableCarStation**: Route to Lavaridge Gym is blocked on the Mt Chimney cable car side: go says the way loops, and the beauty at the corridor (6,6) only offers the cable car; Lavaridge is not reachable from Route 112 by walking as the map shows.

### grass-average-0-high (3 badges, playing)
- **0:09 OldaleTown**: The Oldale Town footprint Maniac blocks the Route 102 entrance; stepping onto the exit tile triggers his 'Please don't come in here' and pushes me back, even after waiting.
- **0:19 OldaleTown**: In Oldale Town, the footprint maniac stands at the west entrance to Route 102 saying 'Wait until I finish sketching', and talking or walking into him does not move him, so Rustboro and Petalburg are unreachable.
- **0:44 OldaleTown**: Oldale maniac sketching footprints blocks the Route 102 entrance (exit left of Oldale) and never finishes or moves, and Cut (needed for Route 110) needs Badge 1 which is in Rustboro past Route 102; how do I get past him?
- **0:56 PetalburgCity**: In Petalburg City, walking west toward Route 104 keeps being pushed back to (15,10) by a gym-guide 'Hiya rookie trainer' message at about x=8; the road to Rustboro is not reachable.
- **1:14 Route104_MrBrineysHouse**: How do I get from Route 104 or Rustboro to Dewford Town (Brawly's gym) without Surf: where is Mr. Briney's boat and what story event unlocks it?
- **3:11 Route116**: How do I reach Mauville City (Wattson's gym) from here (Route 116, 2 badges)? go says the road needs a field move (Rock Smash or Surf) that I do not have.
- **3:22 Route110_SeasideCyclingRoadSouthEntrance**: Mauville is blocked by Seaside Cycling Road on Route 110 (the employee says you need a BIKE). Where do you get a bicycle, or is there another walking road to Mauville?

### normal-average-0-high (3 badges, playing)
- **0:07 OldaleTown**: A maniac in Oldale Town (at the west exit toward Route 102) keeps saying he is sketching rare Pokemon footprints and blocks the way to Route 102 and Petalburg; walking left just repeats his line, so Rustboro cannot be reached.
- **0:17 PetalburgCity**: Walking west out of Petalburg City toward Route 104 (and so to Rustboro) is blocked: stepping onto x=8 on row y=10 or 11 always moves the player back to (15,10) with the Petalburg gym guide's 'Hiya! Are you a rookie TRAINER' text; unclear what story flag or gym is required.
- **1:36 PetalburgCity_Gym**: How do I get from Rustboro/Petalburg to Dewford Town (Brawly's gym) before I have Surf? Mr. Briney's house on Route 104 was empty when I visited.
- **2:35 DewfordTown_PokemonCenter_1F**: After Brawly (2 badges), the road to Mauville City (Wattson's gym) is closed: go says Mauville, Route 117, Verdanturf and Slateport all need a field move. How is Mauville reached at this point?
- **3:12 DewfordTown**: Mauville is unreachable from Dewford and Route 104: the road to Slateport/Mauville needs Surf, and Mr. Briney's boat keeps taking me back to Dewford instead of Route 109. Where does the story send me with the LETTER and the package?
- **3:20 Route110_SeasideCyclingRoadSouthEntrance**: Route 110 north toward Mauville City seems blocked for the walker (go says 'going round in a loop'); not sure whether the Seaside Cycling Road needs a bike or whether another path exists.
- **4:33 Route112**: Route 112 west exit to Lavaridge Town: the tool says no route to LavaridgeTown or Jagged Pass; the left area at x 0-9, y 46-53 seems walled off by one-way ledges on Route 112 at x=10. How do I reach Lavaridge?

### water-average-0-high (3 badges, playing)
- **0:08 OldaleTown**: In Oldale Town a maniac sketching footprints stands at the west exit to Route 102 and blocks the only way to Petalburg and Rustboro; every step left re-triggers his 'wait until I finish sketching' line and he never moves.
- **0:23 PetalburgCity**: Walking west from Petalburg City toward Route 104 (Rustboro road): stepping onto x=8 on rows 10-11 triggers a 'Hiya! Are you a rookie TRAINER?' gym-guide-style message from an NPC (boy 2 near (5,11)), and the player is teleported back to (15,10) each time. Route 104 and Rustboro are unreachable.
- **0:26 PetalburgCity**: In Petalburg City, every step west toward Route 104 (and the path to Rustboro) sends me back to (15,10) with a 'Hiya! rookie TRAINER... PETALBURG CITY's GYM' message; the quest says go to Rustboro for Roxanne.
- **1:49 RustboroCity**: Route to Dewford Town (Brawly's gym) after Stone Badge: go to Dewford/Route105 gives up after 60 legs in Rustboro; not sure if Surf is needed and how to get it.
- **1:58 PetalburgCity_Gym**: With 1 badge (Cut), every route onward (Dewford, Slateport, Mauville, Lavaridge) says it needs Surf or Rock Smash, and Mr. Briney's boat is not on the Route 104 beach. How do I get past Route 104 / reach Dewford?
- **2:43 Route104**: From Dewford/Route 104 with 2 badges, every road to Mauville City (Route 117, Route 110, Slateport, Route 109) says a field move is needed; which way is open to Wattson's gym?
- **2:51 SlateportCity**: Route to Mauville City from Slateport is blocked; go() says going round in a loop at Route110 Seaside Cycling Road south entrance. Do I need a Bicycle or another badge?
- **2:54 SlateportCity**: Capt. Stern cannot be found in Slateport after delivering Devon goods; the Devon goods key item vanished. Where is Stern now?
- **3:33 Route112**: On Route 112 the way left to Lavaridge Town is blocked from the Fiery Path side: the go tool says no way on foot; which way leads to Lavaridge and what is needed?
- **4:09 Route112**: Route 112 west side: go to LavaridgeTown keeps looping back; the path to Lavaridge (exit left of Route112 near Jagged Pass doors) seems closed by one-way ledges. How do I reach Lavaridge for Flannery's gym?

