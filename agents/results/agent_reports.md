# Agent reports, Dec 26 10:51

Unchecked claims by the agents unless a ticket says otherwise.

## Bugs (1)

### ice-average-1-r3x54 (2 badges, playing)
- **0:35 RustboroCity_PokemonCenter_1F**: When Swinub learned Ice Fang and Mud Shot from TMs in the Rustboro Mart, the "learned over" messages printed twice each, and a stray line "Swinub did not learn Ice Shard." appeared during the Route 116 walk after the Pokémon Center, which makes no sense (no Ice Shard was offered).

## Issues (3)

### ice-average-0-r3x54 (2 badges, playing)
- **1:26 DewfordTown_Gym**: Mr. Briney in his Route 104 house walks about constantly, so go("MR. BRINEY") and interact kept missing him and the player wandered around the room for several calls; the name lookup does not find him and only the kind "expert" worked. Making him stand still while talking, or letting go() find him by name, would save a lot of steps.

### ice-average-1-r3x54 (2 badges, playing)
- **1:01 RustboroCity_PokemonCenter_1F**: Caught a wild Drowzee with a Poke Ball and it was sent straight to the PC because it is not Ice type. A ball is spent on a Pokémon that can never join the team; it would help if the game said before the throw that a non-Ice catch goes to the PC, or the ball was not wasted.
- **1:19 DewfordTown_Gym**: On Route 104 by the sea, Mr. Briney is shown in the look list only as "expert m" inside his cottage, and the boat at Route104 (12,54) doesn't respond to interact from any tile I tried, so finding him needs guessing. A name or a clearer marker would help.

## Ideas (0)

## Reviews (6)

### ice-average-0-r3x54 (2 badges, playing)
- **0:44 RustboroCity_Gym**: 6/10. The first stretch was fun to plan around a type, and Snover's Grass/Ice typing gave a real choice, but the ICE-only team felt weak against Roxanne: Snorunt went down to one Rock Throw and Cubchoo was nearly finished by one too. Grinding on Route 104 was slow (3-4 wild battles per heal, each Pokémon fainting), so getting from L11 to L14 took a lot of walking and healing. The Exp. Share made levelling easier and the team did come back to beat Roxanne once they were a few levels up. Team felt powerful only once they were ahead of the gym's levels; the bosses are tuned to make ICE feel like it needs grinding.
- **1:26 DewfordTown_Gym**: 8/10 for the Stone and Knuckle badges so far: the ice-only rule makes each gym a real choice of which Pokémon to raise, and Roxanne and Brawly both felt beatable with a team around L14-19. Brawly's gym trainers (Mienfoo, Crabrawler, Meditite, Makuhita, Machop) hit hard enough that a Snover fainted and I had to heal mid-gym, so the gym stretch is a little long. Briney's boat ride and the Devon letter felt like a nice bit of story. Ice being neutral against Fighting made Brawly the first gym where my team felt like it was working against the type chart rather than with it.

### ice-average-1-r3x54 (2 badges, playing)
- **0:28 RustboroCity_Gym**: 6/10. Roxanne's gym fight was tense: my only Pokémon, Swinub Lv13, dropped to 3 HP against a Nosepass Lv14 that kept Rock Throwing, and it took two Potions to win. Icy Wind landing a critical and Powder Snow finishing were satisfying. With a single Pokémon the early game feels fragile, and the trainers before the gym gave little reason to catch more. The Ice/Ground Swinub looks cute but its move pool is thin (Icy Wind, Mud Slap, Powder Snow, Flail) so I need more catches of the type to feel powerful against bosses.
- **1:19 DewfordTown_Gym**: 8/10 Ice-only monotype with a six-Pokémon team is working well so far: Cubchoo, Snover and Swinub all handle Roxanne and Brawly, and the Ice coverage feels fun to build. Brawly's team (Meditite, Mienfoo, Machop, Makuhita) was low-level and easy, so the gym felt less of a test than the early Rustboro rival fights. The sweep of Dewford's gym trainers healed the party automatically, which was convenient.

### ice-average-2-r3x54 (2 badges, playing)
- **0:41 RustboroCity_Gym**: 6/10. The first gym was a real wall: with only one Lv15 Spheal, Roxanne's Nosepass (Rock Throw does 2x to Ice and about 18 damage) beat me, and the Pokemon Center heal loop plus training on Route 104 took a while. Finding Snover and Cubchoo on Route 104 gave a satisfying team-building moment, and Powder Snow chipping Nosepass down while hail fell was a nice touch. The fight felt tight rather than unfair once I had three Pokemon, but a single-type team that starts with one Pokemon leans heavily on Potions and luck early on.
- **1:10 DewfordTown_PokemonCenter_1F**: 8/10 so far: the Gym leaders are fun and the ICE type feels rewarding against Fighting types, and Brawly went down to my ice team. Trainer fights are fine, but the auto-battle left Sealeo and Cubchoo at 0 HP after a 16-turn win, which felt close and costly for a level 12-15 gym team. The Knuckle Badge explanation is clear and the TM gift is a nice touch. Overall the game feels well paced so far.

## Screens and menus (3)

### ice-average-0-r3x54 (2 badges, playing)
- **0:45 RustboroCity_Mart**: The party picker that opens from the Mart's "?" call says "Choose a POKéMON" with no hint of why, and the fainted label (FNT) is tiny and easy to miss on Snorunt's card, which is the one that matters. Make FNT a bold red bar or a grey card, and show the reason for the picker (e.g. "Pick who to heal" or the shop's purpose) in the top line.

### ice-average-2-r3x54 (2 badges, playing)
- **0:41 RustboroCity_Gym**: QUESTS screen (START, QUESTS). Every entry carries a NEW tag, and 'Next Step' still says to walk by Roxanne's Gym after I had just beaten her, so the log does not say what to do next. Suggest clearing the NEW tag once read and having Next Step name the concrete goal (e.g. 'Go to DEWFORD TOWN via Route 104/Petalburg'); the list text is also cramped in a small box.
- **1:10 DewfordTown_PokemonCenter_1F**: The battle-end messages come quickly after a win; the Fainted list in the auto report reads as if my Pokémon died even though the battle was won. A clearer post-battle summary (HP left, fainted or not) would help.

## Lost, and asked for help (1)

### ice-average-1-r3x54 (2 badges, playing)
- **0:53 RustboroCity_PokemonCenter_1F**: Monotype ICE run: my only Ice/Ground Swinub lost to May's Pawniard (Steel, Metal Claw). Where can I catch Ice-type Pokémon early in this hack (Snorunt, Spheal, Snover, Swinub, etc.) before Dewford?

