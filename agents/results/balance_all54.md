# Balance round on the 54 games of `all54`

Three starters of each of the 18 types, played by Haiku players at high effort on the current `master` game. Sources:
[`bosses_all54.md`](bosses_all54.md) and `.csv`, and the Reviews section of [`agent_reports.md`](agent_reports.md).
Nothing was simulated, played or changed for this digest. The boss tables are from all 54 games (re-collected while
this was written); the reviews are from the 52 games collected when they were read.

**How to read it.** "First try" is the first meeting with a boss. Good, neutral and bad are the player's type against
the boss's type, by `matchup()` in `agents/sim/bands.py`. Small groups swing widely: with 9 games, one game is 11
points. "Outside" below means more than 10 points from the target. "Levels" are the player's strongest Pokémon and the
team's average, minus the boss's ace, at the first try (medians). Training minutes are all the time between a first
loss and the last try at that boss, so they can hold other errands.

## 1. Bosses against their targets

Targets (good / neutral / bad): Gyms 1 to 3 as they were (81 to 91% overall), Gyms 4 to 6 75/65/50, Gyms 7 and 8
70/55/40 (Juan about 55), Elite Four about 80, Wallace 70 to 75.

| Boss | All first tries | Good | Neutral | Bad | Levels (top, average) | Median minutes after a loss | Verdict |
|---|---|---|---|---|---|---|---|
| Roxanne | 63% (34/54) | 67% (10/15) | 62% (13/21) | 61% (11/18) | +1, +0.5 | 19 | **below** 81-91 |
| Brawly | 48% (26/54) | 73% (11/15) | 42% (10/24) | 33% (5/15) | +1, 0 | 22 | **far below** 81-91 |
| Wattson | 85% (46/54) | 78% (7/9) | 86% (31/36) | 89% (8/9) | +2, +1 | 12 | on target |
| Flannery | 70% (38/54) | 67% (8/12) | 81% (22/27) | 53% (8/15) | -1, -2.4 | 19 | neutral **above** |
| Norman | 74% (40/54) | 89% (8/9) | 71% (32/45) | none | +1, -1 | 13 | good **above** |
| Winona | 67% (36/54) | 75% (9/12) | 70% (21/30) | 50% (6/12) | -1, -3 | 15 | on target |
| Tate & Liza | 81% (44/54) | 100% (12/12) | 78% (28/36) | 67% (4/6) | +2, -1 | 9 | **above**, all three |
| Juan | 80% (43/54) | 89% (8/9) | 73% (22/30) | 87% (13/15) | +3, -1 | 15 | **above**, all three |
| Sidney | 89% (47/53) | 100% (9/9) | 89% (34/38) | 67% (4/6) | +5, +1 | 6 | a little above 80 |
| Phoebe | 79% (42/53) | 100% (3/3) | 82% (31/38) | 67% (8/12) | +5, 0 | 2 | on target |
| Glacia | 89% (47/53) | 100% (14/14) | 81% (22/27) | 92% (11/12) | +5, 0 | 2 | a little above 80 |
| Drake | 79% (42/53) | 100% (8/8) | 79% (26/33) | 67% (8/12) | +5, 0 | 0 | on target |
| Wallace | 92% (45/49) | 89% (8/9) | 93% (25/27) | 92% (12/13) | +5, 0 | 2 | **far above** 70-75 |

- **Whole League on the first run:** 21 of 49 champions (43%) won all five without a loss. The target of about half is
  nearly met. Making Wallace harder lowers it (at 72% for him, about 1 in 3).
- **Levels:** players are about level with the ace on average at every Gym, a little under at Flannery and Winona. At
  the League their strongest Pokémon is about 5 above and the average is level.
- Five of the 54 games have no Wallace try on record.

### Rivals, Wally and villains

| Fight | First try | Levels (top, average) | Old target in `bands.py` |
|---|---|---|---|
| May, Route 103 | 87% (47/54) | +2, +2 | 98 |
| May, Rustboro (no retry) | **55%** (27/49) | +1, 0 | 90 |
| May, Route 110 | **62%** (32/52) | +5, +3 | 77 |
| Wally, Mauville | 80% (43/54) | +3, +1 | 87 |
| May, Route 119 | 80% (43/54) | +9, +6.5 | 79 |
| Wally, Victory Road | 79% (42/53) | +7, +4 | 64 |
| May, Ever Grande | 79% (42/53) | +8, +4 | 65 |

