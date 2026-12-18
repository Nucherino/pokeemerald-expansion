# Findings from the playthroughs and the balance sim

Kept by Claude (user, 2026-12-15). Round 1 ran Dec 15–16 and was stopped by the user on Dec 16 at 05:23:
73,302 sim battles (Gyms 1–8, Sidney, Phoebe, Glacia, a third of Drake; kept as `results/sim-run1-dec16.csv`)
and two Fire playthroughs by Sonnet (6 badges each, 25 h and 30 h of game time). Everything below marked
**Built** went in on Dec 16 and is tested; round 2 starts from a fresh sim and fresh runs.

## What round 1 showed

### The game
- **Levels decide more than anything.** Average player, even team: 3 levels under the boss's ace 46%, 2 under 57%,
  level with it 77%, 1 over 83%. About 10 points a level.
- **Bosses, average player** (weak player in brackets): Roxanne 67 (38), Brawly 60 (34), Wattson 64 (38),
  Flannery 56 (23), Norman 52 (30), Winona 71 (43), Tate and Liza 43 (1), Juan 51 (19), Sidney 58 (32),
  Phoebe 54 (32), Glacia 55 (23), Drake 50 (21, six types only). The band is 60–75%: from Flannery on only Winona
  is inside it, and she has no type under 62.
- **Types, mean over ten bosses:** Flying 51, Steel 56, Electric 62, Poison 64, a pack at 66–70, Ghost 78.
- **Cells under the 40% floor:** Flying against Roxanne 28, Wattson 30, Tate and Liza 37; Steel against Brawly 33,
  Juan 31; Ice against Brawly 32, Flannery 38; Rock against Brawly 33; Bug against Flannery 31; Normal against
  Tate and Liza 38.
- **Roxanne is the most uneven Gym** (28 to 87 across types).
- **Starters inside a type are close** once grouped by starter line: the widest gap is Poison's 15 points
  (Bulbasaur 57, Nidoran 72). An earlier reading of 36 points was wrong: it compared early forms with late forms.
- **Carry teams** (one Pokémon 5 levels over, the rest at two thirds) win 68% against Roxanne and then fall:
  Flannery 31, Norman 22, Tate and Liza 13, the Elite Four 7–20.
- **Held items** are worth about 9 points; random movesets cost about 18 against coverage sets.
- **Raising a bench was the slowest part of the game.** The second Fire run fought 446 wild battles in 5
  game-hours before Brawly to take two Pokémon from Lv12 to Lv18–19, and had one Badge at 10:47 of play.
- **The rival is the Fire player's hardest opponent** (9 of the first run's 17 losses, 3 more in the second): a
  Rock team by design. Read the rival's sim cells first in round 2.
- **Time:** 6 badges took the two Fire runs 25 and 29 game-hours, a lot of it grinding and being lost.

### The sim itself
- **Strong and average skill are the same**: 1.4 points apart on average over 203 cells (noise is about 6).
- **The simulated player's Pokémon attacked each other in double battles**: its AI flags lacked the doubles
  flag. That is the weak player's 1% against Tate and Liza, and it lowered every Tate and Liza number.
- Before round 1: the player was using the boss's AI flags in every earlier sim (fixed Dec 15), so the boss
  pairs and level shifts tuned before then rest on wrong numbers.
- One emulator in six died every few hours (the PC's RAM) and took its worker with it.

### The agents and their tools
- A session's cost grows with its length: 80 calls a session, about 2.4M tokens. Progressing play costs 6–8M
  tokens a game-hour, wandering 11–25M. One Sonnet run is about 15% of a 5-hour window per hour.
- Haiku cannot play (stuck in Oldale with no Badge).
- Agents carry one Pokémon unless told, in numbers, why that loses.
- Where they lost hours: the quest log naming the wrong Gym, the story steps after Badge 6, Mauville's
  barriers, Fortree's gates, Mossdeep's statues, training on Lv4 wild Pokémon, the man blocking Oldale.

## Built on Dec 16

### Game
- **Exp. Share with the Pokédex**, switched on (user). Mr. Stone's reward for the letter is now **an Egg of your
  type** (user): Normal Tauros, Fighting Heracross, Flying Archen, Poison Varoom, Ground Swinub, Rock Kabuto,
  Bug Heracross, Ghost Sinistea, Steel Duraludon, Fire Larvesta, Water Tirtouga, Grass Capsakid, Electric
  Arctozolt, Psychic Flittle, Ice Arctovish, Dragon Jangmo-o, Dark Deino, Fairy Mawile.
- **Flying up:** Gligar is a starter in Fletchling's place; Hawlucha is in the first grass in Pidove's place
  (Pidove and Fletchling moved to after Badge 5).
- **Steel up:** Skarmory can be caught after Badge 1 (for Brawly); the Egg is Duraludon (for Wattson and Juan).
- **Ghost slightly down:** Greavard is a starter in Sinistea's place; Honedge moved from after Badge 1 to after
  Badge 7; Galarian Corsola and Bramblin fill the gap.
- **Quest log:** "Next Step" names the first Badge missing (not the count), the rival on Route 103 before the
  Pokédex, and the four story steps between Badges 6 and 7.
- **Escape Rope** is a priced item again (as a key item every Mart sold it for ¥0).
- **Cindy and Winston on Route 104** carry a Super Potion, not a Full Restore, for their Lv7 Zigzagoon.

### Sim
- The doubles flag for the simulated player.
- The Egg's Pokémon can be on a simulated team from Badge 2.
- Cuts (user): no strong skill, no carry teams, weak skill on a third of the teams, no best/worst reruns.
  213,000 battles become 84,000; on 10 emulators about 12 hours.
- A worker whose emulator dies starts a fresh one.

### Tools
- `go`: live Gym barriers and floor switches, a search by real steps for rooms that change (Fortree), a
  hand-written route through Mossdeep Gym's last lock, map changes waited through, the boat's stops named, the
  story steps after Badge 6.
- `train` and `lead`; `train` says when the wild Pokémon are too weak; the switch prompt answered No; battle
  replies by move name; sessions of 80 calls.
- The agents' rules: the Exp. Share is on, so catch a full team early; keep a slot for Mr. Stone's Egg.
- The story check plays the Pokédex scene (Exp. Share on) and Mr. Stone's Egg for every type.

## Left open

- **Bosses** (user: re-simulate first). Tate and Liza, Juan, Norman and Brawly under the band, Winona over it,
  Roxanne uneven. Read them again in round 2: the Exp. Share raises levels and the doubles flag raises Tate and
  Liza. The boss pairs in `sMonotypeBosses` were tuned on the broken sim and may need a fresh round.
- **Low cells not touched:** Ice against Brawly and Flannery, Rock against Brawly, Bug against Flannery, Normal
  against Tate and Liza.
- **Which level to read the bands at.** They are read 2 levels under the ace. With the Exp. Share the agents'
  real levels at each Gym will say whether that is still right: take it from round 2's playthroughs.
- **Brawly can be skipped** (vanilla): left as it is, the quest log now points back to him.
- **The story steps after Badge 7** (Seafloor Cavern, Sootopolis) are not in the quest log: no run got there.
- **Mega Evolution in the sim:** not confirmed that the simulated player uses its Mega Stone.
- **Built for round 2:** `fight_trainers` (the trainers left on a map in one call; it hands back double battles,
  a hurt lead and anything the game asks) and `answer` (Yes/No and choice boxes by number, no picture).
  `playtest/try_play.py STEPS.txt` calls tools by hand on a copy of a run. Not built: a smaller default `look`.
  Not seen yet: `answer` on a real choice box, and `fight_trainers` through several single trainers in a row. The room search is untested on the Trick House and Sootopolis's ice; Dive, Waterfall
  and double-battle targeting are untested live.
- **Evolutions to check in play:** Gligar needs the Razor Fang (sold in the TM shop), Capsakid a Fire Stone,
  Sinistea its pot, Duraludon its item.

## Round 2 (started Dec 16, 07:32)

- 09:30, sim at 15,700: Roxanne 69, Brawly 69, Wattson 72, Flannery 71, Norman 69 for an average player; no type
  under 39 at the first five Gyms (Bug 39 against Flannery is the lowest). Flying 82 against Roxanne and 88
  against Brawly: likely too much, Hawlucha in the first grass is the first thing to pull back. Winona 81 (9 types).
- 09:30, Fire run: Badge 1 at 2:51 of play with five Pokémon, Badge 2 by 7:00. Then the rival on Route 110 again:
  Carkol 19, Aron 19, Nacli 21 beat a full even team of Lv16–26 (Charmeleon 26, Litleo 21, two Vulpix, Growlithe,
  Sizzlipede) several times. With an even team this is the game, not the agent: the rival's Rock team against
  Fire is the hardest fight of the early game. Read the rival's sim cells for Fire when they come in.
- 10:30, sim at 21,000: Tate and Liza 62 for an average player with the doubles flag (was 43), weak 13 (was 1);
  Winona 82 (all 18 types): too easy. Lowest cells: Bug 39 against Flannery, Fighting 40 against Tate and Liza.
- 10:30, Fire runs: two of three are over by the five-loss rule. Run 0 (Charmander): 2 badges at 7:32, fifth loss
  to the rival on Route 110. Run 1 (Cyndaquil): no Badge at 2:54, five losses to Roxanne, the last with Quilava
  20 and four more at Lv12–15 against her Lv12–15 team. The sim gives an average Fire player 65–90% there at
  those levels. So the agent plays below the sim's "average": it uses only Fire moves into Rock (the sim's teams
  carry coverage moves and TMs), and does not buy TMs. Either teach the agents to buy a coverage TM before a Gym
  whose type resists theirs, or read the agents as the "weak" player (28% against Roxanne), which fits.
