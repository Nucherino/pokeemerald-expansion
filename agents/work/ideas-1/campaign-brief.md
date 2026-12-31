# The campaign brief

What the three writers of a campaign direction start from, and everybody who answers or judges their papers. Written on Dec 31, 2026
from [`campaign-facts.md`](campaign-facts.md), which holds every number below with its source; the orchestrator keeps this page, and
what one team needs from another is written here. It proposes nothing: it says what is wanted, what holds, and what is there.

## What the owner wants

- **A much longer main story that the League closes.** "The Elite Four and Champion must remain the final required story content." No
  new story after them.
- **A League with aces around level 90** (today 67 to 72), reached without faster experience. Show 90, 95 and higher with what each costs.
- **Level 100 before the League through play and not through grinding**, for the team of six a player uses: "The six you play with get there
  through the story. The others stay lower." (the owner's choice of Dec 31). A level-100 team must still need good decisions.
- **The next version starts as a new game** (the owner's choice of Dec 31): today's saves need not load, so a direction may lay out flags,
  variables and the space of a save anew and is not bound to the room for about 30 trainers that is left today.
- **"A slightly darker, more mature tone"** with the feel of a Pokémon adventure: "meaningful stakes, character motivations,
  consequences, mystery, conflict and stronger villain motivations, not gratuitous gore or a genre change."
- **All 18 types, each with a journey of its own.** Every addition has a purpose in the story and in play.
- The three directions are shown to the owner as "One table that compares them, and for each a map sketch and a few lines of sample
  dialogue." The owner picks one or mixes them; only then is it worked out.

No question of this page waits for the owner any more. What your paper finds open and only the owner can decide goes into its risks, as a
question with three choices.

## The task, in the words of the owner's draft

> At least three coherent campaign directions: **A** a conservative expansion that keeps most of the structure, strengthens
> weak sections and improves the villains' and legendaries' arcs; **B** a substantial one with more chapters, places, bosses
> and events, guardians, Totem and legendaries moved where they serve it, Gyms only if justified; **C** an ambitious one that
> restructures more of Hoenn, with a larger map, a deeper villain story and perhaps another order of the great events. Each
> includes premise, themes, opening, early, mid and late campaign, villain progression, rival and Wally, the mentor's role,
> guardians, Totem, legendaries, locations, bosses, gyms, level curve, League structure, estimated additional gameplay, how
> all 18 types stay coherent, and the Champion's ending; a milestone table with verified current levels, proposed levels,
> added content and purpose; the side effects on Badges, field moves, wild levels, mentors, quests, boss bands, flags and
> saves; and fights without a Badge compared with new Gyms. Do not add gyms merely to increase Badge count.

How the orchestrator reads it: **A** is Hoenn as players know it, with its weak parts made strong. **B** adds a real second arc to it.
**C** asks what Hoenn's story would be if it were written for this hack. Three different games, not one in three sizes.

## What every direction keeps

- All 18 types can be won with by one rule; no legendary as a counter to a boss, no buff for one type alone.
- Only the type's Pokémon in the party; a field move needs its Badge and nothing else.
- No faster experience, no level cap, no heavy grinding; the 27 win targets of `agents/sim/calibration/targets.json`, moved by no hidden
  hand.
- A new Gym only where the story needs one, never to raise the count of Badges.
- No outside art without its rights. No gore. New Game+ stays.
- What was dropped once comes back only with what is different now (`docs/DESIGN.md`, "Dropped"): extra Gyms in a second act, raids,
  mentors as optional Leaders, past Champions, Exp. Candy as a reward.

## What is there

**The shape of today's run.** 53 steps to the credits. Badge 4 to 5 is one step; Badge 7 to 8 holds 14 steps and the whole climax. A
party stands at 58 when Juan falls and at 71 at the League; the climb from Juan (59) to Wallace (72) is 13 levels and most of its foes stand
under Juan. Villains lost 94 to 99 percent of their first fights in the last play round.

**What the climb costs** (a model without wild battles, all of today's trainers beaten; new trainers have three Pokémon at the member's
own level):

| Goal | Level 90 | Level 95 | Level 100 |
|---|---|---|---|
| A team of six, by growth rate | 72 to 105 more trainers | 94 to 133 | 117 to 162 |
| A roster of 48 | 1,194 to 1,539 | 1,370 to 1,760 | 1,555 to 1,992 |

Six at level 90 is a campaign; a roster of 48 by fights alone is not, and the owner does not ask for it (O133). Its row is there for scale: plan
the six, and say in one line where the others stand.

What moves these numbers is the growth rate of the six, not the type: to 90 from 26 extra trainers (erratic) to 149 (fluctuating), while a
typical six of the hardest type (Dragon) needs 1.18 times what the easiest (Bug) does. So plan for the slow growers, whom nearly every team
holds. What helps today: 16 Rare Candies before the League (15% of the way from 67 to 90), friendship (x1.2), the League's rooms again after a
loss. What gives little: route trainers fought again, wild Pokémon, the Totem Den.

**What higher levels alone do to the League** (measured on Dec 31, part 2 of the facts). In single fights against one of today's five, simulated
players with a party the simulator put together win the first try in 85 of 100 at the aces' own level, 94 four levels above them and 98 eight
above: that is how far a team at 100 stands above aces at 95 and at 90. Those are average hands; weak ones (any move that is not useless) win 56
at level and 90 eight above, strong ones, which switch and know the foe's moves, 84 and 98. Nobody fought all five in a row; multiplied out,
average hands get through at the first try in about 43, 75 and 89 of 100, weak ones in 5 at level and 58 eight above. So aces at 90 do not answer
"a level-100 team must still need good decisions"; at 95 average hands win 94 of 100 fights, and what play adds there was not measured. Say for
your League what answers it: which of the five fights asks what of the player (teams, sets, items, order, a turn that punishes the obvious move),
at which level its aces stand beside the player's team, and what a player may do who loses.

**Places that can carry a chapter without new tiles** (sizes, ways in and what each lacks: part 3 of the facts).

| When | Places |
|---|---|
| from Badge 2 | the Trick House (one more room with each Badge) |
| from Badge 4 | Mirage Tower |
| from Badge 5 | New Mauville, the Abandoned Ship (13 maps), Safari Zone's four areas, Scorched Slab, Mt. Pyre's upper floors, the sea routes 105, 107, 108 and 115 |
| from Badge 6 | Shoal Cave (7 maps); the sea routes 125 and 132 to 134 come later than the others |
| from Badge 7 | the sea floor under Routes 105, 125, 127 to 129 |
| from Badge 8 | Desert Underpass, three ruins and two storm caves, and between Juan and Victory Road the calmest gap of all, with every field move in hand |
| closed today, whole maps, floors walkable | unused rooms of Aqua Hideout and of the Cave of Origin (no way in: doors must be made), Southern, Faraway and Birth Island, Navel Rock (22 maps; behind the Champion flag, a flag of their own and a ticket); open only after the credits: Altering and Artisan Cave, two more Safari areas, Trainer Hill, the S.S. Tidal |

**A town can keep a mark of what happened**, with tiles that exist: ash on Fallarbor, flood or blockage in any town, machines in Lavaridge,
soldiers and fences anywhere. Broken houses do not exist: they would be new art. Room for new tiles is good in most towns' sets, but not in
Mauville's and Verdanturf's.

**Threads that wait for an answer** (part 4 of the facts): nobody ever sees what the villains' plans cost anyone; why the admins follow; the
rival's "…I'll think about it."; Wally's parents, who do not believe he got so far; a mentor who never speaks of the villains; Birch's question
"Was it the type that made a CHAMPION, or the TRAINER?", which has no midpoint; three guardians that appear nowhere of their own; a Totem Den
without a story; a legendary of the type that is mostly a change of name. And three that nobody picks up: a cave in Sootopolis "made to keep
something from getting out" and an old link between Sootopolis and Mt. Pyre, both told in houses; and Drake, who asks what a trainer needs: "a
virtuous heart".

**What must be rewritten at the least** (part 4): A about 13 scenes and 98 text boxes, B 19 and 145, C 72 and 543, of 100 scenes with 1,511 boxes
today. New chapters, the lines that exist once for each type and the mentor's 18 voices come on top.

**What one more thing costs** (part 5): a scene, a flag and a step in the story check; a named boss, 18 teams' worth of shifts and lines; a map,
a layout and a door; more than about 30 new trainers, a higher trainer limit (today's saves need not load, O132).

**What other long hacks show** (part 7, one to a few voices each): the climb after the last Gym is 4 to 34 levels; one long hack puts most of
its story between Gyms 4 and 6, another puts four stages behind the last Gym, which one writer calls overlong; for level 100 most sell or give
candies, and none was found that raises a whole roster by fights.

**What the owner handed in on Dec 31** ([`research/owner-retention-and-two-hoenn-hacks.md`](research/owner-retention-and-two-hoenn-hacks.md), their own
research; read its summary, part 1 and parts 2.3, 3.8 and 6): players stop a long hack over friction and not over difficulty: a boss above what the
way gives in levels, one team or move forced on them, a rule the game does not tell, a long walk or puzzle to repeat after a loss, a save they cannot
trust. Hoenn's Last Wish makes its changed Hoenn the consequence of its premise and publishes its teams; Emerald EX weaves eight more Gyms between
the old ones, and one early player met a first boss 3 to 6 levels above the party. Its lesson for a longer campaign: "add a progression node only
when it has a distinct gameplay or narrative purpose, a fair preparation path, and a reward that makes the extra detour feel earned." So say for each
chapter of your direction what it gives a player that the chapter before did not, where a player heals and saves before its boss, and what is walked
again after a loss.

## What nobody knows

Win rates of a League with other teams than today's, at any level (levels alone are measured); the hours a person needs; whether people like this
story; whether the closed islands' old scripts still run. Write "not known" where your paper rests on one of these, and which number would settle
it.

## The form of your paper (2,400 words at most)

The premise in three sentences and the themes; what it keeps, changes and adds; a table of chapters (after which Badge or
event, where, what happens, which boss, new Gym or fight without a Badge, what it costs in ids, flags and maps, about how
many hours; and for `level_curve.py --plan`: new trainers, Pokémon each, their level, the share that must be fought); a table
of levels (each stretch's top level today and proposed, what is added there and why, the League; the way of a team of six to level
100 with its cost, and where the others of the type then stand); two or three lines for each of these: the villains, the rival
and Wally, the mentor, the guardians and the Totem, the legendaries, the League and the Champion's ending; what it touches
(Badges, field moves, wild levels, quests, boss bands, flags, saves); how the 18 types keep a journey of their own; what it
leaves out on purpose; its risks.

Name every place by its map's folder, every person as the game does, every number with its source. Write no em dash. End with the three
sentences you would say to the owner if they read nothing else.