Magma and Aqua fights: 94 to 100%, easier, as wanted.

## 2. Types

First tries lost and training after losses, over Gyms, League, rivals, Wally, villains and rematches.

| Type | Gyms lost | League lost | All bosses lost | Training minutes, total | Losses over 20 min |
|---|---|---|---|---|---|
| Grass | 10/24 | 3/15 | 25/105 | 353 | 5 |
| Dark | 8/24 | 3/15 | 23/108 | 298 | 5 |
| Poison | 9/24 | 1/14 | 18/106 | 261 | 5 |
| Fairy | 9/24 | 3/15 | 18/108 | 236 | 5 |
| Fire | 9/24 | 3/15 | 20/107 | 217 | 4 |
| Dragon | 9/24 | 1/15 | 23/109 | 214 | 4 |
| Steel | 6/24 | 1/10 | 15/95 | 213 | 6 |
| Electric | 6/24 | 3/15 | 17/106 | 200 | 4 |
| Ground | 9/24 | 1/15 | 14/109 | 167 | 3 |
| Ice | 8/24 | 1/14 | 17/109 | 155 | 2 |
| Psychic | 4/24 | 3/14 | 16/107 | 144 | 2 |
| Water | 10/24 | 1/14 | 17/108 | 135 | 0 |
| Normal | 6/24 | 3/15 | 13/109 | 114 | 1 |
| Ghost | 6/24 | 3/15 | 13/115 | 105 | 3 |
| Bug | 4/24 | 4/15 | 17/107 | 104 | 1 |
| Fighting | 5/24 | 2/15 | 16/107 | 104 | 2 |
| Flying | 2/24 | 2/15 | 8/103 | 93 | 2 |
| Rock | 5/24 | 0/15 | 12/109 | 78 | 1 |

**Hardest:** Grass, Dark, then Poison, Fairy, Fire, Dragon. **Easiest:** Rock and Flying, then Normal and Ghost.

### Worst type against boss (three games each)

| Type, boss | Lost first try | Minutes per losing game |
|---|---|---|
| Ground, Brawly | 3/3 | 26, 52, 15 |
| Poison, Roxanne | 3/3 | 19, 42, 25 |
| Dragon, Flannery | 3/3 | 26, 22, 32 (2 to 4 levels under) |
| Steel, Brawly | 3/3 | 35, 23, 21 |
| Fire, Brawly | 3/3 | 10, 20, 38 |
| Dark, Brawly | 3/3 | 11, 29, 30 |
| Grass, Winona | 3/3 | 9, 14, 37 |
| Grass, Brawly | 3/3 | 33, 4, 45 |
| Psychic, Wally in Mauville | 3/3 | 13, 19, 28 |
| Fairy, Winona; Fairy, May in Ever Grande | 3/3 each | up to 22 and 32 |

Also 3 of 3, shorter: Water at Roxanne, Ice at Flannery and Norman. In Rustboro (no retry) Bug, Dragon, Fighting,
Ground and Steel lost all three; on Route 110 Dragon, Electric and Normal. Longest single stretches: Steel at Maxie on
Mt. Chimney 63 min, Ground at Brawly 52, Poison at Tate & Liza 51.

## 3. What the reviews say

465 reviews from 52 games. The counts are of reviews that mention the theme, found by key words and spot-checked, so
read them as about right, not exact. One game writes about nine reviews, so "games" is given too.

### Drags

| What | Reviews (games) | In their words |
|---|---|---|
| Grinding wild Pokémon for levels | 127 (48) | "Training is slow because Route 104 wild fights knock out the low-level party quickly." / "The grind to level 48-50 was a bit long" |
| Few or no good answers for the type | 82 (42) | "a monotype Poison team has almost no answer to Rock, Ground or Steel" / "it needs more bug answers to Water and Ice before the last gyms" |
| Long walks and backtracking | 70 (41) | "Long walks between towns with no bike or Surf until late get tedious." / "Long walks between towns and repeated Pokémon Center trips slow things down a bit." |
| Long boss fights (healing Leaders, status chains) | 54 (35) | "he heals his Pokémon with Hyper Potions between turns, so a fight becomes a stall" / "Norman's battle is long (25 turns of auto)" |
| Healing trips | 53 (31) | "wild grass on Route 104 keeps knocking my lead out" / "a lot of wild battles ... and healing trips back and forth to Rustboro" |
| Gym mazes, mostly Petalburg | 47 (37) | "Petalburg Gym is a maze of rooms with a trainer gauntlet before Norman" / "the Gym's maze of doors ... is a slog with a confusing layout" |
| Credits are long | 36 (28) | "the credits take dozens of button presses" / "The Hall of Fame credits are long to sit through" |
| Trainers or grunts in a row on routes | 30 (25) | "The Mt Chimney stretch is a bit long with many grunts in a row" / "Too many trainers on Route 120 and in the gym made travel feel slow." |

