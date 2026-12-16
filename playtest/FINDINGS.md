# Running lists from the playthroughs and the balance sim

Kept by Claude while the sim and the agent runs go (user, 2026-12-15). Newest at the bottom of each list.

## Bugs and rough spots found by the playthroughs

- **Fixed:** the quest log's "Next Step" went by the number of Badges, so with Roxanne and Wattson beaten it named Wattson, not Brawly. It names the first Badge missing now.
- Open: Petalburg Mart sells the Escape Rope for ¥0.
- Open: Cindy and Winston on Route 104 use a Full Restore on a Lv7 Zigzagoon.
- Open: before the Pokédex, "Next Step" says "Earn your first Badge" while the real step is the rival on Route 103; the man sketching footprints in Oldale blocks the way west until then (the Haiku agent pushed at him for an hour).
- Open (the biggest so far): after Badge 6 the quest log only says "Earn your seventh Badge", but the sea east of Lilycove is shut by Team Aqua's Wailmer until four story scenes are done (Mt. Pyre's summit, Capt. Stern in Slateport, the Magma hideout, the Aqua hideout). The Fire run spent 80 game-minutes and about 17 million tokens trying to Surf out. Suggestion: "Next Step" names the story step when one stands between the player and the next Gym. The tools tell the agent for now.
- Open (pacing): raising a bench before Brawly is very slow. The second Fire run fought 446 wild battles in 5 game-hours on Routes 102/104 and Petalburg Woods (wild Lv4–7) to take two bench Pokémon from about Lv12 to Lv18–19: 15 battles a level. It is at 10:47 of play with one Badge. Part is the agent picking weak routes (the `train` tool now says so), part is the game: nothing near Dewford is above Lv10 except Granite Cave, and there is no Exp. Share. Options for the user: an Exp. Share from an early NPC, stronger wild Pokémon in one early spot, or rematchable trainers before Badge 2.
- Open (design): Brawly can be skipped (vanilla). The Fire run met Wattson first, and then had to find Mr. Briney's boat again.
- Open (balance signal): the average Fire player lost 4 times to Roxanne in three separate runs, 4 times to the rival on Route 110, and 3 times to the rival at Lilycove (five Rock types at Lv31–33 against Charizard 49 and a bench at 22–33: Klawf's Stone Edge and Crabhammer take the whole team).

## Tooling upgrades that would save tokens

- To do after the current run: `go` does not know the cable car to Lavaridge (about 20 "No way" replies) nor the pit floors of Lavaridge Gym (about 10 "Something blocks").
- Done (19:30): Fortree Gym's turning gates cost the Fire run a whole game-hour of pushing by hand. `go` now finds the way through a room that changes as you walk it by trying real steps with snapshots (about 30 s for Fortree). Should also serve the Trick House gates and Sootopolis's ice; untested there.
- Open (23:30): Mossdeep Gym (warp pads, floor switches that move statues). The room search now handles warp pads and counts where statues stand, tried 741 positions in 99 statue arrangements and still found no way to Tate and Liza from where the Fire run stands: the statues at (11,34), (12,33), (12,34) never clear the way from pad (11,35) to pad (13,32). Either the search misses something about the switch at (15,34), or the puzzle can be left unsolvable. The Fire run (6 badges, 25:31) is held until this is understood; the next run goes on.
- Idea: story rides and item-giving scenes (Mr. Briney, the PokéNav, Devon) still take `keys` with pictures; one `answer` tool for a multichoice box would cut them.
- Idea: `look` is called about once in eight calls; a shorter default radius would trim its replies.
- Idea: a `fight_trainers` tool for a route (go to each trainer left, hold the best move) like `train` does for wild Pokémon.
- Done: sessions of 80 calls, `train`, `lead`, the switch prompt answered No, battle replies by move name, live Gym barriers, the boat's stops named, map changes waited through.

## Possible changes for the sim's win rates

(Nothing is changed without the user's word. Player-side levers such as wild Pokémon, TMs or stats need separate approval.)

- The carry shape (one strong Pokémon, weak bench) wins far less from Flannery on (28% against her, even teams 58%): that is the habit the agents show. Options: teach it in the game (a mentor or Gym guide line on training the whole team), an Exp. Share early, or accept it.
- Lowest cells so far (average skill, even team): Flying 28% against Roxanne and 30% against Wattson; Ice, Rock and Steel 32–33% against Brawly. Band floor is 40%: candidates for the softer swap pair.
- The weak skill sits at 26–38% against the first four Gyms. If a beginner should win a first Gym about half the time, Roxanne and Brawly are the ones to ease.
- Norman (13 of 18 types): carry teams win 26%, even teams 60%. The gap between the two shapes grows with every Gym (Roxanne +17 for carry, Wattson −12, Flannery −22, Norman −34).
- Bug 31% and Ice 38% against Flannery are under the 40% floor.
- The rival is the Fire player's hardest opponent in the agent run (9 of its 17 losses): its Rock team is the type that beats Fire, by design. Worth reading its sim cells first when the rival rows come in.
- Norman is the hardest of the first six Gyms for an average player (52%; Psychic 43, Dark 48) and the worst for carry teams (22%). Winona is the easiest (71%, no type under 62).
- Tate and Liza, first type in (Normal, 360 battles): weak 0%, average 26%, strong 30%, carry 5%. If the other types look alike, the double battle is far under its band: check whether the simulated player handles doubles properly before touching the Gym.
- Tate and Liza, all 18 types: average 43%, strong 45%, carry 13%, weak 1%; lowest Flying 37, Normal 38, Psychic 43. Far under the 60–75% band. First check the weak rule in doubles (1% is not believable), then the Gym.
- Juan (9 of 18 types): average 49%, weak 19%, carry 22%. Also under the band so far.
- From Flannery on, every Gym but Winona is under 60% for the average player: 56, 52, (71), 43, 49. The curve gets harder late, before the Mega Stone and trial Pokémon are even counted as missing: they are in these teams.
- **Read at 66,000 battles (first ten bosses, average skill, even teams; about ±11 a cell):**
  - Types by mean win rate: Flying 51, Steel 56, Electric 62, Poison 64, then a pack at 66–70, Ghost 78. Flying and Steel are the weak ones, Ghost the strong one (never under 67, 92 against Winona).
  - Cells under the 40% floor: Flying against Roxanne 28, Wattson 30, Tate and Liza 37; Steel against Brawly 33, Juan 31; Ice against Brawly 32, Flannery 38; Rock against Brawly 33; Bug against Flannery 31; Normal against Tate and Liza 38.
  - Bosses by mean: Tate and Liza 56, Brawly 59, Juan 60, Roxanne 61, Flannery 64, Norman 64, Wattson 68, Phoebe 70, Sidney 73, Winona 79. Roxanne is the most uneven (28 to 87 across types), Winona too easy for everyone.
  - Levels decide more than anything: 3 under the ace 46%, 2 under 57%, level with it 77%, 1 over 83%. The bands are read at 2 under, so the game as a whole sits just under its 60–75% band.
  - Held items are worth about 9 points; random movesets cost about 18 against coverage sets.
  - Starters matter inside a type: Rock 41 (Rockruff) to 77, Ice 50 (Swinub) to 83, Dragon 55 (Bagon) to 87. Slow three-stage starters fare worst.
- **Decided by the user (Dec 16, 05:10), to do once the long sim has ended:**
  - Raise Flying's and Steel's win rates by changing the starters and wild Pokémon those types are offered (not by softening bosses first).
  - Make Ghost slightly harder the same way: its starters and wild Pokémon.
  - Close the starter gaps inside a type. They need not be equal: within 25 points of each other, or uneven in a way that makes sense (a starter that is strong late may struggle in the first few Gyms). Read each starter's win rate per boss, not only its mean, before changing any.

