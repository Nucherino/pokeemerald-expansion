# Agent reports, Dec 23 06:56

Unchecked claims by the agents unless FINDINGS.md says otherwise.

## Bugs (5)

### dragon-average-1-haiku (2 badges, done)
- **0:14 PetalburgCity**: In Petalburg City, walking west along row y=10 from x=15 keeps snapping the player back to (15,10) with the same 'Hiya! ... GYM sign' text, so Route 104 (the west exit) cannot be reached; go() loops too.
- **0:16 PetalburgCity**: In Petalburg City, walking west from the Pokémon Center area toward Route 104 keeps snapping the player back to (15,10) with the same gym-sign text ("Hiya! Are you maybe… A rookie TRAINER?"). Steps west from x=15 stop around x=9-10 and reappear at (15,10); go(Rustboro City) also loops to this spot. Possibly a scripted tutorial NPC/sign forces the player back.
- **0:42 Route104**: On Route 104 the battle screen showed a wild GOOMY, but catch(pokemon="") reported "MARILL Lv7: caught" and the Marill is not in the party; Goomy (pure Dragon, my type) was not caught. Possibly the wrong target or the catch went to the PC.

### grass-average-0-high (0 badges, playing)
- **0:06 OldaleTown**: Oldale Town: the Maniac at the west edge (just north of Route 101 entrance) sketching footprints keeps blocking the way to Route 102. Every step onto the Route 102 exit tile triggers 'Please don't come in here' and sends me back to (1,10); waiting and talking did not release him.

### water-average-0-high (0 badges, playing)
- **0:08 OldaleTown**: In Oldale Town, the maniac at the west edge (about 1,11) who is sketching footprints blocks the only exit to Route 102. Every step left gives his 'Please don't come in here... wait until I finish sketching' line and I stay put; waiting, talking to him again and repeated steps did not move him or open the way.

## Issues (4)

### dragon-average-1-haiku (2 badges, done)
- **0:20 PetalburgCity_Gym**: The west road from Petalburg City to Route 104 and Rustboro is blocked by an invisible trigger around x=8 that pushes the player back to the spot by the Pokémon Center with the gym-sign text. Nothing says so; the fix was to enter the Petalburg Gym and watch Wally's catch tutorial first. The game should hint at that (or let the player pass).
- **0:54 RustboroCity_PokemonCenter_1F**: Monotype Dragon is hard early: Roxanne's rock/ground/grass team resists or neutralises Dragon moves, so only Bagon's Ember and Noibat's Gust help; the Dragon pool needs more early options (e.g. Goomy catch/Dragon coverage) or a boost.
- **1:35 RustboroCity_PokemonCenter_1F**: Roxanne's Lileep spams Confuse Ray; a Dragon-only team has no cure beyond Pokemon Center trips, and confusion self-hits keep killing Bagon. Grinding wild Route 104 at these levels is slow (heal every 1-3 fights).

### dragon-average-1-sonnet (2 badges, done)
- **2:10 DewfordTown_Gym**: Granite Cave 1F: wild Abra, Makuhita and Druddigon stay in view around x16-26, y3-5, but walking to them repeatedly fails (only 1 battle from several tries, automated walking went in circles). They may be spawning on tiles that are hard or impossible to reach from the player's level.

## Ideas (0)

## Reviews (4)

### dragon-average-1-haiku (2 badges, done)
- **1:46 RustboroCity_Gym**: Score 3/5. Winning Roxanne took many tries: her Lileep's Confuse Ray and Acid kept confusing my Goomy into hurting itself, and Ancient Power hit Noibat for super-effective damage. The Dragon type is fun to raise, but it's thin early: Rock and Ground foes resist much of my normal/fire coverage, so I had to rely on Dragon Breath. Retraining on Route 104 was slow but worked, and the badge felt earned.
- **3:11 DewfordTown_Gym**: Score 3/5. Fun: Noibat's Flying moves were great vs Brawly's Fighting team, and Exp Share spread levels well. Dragged: Brawly took three attempts, and wild grinding on Route 104 was slow and tedious for a monotype team. Confusing: little said about which of my Pokémon resist Fighting. Dragon monotype felt fine, but the mid-game is thin on Dragon-friendly options.

### dragon-average-1-sonnet (2 badges, done)
- **1:07 RustboroCity_Gym**: Score 3/5. Catching a small Dragon team early (Noibat, Goomy, Dracovish) was fun, and Roxanne's line about having no chapter on an all-Dragon team was a nice touch. The drag was grinding after losing to her at Lv 8-12: Route 116 training stopped every few fights for a walk back to heal, because the team is frail and early moves are weak; once at Lv 12-16 with Water moves, she fell without trouble.
- **2:10 DewfordTown_Gym**: 3/5. Brawly was a tense, good fight: I lost my first try, then won with only Druddigon standing and Noibat's Flying moves doing the heavy lifting, though Fake Out from two of his four felt grating. Dragons are thin early on (Noibat carries, Goomy, Bagon and Druddigon hit softly), and grinding in Granite Cave dragged.

## Lost, and asked for help (10)

### dragon-average-1-haiku (2 badges, done)
- **0:06 OldaleTown**: In Oldale Town a maniac stands at the west exit to Route 102 and sketches footprints; go keeps looping and I cannot get past. Where does the story go next?
- **0:19 PetalburgCity**: In Petalburg City, every walk west past x=8 on row y=10 (toward Route 104 and Rustboro) is pushed back to (15,10) with the gym-guide text; what must I do to get to Rustboro?
- **1:50 Route104_MrBrineysHouse**: After Roxanne's Stone Badge in Rustboro, the road to Dewford (Brawly) is closed; Mr. Briney's house on Route 104 is empty and Route 109 is blocked. How does the story get me to Dewford?

### fire-average-0-high (0 badges, playing)
- **0:06 OldaleTown**: In Oldale Town a maniac stands at the west exit to Route 102 and keeps saying 'Wait until I finish sketching the footprints', so Route 102 and the way to Petalburg and Rustboro never opens.
- **0:20 PetalburgCity**: In Petalburg City, every step near the gym sign (around 13-15,9-12) snaps the player back to tile (15,10) and repeats the gym-sign guide text, so Route 104 and Rustboro can't be reached on foot.

### grass-average-0-high (0 badges, playing)
- **0:09 OldaleTown**: The Oldale Town footprint Maniac blocks the Route 102 entrance; stepping onto the exit tile triggers his 'Please don't come in here' and pushes me back, even after waiting.
- **0:19 OldaleTown**: In Oldale Town, the footprint maniac stands at the west entrance to Route 102 saying 'Wait until I finish sketching', and talking or walking into him does not move him, so Rustboro and Petalburg are unreachable.

### normal-average-0-high (0 badges, playing)
- **0:07 OldaleTown**: A maniac in Oldale Town (at the west exit toward Route 102) keeps saying he is sketching rare Pokemon footprints and blocks the way to Route 102 and Petalburg; walking left just repeats his line, so Rustboro cannot be reached.
- **0:17 PetalburgCity**: Walking west out of Petalburg City toward Route 104 (and so to Rustboro) is blocked: stepping onto x=8 on row y=10 or 11 always moves the player back to (15,10) with the Petalburg gym guide's 'Hiya! Are you a rookie TRAINER' text; unclear what story flag or gym is required.

### water-average-0-high (0 badges, playing)
- **0:08 OldaleTown**: In Oldale Town a maniac sketching footprints stands at the west exit to Route 102 and blocks the only way to Petalburg and Rustboro; every step left re-triggers his 'wait until I finish sketching' line and he never moves.