### Confusions

Only 110 reviews name a confusion, and many say "nothing major".

| What | Reviews (games) | In their words |
|---|---|---|
| Type matchup not told before the loss | 24 (19) | "nothing signposts that Ground is the only answer to Electric" / "nothing in the gym tells you that Fairy moves are resisted by Fire" |
| Where to go next, story gates, quest text | 19 (16) | "the road stays closed until Maxie is beaten with no hint why" / "the quest text should name the place" |
| Petalburg Gym: the way to Norman, "no way" messages, door signs | 18 (16) | "The 'no way to Norman' message appeared before the gym's trainers were cleared" / "nothing hints which door leads on" |
| Move-learn prompt and TMs | 11 (10) | "the move-learn prompt asks for a slot with no clear on-screen hint" / "TM learning gave no choice of which move to forget" |
| Battle readouts (double targets, mid-battle type change, weather) | 11 (11) | "the foe targeting in double battles ... shifts as foes faint" / "the weather change is easy to miss" |
| Mossdeep and other Gym layouts | 11 (10) | "it was not clear which door led to the gym leaders' room" / "The Trick House statues in Mossdeep's Gym approach are a bit confusing" |
| Long or cut dialogue | 5 (5) | "the aide's text is cut off" / "the Pokénav/TM messages stack up in one wall of text" |
| Levels and size of the next team not shown | 3 (3) | "it is not clear how many Pokémon are left in Brawly's team" / "no hint about what level a gym wants" |

### Fun

