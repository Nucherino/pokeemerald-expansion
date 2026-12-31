# Research, balance: hard Leagues, level ladders, one-type teams, advice and the bench

*Paper of the round `ideas-1`, research, seat `balance.research-lead`, by a stand-in (this seat's own model was not available on that day; the seat's next holder may answer it). Handed in on Dec 31, 2026, 13:23 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Round `ideas-1`, research only, seat `balance.research-lead`. Written by a stand-in on the opus family for a seat of the fable family, which has no allowance left today.*

This paper holds findings, not proposals. "Search" means that I read only what a web search returned. "Direct" pages were read through a tool that answers questions about a page, so short quotes are the tool's. Most level figures come from one fan site, [ROM Hack Guides](https://romhackguides.com/level-caps/); I did not check the makers' documents. A few pages the Story researchers had listed were opened again for balance questions. They have no second row in the list.

Player opinion here is a handful of posts and reviews. It gives hints, not a survey.

## In short

1. High Leagues stay hard through **full teams, items, chosen moves and stronger AI**. Most of the hacks compared also use level caps or lock the bag.
2. Players call a loss **fair** when they can see their own mistake and answer it with another team. They call it **cheap** when the foe has something they cannot have or could not know.
3. Our Champion is about 18 levels under the usual one in these hacks, but **so is our last Gym**. Raising only the League makes the last climb the longest found.
4. **Outside type rankings do not transfer.** Grass and Electric look weak nearly everywhere; Rock, our simulator's best type, is near the bottom elsewhere.
5. No hack was found that **brings a wide roster to the top by fighting alone**. They hand out the levels.

## 1. What keeps a League hard

| Means | Who does it | Here today |
|---|---|---|
| Six Pokémon with items at every Leader | Renegade Platinum | Six from Gym 6; 36 of 69 Pokémon in the Gym and League first teams hold nothing |
| Several League teams, one at random | Renegade Platinum (four); Radical Red (three, late bosses, search) | A pair of two that follows the player's type |
| Doubles | Lucid: 58 of 220 fights, the Elite Four among them; Run & Bun: a single and a double version of each member | One double Gym |
| Bag locked | Run & Bun; Radical Red at Leaders and some bosses | Open; Sidney, Drake and Wallace carry a Full Restore |
| Healed before the fight | Run & Bun, Blaze Black 2 Redux (Challenge) | Rival, Wally, and after each League room |
| Lasting weather or fields | Run & Bun, Reborn | Not looked at |
| Level caps | Radical Red, Lucid, Run & Bun, Elite Redux and others | None, by the owner's rule |

Two things follow.

**Construction has room here before levels do.** Beyond the missing items, our trainer file holds no EV line at all.

**One strong trick can beat good teams.** A Smogon poster says about 90% of Renegade Platinum's bosses fell to Intimidate and one set-up Pokémon (search). A raised League should be tested against that kind of play, not only against the simulator's average hand.

**AI.** Our sharp AI changed win rates by about 0 to -1 point in the lever run. In other hacks better AI comes together with better teams, so its own share is unknown. The engine has further switches: predicting a switch with a 50% failure rate, or knowing the party's species as in a team preview. Neither is tested here. My own reasoning, with no source: prediction may hurt a one-type party more, because its switches are easier to guess.

## 2. Fair and cheap

