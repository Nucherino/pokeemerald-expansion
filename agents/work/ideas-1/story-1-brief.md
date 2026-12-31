# The Fourteen in detail: the brief

*Round `ideas-1`, the orchestrator, Dec 31, 2026, about 23:10 UTC. The owner chose story 1 of the five. This page is the
brief for the whole campaign (step 7 of the session's prompt) and for the study of variety the owner asked for with it.
Nothing of the game changes.*

## What the owner said

In the owner's own words (Dec 31, 2026, the fourth answer of the evening):

> Story 1 seems the best. Make the gym leaders either new or other characters from pokemon shows that don't overlap with
> the mentors. We should try to add more families to types that have under 40-45 since the game is longer the user may
> want more variety. Don't overstuff the routes add more routes if needed since we added some more maps. I would add any
> regional variants and then look into re-typing mons not currently catchable into typings that make sense and fill gaps
> for types with less variety.

What is decided, and what is not:

1. **Decided: the story.** [`b-stories.md`](b-stories.md), suggestion 1, "The Fourteen", with what its check found
   ([`b-stories-check.md`](b-stories-check.md)). Fourteen Gyms: today's eight and six watch Gyms over the seals, of the six
   types Hoenn has no Leader for (Ground, Poison, Bug, Steel, Fairy, Grass). The places of both map papers.
2. **Decided: who may lead the six.** New people, or characters of the Pokémon games and shows who are not among the 18
   mentors (Whitney, Chuck, Falkner, Janine, Clay, Brock, Bugsy, Morty, Jasmine, Blaine, Misty, Erika, Lt. Surge, Sabrina,
   Pryce, Clair, Karen, Valerie). The paper offers two or three candidates for each Gym and names its pick.
3. **Asked for: more variety.** More families for the types with fewer than 40 to 45, regional variants first, then species
   nobody can catch today given a type that makes sense. Routes are not overfilled; new routes and the new maps carry
   the additions. This is the second paper of this brief ("The study of variety"). Each list is the owner's to approve.
4. **Not decided: what a watch Gym gives.** The owner's direction in `docs/DESIGN.md` says a new Gym never raises the Badge
   count; story 1 as written adds six Badges, and 69 files name Badges. The paper compares two ways (Badges 9 to 14; a
   seal mark shown beside the eight Badges, with what each gates) and names its pick. The owner chooses.
5. **Not decided: any piece of new art.** A Leader without a battle picture and a map sprite in the game needs them drawn,
   or a stand-in from the pictures the game has. Each drawn piece is the owner's own yes, and no outside piece is
   proposed for use without verified rights.

## The campaign paper

One paper, `story-1-campaign.md`, in the form the session's prompt sets for a direction paper, 2,400 words at most:
the premise in three sentences and the themes; what it keeps, changes and adds; a table of the road from Littleroot to
the Champion (after which Gym or event, where, what happens, which boss, new Gym or fight without a Badge, what it costs
in ids, flags and maps, about how many hours; and for `level_curve.py --plan`: new trainers, Pokémon each, their level,
the share that must be fought); a table of levels (each stretch's top level today and proposed, what is added there and
why, the League; the way of a team of six to level 100 with its cost, and where the others of the type then stand); two
or three lines each for the villains, the rival and Wally, the mentor, the trials and the Totem, the legendaries, the
League and the Champion's ending; what it touches (Badges, field moves, wild levels, quests, boss bands, flags, saves);
how the 18 types keep a journey of their own; what it leaves out on purpose; its risks; open decisions for the owner,
each with three options.

It must answer what the check and the owner's words left open:

- **The gates.** Steven's cave needs Waterfall today, the wreck's lower floor Dive, the three ruins, the Desert Underpass
  and the Cave of Origin's door eight Badges. For each place on the road: what opens it in the longer game.
- **Field moves over fourteen Gyms.** Which Gym gives which field move, so that no stretch is a walk without a new way.
- **The six Leaders.** For each: candidates, the pick, the team's idea in one line, and the pictures. The game holds battle
  pictures of Kanto's Leaders and League (among them Koga and Giovanni), of the Frontier's heads and of Emerald's trainer
  classes (`app/graphics/trainers/front_pics/`): check there and among the map sprites before naming a cost in art.
  Steven's team is half Steel today.
- **The legendaries along the road.** The check found none of the six spot legendaries before Mossdeep. Say where the
  trials, the Totem and the six stand and why, and whether one could stand earlier.
- **The ladder.** The plan that was run needed 126 new trainers and 20 raised ones for 98 before Juan, and its villain
  fights did not match the road. Bring road and plan into one, run it, and give the tool's figures for a medium-fast six
  fighting all, three quarters and only what is forced, and for a slow six.
- **The seals that break.** Which two, what the player sees, what stays changed, and what the player could not have done.
- **How it is built in parts.** The order in which pieces could be built and judged one by one, each a state of the game
  that can be played, with the first piece named.

## The study of variety

A second paper, `variety-study.md`, by the balance team. First the count, by script, from the game's tables
(`app/src/monotype/data/`): for each of the 18 types the families a run can catch today and where (starters, early kinds,
each stretch's kinds, rares, Egg, exchange, gifts, guardians, legendaries), and which types stand under 40 and under 45.
Then, in this order:

1. **Regional variants.** Every regional form the game's species list holds that no type can catch today, with the types
   it would serve.
2. **Species nobody can catch today**, by type, without any change of type: which thin types they would fill.
3. **Re-typing**, only for gaps that 1 and 2 leave, and only for species nobody can catch today. The game's rules stand
   (`docs/DESIGN.md`): a retype never drops a type from part of a line, every final form has 450 BST or more, each gets
   moves of its new type by level. For each candidate: why the type makes sense, and whether another hack or fans did it
   (the earlier retypes had such a precedent; say where one is missing).
4. **Where they stand.** Fourteen Gyms make more stretches than eight, and a stretch holds up to six kinds of a type.
   Say how many kinds each new stretch and each new map would carry, so that no route holds more than today's fullest,
   and which additions need a new route.

Every addition is checked against the rule that no family is given twice. Nothing is added to a list by this paper: it
proposes, with a table for each type, and the owner approves list by list.

## Rules

Nothing in the repository is changed; writers write only to the scratch folder they are given. No build, no emulator,
no simulation, no check that plays the game; `agents/sim/sim.py` is never imported or run. Read-only scripts may run. No
invented number: an estimate is called one. No ROM, patch or save of another game. No outside art is proposed for use.
Plain words, short sentences, no em dashes.