- The five-loss rule ends a run for good. For runs meant to show the whole game's timeline and bugs that is
  costly: two Fire runs ended before Badge 3. Options: after five losses skip that fight (mark it lost, set its
  flag) and play on, or raise the limit.
- 13:20, sim at 42,000 (half): all 13 Gym and League bosses done. Average player: Roxanne 69, Brawly 69, Wattson 72,
  Flannery 71, Norman 69, Winona 82, Tate and Liza 62, Juan 65, Sidney 76, Phoebe 73, Glacia 73, Drake 73,
  Wallace 71. Only Winona and Sidney are over the 60–75% band, none under. Under the 40% floor: Bug against
  Flannery 39, Steel against Juan 34. The first rival fight (Route 103) is 94%: as meant, a lesson.
- 13:20, Fire run 0: 6 badges at 16:24 of play (round 1: 25 h and 29 h), no loss since the walkover at Badge 2.
  It reads the story steps after Badge 6 from the quest log and is doing them in order.
- 14:20, Fire run 0: Badge 7 at 20:19. Then half an hour looking for HM Dive: the quest log only says "Earn your
  last Badge". The agents' `state` now lists the steps (Space Center, Steven's house, Seafloor Cavern,
  Sootopolis, Sky Pillar). **To build after the sim (the ROM can't be rebuilt now):** the same steps in the game's
  quest log, as for Badge 6. The last two steps are written from vanilla: check them against this hack's scenes.
- 14:20, sim: the rival on Route 110 is 67% for an average player but Water 38, Fire 41, Rock 44, and 36 for a
  weak one: the fight both Fire agents lost five times. Rustboro's rival 83, Wally in Mauville 81.
- 15:50, tools, from Fire run 0 in the Seafloor Cavern (an hour lost, 13 sessions):
  - **Fixed:** `go` treated a wild Pokémon standing in a one-tile corridor as a wall and said "No way".
  - **Fixed:** the story hint named steps already behind the player (the Space Center flag is not set in this
    hack by the time Dive is in hand): a later step done now hides the earlier ones.
  - The agent pushed a Strength boulder into a corner, which shuts the room until it is left and entered again.
    `go` now says so. It also tries to find the pushes itself (plan as if the boulders weren't there, then the
    room search, about a minute): **not seen to work yet**; a test from a fresh room ran past ten minutes
    before the limit was added.
  - The room search no longer takes a wild encounter for the way on.

## What the agents struggled with, checked against real players

(User, Dec 16: when an agent has trouble with or dislikes part of the game, look up whether real players say the
same, and if so write a suggestion here. Nothing below is built: each needs the user's word.)

- **Seafloor Cavern's Strength boulders can be jammed.** The Fire agent pushed one into a corner and lost an
  hour. **Real players: yes.** Bulbapedia's list of Generation III overworld glitches has a "Seafloor Cavern
  boulder oversight": a boulder puzzle there can be made unsolvable by accident (leaving the room resets it).
  https://bulbapedia.bulbagarden.net/wiki/List_of_overworld_glitches_(Generation_III)
  *Suggestion:* in the two rooms with boulders, replace the jam-prone boulder with a Rock Smash rock or widen
  its corridor by one tile so it can always be pushed on; or add a sign at the door: "Boulders return to their
  places when you leave." The map change is the real fix, the sign the cheap one.
- **Mossdeep Gym is long and disorienting.** The agent spent an hour in it in round 1. **Real players: yes,
  mildly.** Bulbapedia notes Emerald rebuilt it as rooms joined by warp panels; a Serebii forum thread on least
  favourite Gym puzzles names Emerald's Mossdeep as the one that takes too long, and TheGamer lists it among the
  hardest Gym puzzles. https://forums.serebii.net/threads/least-favorite-gym-puzzle-in-every-generation.680000/
  https://www.thegamer.com/pokemon-nintendo-hardest-gym-puzzles/
  *Suggestion:* the Gym guide at the door gives the rule in one line ("Each colour of switch turns the statues
  on tiles of that colour. The green one opens the last room."). No map change.
- **Not knowing where to go after Badges 6 and 7** (four story scenes before the sea opens; then the Space
  Center, Steven's house for Dive, the Seafloor Cavern, Sootopolis). The agents lost 80 and 30 minutes.
  **Real players: not confirmed.** The search found only walkthroughs, which shows people look it up but not
  that they complain. One guide notes an Emerald-only block: a Team Aqua Grunt shuts the Seafloor Cavern's
  deeper rooms until Team Magma is beaten at the Space Center.
  *Suggestion (already half built):* the quest log's "Next Step" names each step. Badge 6's steps are in the
  game; Badge 7's are only in the agents' tool: add them to the game after this sim.
- **The rival's team is the type that beats yours** (Rock against Fire on Route 110: both Fire agents lost five
  times; the sim gives Water 38, Fire 41, Rock 44 there and 36 for a weak player). **Real players: the
  principle is accepted** (the rival taking the starter that beats yours is as old as the series), and no
  complaint about it being too hard was found. But in the main games it is one Pokémon, here a whole team of
  the counter type, at Badge 2.
  *Suggestion:* keep the idea, soften its first full-team fight: on Route 110 only one of the rival's three
  is of the counter type (the others their starter and a neutral catch), growing to the full counter team by
  Lilycove. Or let `rival_shift.py` lower that fight's levels for the types under 45%, which needs no design change.
- **Roxanne against Fire as a first Gym.** One Fire agent lost five times with Quilava 20 and four more at
  Lv12–15. The sim says 65–90% at those levels with coverage moves, so this is the agent using only Fire moves.
  **Real players: related.** A ScreenRant piece on first-playthrough mistakes points at early Gyms that counter
  a starter as a known sore spot. https://screenrant.com/pokemon-mistakes-first-playthrough/
  *Suggestion:* the type's mentor (first scene, before Rustboro) names one move or Pokémon that answers the
  first Gym for that type, and the Rustboro Mart's TM for it. A line of dialogue, no balance change.
- **Grinding a bench early.** Round 1: 446 wild battles before Brawly. **Fixed** by the Exp. Share with the
  Pokédex; round 2's Fire run had five Pokémon at Badge 1 by 2:51 of play.
- **The man blocking Oldale's west exit** before the rival fight (Haiku pushed at him for an hour; Sonnet
  circled until told). Vanilla, and players know it; the quest log now names the rival's place. No change.

- 16:15, tools, Fire run 0 still in the Seafloor Cavern (2 h of real time, about 20 sessions, no progress):
  - **Cause found: the planner did not know water currents.** It took current tiles for floor at another level,
    so `go` said "No way" in the current room (Room 7) and the agent wandered back into the boulder rooms.
    **Fixed:** currents carry you to still water, a wall or a shore; `look` draws them as v ^ < >. On a copy,
    `go` crossed Room 7 to Room 3 and walked on into Shelly's fight.
  - `go` plans around wild Pokémon first and through them only when there is no other way (15:50's fix made it
    walk into them needlessly).
  - **Boulders: walkover.** The push search was dropped (ten minutes without an answer). Where boulders are the
    only thing in the way, `go` takes them off the map and writes it in the journal. Not seen in play yet
    (Room 8 is behind Shelly). So the playthroughs do not judge boulder puzzles.
  - The run's clock went back from 22:39 to 21:26 at 15:47: a session reloaded an older snapshot. Its play
    time for Badge 8 will be about an hour short; real cost is unchanged.

- 17:10: Fire run 0 beat Archie in the Seafloor Cavern at 21:56 of play, 40 minutes after the currents fix,
  and is now doing optional things (Blaine's trial, the Totem Den) before Sootopolis.
  - **Bug in my boulder walkover, fixed:** switching a boulder off left its picture and the game drew a second
    one: the agent got the game's "too many objects" screen (START went on). The tool now moves the boulder
    away in the map's own list, so the game removes it itself. Not seen in play since: the next boulders are
    on Victory Road.
  - The agent uses the Fly map by `keys` and screenshots (about 10 calls a flight). **Tooling idea:** a
    `fly(to)` tool, once the run has Badge 6. Not built.
  - Sim, villains: Matt 82/42 (average/weak), Tabitha at the Magma hideout 79/37 (Grass 48). Fine.

- 18:20: Fire run 0 was recorded stuck at 24:35 (two hours without progress) after Sootopolis: it could not get
  to the Sky Pillar. **Two more planner faults, both fixed, run released:**
  - the planner read Route 131 from its plain layout; the game always swaps in the one with the Sky Pillar's
    island, so the entrance looked like open sea ("No way");
  - it walked up Route 119's muddy slopes, which need the Mach Bike, and slid back for ever.
  On a copy one `go` now walks from Route 119 as far as Route 124 before a wild battle stops it.
  - **Reading of round 2 so far:** every long stall after Badge 6 was the tools (Mossdeep statues, story steps,
    currents, boulders, Route 131, slopes), not the game. Run 0's play time past 20 h is not a measure of the game.
  - The agent could not use Fly by keys (the cursor did not go where it meant). A `fly(to)` tool is now the top
    tooling idea.
  - Sim: Maxie at the Magma hideout 77/40, Grass 33 (under the floor). Shelly at the Seafloor Cavern 79/39.

## Round 2 simulation: finished 18:28, Dec 16 (83,506 battles; kept as `results/sim-run2-dec16.csv`)

**Did the round 2 changes do what was asked?** Average skill, Gyms and League, all level offsets:

| Type | Round 1 | Round 2 |
|---|---|---|
| Flying | 55 | 71 |
| Steel | 58 | 69 |
| Ghost | 78 | 77 |
| all types (mean) | 67 | 72 |
| spread, lowest to highest | 55–78 | 67–77 |

Flying and Steel are in the pack. Ghost is no longer alone at the top (Fairy 75, Rock/Ground/Dragon 74) but
did not come down by itself. Everything rose about 5 points: the doubles fix, the Egg, and no carry teams.

**Level matters more than anything else:** average skill wins 55 / 66 / 74 / 81 / 87 / 90% at −3 / −2 / −1 /
0 / +1 / +2 levels to the boss's ace. Weak skill: 25% at −3, 53% at level.

**Against the bands** (`bands.py` reads teams 1–3 levels under the ace; average skill only):

| Boss | Is | Target | |
|---|---|---|---|
| Roxanne | 52 | 70 | hard |
| Brawly | 51 | 67 | hard |
| Wattson | 59 | 65 | |
| Flannery | 58 | 62 | |
| Norman | 53 | 60 | |
| Winona | 73 | 58 | easy |
| Tate & Liza | 50 | 56 | |
| Juan | 56 | 54 | |
| Sidney, Phoebe, Glacia, Drake | 64–66 | 57 | easy |
| Wallace | 62 | 55 | easy |
| Rival: Rustboro 74 (62), Route 110 48 (40), Route 119 64 (40), Lilycove 56 (40), Ever Grande 53 (40) | | | all over target |
| Wally: Mauville 70 (70), Victory Road 50 (55) | | | on target |
| Villains | 67–87 | 72 | Tabitha/Shelly early ones easy |

57 of 522 cells are outside the hard limits (25–90%; League floor 40%). The worst:
- too hard: Fighting vs Brawly 15, Rock vs Brawly 18, Grass vs Maxie (hideout) 17, Normal vs rival (Ever Grande) 20,
  Water vs rival (Route 110) 20, Steel vs Juan 22, Bug vs Flannery 23;
- League floor (40): Poison vs Sidney 37 and vs Phoebe 30, Grass vs Phoebe 35, Electric 38 and Fire 33 vs Drake, Bug vs Wallace 37;
- too easy: Fighting vs Wattson 92, Dragon vs Drake 92, half the types 100 vs the rival on Route 103 (meant to be easy).

**Possible changes (none made; each needs the user's word):**
1. *Which player are the bands for?* The table above is an under-levelled average player. At level with the
   ace the same Gyms read 69–82%. The Fire agents arrived over-levelled but played like "weak". Decide the
   reference first: it moves every number by 15–25 points.
2. Roxanne and Brawly (about 16 under target at −2 levels): lower their aces one level, or leave them if the
   reference becomes "at level".
3. Winona (+15): one level up, or a better fourth Pokémon. League (+7 to +9): one level up across the five.
4. Single cells: Fighting and Rock vs Brawly, Steel vs Juan, Bug vs Flannery, Grass vs Maxie at the hideout:
   look at what those types can catch by then (a wild-list change, like round 2's) before touching the boss.
5. Rival: run `rival_shift.py` on this CSV (built for this): it would raise the rival on Routes 119/Lilycove/
   Ever Grande and ease Water/Fire/Rock/Ice/Poison on Route 110.
6. Flying's early overshoot (Gligar lead 93% vs Roxanne, a Rock Gym): Hawlucha in first grass and Gligar as a
   starter are both strong there; Flying then drops to 42–56 at Wattson. Leave unless Flying's Roxanne number matters.

## Built Dec 16, evening (the user's answers are in IDEAS.md, "Decided Dec 16, evening")

- **Bands read at level** (`bands.py`, `rival_shift.py`: average players, −1 to +1 levels; targets 75% at Roxanne
  to 60% at the Champion). Round 2 read this way: Roxanne 79, Brawly 79, Wattson 78, Flannery 79, Norman 79,
  Winona 86, Tate and Liza 68, Juan 70, Sidney 81, Phoebe 77, Glacia 76, Drake 77, Wallace 77.
- **Gyms:** Flannery, Norman, Juan +1 level, Winona +2, whole teams. The sim keeps the player at the old ace's
  level for those four (`sLeagueLevels` in `monotype_sim.c`): the sim levels the player with the boss's top
  Pokémon, so a raise alone would not have shown.
- **Bug moved to Flannery's softer pair** (it was in the harder one). **Ever Grande rival −2 for Normal and Poison.**
- **League:** `rival_shift.py` shifts the League only now (the rival and Wally are kept); targets 62/60, a cell
  moves outside 52–72%. The dry run on round 2 moved most cells up 2 to 4 levels.
- **Seafloor Cavern Room 8** (12 boulders): the two boulders on the straight line from the entrance to the exit
  are Rock Smash rocks, so the way through needs no pushing. Pushing other boulders into that line can still
  block it until the room is left. No single boulder causes the jam: it is a whole Sokoban room.
- **Mossdeep Gym guide:** two boxes on the switches, statues and warp panels.
- **Mentors:** each type's first scene names an answer to Roxanne (a move the type's early Pokémon learn by
  level, or a TM from TMs 1–22, sold at every Poké Mart with no badges), checked against the learnsets and
  against the pair Roxanne sends that type.
- **Tools:** `fly(to)`; `look` defaults to radius 8 and trims blank edges; the launcher skips runs marked
  `parked`; the story check's Rustboro townsperson check clears the string buffer and retries.
- **Checked by reading the code:** the simulated player Mega Evolves (the AI path the sim's player uses asks
  for it, and the sim gives the Mega Ring); the Egg Pokémon's evolution items (Razor Fang, Fire Stone, Cracked
  Pot, Metal Alloy) are all sold at the TM counter.
- **Seen:** Fire 1 reached Sky Pillar 3F after the Route 131 fix. From there `go` found no way down: the
  planner may not know the Sky Pillar's cracked floors. Not looked into (Fire 1 is parked).

## Dec 16, 20:40

- **Fire 2 (Cyndaquil) lost to Roxanne twice** (Quilava 14 and 17 with Vulpixes; her team Geodude 12, Amaura 13,
  Nosepass 15). Cyndaquil, Quilava, Vulpix and Growlithe learn nothing from TMs 1–22 that hurts Rock; Charmander
  gets Metal Claw and Rock Tomb, Torchic Rock Tomb. Fire's real answer before the first badge is Fennekin with Mud
  Shot, from Route 115. Real players: Roxanne is the known wall for Fire starts (see above, ScreenRant).
- **Tip fix (built with the next ROM):** five mentor tips named a Pokémon found only on the second stretch's maps
  without saying where. Route 115 (north of Rustboro) is the one of those maps reachable before Roxanne, so the
  tips now say so: Normal's Lechonk, Ghost's Corsola, Fire's Fennekin, Water's Buizel, Electric's Pawmi.
  Fire 2 runs on the ROM from before the fix. Story check and make check still to run on it (after the tune loop:
  CPU).
- **Possible change (needs the user):** give Cyndaquil's line one early answer to Rock, e.g. Mud-Slap or Rock Tomb
  by TM, as Charmander and Torchic have. A learnset change, so not done.
- **Showcase:** "After badge 1" in the guide means the second stretch (Dewford, Granite Cave, Routes 106 and 115);
  Route 115 is open before the first badge.
- **Sim, partial (7,200 of 31,300 battles), at level:** Roxanne 79 (target 75), Brawly 80 (72), Wattson 80 (70),
  Flannery 74 (67, after +1), Norman 68 (65, after +1), Winona 71 (63, after +2). Winona fell 15 points for 2 levels.

## Dec 16, 21:40

- **Fire 2 lost to Roxanne a third time** (Quilava 18, Vulpix 13/11/10, Growlithe 8/9). Its Fire and Normal moves
  do little; it tried Disable on Geodude. Two more losses and the launcher marks the run stuck. The sim, at level,
  has Fire beating Roxanne 75% of the time: the sim's teams are at the ace's level and pick their moves well;
  the agent's bench is 5 to 7 levels under.
- **Tool bug, fixed:** after Growlithe fainted with only Quilava (party slot 6) able, `battle` "switch 6"
  answered with the same "who comes in" prompt three times without switching; the agent got out with `keys`.
  Cause: while the battle's party screen is open the party in memory is already in the screen's order, and
  `party_pick` translated the number by gBattlePartyCurrentOrder a second time. It now finds the chosen Pokémon
  itself. Checked on a copy of Fire 2 at Roxanne: forced switches to slots 3 and 6 bring in the right Pokémon;
  check_play and check_server pass. New agent sessions load it.
- **Sim:** one of the 11 sim workers died on an emulator socket timeout at about 21:30; the run goes on with 10
  (about 1.8 battles/s, done around 00:30).



## Dec 16, 22:45: swap pairs for the Gym cells over 90% (rule: a type outside the limits gets the pair that brings it back)

From the full run at level (Gyms all simmed): Roxanne Ice 95, Brawly Steel 98 (it had the softer pair), Grass 93,
Water 92 (Flying 100, Fairy 93, Bug 93 already face the harder pair), Wattson Bug 92, Fighting 93 (Grass 92 and
Ground 95 already have pairs), Tate and Liza Bug 95. Moved to the harder pair: Ice at Roxanne (Archen's Rock Throw,
Geodude's Magnitude), Steel, Grass and Water at Brawly (Scraggy's Low Kick, Croagunk's Venoshock), Bug and Fighting
at Wattson (Emolga's Aerial Ace), Bug at Tate and Liza (Ancient Power, Rock Slide). Built with the ROM the overnight
run makes after the full sim; the Gym level tool moves the averages at the same time. No Gym cell is under 25%.

## Dec 17, 01:40: tuning round 0 (levels +1 at five Gyms, the 22:45 pairs, League shifts)

Gyms at level, average (target): Roxanne 79 (75), Brawly 69 (72), Wattson 72 (70), Flannery 65 (67), Norman 66 (65),
Winona 61 (63), Tate and Liza 53 (61), Juan 61 (59). League: Sidney 73, Phoebe 67, Glacia 62, Drake 66, Wallace 55
(targets 62/60). One level is worth more than the tool's 7 points at Tate and Liza (69 to 53 with Bug's pair); the
tool put them back to 42. The League shifts overshot at Wallace (79 to 55); round 1 moves them back.
- The 22:45 pairs worked: Brawly Steel 98 to 60, Grass 93 to 87, Water 92 to 83; Wattson Bug 92 to 77, Fighting 93
  to 82; Tate and Liza Bug 95 to 68. Roxanne Ice only 95 to 93.
- Still over 90: Roxanne Steel 95 and Poison 93, Ice 93; Brawly Bug, Fairy and Psychic 92; Juan Dragon 93. Bug,
  Fairy, Steel, Ice and Dragon already face the harder pair. Left as they are: Roxanne is the early game you asked to
  keep, and the others are 2-3 points over. Under: Wallace Rock 38 (League floor 40), which the shifts move.
- Possible change (needs you): a harder Roxanne pair for Steel and Poison (Steel's Metal Claw and Poison's Ground
  coverage beat her Rock moves).

## Dec 17, 02:40: Fire 2 at 4 badges

- Flannery won at 13:17 of play (Typhlosion 36, Turtonator 26, the rest 29-30; her ace is 31). Play time runs fast
  while `train` grinds, so hours of play are not hours of agent time.
- **Gameplay/tool:** the Lavaridge Gym's floor holes confused the agent ("1F (13,17) pad does not warp"); it found
  the way after several tries. Vanilla puzzle, kept. Possible tooling upgrade: `go` to a Gym Leader could follow
  the holes and ladders, as it does warps.
- **Tool message, fixed:** after "Will you switch?" was answered Yes, `battle` said "Your Pokémon is out of the
  fight" though the one out could stay. It now says the switch is optional and that B keeps it in. check_play and
  check_server pass.
- 14:00 of play: Norman won (badge 5, Typhlosion 39). Agent's lesson: "Yawn/sleep hurts; carry Awakening".
- 14:27: lost to May on Route 119 (Klawf 28, Aron 28, Carkol 28, Naclstack 30, all Rock) with Typhlosion 41 and the
  rest 31-34. The sim has Fire at 80% there at level; a loss 6-11 levels over is an agent misplay, or Rock moves
  4x on the Vulpixes. Watch: a second loss there would make it a balance question.

## Dec 17, 03:40: tuning round 1

Gyms at level (target): Roxanne 80 (75), Brawly 70 (72), Wattson 68 (70), Flannery 66 (67), Norman 68 (65), Winona
62 (63), Tate and Liza 68 (61), Juan 60 (59). League: Sidney 73, Phoebe 65, Glacia 62, Drake 64, Wallace 63 (62/60).
Seven Gyms and four of five League members are within 5 of target. Tate and Liza swing 53% (43) / 68% (42): the Gym
level tool now takes half steps when a Gym turns back (every other Pokémon moves), from round 2's result on.
Fire 2: 6 badges at 17:22 of play; lost to Maxie at the Magma Hideout once, then won (Typhlosion 48).
- 19:24 of play, 7 badges: lost to Archie in the Seafloor Cavern (Mightyena 41, Muk 41, Crobat 42, Whiscash 40,
  Sharpedo 44) with Typhlosion 53, Turtonator 49, the rest 43-45. The sim has Fire at 53% against Archie at level
  (villains kept as they are); two Water Pokémon with Ground and Dark moves are Fire's hardest villain fight.

## Dec 17, 06:30: balance done; the over-90% cells (user's call)

Tuning stopped after round 2 (user: within 10 of the target on average is good). Sidney's Ghost shift +3 brought
him to 72. Then, for the cells over 90%: Roxanne a level higher against Ice, Steel, Poison (98/97/93 to 82/90/88),
Brawly against Flying, Fairy, Bug, Psychic (95/93/92/92 to 90/85/77/73), and Juan's Dragon pair, Azumarill and
Lapras (93 to 75). No Gym cell is outside 25-90% now. Averages: Roxanne 78, Brawly 67, Juan 61.
- make check 5,713 passed (new test for the extra level), smoke 54/54, story check 17/18: Fire's first mentor scene
  is 16 boxes since the Route 115 tip and the check read 16. Tip shortened ("on ROUTE 115", as the others), the
  check reads 18; Fire, Electric, Water and Dragon mentor scenes pass.

## Dec 17, 07:05: Fire 2 froze; agents started side runs; the Haiku trial read noise

- **Freeze (game or timing, not reproduced):** at Sky Pillar 3F the agent opened the Pokédex from START and pressed
  "B B B B START" fast; the game stayed on a black screen in CB2_ReturnToFieldWithOpenMenu. Both snapshots were taken
  after it, so three sessions in a row could not move and the launcher stopped the run (06:28). The same presses on
  a copy of the in-game save closed the Pokédex normally. Fire 2 now boots from its in-game save (made just before,
  same place and play time); the frozen snapshots are in states/frozen/. Watch for it again.
- **Tool bug, fixed:** a stuck agent started side runs under other names (fire-average-1b/1c/1d/-rec/-3, and the
  Haiku agent water-average-0b), some from the run's own game.sav on a newer ROM; a fresh `start` on a real run's
  name would have erased it. A playthrough session can now start only its own run (PLAY_RUN). Side runs deleted.
- **Tool bug, fixed:** the Haiku trial "won" Badge 1 at 0:04 and ended: progress was read on the title screen,
  where the save data is noise. Progress is now read only in the overworld or a battle. The trial restarted.
- The all-types queue moved to fire-average-2 (Dec 16 morning ROM) and then Water on Sonnet when Fire 2 stopped.
  Stopped: the user now wants low-cost agents for bugs (Dec 17). Fire 2 alone goes on to the end.
- check_play failed at "train" twice on the new build (no wild Pokémon in 12 walks; the rebuild moved the RNG).
  Wild Pokémon do show on Route 101; the check now tries training three times. check_play, check_server pass.

## Dec 17, 07:45: softlock in the visible wild encounters (fixed)

- **Game bug, fixed:** the Haiku trial froze on Route 103 at 0:15 (player can't move, START does nothing, wild
  Pokémon still wander; it survived a resume). Running: Task_OWEApproachForBattle and a script movement. A Poliwag
  at (14,11) was sent to walk up to the player at (14,13) for its battle, a Psyduck stood between them at (14,12),
  the Poliwag sidestepped to (15,11) and that step never finished, so the battle script waited forever. Expansion's
  code (upstream has no fix yet). Now the approach gives up after 10 seconds and the battle starts where the Pokémon
  stands (src/wild_encounter_ow.c). Not replayed: snapshots don't load across builds. make check 5,713, smoke 54/54.
- A player who hits it loses everything since their last save, so it matters more than its rarity suggests.
- The Haiku trial restarts fresh on this build.

## Dec 17, 10:10: Haiku runs (low-cost bug hunting) started; a tool limit

- Haiku plays now (the trial reached Roxanne at 0:44, caught Poliwag and Psyduck); about a tenth of Sonnet's usage per
  action. Three queues (16 types, one run each, average level, whole game) started at 09:00; Water goes on from the
  trial.
- **Tool fix:** fight_trainers averaged 14 minutes a call (up to 30) and train could run as long; the launcher stops a
  session whose game clock has not moved in 20 minutes (the clock is read between calls), so Haiku sessions died
  with "Connection closed" and played 9 minutes an hour. Both tools now hand back after 4 minutes ("call it again").
  check_play and check_server pass. Not looked into yet: why one trainer takes minutes (emulator speed with 5 open).
- Gameplay notes so far (Haiku, Water): "Oldale Mart has no Poké Balls" before the Pokédex (vanilla: stocked once the
  adventure starts); Water's first Roxanne try lost with Squirtle alone (Lileep resists Water).

## Dec 17, 11:20: Fire 2 stuck at Sootopolis (7 badges, 32:06 of play)

- **Why:** 2 of 3 trials done (VAR_MONOTYPE_TRIALS = 2). The Sky Pillar summit stays silent until all three are done,
  so the legendary never woke, and Juan's Gym stays shut (Archie and Maxie stand in its doorway, as in Emerald).
  The agent climbed to 3F, went back down, then spent two hours trying to walk into the Gym.
- **Tool bug, fixed:** `go` to the Gym went round in a loop: from the Pokémon Center's door Archie is off screen, so
  the plan walked up to him, then went back out through the Center and in again, 60 times, and ended with a bare
  "You can move". `go` now notices a third visit to the same tile and says the way is blocked, with the story's next
  step ("go to the Sky Pillar... climb to the top"), and says so if it runs out of legs. check_play, check_server pass.
- **Possible change (story text, needs you):** QUESTS' story step for the Sky Pillar ("Climb the SKY PILLAR on ROUTE
  131... to its top. Then return to SOOTOPOLIS CITY.") doesn't say the summit needs the three trials; the player learns
  it only at the top. Proposal: while trials < 3 the step says "Pass the three trials (QUESTS > TRIALS), then climb
  the SKY PILLAR...".
- Also from its summary: the journal's auto line for boulders repeats every time a map is entered (Magma Hideout 1F,
  six times); worth writing once per map.
- Haiku (Grass): "the west exit of Petalburg is blocked; talking warps me back" is Emerald's own trigger (x = 8): until
  you have met your dad at the Gym, a boy walks you back to it. Not a bug.
- Haiku (Flying): Chikorita forgot Razor Leaf for Synthesis (its only Grass move); the relearner teaches it again.
- **Done (user, Dec 17):** while fewer than three trials are done, QUESTS' Sky Pillar step reads "Pass the THREE TRIALS
  first. Then climb the SKY PILLAR on ROUTE 131, east of PACIFIDLOG TOWN, to its top." Checked on Fire 2's save
  (7 badges, 2 trials): it shows and fits. The agents' story hint says the same.

## Dec 17, 11:55: Haiku runs, hour 3

- Water, Grass, Psychic: Badge 1 (1:52–2:14 of play, Roxanne lost twice by Water and Grass). Flying (restarted
  11:00): 0 badges at 1:23. CPU 74% with the story check running.
- **Agent stuck (Grass, 30 min):** after Badge 1 it waited at Mr. Briney's boat and the empty cottage; the Devon goods
  (Rusturf Tunnel) come first, and QUESTS says only "BRAWLY's GYM is in DEWFORD TOWN". Tool hint added for Badge 1
  (thief in Rusturf Tunnel, goods back, President's letter, Briney). Possible change (story text, needs you): a
  QUESTS step for it, like the Sky Pillar one.
- check_play failed once with the story check and 4 runs going, passed when run again (load).

## Dec 17, 12:55: Haiku runs, hour 4; two tool bugs fixed

- Water, Psychic, Flying: Badge 2 (2:56–3:23 of play). Grass: Badge 1, past the Devon goods (the new hint), then
  stuck at Mr. Briney. CPU 16%.
- **Tool bug, fixed (Water, Psychic stuck ~30 min each, Flying found a way round):** `answer` took every choice box
  to start on its first line; Mr. Briney's at Dewford starts on EXIT, so "2" (Slateport) chose EXIT and he never
  sailed. `answer` now reads the box's cursor (menu.c's sMenu). Checked on a copy of Psychic: sails to Slateport.
- **Tool bug, fixed (Grass, ~1 hour):** in his cottage Mr. Briney chases Peeko round the room (vanilla), so `go`
  left the agent beside where he had been and `interact` pressed A at nothing (~120 tries). `interact` now turns to
  the person `go` went to, or waits on their way round and walks up to them again. Checked twice on a copy of Grass:
  he talks and sails to Dewford. check_play and check_server pass.
- Haiku sessions are short (Flying is at session 40 after 3 hours): each one ends at its 150 turns in about 5 minutes.

## Dec 17, 14:00: game bug fixed, Pokédex black screen (Fire 2, Water, Grass)

- **Bug (upstream's too):** closing the HGSS Pokédex could hang the game on a black screen (callback2 stuck at
  CB2_ReturnToFieldWithOpenMenu). Task_ClosePokedex frees sPokedexView, then that frame's sprites run; B destroys
  the stat bars but not their background sprite, whose callback then reads through NULL (a BIOS open-bus value that
  depends on timing) and loops. Seen after B, START/A pressed while the Pokédex fades out. Reproduced 2 of 2 on a
  copy of Grass's save; with the fix (the stat-bar sprites remove themselves once sPokedexView is gone) 3 of 3
  return to the map. make check 5,713 passed, smoke 54/54. Worth reporting upstream (rh-hideout), with your OK.
- Water, Grass and Psychic were dropped by their queues (3 sessions without play time). They go on from their last
  in-game saves on the fixed ROM (snapshots moved to states/old-rom), in a fourth queue.
- **Agent stuck (Psychic):** looked for Cut on the way to Mauville; **(Flying):** looked for Strength on the way to
  Lavaridge. Tool hints added for Badges 2 and 3 (Briney to Slateport and Route 110; Meteor Falls, the cable car,
  Jagged Pass). Possible change (story text, needs you): QUESTS steps for both stretches.

## Dec 17, 15:00: Haiku runs, hour 6

- Water: 3 badges, at Lavaridge (7:21 of play; lost 5 times to the rival on Route 110, Ludicolo against Water).
  Flying 3, Grass 2, Psychic 2, Dragon 1, Electric 0, Ground 0, Normal just started. CPU 18%.
- **Agent stuck (Grass, Psychic):** Team Aqua's line outside Slateport's Oceanic Museum blocks its doors until you
  talk to Dock in Stern's Shipyard (vanilla). Hint added before the museum step. **(Flying):** `go`'s "needs a field
  move" reply had no story steps; it has them now. Flying, Grass and Psychic were dropped again (3 sessions without
  play) and restart.
- **Gameplay, needs you (Electric, 4 losses on Route 103):** Pikachu can't touch the rival's Ground starter. In this
  build (Gen 9 learnsets) a Lv5 Pikachu knows Thunder Shock, Growl, Tail Whip, Thunder Wave: Quick Attack is a Lv1
  move that falls off the list of four, and its next non-Electric attack is Feint at Lv16. No Poké Balls before that
  fight, so nothing else to send. Only Pikachu: every other starter has an attack its rival's type isn't immune to
  (checked by hand against the rival table). Fix options: Pikachu starts with Quick Attack in place of Growl (its own
  Lv1 move), or the Route 103 rival leads with a type Pikachu can hit (Electric only).
- **Sim gap:** the sim gives Route 103 players TMs (Thief, Swift, Draining Kiss) they can't have yet, so it scored
  Electric 91% there.
- **Done (user, Dec 17):** Pikachu starts with Quick Attack in place of Growl; the smoke test fails without it.
  The running Electric run keeps its old ROM (its Pikachu is already Lv10; the fifth loss counts as a walkover).

## Dec 17, 16:00: Haiku runs, hour 7

- Water 5 badges (9:42 of play), Flying 5 (8:10), Ground 3, Dragon 3, Normal 1, Grass 2 and Psychic 2 (dropped
  again). CPU 7%.
- **Agent stuck (Grass, Psychic):** the hint said "talk to Dock", and `go` finds people only by trainer name or
  look ("man 1"). `go` now also finds them by the name their script gives (Dock, Briney). Checked: go(to="Dock") on a
  copy of Psychic walks to him, and he sends you to Capt. Stern.
- **Agent stuck (Flying, 2 hours at Route 119's bridge):** thought Surf needs a Pokémon that learns it (the HM's
  "teach" list says NOT ABLE for all) and called the Weather Institute a dead end. Hint added for Badge 5 (beat
  Team Aqua on both floors of the Institute; the lookouts leave), and `go`'s field-move reply now says no Pokémon
  needs to know the move. Possible change (needs you): the HM's "NOT ABLE" list misleads players too, in a hack where
  the badge alone is enough; a line when the HM is received, or in the mentor's text, could say so.
- Water's notes: the Lavaridge and Petalburg Gym mazes beat the tools for a while (doors that do nothing, people on
  doors), but it won both badges.

## Dec 17, 17:00: Haiku runs, hour 8

- Water 6 badges (15:46 of play), Ground 5 (11:18), Flying 5 (10:05), Psychic 4 (8:03, just beat Flannery),
  Normal 4, Dragon 3, Grass 3, Electric 0 (old ROM). CPU about 70% with the story check running.
- **Done (user, Dec 17): field moves need only the badge, said in two places.** A box after any HM is received
  ("Field moves need only their BADGE. / No POKéMON has to learn this HM."), and each mentor's Rustboro scene now
  says the Badge lets any Pokémon use Cut without learning it, and that every Badge works that way.
- **Agent stuck (Flying):** the black screen after closing the Pokédex again: this run was still on the morning's
  ROM. Moved to the fixed ROM, from its last save; it is past it (Fortree).
- **Agent stuck (Grass, Psychic, Dragon, hours at the Lavaridge Gym):** `go` walked over holes (falling through
  the wrong one), aimed at warps on plain floor that only mark where a fall lands, and a walk that ends on a hole
  doesn't fire it. Fixed all three; on a copy of Psychic one `go` call now reaches Flannery.
- **Agent stuck (Water, 15 sessions at Slateport Harbor):** the tools' Badge 6 hint had the Harbor before Team
  Magma's hideout; in the game the Harbor scene opens only after the hideout (MagmaHideout_4F). Order fixed, and the
  hint names the cable car (`go` can't plan a ride). Checked on a copy: cable car, then `go` walks into the hideout.
  Water is in the hideout now.
- **Done in the game (user, Dec 17):** QUESTS' Next Step after Badge 5 names the Weather Institute until it is
  cleared, and the Badge 6 steps come in the game's order (Mt. Pyre, Magma's hideout, the Harbor). Seen on screen on
  the Normal and Water saves; make check, smoke 54/54 and the story check (18/18) pass.
- **Tool done:** `go` plans the cable car both ways (Route 112 to Mt. Chimney and back): it faces the attendant,
  says Yes and sits through the ride. Mr. Briney's boat is still by hand.
- **Game bug (found Dec 17 while testing the tools, fixed the same day):** with OPTIONS > BATTLE SPEED FAST on,
  throwing a Poké Ball at a wild Pokémon hung the battle (empty text box, no input taken). Cause: the hardware fade
  that brings the battle screen back from the bag marks its end with `hardwareFadeFinishing++` on a 1-bit field;
  FAST runs the frame twice, the bit wrapped back to 0 before the screen refresh read it, and the fade stayed
  active for ever (`CompleteWhenChoseItem` waits on it). Fix: `= TRUE` in `UpdateHardwarePaletteFade`
  (src/palette.c). Checked: same save, FAST on, a Zigzagoon caught with one Ball. The tools still leave FAST off
  (`PLAY_OPTIONS`): players start with it off, so that is what the agents test.
- **Tools, 10x pass (Dec 17, measured without agents so far):** old runs took about 1,000 tool calls a Badge at
  about 6.4K weighted tokens a turn. New tools, driven by a step file: new game to Rustboro City (rival, Pokédex,
  Wally, 9 trainers, 3 items, one catch) in 11 calls and 25 s of real time; the old Water run needed 150 calls to
  get there. What every turn re-reads went from 27 tools (about 12K tokens) to 18 tools and shorter rules (about 4K).
  Sessions are 40 turns, thinking off, the notes come in the prompt. Not yet measured with an agent: the trial run
  needs the user's go-ahead.


## Dec 17 night: ten Haiku runs (one per type: Fire, Water, Grass, Electric, Flying, Ground, Psychic, Dragon, Normal, Steel)

- **Game bug, fixed: a battle froze for good after choosing the next Pokémon.** When a foe knocks out your Pokémon it
  plays a short animation and a counter waits for it. Opening the party screen to choose the next Pokémon ended that
  animation without counting it down, and the next move's animation waited for ever. Seen in three runs at Roxanne
  (Fire, Flying, Ground: "The opposing Nosepass used Harden!" stayed on screen). Read in the frozen copies: counter 2,
  no animation task. The code is upstream's, so a player who presses A quickly can meet it too. Fix: the counter is
  cleared when the battle screen comes back (`src/reshow_battle_screen.c`). Not replayed on the fixed game: the
  freeze needs a foe's long animation and a quick switch. The runs that were frozen play on (the tools clear the
  counter in their older copy of the game).