**Called fair**
- "Your failures in Radical Red always feel explicitly like YOUR failures" (one [reviewer](https://retrododo.com/pokemon-radical-red/)).
- Losing, then trying another team: one [poster](https://www.smogon.com/forums/threads/unpopular-opinions.3530232/page-687) calls that "exactly the point". Another agrees.
- Trainers with better moves and better AI, rather than more levels (several forum extracts, search).

**Called cheap**
- Lasting help for the foe only: Magma Storm and Aurora Veil in three areas of [Run & Bun](https://stealthoptional.com/news/pokemon-run-and-bun-hack-too-hard/).
- Pokémon taken from the player that trainers still use (same article).
- Fights solved only by trial and error, and sudden spikes ([Emerald Imperium](https://retrododo.com/pokemon-emerald-imperium-rom-hack-review/), one reviewer).
- A foe that seems to read the switch. Reborn has a thread named "I swear the AI cheats"; answers say it is only smart (search).
- A boss that seems to allow one team only (one Reddit voice on Radical Red, search).

**Where we stand.** A comment in `app/src/monotype/monotype.c` says that no boss reads moves, items or party before they were shown. The engine's own "Smart Trainer" preset does read them, and Run & Bun's AI is reported to. Ours is the fairer rule, and players are probably not told.

The swap of a boss's first two Pokémon by the player's type is unusual. I found no model and no opinion. The last complaint above is a warning: it must never look as if the boss was built against the player.

**An idea seen once.** One [player](https://www.smogon.com/forums/threads/ardy-presents-solving-pokemon-elite-redux.3760132) writes that Elite Redux's Leaders start with buffs, and that beating the Gym's trainers removes some. That is open help, earned by playing. My search did not confirm it.

## 3. The level ladder

Highest level a boss brings:

| Hack | Gym 1 | Gym 4 | Last Gym | Champion | Last climb |
|---|---|---|---|---|---|
| Radical Red | 14 | 44 | 81 | 85 | 4 |
| Inclement Emerald (foes scale) | 16 | 53 | 94 | 98 | 4 |
| Elite Redux (foes scale) | 16 | 45 | 70 | 80 | 10 |
| Black Pearl Emerald | 15 | 42 | 78 | 90 | 12 |
| Lucid (bosses reordered) | 16 | 40 | 77 | 90 | 13 |
| Renegade Platinum | 16 | 39 | 62 | 78 | 16 |
| Emerald Kaizo | 15 | 42 | 77 | 100 | 23 |
| **Median of the seven** | **16** | **42** | **77** | **90** | **12** |
| **This game** | **11** | **33** | **59** | **72** | **13** |

These seven were chosen by the task and by having a table. They are difficulty hacks, not a sample of all hacks.

**What it shows**
- Our last climb is ordinary today. With the Champion at 90 and Juan at 59 it would be 31.
- Kaizo's 23 is the longest here. ROM Hack Guides speaks of about 23 levels of grinding before that League, and the game sells very cheap Rare Candies there.
- Black Pearl climbs exactly 9 levels each Gym. That is the plainest ladder in the table.
- Arithmetic only: with a last climb of 13, a Champion at 90 puts Juan at 77. That asks for about 9.4 levels between Gyms instead of 6.9. It would touch every stretch, every evolution date and every measured fight.

**The gap to a boss.** Where caps exist, they sit at the boss's highest level or one above. The planned gap is nearly zero, and nothing in the tables plans for a party that comes in low. Our bands at 1 to 2 and 3 to 4 levels below have no counterpart in what I read.

**A party above the boss**

| Treatment | Hack |
|---|---|
| Far less experience until the boss falls | Radical Red |
| One point a knock-out | Elite Redux (search) |
| None at all | Run & Bun |
| A limiter the player may switch on | Black Pearl Emerald, Standard |
| Nothing listed | Renegade Platinum, Emerald Kaizo |

Radical Red's maker gives the reason: many hard hacks can be beaten by overlevelling (search). Kaizo's thread warns that a player who overlevels early is shocked by a League at 100.

Our scaled experience is a mild form of the first row. The optional limiter takes nothing from people who like to train. It is still a cap, and needs the owner's yes.

## 4. One-type teams

| List | Named weakest |
|---|---|
| Our simulator, whole game | Grass, Psychic, Electric, Fire |
| Reborn players, several threads (search) | Electric, Ice, Dragon, Rock, Grass |
| A guide to the unmodified Hoenn games | Ice, Dragon, Electric |
| One player's HeartGold/SoulSilver list | Ghost, Steel, Dragon, Ice; then Grass, Dark |
| Smogon's council, battles between people | Ice, Psychic, Electric, Grass, Rock |

- **Grass and Electric** are each weak in our simulator and in three of the four outside lists. The lists measure different things, so this supports the worry and proves nothing.
- **Rock** is our best type and low in two lists. **Ice and Dragon** are low outside, yet middling in our simulator (87% each at ace level).
- So a type's place depends on what can be caught and whom it meets. Both are ours to set. The audit adds that real games did not confirm the simulator's type order.

**In hard hacks I found almost nothing.** One player who finished Run & Bun calls one-type runs there "quite infeasible" and more feasible in Radical Red (search). A [MonoFighting run](https://www.smogon.com/forums/threads/5fmp-jumps-into-the-harsh-world-of-the-pokemon-kaizo-series-a-monofighting-run.3642829/) of the Kaizo hacks stops after three Gyms, with much grinding. A game built for one type at this difficulty has few rivals, and few models.

**Help for weak types.** The hacks widen everything: more Pokémon early, better stats and moves for weak species, gifts for everybody. A Blaze Black 2 player praises that even Delibird is usable. Another poster dislikes having to "study a changelog". No hack was seen that changes a boss because one type cannot beat it.

**Rules players set in Hoenn** stand in the Story paper on nearest relatives. The new posts agree: every Pokémon shares the type, and a later evolution into it counts if it comes soon.

## 5. Advice and information

Three positions stand in one Smogon thread:

- Changing the team after a loss is the game.
- Making a player stop and think is the goal of a hard Leader.
- Having to look up movesets first is not difficulty, and removes it.

These fit together: **tell little before the first try, and more after a loss.** Our game already does this. The guide says the ace's level, the mentor names two or three Pokémon, and after a loss he names what felled the most and one answer.

A full team board outside a Gym was tried by one developer; I found no released hack that has it. Shown before the first try, it would do inside the game what the third poster complains of. After a loss it would not.

**Should advice fade from Gym 4?** I found no hack that fades its help, so there is no model. From the audit: at level the full advice is worth 8 to 14 points after Gym 3, below level 16 to 28. Taking it away would hurt the player who is already behind. A gentler step is to change its kind: early on name the answer, later name the danger. That is my reasoning and is not measured.

## 6. Raising more than six

**What makes players rotate**
- Bosses that need different answers. The Renegade Platinum guide tells players not to stay with one six.
- A quick way to bring a newcomer up: Lucid's key item, Run & Bun's Endless Candy, Elite Redux's Candy Box, the training trainer in Renegade Platinum.
- A PC within reach anywhere (Lucid).

**What makes it a chore**
- The newcomer is far behind and wild Pokémon are the only way up.
- Slow growth. A tier list for Emerald says an Erratic grower needs about twice the foes and lags until about Gym 7.
- Having found six one likes. One poster then never rotates (search).

**For goal A (six at 100)** the pages show no Emerald hack that earns it by fights alone. The two that claim it are 3DS hacks in the Story paper, and they raise the whole curve.

**For goal B (the whole roster)** I found no model and no wish for it. The hacks that expect a wide box give the levels away, and Exp. Candy rewards are among our dropped ideas. I do not argue for bringing them back; the owner should only know that this is how others pay for it. A smaller aim, such as a core and a few specialists for the League, is what players describe doing.

## 7. Answers to the audit's questions

**From part 1**
1. *Which hacks reduce preparation help over time?* None found.
2. *Which expect the whole box to be raised?* None fully. The hard ones expect a wide choice and hand out levels.
3. *Slow growers and late catches near 90 to 100?* Candy to the cap makes growth speed nearly meaningless. Nothing found for hacks without it.
4. *Thin types?* More species, better species, early gifts for all.

**From part 2**
1. *What keeps a League at the player's level hard?* Section 1.
2. *An over-levelled League?* It is accepted as a wall in Kaizo and paid for with candies. Few voices.
3. *Win rates or targets by type?* None on the pages I read. I made no search for this alone.
4. *AI changes players notice?* Smart switching is noticed; seeming to read a switch is called unfair.
5. *A boss one type cannot beat?* No case found. Our swap is the only one I know of from this reading.

## 8. What this does not show

- Whether a League at 90 or 95 is right for this game. That needs the simulator runs the audit names.
- Anything about a level-100 party against our League.
- What most players think. Reddit, PokeCommunity, Reborn's forum and Backloggd refused, and nobody got round it. The extracts of two Reddit threads come from copies a search returned; I did not open them.
- How these hacks play. Nothing was downloaded or played.

## The findings in one table

| # | feature | hack | how_it_works | problem_it_solves | praise | complaints | fit | sources |
|---|---|---|---|---|---|---|---|---|
| 1 | A hard League without relying on levels: six Pokémon, items, chosen moves, varied teams | Pokémon Renegade Platinum by Drayano (Platinum hack; v1.3.0; whether its maker still works on it was not checked). Compared with Radical Red 4.1 (FireRed) and Lucid (Emerald, v1.2.14). | Every Gym Leader has six Pokémon with items. Each Elite Four member and the Champion has four teams, one picked at random on the first run. No level cap is listed. Radical Red reportedly picks one of three teams for late bosses. Lucid gives items to all trainers' Pokémon and makes 58 of 220 fights doubles, the Elite Four among them. | A League that a well-levelled party would otherwise walk over. | One guide site says Drayano's games 'hit the difficulty sweet spot' for most ROM hack players. A Retro Dodo reviewer of Radical Red writes that failures 'always feel explicitly like YOUR failures'. | One Smogon poster (search) beat about 90% of Renegade Platinum's bosses with Intimidate and one set-up move, so items and levels alone did not stop one strong trick. Another dislikes 'Showdown-style bosses' in every difficulty hack. | Fits. Our audit counts 36 of 69 Pokémon in the Gym and League first teams without an item, and trainers.party holds no EV line at all, so construction has room before levels do. Adapt: random teams would blur the per-type measurements, so any variety must be a small, measured set. To be better here than there, check each team against all 18 types and against set-up sweeping, which one type can or cannot do. How a raised League then plays is unmeasured. | ['https://romhackguides.com/hacks/renegade-platinum/', 'https://romhackguides.com/articles/hardest-pokemon-rom-hacks/', 'https://www.thegamer.com/pokemon-hardest-fan-games-to-nuzlocke-ranked/', 'https://nuzlockeuniversity.ca/2025/06/21/9-of-the-best-pokemon-rom-hacks-to-nuzlocke-for-all-skill-levels-including-the-hardest-pokemon-game-ever-made/', 'https://retrododo.com/pokemon-radical-red/', 'https://www.smogon.com/forums/threads/unpopular-opinions.3530232/page-327', 'https://www.smogon.com/forums/posts/10237968/'] |
| 2 | Rules around the battle: bag locked, team healed, Set style | Pokémon Run & Bun by dekzeh (Emerald, v1.07), Radical Red 4.1, Elite Redux 2.65.1 (Emerald, updated Dec 2026), Blaze Black 2 Redux (Challenge mode). | Run & Bun locks the bag in trainer battles, forces Set style, and Gym trainers heal the party. Radical Red locks the bag against Gym Leaders and some bosses. In Elite Redux one player reports a heal after every fight. In Blaze Black 2 Redux's Challenge mode important trainers use no items and the player is healed before most important battles. | Healing items can outlast any boss; full health makes each fight a clean test. | One Smogon poster praises Run & Bun's trainers and lists these rules as part of its difficulty (search). | A Retro Dodo reviewer of Emerald Imperium finds portable healing and a portable PC undercut the challenge. No complaint about a bag lock was found, nor a clear praise of it. | Half is here already: the rival and Wally heal the team, and the League heals after each room. The bag is open and bosses carry potions (Full Restore at Sidney, Drake and Wallace). An even rule, where neither side uses items, would be one rule for all 18 types and no hidden help. It changes every measured win rate, and I did not check whether the simulator's player uses items. Owner's decision. | ['https://romhackguides.com/hacks/run-and-bun/', 'https://romhackguides.com/articles/hardest-pokemon-rom-hacks/', 'https://www.smogon.com/forums/threads/ardy-presents-solving-pokemon-elite-redux.3760132', 'https://smilingzero.github.io/BlazeBlack2ReduxWiki/nuzlocke', 'https://retrododo.com/pokemon-emerald-imperium-rom-hack-review/', 'https://www.smogon.com/forums/threads/unpopular-opinions.3530232/page-687'] |
| 3 | Stronger boss AI, and what it may know | Run & Bun (community AI document for 1.07), pokeemerald-expansion (the engine this game uses; actively developed), Pokémon Reborn (finished fan game). | Run & Bun's AI scores each move and target and is said to know the player's whole team, moves and abilities from the start. The engine offers this as a switch (Omniscient), and separate flags for smart switching, switch prediction with a 50% failure rate, and knowing only the party's species, 'like team preview'. The engine's own Smart Trainer preset includes Omniscient. | Bosses that waste turns or stay in a lost matchup. | A Smogon poster praises Run & Bun's trainer AI and movesets. One forum poster would rather have better AI than tricks around a dumb one (search). | Reborn has a thread titled 'I swear the AI cheats'; answers say it is only smart (search). One player feels that Emerald's AI reads switches (search). A run of the Kaizo hacks calls the AI 'a cheating bastard' and dislikes its endless PP. | Our rule is already the fairer one: a comment in monotype.c says nothing reads moves, items or party before they were shown. It is worth telling players. But our sharp AI moved win rates by about 0 to -1 point in the lever run, so AI alone will not hold a League at 90. Prediction and knowledge of species are untested here; a one-type party already tells the foe much, so prediction may hit monotype harder than mixed teams. That last point is my reasoning, not a source's. | ['https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07', 'https://rh-hideout.github.io/pokeemerald-expansion/tutorials/ai_flags.html', 'https://www.rebornevo.com/forums/topic/42889-i-swear-the-ai-cheats/', 'https://www.smogon.com/forums/threads/unpopular-opinions.3530232/page-687', 'https://www.smogon.com/forums/threads/5fmp-jumps-into-the-harsh-world-of-the-pokemon-kaizo-series-a-monofighting-run.3642829/'] |
| 4 | Weather, terrain and field rules on bosses | Run & Bun; Pokémon Reborn (finished fan game). | In Run & Bun abilities set weather and terrain for good, some routes have standing weather, foes in Seafloor Cavern have Aurora Veil and Groudon's room traps the player's team in Magma Storm. In Reborn each arena has a field that changes moves; it helps the Leader but can be turned against them. | Makes a place and a boss different without more levels. | Reborn players name Leaders whose field can be used or cancelled by a prepared team (search). | An article reports a Reddit player's criticism of Mt. Pyre and the two hideouts in Run & Bun for giving foes lasting Magma Storm and Aurora Veil. | A field that works for both sides suits us; one that helps only the foe is what the complaint is about. Danger for monotype: a field that weakens one type weakens the whole party. Better here only if each field is checked for all 18 types and no type loses its attacks at a required fight. | ['https://romhackguides.com/hacks/run-and-bun/', 'https://stealthoptional.com/news/pokemon-run-and-bun-hack-too-hard/', 'https://www.rebornevo.com/forums/topic/23040-abusing-field-effects/', 'https://www.rebornevo.com/forums/topic/6617-meet-the-gym-leaders/'] |
| 5 | Gym trainers who weaken their Leader | Elite Redux (Emerald; 2.65.1 of Dec 2026). | One player's write-up says that Leaders start with buffs, and that beating the Gym's trainers removes some of them. A search of my own did not confirm it. | Gives optional trainers a purpose besides experience, and lets the player choose how hard the boss is. | The same player calls the fights 'genuinely fun and interesting to play through'. That is about the fights in general, not this rule. | The same player calls the game 'not balanced, not even a little bit'. Again not about this rule. | Interesting for longer story chapters, because the help is open and earned by playing, not hidden. It is one rule for all types. The full buff would need its own measurement, and a weak type that skips trainers would meet the wall. One case only: check the maker's own document before leaning on it. | ['https://www.smogon.com/forums/threads/ardy-presents-solving-pokemon-elite-redux.3760132'] |
| 6 | The level ladder from Badge to Badge | Seven hacks with a table each: Radical Red, Inclement Emerald, Emerald Kaizo, Lucid, Black Pearl Emerald, Elite Redux, Renegade Platinum. | Highest level at Gym 1 / Gym 4 / last Gym / Champion: medians 16 / 42 / 77 / 90. Ours: 11 / 33 / 59 / 72. The climb after the last Gym is 12 levels in the median (4 to 23), 13 in ours. Black Pearl climbs exactly 9 levels each Gym, then 12. | An even ladder avoids a dead stretch in the middle and a wall at the end. | Crystal Legacy's stated aim of a straighter curve is reported as a fix for a mid-game dip and a League spike (search). No player praise for a given ladder was found. | Emerald Kaizo, with 23 levels after the last Gym, is said to need about 23 levels of grinding there and sells very cheap Rare Candies. A Retro Dodo reviewer blames 'difficulty spikes' in Emerald Imperium for tedium. | Raising only the League to 90 leaves 31 levels after Juan, more than any hack here. Keeping today's 13 would put Juan near 77 and ask for about 9.4 levels a Gym instead of 6.9. That is arithmetic, not a proposal: it changes the experience needed in every stretch, evolution timing (Dragon, Steel and Ice are late already) and every measured fight. A longer story between the Gyms could carry it. | ['https://romhackguides.com/hacks/radical-red/level-caps/', 'https://romhackguides.com/hacks/inclement-emerald/level-caps/', 'https://romhackguides.com/hacks/emerald-kaizo/level-caps/', 'https://romhackguides.com/hacks/lucid/level-caps/', 'https://romhackguides.com/hacks/black-pearl-emerald/level-caps/', 'https://romhackguides.com/hacks/elite-redux/level-caps/', 'https://romhackguides.com/hacks/renegade-platinum/level-caps/', 'https://romhackguides.com/articles/hardest-pokemon-rom-hacks/', 'https://retrododo.com/pokemon-emerald-imperium-rom-hack-review/'] |
| 7 | What happens to a party above or below the boss | Radical Red and Elite Redux (soft), Run & Bun and Lucid (hard), Black Pearl Emerald (a switch in Standard), Renegade Platinum and Emerald Kaizo (none listed). | Cap hacks set the cap at, or one level above, the next boss's strongest Pokémon, so the planned gap is about zero. Radical Red: a Pokémon at the cap gains far less experience until the boss falls. Elite Redux: one point a knock-out (search). Run & Bun: none. Black Pearl's Level Limiter is optional outside Nuzlocke mode. No table read plans for a party below the boss. | Radical Red's maker says many hacks can be beaten by overlevelling, and wants players to rethink team and strategy. | One reviewer (in the Story list) found the reduced-grind mode much the same experience with less training. No survey of caps was found. | A Reddit commenter says many hacks now have caps because Radical Red did; some there blame it for a trend (search). Kaizo's thread warns that players who overlevel earlier are shocked by the level-100 League. | Our scaled experience is already a mild form of the soft model, and the owner has closed caps. An optional limiter like Black Pearl's is the only form that takes nothing from players who like to train, and still needs the owner's yes. Our three level steps (at, 1-2 below, 3-4 below) plan for something these hacks do not: a player who comes in low. | ['https://romhackguides.com/hacks/radical-red/level-caps/', 'https://romhackguides.com/hacks/lucid/level-caps/', 'https://romhackguides.com/hacks/black-pearl-emerald/level-caps/', 'https://romhackguides.com/hacks/run-and-bun/', 'https://romhackguides.com/hacks/renegade-platinum/level-caps/', 'https://nuzlockeatlas.com/emerald-kaizo/', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-radical-red-version-4-1-released-gen-9-dlc-pokemon-character-customization-now-available.437688/', 'https://www.pokecommunity.com/threads/499227/', 'https://backloggd.com/u/UselessCleric/review/836658', 'https://lr.us.psf.lt/r/PokemonROMhacks/comments/1e5g6iw/why_is_radical_red_so_hated/ldlzne2'] |
| 8 | One-type teams in hard games: who struggles | Pokémon Reborn (finished), the unmodified Hoenn games and HeartGold/SoulSilver, Smogon's Scarlet/Violet monotype format, Run & Bun and Radical Red (one post). | Reborn players most often name Electric, Ice, Dragon, Rock and Grass as hard. A Hoenn guide puts Ice, Dragon and Electric last. A HeartGold/SoulSilver list has Ghost, Steel, Dragon and Ice nearly impossible, Grass and Dark hard. Smogon's council puts Ice, Psychic, Electric, Grass and Rock in its lowest tier. Our simulator's lowest four are Grass, Psychic, Electric and Fire. | Tells us which types a returning monotype player will expect to be weak. | Players find Bug, Normal and Fire runs manageable and like the planning. One Reborn poster called Ice their easiest (search). | Few early catches, many weaknesses, late strong lines. One player calls monotype in Run & Bun 'quite infeasible' and easier in Radical Red (search, one post). In Emerald a Ground player names Winona, Wallace and Drake; another calls Bug the worst choice. | Grass and Electric are weak in our simulator and in three of the four outside lists each. Rock is our best type and is near the bottom in two. So a type's place depends on the game's catches and bosses, which we control. Rankings differ from ours by format (people, other games), so they raise questions and settle none. The simulator's own order was not confirmed by real games. | ['https://www.rebornevo.com/forums/topic/12002-hardest-mono-run/', 'https://www.rebornevo.com/forums/topic/61242-mono-run-ranking-list/', 'https://unapologeticnerd.com/2018/09/28/best-types-for-a-single-type-run-in-pokemon-ruby-sapphire-emerald-and-oras/', 'https://www.smogon.com/forums/threads/monotype-challenge.3482323/', 'https://www.smogon.com/forums/threads/monotype-type-viability-rankings.3785442/', 'https://www.smogon.com/forums/posts/10857222', 'https://lr.us.psf.lt/r/PokemonHallOfFame/comments/12ywgl6/pokémon_run_and_bun_done'] |
| 9 | Help for a weak type or a wall | Blaze Black 2 (Drayano), Renegade Platinum, Pokémon Reborn. | The hacks widen everything: many more Pokémon early, better stats and moves for weak species, gifts everybody gets. Reborn's type passwords steer early gifts (in the Story papers). In what I read no hack changes a boss because the player's one type cannot beat it. Radical Red's rival team follows the starter, and that is all. | Thin early choice and species nobody would use. | A Smogon poster likes that in Blaze Black 2 'so many pokemon are available and viable', Delibird included. A Renegade Platinum player was glad to find in the documents that Wormadam had been improved. | One poster dislikes changed stats: 'I don't think I should have to study a changelog'. A National Dex 'kind of messes with the identity of a region', says another. | Our first-two-slots swap by the player's type is unusual; I found no model for it and no opinion on it. If players learn of it, it should read as the boss preparing, not as pity. The design forbids stat buffs for one type, so catches, moves and boss teams remain for Grass at Winona or Psychic at Wally Mauville. Showing species changes inside the game answers the changelog complaint. | ['https://www.smogon.com/forums/threads/favorite-hack-game.3482988/', 'https://www.smogon.com/forums/threads/ardy-nuzlockes-renegade-platinum.3692566/', 'https://www.smogon.com/forums/posts/10237968/', 'https://nuzlockeuniversity.ca/2020/09/22/the-definitive-guide-to-a-renegade-platinum-nuzlocke/', 'https://romhackguides.com/hacks/radical-red/'] |
| 10 | Information before a boss | Run & Bun and Renegade Platinum (documents and calculators outside the game); a developer's question about team boards on Gym signs in pokeemerald. | Full teams stand in documents or fan sites. Players read them, plan, and return. One developer tried to show the Leader's whole team on the sign before the Gym. No released hack with such a board was found. | A first loss to something nobody could have known. | 'Try again with another team is exactly the point', writes one Smogon poster; a second says making the player stop, think and change the team is the goal. | A third says players of Run & Bun are 'forced to constantly check opponents moveset on their wiki', and that reading movesets first removes the challenge. The Emerald Imperium reviewer dislikes fights that need trial and error. | Our order is close to what both sides want: before the first try the ace's level and the mentor's two or three Pokémon, after a loss what felled you and one answer. A full team board before the first try would move us toward the complaint; after a loss it would not. If advice shrinks from Gym 4, shift from naming the answer to naming the danger rather than going silent: full advice is still worth about 16 to 28 points to an under-levelled party there. No hack that fades its help was found, so this is reasoning. | ['https://www.smogon.com/forums/threads/unpopular-opinions.3530232/page-687', 'https://www.smogon.com/forums/threads/ardy-nuzlockes-renegade-platinum.3692566/', 'https://www.pokecommunity.com/threads/pokeemerald-team-preview-in-overworld.498199', 'https://retrododo.com/pokemon-emerald-imperium-rom-hack-review/'] |
| 11 | Raising many Pokémon and not only six | Renegade Platinum, Radical Red, Lucid, Elite Redux, Run & Bun; official games for the habit itself. | Rotation comes from bosses that need different answers. It becomes cheap through a lift to the current cap (Lucid's key item, Run & Bun's Endless Candy, Elite Redux's Candy Box), a PC reached anywhere (Lucid), or a trainer who trains the team (Renegade Platinum's Solaceon trainer). | A new catch can be tried at the next boss, not an hour later. | Renegade Platinum's guide tells players not to stay with one six and to rotate. A Radical Red reviewer: 'Maybe you just need to change your party'. One Smogon poster keeps a core and rotates the rest because boxes and shared experience make it easy (search). | One player of an official game stops rotating once six are found (search). A tier list says an Erratic grower needs about twice the foes of a Medium Slow one and stays behind until about the seventh Gym. Grinding is called 'tedious for no reason'. | For goal B this is the central gap: every hack read that expects a wide box gives the levels away. Exp. Candy rewards are among our dropped ideas, and the owner wants no faster experience. What stays is wild catches that join near the team and story fights that ask for other members. That supports rotating perhaps 8 to 12; no source shows players wanting to bring 38 to 69 families to 100. Slow growers (53% of Dragon's families) would need more fights by the same rule. | ['https://nuzlockeuniversity.ca/2020/09/22/the-definitive-guide-to-a-renegade-platinum-nuzlocke/', 'https://retrododo.com/pokemon-radical-red/', 'https://pklucid.github.io/Pokemon-Lucid', 'https://romhackguides.com/hacks/run-and-bun/', 'https://www.pokecommunity.com/threads/499227/', 'https://www.smogon.com/forums/threads/pokemon-ruby-sapphire-and-emerald-in-game-tier-list-gp-1-1.3752689', 'https://www.smogon.com/forums/threads/unpopular-opinions.3530232/page-687', 'https://bulbagarden.net/threads/do-you-rotate-your-team.111277/', 'https://www.smogon.com/forums/posts/10740316'] |

## Could not be read (as handed in)

- {"url": "https://www.pokecommunity.com/threads/whats-the-best-way-to-add-difficulty-pros-cons.444011/", "why": "Refused (403). The best single page on what hack makers and players call good or cheap difficulty."}
- {"url": "https://www.reddit.com/r/PokemonROMhacks/comments/1e5g6iw/why_is_radical_red_so_hated/", "why": "Reddit is closed to automated readers. The liveliest argument about the best-known hack with a League at 85: caps, required teams, boss rush. Address rebuilt from a search result; not opened."}
- {"url": "https://www.pokecommunity.com/threads/pok%C3%A9mon-radical-red-version-4-1-released-gen-9-dlc-pokemon-character-customization-now-available.437688/", "why": "Refused. The maker's own reasons for the soft cap and years of players' replies."}
- {"url": "https://www.rebornevo.com/forums/topic/61242-mono-run-ranking-list/", "why": "Refused (403). Players' order of all types in a long, hard game; the nearest outside check on our weak types."}
- {"url": "https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07", "why": "Did not load. Says exactly what Run & Bun's praised AI knows and how it chooses."}
- {"url": "https://www.tvtropes.org/pmwiki/pmwiki.php/YMMV/PokemonRadicalRed", "why": "Refused (403). Lists the fights players hate and the tricks that break them."}
- {"url": "https://bulbagarden.net/threads/do-you-rotate-your-team.111277/", "why": "Refused (403). A whole thread on why people do or do not rotate; matters for the goal of a whole roster at level 100."}
- {"url": "https://backloggd.com/games/pokemon-blaze-black-2-redux/", "why": "Refused (403). Player reviews of a hard hack with no cap found on the pages read, our nearest model for difficulty."}

## Not reached (as handed in)

- First-hand documents of Renegade Platinum, Blaze Black 2 Redux, Elite Redux and Radical Red: levels and rules come mostly from one fan site
- Blaze Black 2 Redux's level ladder: no table found (one page gave 404)
- Whether Elite Four fights in these hacks allow healing or team changes between members (one search, no answer)
- Player opinion on doubles in the League: nothing found, and no search was made for it alone
- Emerald Imperium's AI and documents: one search, nothing on how it behaves
- Player views on a boss team that changes with the player's type: one search, no model and no opinion found
- Elite Redux's rule that Gym trainers remove a Leader's buffs: one player's account; the maker's document was not read
- Win rates by type published by any hack: none seen on the pages read; no search was made for this alone
- Finished one-type runs of Radical Red, Inclement Emerald, Lucid or Emerald Kaizo: three searches found none
- Videos and Discord servers, where most of this talk probably is
- How players feel about slow growers in hacks ending at 90 to 100: only an official-game tier list was found
