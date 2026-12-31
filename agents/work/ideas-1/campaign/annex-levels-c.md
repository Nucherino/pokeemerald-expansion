# Direction C, The Long Weather: annex to the second final text

*Round `ideas-1`, seat player-experience.lead, Dec 31, 2026. Nothing built, played or simulated. This annex holds the
level ladder, the runs behind every level figure of the paper (`final2-campaign-c.md`), where today's villain fights
go, and one line for each should-fix of the two reviews.*

## 1. Whose figures these are

- **The model** is `model_c.py`, beside this file (`python3 model_c.py`, `python3 model_c.py --more`). It is mine, written
  for this text. It uses the formula, the trainers and the required lists of `agents/orchestrator/level_curve.py`
  (imported, read only) and does what the tool's `--plan` cannot: a fight of today that C raises is raised in place
  (every level of the team moved by the same number), Archie's fight is moved to Mt. Pyre, Shelly's Seafloor fight is
  dropped, Juan comes last, and the hall's trial follows the party's level. Its first four rungs equal the tool's
  figures for today (14, 17, 26, 32).
- **The tool's lower bound** is `level_curve.py --plan final2-plan-c.txt`: the new fights only, every fight of today
  at today's level. At Sidney's door: medium-fast 92 with all fought, 89 with three quarters, slow 88 and 85, forced 77.