| What | Reviews (games) | In their words |
|---|---|---|
| Boss fights that test the team | 271 (52) | "Winona's ... team was a real puzzle ... needing Rock Tomb from TM06 and a rethink made it feel earned." / "a fun double-battle gym with a clear theme" |
| Strong Pokémon carrying the team | 161 (51) | "the Golem/Solrock core felt strong from the middle of the game" / "Abomasnow, Avalugg, Beartic and Glalie carry the fights" |
| The one-type rule as identity and puzzle | 151 (48) | "Ice monotype is a fun, distinctive challenge" / "The monotype rule makes the Gyms feel like a fair puzzle" |
| Story beats and set pieces | 97 (46) | "Weather Institute and Steven's hidden Pokémon scene were good moments." / "the Furfrou/Kangaskhan/Farigiraf guardian trials are a nice touch" |
| Gym gimmicks (Wattson's doors, the twins) | 57 (40) | "the gym's rigged-door puzzles and the double-battle trainers were fun" / "had to read each Pokémon and swap attacks" |
| Rewards (TMs, Surf) | 47 (33) | "Aerial Ace TM was a welcome answer to Brawly's all-Fighting team" / "The Mind Badge reward (TM45 Calm Mind) was a nice touch." |
| Beating a bad matchup by coverage and switching | 46 (30) | "a real puzzle for a water-only team" / "made me think about the team instead of spamming" |
| Catching and building a varied team | 30 (24) | "catching Wurmple, Nincada ... along the early routes felt rewarding" / "The team is fun to build around" |

## Did the team feel powerful?

166 reviews say how strong the team felt (read and labelled by hand). **Yes: 53. Yes, with a reservation: 79. No
(thin, fragile or weak): 34.** 23 of the 34 are from the first 3 hours.

| Type | Yes | Yes, but | No | What makes them say no or "but" |
|---|---|---|---|---|
| Ice | 4 | 5 | 6 | few Ice catches early; Rock, Fighting, Steel and Fire hit hard |
| Dark | 3 | 6 | 4 | only Normal attacks until TMs; Fighting and Fairy |
| Steel | 0 | 4 | 4 | three Pokémon early; only Steel attacks; status chains; Fire and Fighting |
| Dragon | 2 | 4 | 4 | narrow early pool (Noibat, Goomy, Bagon); Fire Gym; Ice |
| Bug | 3 | 3 | 3 | Fire, Flying, Rock; few answers |
| Poison | 2 | 4 | 2 | frail Ekans and Nidorina; Ground and Psychic |
| Grass | 3 | 4 | 2 | Flying and Fire |
| Fire | 4 | 7 | 2 | frail Growlithe and Vulpix; Rock and Ground |
| Ground | 5 | 5 | 2 | Water, Grass, Fighting; team leans on two or three |
| Electric | 2 | 3 | 1 | Ground (May's Mega Excadrill, Wallace) |
| Psychic | 2 | 5 | 1 | few moves ("samey"); Dark and Ghost |
| Ghost | 5 | 4 | 1 | moves that do nothing to Normal |
| Normal | 3 | 4 | 1 | Rock, Ghost; weak before Taillow evolves |
| Water | 1 | 5 | 1 | relies on TMs against Flying, Fairy, Dragon |
| Rock | 4 | 3 | 0 | few early picks |
| Fairy | 6 | 5 | 0 | Fire and Steel Gyms |
| Fighting | 2 | 7 | 0 | Flying, Psychic, Fairy, Ghost |
| Flying | 2 | 1 | 0 | Electric, Rock |

Late evolution was not given as a reason.

### Pokémon called dull, weak-looking, boring or disappointing

**None.** No review calls any Pokémon dull, boring, ugly or disappointing, or complains about how one looks. So there
is no sprite request from this round. These were named as **weak in play** (not in looks):

| Pokémon | Run | Said |
|---|---|---|
| Venipede | bug-average-0 | Poison moves nearly useless against Geodude |
| Goomy, Dratini | dragon-average-0 | fragile against Fighting |
| Axew, Goomy | dragon-average-2 | weak early moves, no real Dragon move for Axew |
| Electrike | electric-average-1 | still weak, needs levels |
| Hatterene | fairy-average-2 | weak point at level 67 |
| Machop | fighting-average-0 | fragile |
| Growlithe, Vulpix | fire-average-1 | fragile |
| Diglett | ground-average-1 | fragile line |
| Ekans, Nidorina | poison-average-2 | fragile early |
| Honedge | steel-average-1 | hits hard but fragile |
| Celesteela | steel-average-1 | clearly underlevelled |

## 4. Why nobody scored 9 or 10

No review gives a reason for not scoring higher, so this is read from what the 8s complain about. Of 217 reviews with
8 out of 10 (all 52 games): grinding 44, long walks 38, long credits 35, few answers for the type 27, Gym layouts 23,
long boss fights 22, healing trips 20, Petalburg maze 20, route trainers 16, League requirements 16.

- What pulls a score to 6 (41 reviews): grinding (14) and long boss fights (10, a quarter of them).
- About a dozen reviews say the end was **too easy** ("the bosses fell to auto play", "a higher level curve or tougher
  Elite Four would add stakes", "felt powerful ... maybe too much").
- So the 8s are missing less waiting between the good parts, an earlier answer when the type is walled, and an ending
  with more bite.

## Tickets for the owner

| Ticket | Question |
|---|---|
| BAL-006 (reopened) | Roxanne and Brawly below the old 81 to 91% |
| BAL-009 | Tate & Liza too easy |
| BAL-010 | Juan too easy, most for bad matchups |
| BAL-011 | Flannery and Norman by matchup (small gap) |
| BAL-012 | Wallace too easy, against the clear rate |
| BAL-013 | Rival fights in Rustboro and on Route 110 |
| BAL-014 | Worst type and Gym pairs |
| BAL-015 | Types that feel weak early |

## For the other teams (not balance, not filed)

- Petalburg Gym: players cannot tell the way to Norman; the "no way" message is partly the players' tool.
- Mossdeep Gym's statues and warps read as a maze (BAL-002 was archived without change).
- A missing hint about the Gym's type answer before the first loss.
- Story gates with no reason given (Route 112, cable car); quest text that names the wrong place or not the place
  (Captain Stern); the legends and rematches needed for the League are learned late.
- Move-learn prompt: players say the four current moves or the keys are not clear.
- Credits are still called long (UI-015 is done).
- Tools: a `heal` call in the Champion's room walks into Wallace and the fight is not shown; the move-learn prompt left
  on the title screen after the credits.