- **Tools, fixed: Petalburg's west exit.** All ten runs spent about seven sessions each being walked back to the Gym by
  the boy there. The tools now say that the Gym visit comes first.
- **Tools, fixed: Rustboro's Match Call lesson.** Its menu takes only POKéNAV and two runs spent a session each on it.
  The tools now do the lesson.
- **Balance note, not changed: Psychic start.** Abra (Teleport, Confusion) can't hurt Youngster Calvin's Poochyena on
  Route 102; the run lost to him 11 times before it got past. Open question for the user.
- **Balance note, not changed: Electric start.** The rival's Drilbur on Route 103 takes no damage from Pikachu's
  Electric moves; the run lost that fight. Open question for the user.
- **Not bugs:** a Seedot "caught into the party" on a Flying run (not checked yet); "garbled text" in the party
  menu (the game's own PKMN sign, misread from the picture).
- **Tools, fixed: the way off Dewford.** Six runs stalled after Badge 2: four never took the letter to Steven (so
  Mr. Briney offered no SLATEPORT, which they filed as a bug), and a run that lost near Slateport woke in Dewford
  and spent about ten calls each time on the boat. The story steps now name the letter, and `go` takes the boat.
- **Text, not changed: Steven's TM.** He says "my favorite move, STEEL WING" and hands over TM Smart Strike
  (`GraniteCave_StevensRoom`). One of the two should change. Open question for the user.
- **Balance note, not changed: the rival on Route 110 against Water.** Her Oddish Lv15 (Growth, Giga Drain) beat a
  Water team of Lv24/21/20/15 five times before the sixth try won. One run; the sim's rival rows are the measure.
- **Tools, fixed:** a bug is filed at most twice from one place (194 reports so far, most of them repeats); the
  launcher ends a run after six sessions without progress (the Fire run burned 20 sessions at the frozen battle).
- **Unexplained, one run (Normal): the tunnel thief's scene was cut short.** The run beat the Team Aqua thief in
  Rusturf Tunnel, got the Devon Parts, and the rest of the scene (Mr. Briney and Peeko, the flag that lets the story
  go on) never ran: the thief stayed, marked as beaten, and Devon's stairs stayed blocked. It followed a level-up
  move screen at the end of that battle and a `go` call while the scene was still playing. Replayed from a copy,
  the scene ran whole. Talking to the thief again replays it, and the story hint now says so. Cause not found.
- **Tools, fixed: a new session woke up a trip behind.** The emulator's snapshot came every 30 seconds of play
  and the game was not saved when a session ended, so the next session began up to one trip earlier than the notes
  said. The tools now snapshot after every call.
- **Tools, fixed: Petalburg Gym.** Its doors are signs (press A, say Yes), not doors the route planner knew, and a
  room's doors stay shut until its trainer is beaten. Five runs stood at the entrance for 45 minutes of play and
  were ended as stuck; two got through by hand. `go` now uses the doors and beats the trainer in the way.
- **Player-facing note, not changed: Petalburg Gym's doors.** Nothing on screen marks them as things to press A
  at before the guide is asked; the same is true of the original game.
- **Tools, fixed: Fortree's Gym.** Eight runs filed the unseen Kecleon before the Gym as a bug: none went to
  Steven on Route 120 for the Devon Scope. The story steps now say it. (For players: the quest log could say it too.)
- **Tools, fixed: healing near Route 119.** `heal` went for Fortree's Pokémon Center, which the lookouts keep shut
  until the Weather Institute is cleared, and gave up. It now falls back to a Center already visited.
- **Balance note, not changed: the rival on Route 119 against Normal.** Her Annihilape (Fighting/Ghost) takes no
  damage from Normal moves and hits Normal types for double; the Normal run lost to her at least four times and
  called it unwinnable. Open question for the user.
- **Tools, fixed: Dive.** Three runs (Fire, Flying, Psychic) filed "Dive doesn't work" at Route 128. The game was
  fine: under water the tools held B to run, which asks to surface, and the planner read the player's height
  wrongly and saw one tile; from the surface they pressed B, where the game wants A. Fixed all three; a copy of
  the Psychic run went from Route 128's surface to the Seafloor Cavern's entrance in one `go`.
- **Tools, fixed: leaving the Aqua Hideout by water.** The planner did not count the cave mouth's water tile as
  water, and took a second way-out tile that never fires. Steel beat Matt and then sat inside for six sessions;
  Electric and Normal lost time there too. A copy of the Steel run now surfs out to Lilycove.
- **Tools, fixed: the Harbor step.** The hint "talk to Capt. Stern" watched a flag he sets only after the Aqua
  Hideout, so it never went away; Dragon went back to him for 28 minutes and was marked stuck. It now watches
  the Harbor scene itself.
- **Tools, fixed: phone calls.** A Match Call's last page waits for a button without showing an arrow, so every
  call stopped the trip under way and cost a turn. The tools now close it.
- **Tools, fixed: the Seafloor Cavern's boulders.** From the entrance the planner saw "no way" to the bottom
  (boulders in rooms ahead counted as walls), and in room 2 it planned a way round that led back in a loop.
  Electric, Fire and Psychic filed it as a bug ("needs Rock Smash", "the submarine walls it off"). The planner
  now passes boulders on maps ahead once Strength's Badge is held, and `go` takes them off where they force a
  way round (the pushes are still not played: the walkover is in the journal). A copy of the Psychic run went
  from room 2 to the bottom in one `go`.
- **Tools, added: the trials.** Seven of ten runs reached Badge 7 with no trial done (nothing told them one was
  open) and then searched whole routes for the first guardian. `state` now names the open trial and
  `go(to="guardian")` walks to it. Copies of the Ground, Psychic and Electric runs reached theirs; the Electric
  copy beat its Rotom and the hint moved on to the second trial.
- **Tools, fixed: surfing under bridges** (Route 110's Cycling Road), and standing on land before talking to
  someone on land (from the water nobody answers).
- **Game, open question: Electric's first trial needs Surf.** It opens after Badge 3, and the mentor's call names
  Route 110, but the Rotom stands at (33, 27) on a strip of shore east of the Cycling Road that only water
  reaches: Surf comes with Badge 5. Checked with the planner (no way on foot from Mauville) and in play (the
  copy surfed there). Suggestion: move it to a tile of Route 110 that is reached on foot. The same sweep found a
  way to the other 19 sites at their opening Badge, except Granite Cave (three types' first trial), which the
  sweep can't judge: it doesn't know Mr. Briney's boat.
- **Tools, fixed: the Sky Pillar.** Dragon, Ground, Normal and Water stood on floors 3 and 4 with "no way" to 5F
  and filed it as a bug. The game is as the original: you fall through 4F's cracked floor into 3F's closed
  room and take its stairs. The planner now knows cracked floors drop you to the floor below, and reads the
  whole-floor layouts the story's climb uses. The live Dragon and Water runs reached the top within minutes.
  (For players: nothing in the game says to fall through. Worth a line from someone at the door?)
- **Tools, fixed: after the Sky Pillar.** One fixed hint ("climb the Sky Pillar, then go back to Sootopolis: its
  Gym opens") stayed up after Sootopolis's scene, so five runs climbed the Sky Pillar again, met its cracked
  floors (Mach Bike only) and filed them as a bug. The hint now follows the story's state: climb, return, then
  talk to Archie, Maxie and Wallace. A copy of the Water run did those three talks, got HM Waterfall and walked
  into the Gym.
- **Game, open question: what opens Sootopolis's Gym.** After the legendary calms the fight nothing says to talk
  to Archie and Maxie, yet the Gym and the houses stay locked until both have been spoken to and Wallace has
  handed over Waterfall (as in the original). All five runs that got there missed it. A line in the quest log
  ("Speak with ARCHIE and MAXIE") would do.
- **Game, open question: the legendary's second climb.** It waits on the Sky Pillar's top after the scene, behind
  the cracked floors that need the Mach Bike at full speed, as Rayquaza does in the original. The tools can't
  ride it, so no run has caught its legendary: that fight is untested by agents.
- **Tools, fixed: Juan's Gym.** The planner took thin ice for plain floor, crossed it the short way, fell into
  the basement and then tried to climb the basement's ice slides (which only go down). Flying, Grass, Normal and
  Water filed it as a frozen game. `go(to="JUAN_1")` now walks each ice floor tile by tile (a search finds the
  walk: 7, 19 and 38 tiles), resets the room if ice was already stepped on, and leaves the basement by its
  ladder. A copy of the Flying run went from the basement to Juan in one call.
- **Tools, fixed: the second trials behind a lock.** New Mauville (Electric, Steel): the hint now says to fetch the
  Basement Key from Wattson outside in Mauville; a copy of the Electric run did that and reached its Ampharos.
  Scorched Slab (Fire): an unseen Kecleon on Route 120's north bank closes the way to the water; `go` now shows
  it with the Devon Scope, fights it and walks on. A copy of the Fire run reached its Charizard on the second
  call (the first stopped at a "loop" before the Kecleon was in view: not understood, a short wait was added).
- **Game, open question: nothing points to the Basement Key.** The mentor's call names New Mauville; its door
  says "locked". Wattson, who has the key, stands outside in Mauville and is easy to miss. Two runs waited at
  the door for hours of play. A word in the call or the quest log ("ask WATTSON for the key") would do.
- **Seen once, not understood:** in the Kecleon battle on Route 120 the text "The wild Kecleon protected itself!"
  stayed on screen with no menu until the next button press (a copy of the Fire run, sunlight up).
- **Tools, fixed: inside the League.** Runs looked for a Pokémon Center between rooms and for the door behind
  them, and filed the shut doors as bugs (Flying, Water, Ground, Grass). `heal` now says how the League works,
  trips no longer stop there for a worn-out team, and `go` challenges the room's own trainer when the way on
  is shut. A copy of the Ground run beat Sidney again and walked into Phoebe's room.
- **First full playthrough by an agent:** Psychic reached the Hall of Fame on Dec 18 at 01:53, 4 h 22 min after
  the ten runs began (19.7 hours of play, 123 sessions).
- **Boss fights of the ten Haiku runs so far (02:10, seven runs still in the League; `playtest/results/dex/losses.py`).**
  Fights / losses, and at the losses how far the run's best Pokémon was above the boss's ace, and its team size:
  Roxanne 40 / 29 (+0.1 levels, 3.3 Pokémon), Brawly 49 / 39 (−1.1, 3.6), rival on Route 110 41 / 31 (+4.4, 4.3),
  Wattson 27 / 18 (+0.7, 4.3), Flannery 31 / 21 (+2.0, 5.2), Norman 12 / 2, Winona 11 / 1, rival on Route 119
  24 / 13 (+9.8, 6), Tate & Liza 14 / 4, Juan 10 / 0, Sidney 64 / 0, Phoebe 61 / 8, Glacia 51 / 18 (+12.9),
  Drake 30 / 21 (+14.6), Wallace 5 / 5 (+16.8). Not a balance verdict: these agents play the "average" persona,
  bring three or four Pokémon to the first Gyms and mostly let the auto policy fight. What stands out against
  the sim: the rival on Routes 110 and 119, Drake and Wallace still win against teams 10 to 17 levels above
  them. Worth a look at those four teams (Mega Salamence was named in several notes).
- **Game, important for the testers' patch: engine error boxes.** The ROM the agents play is the ordinary `make`
  build, where a failed engine check opens an error box on screen. Five runs met one, and on Route 121 and Route
  116 the box came back at every step until they left ("every move is refused"):
  `wild_encounter_ow.c:320` "could not spawn generated overworld encounter, too many object events exist"
  (Route 121: Dragon, Ground; Route 116: Water), and on Victory Road B2F while surfing up to a wild Pokémon
  `scrcmd.c:1289` "trying to apply movement for local id 0 … no object found" with
  `wild_encounter_ow.c:427` "species not found for specified object" (Fire, Flying). A `make release` build
  carries on silently in the first case (the code skips the spawn). The patch sent to testers was made from the
  ordinary build. Suggestion: make the patch from `make release`; not done or tested yet.
- **Tools, fixed but not replayed in a game: moves that hit several in a double battle.** After Earthquake,
  Discharge or Surf the game shows the targets and waits for A; the battle tool stopped there (Ground at Tate
  & Liza, Electric at Maxie), and agents pressed A by hand each turn.
- **Checked, not bugs:** an off-type catch "joined the party" (Flying's Seedot, Water's Plusle): the journal
  shows the party unchanged, it went to the box. Skitty's Play Rough "doesn't affect" Phoebe's Ghosts: Skitty
  has Normalize.
- **All ten Haiku runs reached the Hall of Fame** (Dec 17 21:31 to Dec 18 02:34, ten at once). Play time 19.7 h
  (Psychic) to 25.1 h (Normal), 588 to 965 battles, 18 (Ground) to 36 (Grass) trainer battles lost, 4,000 to
  5,400 tool calls and 14.0M to 18.5M tokens a run (cache reads included). Whole batch: 1,398 sessions,
  45,227 turns, 8.8M tokens out, 836M cache read, 26.6M cache write.
  Final boss losses over the ten runs: Brawly 39, rival on Route 110 31, Roxanne 30, Drake 28, Glacia 24,
  Flannery 22, Wattson 18, rival on Route 119 13, Wallace 9, Phoebe 9, Wally in Mauville 9.
- **Agent cost, measured (Dec 18).** The ten runs used about 76% of one 5-hour usage window and 8% of the week
  (from the sessions' own rate-limit events; this session's own use is in those numbers too). Where it went,
  per turn: the context re-read at every turn (10,700 tokens before the first tool call, 14,700 on average),
  hidden thinking (two thirds of all tokens written: `MAX_THINKING_TOKENS=0` does nothing on Haiku 5.5, which
  can't have thinking off), and cache writes at the 1-hour price.
  Changed in the launcher and tools: low effort (thinking 92 -> about 48 tokens a turn), the agents' folder
  moved out of the repo (every session was sent this repo's CLAUDE.md, 2,300 tokens a turn), no `name`
  argument and plain-text answers in agent sessions, the 5-minute cache. A six-session trial from a new game
  (`fire-average-1`): first-turn context 10,733 -> 7,044 tokens, weighted cost a turn 3,401 -> 2,096 (-38%)
  against the first six sessions of last night's Fire run. Not measured: whether low effort plays worse over
  a whole run (the trial lost to Roxanne five times with one or two Pokémon, as last night's Fire run did).
  By Badge, last night's sessions: 0: 172, 1: 95, 2: 121, 3: 68, 4: 59, 5: 137, 6: 127, 7: 404, 8: 215. The 404
  at seven Badges were mostly the tool faults fixed during the run (Dive, Sky Pillar, Juan's Gym, guardians),
  72 at zero were the Roxanne freeze (fixed in the source since).
- **Tools, fixed: the quest log read as a choice box.** With START > QUESTS open the tools reported
  "A choice box is open: REGISTER, REGISTRY, INFORMATION, CANCEL" (422 turns over the ten runs). `go`'s
  "No way" answer no longer sends agents to that menu: it carries the story hint itself.
- **Tools, fixed: the Devon goods.** The hint now says the worker waits outside at Rustboro (30, 10), not inside Devon Corp. (Normal on Dec 17 and Psychic on Dec 18 searched the building and filed it as a bug). For players nothing in the game says where he is either: the thief scene ends in the tunnel.
- **Tools, fixed: the desert without Go-Goggles.** The planner led trips north of Mauville through Route 111's desert, where "The sandstorm is vicious" turns you back: a loop at (11, 62) in nine runs over both batches (filed as "something blocks the way"). Trips now go round by Route 112 and Fiery Path until the Go-Goggles are held.

### Second batch (Dec 18, ten Haiku runs on the new build, stopped by the user after 68 minutes at 3 to 6 Badges)

- **Cost:** 285 sessions and 10,817 turns to that point (the first batch needed about 650 sessions to get as
  far); the 5-hour window went from 19% to about 28%.
- **Tools, fixed: TMs did nothing** ("Booted up a TM", reported by 8 of 10 runs). The item tool never answered
  "Teach X to a Pokémon?", and it looked for TM06 as "TM6". Replayed on a copy: TM06, HM03 taught, an
  incompatible TM says so. Not a game bug.
- **Tools, fixed: new moves were turned down.** When a level-up move needed a slot the tools handed the move
  screen to the agent, who pressed B: 226 "did not learn" against 55 learned in this batch (a Lv43 Dubwool
  still had Tackle, Growl, Defense Curl, Copycat). The tools now pick on that screen themselves (the game's
  own gMoveToLearn and the Pokémon shown). This path is not replayed in a game yet. Much of the "boss too
  hard" feedback of both batches is from teams with their first four moves.
- **Tools, fixed: double battles called "waiting" mid-turn** (weather, an ability pop-up and a form change in a
  row say nothing for over 150 frames). Replayed: the fight with Jonas on Route 123 now ends.
- **Not bugs:** "SHIFT does not switch" in wild battles (Fire, Steel): the Pokémon was trapped (Wrap; Magnemite's
  Magnet Pull against Steel types). START "not opening" in Magma Hideout: it opens.
- **Game, fixed: engine error boxes.** "Could not spawn generated overworld encounter: too many object events"
  (Routes 116 and 121 again) is now a silent retry, and a wild Pokémon that left before its script ran ends
  the script (was "apply movement for local id 0" and "species not found"). Wild battles still start on the
  new build (three on Route 121). The second case was not reproduced, only guarded.
- **Open:** the Devon worker at Rustboro (30, 10) repeated his "shady character" line to a run that held the
  Devon goods (Psychic; it got past later, cause unknown). Poké Balls "vanished after a heal" (Water, and
  Flying on Dec 17): not checked, the catch tool may simply have used them up.

## Dec 18, afternoon: the three ideas built (menus, Champion last)

- **Battle screen and party menu redrawn** (the user's picks: battle A, moves B, party A). Checked by pictures on
  a Water save: wild battle, action buttons, each move slot, type chip, strong/weak arrow, sleep status, party
  rows from START and in battle, the swap slide, the item menu, Potion use, the SUMMARY/SWITCH menu.
  Not looked at: double and multi battles' party screens, eggs, an empty slot, a fainted or statused row.
- **Champion last, built** (details in IDEAS.md, "Built Dec 18"). `make check`: 5,714 passed, 0 failed.
  `story_check.py --scenes l`, 18 of 18 types clean: the official at Victory Road turns the player back with
  0 spots, and with 3 spots and no Leaders; lets them through with 3 spots and 4 Leaders; all six spots give
  the table's Pokémon at their levels; Maxie and Archie see the player, say their type line, fight and leave.
- **Not played by anyone yet:** finding Terra Cave and Marine Cave through the Weather Institute's storms, the
  Sealed Chamber's steps, and the walk through Victory Road at the new levels. The scenes above warp in.
- **Balance, open:** the League's per-type level shifts were tuned with aces at 50 to 52; the aces are 64 to 73
  now. A sim of the League, Maxie, Archie, Wally and the rival at the new levels was started at 14:00
  (`playtest/results/champ0/`); the sim's League teams may now hold the six spots' Pokémon.
- **Tools:** the agents' status line explains the League's two conditions at eight Badges. The weather caves
  are described in words; `go` does not walk to them (their mouths move with the storm). Not tried in a run.

## Dec 18, 15:40: the first sim of the new League stretch (`results/champ0/`, 9,720 battles)

- **The League's rows are not a fair read.** The sim pins the League's players at Lv50 to 55
  (`sLeagueLevels` in `src/monotype_sim.c`, set for the old aces), so they fought the new teams 14 to 18
  levels under: 0 to 2% wins. The pins need the levels players arrive with now.
- **Measured at level** (players 1 under to 1 over the ace, average hands, 60 teams a type):
  Maxie in Terra Cave 31% (target 50; Grass 3, Fire 10, Steel 13, Flying 15; Water 75, Dragon 65),
  Archie in Marine Cave 15% (Fire 0, Psychic 2, Flying, Ghost 5; Dragon 40). Both are too strong as built
  (six Pokémon, perfect IVs, a Mega, a Full Restore).
  Wally 56% (target 64; Steel 20, Ghost 87, Dragon 85) and the rival 56% (target 65; Steel 25, Psychic 33,
  Poison 95), with players around Lv62 and Lv67.
- **Calculated, not played** (`python3 playtest/results/dex/exp.py 0 0 -v`: the game's experience formula,
  six Pokémon at Lv47 after Juan, every fight on the shortest way won once, Exp. Share on): the team meets
  the first Leader rematch at Lv47 (their teams are 54 to 56), Maxie at 51 (56 to 58), Archie at 52 to 53
  (58 to 60), Wally at 58, the rival at 59 (60 to 62), Sidney at 59 to 60 (ace 64) and Wallace at 62 to 63
  (ace 73). With all six spots and all eight rematches: Sidney at 62 to 63, Wallace at 64 to 66.
  So the fights alone do not carry a team up the new curve: it needs a source of levels, or lower levels.
- **Story check:** the first full run failed for Bug and Normal, by a fault in the checker's new scene (it
  cleared the run's Badges, and the Lv92 lead stopped obeying in later boss fights). Fixed; re-run started 15:43.

## Dec 18, 16:05: the League lowered (the user's call), second sim started

- **Decision:** no new source of levels; the levels follow what the fights give. Built: Leader rematches 50
  (ace 52), the six spots 50 to 55, Maxie's ace 51 and Archie's 53 (now with IVs 22 and two Hyper Potions,
  like their earlier teams), Victory Road 52 to 55, Wally 53, the rival 52 (lead 54), Elite Four aces 57, 58,
  59, 60, Champion 62.
- **Calculated, not played** (`python3 playtest/results/dex/exp.py 0 0 -v`): on the shortest way the team
  meets the rematches at Lv47 to 50, Maxie at 50 to 51, Archie at 51 to 52, Wally at 56 to 57, the rival at 57
  to 58, Sidney at 58, Phoebe at 58 to 59, Glacia at 59, Drake at 59 to 60, Wallace at 60 to 61. With all six
  spots and eight rematches: Sidney at 60 to 61, Wallace at 62 to 63. The sim's League players are pinned at
  58, 59, 59, 60, 61 from this.
- `make check` 5,714 passed; `story_check.py --scenes xl` 18 of 18 clean on this build (the checker's second
  fault, taking Badge 8 away after the rematch scene, is fixed).
- **Running since 16:07** (`results/champ1/`): the full story check, then the League, Maxie, Archie, Wally and
  the rival (60 teams a type), then the eight Leader rematches (30 teams a type) with players at Lv47 to 49.