- **Not a measurement, either of them:** no wild battles, every member there from the start, one member sent out
  against one foe in six. A raised team keeps its species, so a raised Wingull pays as a Wingull: the model is low
  there (the engineering answer's point on re-levelling). Nobody but me has read `model_c.py`.
- **Forced** means the tool's required lists, which name fewer fights than `forced-fights.md`; the balance seat's
  forced team stood 3 levels higher than this model's at Wattson and Flannery today. For new roads it is the share
  the plan writes; the column "1 in 10" sets every new road to one fight in ten, as the balance answer did.
- The balance seat's own model of the first paper is not stored and no figure of it is used here.

## 2. The ladder: every rung, today and in C, and the six on arrival

|Rung (chapter, who; a level is the team's highest)|Today|C|Medium-fast: all|three quarters|forced|forced, 1 in 10 of new roads|Slow: all|three quarters|forced|
|--|--|--|--|--|--|--|--|--|--|
|Roxanne, Badge 1|11|11|14|13|6|6|13|12|6|
|Brawly, Badge 2|16|16|17|16|8|8|16|15|8|
|Wattson, Badge 3|25|25|26|25|14|14|25|23|13|
|Flannery, Badge 4|33|33|32|31|21|21|31|29|19|
|2 Route111 and the tower's foot: 10 trainers (new)|none|32|33|31|23|23|31|30|21|
|2 Tabitha, the Dry Post (new)|none|35|38|36|29|24|36|34|27|
|Norman, Badge 5|34|38|39|37|30|27|37|35|29|
|3 the Wreck: 6 trainers (new, optional)|none|41|40|38|32|29|38|36|30|
|3 Matt, the Wreck (new, optional)|none|44|43|41|32|30|40|39|30|
|Winona, Badge 6|42|44|48|45|33|31|45|43|31|
|4 Mt. Pyre and the hideouts: 10 trainers (new)|none|48|48|46|35|33|46|44|33|
|4 Archie, Mt. Pyre (today's Seafloor fight, moved)|50|50|52|50|40|34|49|47|38|
|4 Tabitha, Magma Hideout (raised in place)|38|48|53|51|41|36|50|48|39|
|4 Maxie, Magma Hideout (raised in place)|40|51|53|51|41|36|50|48|39|
|4 Matt, Aqua Hideout (raised in place)|39|52|53|51|41|36|50|48|39|
|Tate & Liza, Badge 7|50|55|57|55|44|40|55|52|42|
|5 Tabitha and a Magma grunt, the clash (today's pair, raised)|52|58|60|57|46|43|56|54|44|
|6 storm crews, Marked Hoenn: 12 trainers (new)|none|60|61|59|49|46|58|56|46|
|7 the Posts: 35 trainers, five a Post (new)|none|65|64|62|52|47|61|59|49|
|7 Watch Leader at the first Post held (rematch team)|62|62|66|64|54|47|63|60|51|
|7 Watch Leader at the fourth Post held (rematch team)|62|68|72|69|59|53|68|66|56|
|7 Watch Leader at the seventh Post held (rematch team)|62|70|76|74|63|55|72|70|59|
|8 Seafloor Cavern: 22 trainers (new)|none|73|77|74|63|55|73|70|59|
|8 Matt, the Trench (new)|none|76|82|79|67|56|77|75|63|
|9 Magma Hideout: 22 trainers (new)|none|77|82|79|68|57|78|75|64|
|9 Tabitha, the Furnace (new)|none|81|86|84|72|59|82|79|68|
|10 the currents: Route132 to Route134's 24 trainers (raised behind the gate)|35|82|87|84|73|60|82|80|69|
|10 the last keeper's three, the hall (new; the party's level, 85 at least)|none|85 to 89|89|86|74|61|84|82|71|
|11 the last crews on Mt. Pyre: 8 trainers (new)|none|87|89|86|75|62|85|82|71|
|11 Sootopolis Gym's 10 trainers (raised)|50|87|92|89|78|62|87|84|74|
|11 Juan, Badge 8|59|90|93|90|78|62|88|85|74|
|12 the 12 grunts at the six spots (raised; three spots needed)|54|90|93|90|79|64|88|85|74|
|12 Maxie, Terra Cave, and Archie, Marine Cave (wardens, raised, optional)|55|92|96|93|81|69|91|88|77|
|12 Victory Road's 16 trainers (raised)|57|91|97|94|81|69|92|89|77|
|12 Wally, Victory Road (raised)|64|91|99|96|81|69|94|91|77|
|12 the rival, the League's door (raised)|66|92|99|96|82|70|94|91|78|
|12 Sidney|67|93|100|96|83|71|95|91|78|
|12 Phoebe|68|94|100|97|83|72|95|92|79|
|12 Glacia|71|96|100|97|84|73|95|92|79|
|12 Drake|70|95|100|98|85|74|96|92|80|
|12 Wallace|72|97|100|98|85|75|96|93|81|

- The hall's trial stands at the party's level, 85 at least, so its "C" column is 85 to 89.
- The Watch's Leaders stand at 62, 64, 66, 68 for the first four Posts held and 70 after.

## 3. The six against each boss (party less the boss's top)

|Boss|Top in C|Medium-fast, all|Medium-fast, three quarters|Slow, three quarters|Medium-fast, forced|Slow, forced|
|--|--|--|--|--|--|--|
|Roxanne, Badge 1|11|+3|+2|+1|-5|-5|
|Brawly, Badge 2|16|+1|+0|-1|-8|-8|
|Wattson, Badge 3|25|+1|+0|-2|-11|-12|
|Flannery, Badge 4|33|-1|-2|-4|-12|-14|
|2 Tabitha, the Dry Post (new)|35|+3|+1|-1|-6|-8|
|Norman, Badge 5|38|+1|-1|-3|-8|-9|
|Winona, Badge 6|44|+4|+1|-1|-11|-13|
|Tate & Liza, Badge 7|55|+2|+0|-3|-11|-13|
|5 Tabitha and a Magma grunt, the clash (today's pair, raised)|58|+2|-1|-4|-12|-14|
|7 Watch Leader at the first Post held (rematch team)|62|+4|+2|-2|-8|-11|
|7 Watch Leader at the fourth Post held (rematch team)|68|+4|+1|-2|-9|-12|
|7 Watch Leader at the seventh Post held (rematch team)|70|+6|+4|+0|-7|-11|
|8 Matt, the Trench (new)|76|+6|+3|-1|-9|-13|
|9 Tabitha, the Furnace (new)|81|+5|+3|-2|-9|-13|
|11 Juan, Badge 8|90|+3|+0|-5|-12|-16|
|12 Sidney|93|+7|+3|-2|-10|-15|
|12 Wallace|97|+3|+1|-4|-12|-16|

- The balance seat's rule calls more than 4 either way a fault. A six that fights everything stands 5 to 7 above at
  the seventh Post, Matt (Trench), Tabitha (Furnace) and Sidney; a forced six stands 7 to 16 under from Norman on (medium-fast 7 to 12, slow 9 to 16).
- **Inside the 27 cells** (they end 3 to 4 below the ace): the medium-fast six at three quarters (1 under to 4
  above) and the slow six at three quarters (0 to 5 under). The full six and the forced six stand outside them.
- Today, by the balance answer: forced 8 to 15 under from Norman to Juan. C does not cure the forced team.
- If more of each new road is required (model, medium-fast, forced): at three quarters the six stand 3 under Matt
  (Trench), 2 under Tabitha (Furnace), 6 under Juan, 5 under Sidney; at all of it 2 above, 2 above, 1 under, 1 under.

## 4. More runs of the model (`--more`)

|Run|At Juan|At Sidney|At Wallace|
|--|--|--|--|
|slow, all fought, friendship x1.2 from the start (an upper bound)|92|99|100|
|slow, three quarters, friendship x1.2|89|95|97|
|medium-fast, three quarters, friendship x1.2|94|100|100|
|medium-slow, all fought|91|98|100|
|medium-slow, three quarters|88|95|96|
|fluctuating, all fought|83|89|90|
|the type's legendary (slow, joins at 50 after the clash) in a six that fights all|86|93|95|
|the same in a six that fights three quarters|84|90|92|
|the same in a forced six|74|79|81|
|a roster of 48 taking turns, all fought|55|60|61|

- **To reach 100 at Sidney's door:** a medium-fast six at three quarters needs 24 more optional trainers of three
  Pokémon at 90 before the League; a slow six that fights everything needs 34; a slow six at three quarters, 71.
- The tool's own `--need 100` on the first final plan asked for 19 more trainers at par (32 at three quarters): the
  code reviewer's run.

## 5. Levels that move and are not rungs of the road

|What|Today|C|Rests on|
|--|--|--|--|
|The type's legendary, on `SkyPillar_Top`|50, met before Juan (59)|50, met after the clash (58): owner's question 6|`monotype.c` 833; today 9 under the next boss, in C 8|
|The six spots' Pokémon (Cave of Origin, Desert Ruins, Island Cave, Ancient Tomb, Terra Cave, Marine Cave)|50, 51, 52, 53, 54, 55|84, 85, 86, 87, 88, 89|`legendary_spots.h`: "under Juan's ace"; today's plus 34|
|The 12 grunts at the spots|48 to 54|84 to 90|today's plus 36; behind Badge 8, so safe to raise|
|Maxie in Terra Cave, Archie in Marine Cave|53, 55|91, 92, as wardens|their ids and shift rows are kept|
|Victory Road's 16 trainers|54 to 57|88 to 91|today's plus 34; behind Badge 8|
|Wally; the rival|62, lead 64; 64, lead 66|89, lead 91; 90, lead 92|`rivals.h`|
|Sootopolis Gym's 10 trainers|49, 50|86, 87|the Gym is shut until chapter 11|
|Route132 to Route134's 24 trainers (42 Pokémon)|32 to 35|79 to 82|behind the gate at Pacifidlog until chapter 10|
|Trial guardians 1 to 3|the party's average, at least 25, 36, 46|the same|trials stay after Badges 3, 5, 7|
|The hall's trial|none|the party's average, at least 85|the trials' own rule, a fourth stage|
|Totem Den, by Badges|15, 19, 24, 29, 31, 33, 42, 46; 66 after the credits|as today to Badge 6; by stage 42, 48, 58, 63, 67, 72 (clash, Watch, Trench, Furnace, hall, lock), 74 with Badge 8; 91 after the credits|`trials.c`: today 17 and 21 under the next boss, 6 under Wallace after the credits; about the same distances|
|Wild cap|the next Leader's ace less 8 (Juan's for the whole second half: about 80)|the stage's next boss less 8|`monotype.c` 312 to 343; needs the stage key|
|Route trainers of the sea road, Route124 to Route131 (57)|31 to 36|as today|on the road to Badge 7: raising them would be a wall; they stay 20 under, as today|
|The Leaders' daily rematches after the credits|62|not set here| |

## 6. Today's villain fights: stay, move or go

|Fight of today (`docs/STORY.md`)|In C|
|--|--|
|Mt. Chimney: Tabitha 26, Maxie 28|stay|
|Weather Institute: Shelly 31|stays|
|Mt. Pyre's four grunts|stay; Archie's fight for the Orb is added there (today's Seafloor team, 50)|
|Magma Hideout: Tabitha 38, Maxie 40|stay, raised to 48 and 51|
|Aqua Hideout: Matt 39|stays, raised to 52; Kyogre wakes meanwhile|
|Space Center: seven grunts; Maxie 52 and Tabitha 40 against the player and Steven|the grunts stay; the pair becomes Tabitha and a Magma grunt at 58 on the same two ids; Maxie refuses and watches|
|Seafloor Cavern: five grunts, Shelly 44, Archie 50|the grunts stay; Shelly's fight goes (she is the camp of chapter 4); Archie's is the one moved to Mt. Pyre; Room 9 holds the empty chamber and Archie|
|Terra Cave: Maxie 53; Marine Cave: Archie 55|stay as wardens' tests at 91 and 92, optional as today|
|Twelve grunts at the six spots|stay, as the wardens' crews, 84 to 90|
|New: Tabitha 35 (Dry Post), Matt 44 (Wreck, optional), Matt 76 (Trench), Tabitha 81 (Furnace)|five bosses to build for 18 types with the clash's pair|

## 7. The should-fixes of the two reviews, one line each

- **Obedience (S1):** read in the review, not by me: with seven Badges a traded Pokémon obeys to level 80. Obedience
  joins the list that follows the stage key, with a unit test.
- **The legendary's level (S2):** kept at 50; the model puts it at 90 to 93 at Sidney's door, at or under every ace;
  every boss from the Watch on is measured with and without it; owner's question 6.
- **Chapter 5's place (S3):** the Space Center is back in the row; Room 9 holds the empty chamber and Archie, no fight.
- **Archie and Maxie "come along" (S4):** they stand at the camp and before the boss's door and do not fight; no back
  picture is drawn.
- **The hall scene (S5):** written anew for a mentor who watches: `final2-sample-c.md`, 13 boxes by type.
- **The gaps (S6):** part 3 above gives both ends and the team between; the forced gap is owner's question 4.
- **What makes chapters 2 and 3 required (S7):** chapter 2 by Norman's shut Gym (he is at the desert until Tabitha
  falls); chapter 3 is optional and its plan shares are 0.
- **Posts on trial maps (S8):** six of the seven stand on a map that is a trial place for some type; trials end before
  chapter 5, so no clash in time. "Post" now means a Leader's place only; nobody was placed on a map.
- **Chapter 5's second foe** (code review): a Team Magma grunt, on the id of today's second.
- **Birch's first asking** (code review): in `LittlerootTown_ProfessorBirchsLab`, in the scene that introduces the
  mentor (`docs/STORY.md`, step 3), which every player sees. The farmer stands on `Route113`, on the road of the
  Magma chase; chapter 6 sends the player to both towns by Norman's errand.
- **Costs after the cut** (code review): bosses are recounted: 5 new, the Watch's 7 and 13 of today's rows moved
  (the balance answer's 11 and the two wardens), 25 in all. At the engineering answer's 16,200 fights a boss that is
  405,000 fights and 31 to 52 hours for a first measure; at the balance answer's 3,240 fights a pass, 81,000 and
  about 9 hours (both my arithmetic on their rates). Text boxes and coder tickets were not recounted: engineering's.
- **Each type's own journey is thin** (note): true. "Rewards by type" is gone from the paper; what a type has of its
  own is said there in one line.
- **Whether the Watch's rematch ids collide** with the rematches after the credits: not checked; engineering's.

## 8. Changed after the five answers (kept from the first final text)

1. Words: the strongest of a kind answers its keeper; the office lapsed, not the legend; the mentor asks one thing.
2. Art: nothing drawn; the Trench is in air; Slateport is water round the stalls.
3. Places: nothing shut before Badge 8 is used; islands, ferry and Aqua rooms cut; the tower's foot only.
4. Levels: Trench then Furnace in a fixed order; the wild cap corrected.
5. League: 93 to 97; no ace passes 99 with its shift.
6. Engine: stage key, edge strips of the layouts, the Watch's Leaders counted.
7. Screens: the three questions are the owner's.

## 9. Not verified or reached

- `model_c.py` had no second reader. Its forced rows rest on the tool's required lists.
- The species of raised teams were not changed in the model; the levels in parts 2 and 5 are proposals, none fitted
  to a win rate.
- Whether the currents of Route132 can be entered only from Pacifidlog (the gate's place) is from Emerald, not walked.
- The Totem Den's proposed numbers keep today's distances and were not tried.
