# Story: every change against Emerald, in play order

Emerald's plot and places are kept. This file lists what is different, so a tester (or an agent's tools) knows
what to expect. Much of the dialogue is generated: mentors in `app/dev_scripts/monotype_mentor_text.py`; bosses, the
rival, type lines and the rewritten villain scenes in `app/dev_scripts/monotype_boss_text.py`. The rest (trials,
legendary quests, systems, most of `monotype_story.inc`) is written by hand in `app/data/scripts/monotype_*.inc`.
`tests/play/story_check.py` plays all of it for the 18 types (scene letters in brackets below).

## The frame
- **Prof. Birch studies trainers who keep to one type.** That is why only Pokémon of the player's type stay in
  the party and the rest go to the PC (and from there to his exchange aides).
- **The rival** (Birch's child) picks the type that beats the player's, on purpose. Competitive, a bit cocky, wants
  the Champion's seat; no villainy.
- **Wally** picks the player's own type.
- **A mentor** of the player's type (a Leader from another region: Whitney, Chuck, Falkner, Janine, Clay, Brock,
  Bugsy, Morty, Jasmine, Blaine, Misty, Erika, Lt. Surge, Sabrina, Pryce, Clair, Karen, Valerie) follows the run.
- **The player's type's legendary takes Rayquaza's part** (Dragon keeps Rayquaza; Ground gets Landorus, Water
  Palkia, because Groudon and Kyogre are the ones fighting).
- **People talk about the type**: every boss before the fight (three lines by matchup; the Champion, the rival in
  Rustboro and Wally on Victory Road one per type), the bosses during the fight (first super effective hit, last
  Pokémon, Mega Evolution; not Wally and not Maxie's or Archie's other fights), Mom, Birch, Norman, Scott, Wally, Wallace, the first Nurse
  and one person in each town.

## Next Step, the thread through the story
The quest log's Next Step has one line for every thing the player has to do, from the lab to what is left after the
credits, with the place and the way there. A line goes when its step is done, by a flag or variable the game sets itself.
The lines, in play order, are the rows of `sStorySteps` (`app/src/monotype/data/quests.h`). Before the League its two
counts, and inside the League the next opponent, take its place (`mentor.c`). Only the points that need explaining are
named below. Where one line covers more than one moment, because no flag that has to be set tells them apart: crossing Route
118 and reaching the Weather Institute; Wally and the way through Victory Road. The rival's rematch in the lab leaves no
flag either, so Birch's line and the mentor's goodbye speak of it.

## Before Badge 1
1. **New game.** Birch's speech asks for the type (18 choices) after the name. [n]
2. **Littleroot.** As Emerald. On a New Game+ the player steps off the truck with the clock set and the house
   tour, clock and TV scenes skipped. [n]
3. **Route 101.** Birch's bag holds three starters of the type. Back in the LAB, after he sends the player to the
   rival, Birch introduces the mentor (on a New Game+ too): a friend of his who has trained the type all their life
   and will be waiting in Oldale's Center. Until the first meeting the quest log's Mentor entry says the same. [m]
4. **Route 103, rival fight 1.** A lesson: the rival's starter holds back its super effective attacks, and it is one or
   two levels under yours (Lv3 to 5, by type) where the test players lost most. Before this and every later fight
   with the rival or with Wally the team is healed (a jingle, no words), so each is fought at full strength. [r]
5. **Oldale Center, mentor scene 1.** The introduction, the rival on Route 103 and the advice for Roxanne in one: two or
   three Pokémon of the type to have by then and the TM the Mart sells for each. Gift: an early same-type TM. [m]
   - A visit walked past is not played late, at any of the six: once the Badges open a later one, the mentor waits
     there instead and hands over the missed gifts first.
   - Once a visit's rival fight is won the mentor says less: Oldale drops its Route 103 lines, the later ones
     keep the greeting and the gift.
6. **Petalburg.** Before Wally's catching lesson the game asks whether to watch. Wally catches one of the type's
   early Pokémon. [p] Until then the west exit walks you back; Next Step sends you to Dad's Gym, and after it through Petalburg
   Woods to Rustboro.
   - The exchange aide in the Center says "A TRAINER like you? Take this one!" to a Dragon, Fairy, Fire, Ice or Steel
     player who has no Badge: any one Pokémon from the exchange list but the families the run is given later
     (starters, Egg, guardians, legendaries), for nothing, once. Next Step tells of it, after Dad's
     Gym, while it waits, with the way to Rustboro (there, with Roxanne's Gym). After it, after a Badge, and for every other type he is the usual aide. [x]
7. **Routes 101 to 104, Petalburg Woods, Route 116.** Two kinds of the player's type are in the grass (three for Dragon,
   Fairy and Ice, four for Fire).
8. **Rustboro's Gym.** No mentor before it (Oldale's scene had the advice). Before Gyms 2 to 8 the mentor waits in the Gym
   town's Center until that Badge is won, and hands over nothing: the Leader's type, then two or three Pokémon of the
   player's type with the place where the grass has them and a TM each can learn, and that the Mart sells them (Dewford
   has none: Petalburg's, the nearest to Mr. Briney's cottage). Where a TM is not super effective the mentor says so. Once a Gym; from the table of
   `app/dev_scripts/monotype_gym_advice.py`. [x] In the Gym, the guide by the door adds "Their strongest is Lv N."
   to his advice (every Gym). **A lost Gym fight:** the mentor is in the Center where the player wakes and, after the
   Nurse, gives the Leader's type and strongest level, the Pokémon that felled the most of the player's, and one
   answer: a super effective move someone in the party or PC knows; else the TM for that Gym (from `app/dev_scripts/monotype_gym_tms.py`; handed over, or
   "teach it" if it is already in the Bag and someone can still learn it); else train up to the level. Then
   "Straight back to the LEADER?": Yes puts the player outside the Gym's door. [d] **The next try:** the Pokémon that
   won is named as it comes out ("GEODUDE. The one that beat you."); when it falls, "REVENGE!" and a line from the
   boss, once. The rival, Maxie, Archie, the Elite Four and Wallace remember theirs the same way. **A lost rival
   fight** (any of them): the mentor is there too: the rival's type against the player's, the level to aim for, the
   Pokémon that felled the most, and one answer: a super effective move in the party or PC; else a TM in the Bag someone
   in the party can learn; else Birch's aide's exchange (if one can be made now); else train up to the level. No
   way back is offered. The others have no mentor's talk. [d]

## Badges 1 to 4
9. **Rustboro.** Mentor scene 2 after Badge 1 (the type's held item, or for Dragon and Fairy the strong TM, Dragon Claw or
   Dazzling Gleam; says that field moves need only the Badge).
   Rival fight 2: lost or declined, the rival waits at the same spot until beaten once, however far the story has
   gone; beaten after the player has reached Dewford, the rival leaves (no boat hint). [d] A type quest in the Center (three different Pokémon of the type: 5 Great Balls). [m r p]
10. **Devon goods.** As Emerald; the "goods recovered" flag is set with the item. The quest log's Next Step names
    the trouble in Rustboro (by Roxanne's Gym, where the theft starts), the chase into Rusturf Tunnel, the worker who waits in Rustboro's north-east, Mr. Stone (and the sailor he
    knows), Briney's boat from his cottage on Route 104, Steven's letter in Granite Cave after Badge 2 (Briney sails to
    Slateport only then; Steven's thanks is a TM of the player's type, not Steel Wing: `sStevenTms`), the boat to Slateport, Dock, Capt. Stern
    upstairs in the Oceanic Museum (Team Aqua blocks Route 110 until he has the goods; Dock too says he is at the
    Museum), then the road Team Magma shuts to Lavaridge (their crew: Fiery Path, Fallarbor, Meteor Falls) and Mt.
    Chimney by the cable car in turn.
11. **Slateport.** Mentor scene 3 after Badge 2 (a same-type TM of 75 power or more; for Dragon and Fairy the held item). In the Oceanic Museum the
    villain's speech is rewritten: wrong but sincere. [m b]
12. **Route 110, rival fight 3.** From here the rival uses TM moves and items. **Mauville:** Wally's fight (his
    team is the player's type); a type quest in the Center. [r p]
13. **Badge 3 (Wattson).** Fly works from this Badge (Emerald: Badge 6). The mentor phones: the first trial, and
    nobody speaks of trials before this (the quest log's Three Trials entry appears when the trial opens). The
    Totem Den opens, a clearing behind the gap in the trees at Route 118's west end (a daily totem of the type in a
    ring of flowers; the mentor near the entrance does Hyper Training for Bottle Caps). [t x]
14. **The three trials** (after Badges 3, 5 and 7; needed for the Sky Pillar). Each is a guardian Pokémon of the
    type in a place that fits it; beaten or caught, it joins. Rewards: the type's Plate, then a Mega Stone with
    the Mega Ring (the second trial's line says to have the guardian hold it and to press START when picking
    a move), then the Poké Flute; and a Master Ball each time.
    Straight after the second trial the mentor appears, and a short practice fight follows with the
    guardian, lent its stone (the Bag shut; the foe holds on at 1 HP through a first turn without the Mega, and the
    mentor calls out to press START). The party, money and Pokédex are as before afterwards, and a loss ends it with a kind
    line. A save already past that trial is asked once (yes or no) the next time the mentor is talked to: in a Center, at
    a Gym tip or at the Totem Den. [t] Where the place is New Mauville, the quest
    log says that Wattson has its key. The guardian has the party's average level (at least 25, 36 or 46) and
    perfect IVs. The quest log names the place of the next trial, and so does Wallace (Cave of Origin, Sky Pillar)
    while one is missing. Then "TRIAL PASSED! (1 of 3)" with the reward; a guardian that finds the party full goes to
    the PC, and the game says so. [t]
15. **Mt. Chimney.** Maxie's speech rewritten. [b]

## Badges 5 to 7
16. **Badge 5 (Norman).** With one to three Badges he only talks, and ends on his doors opening at four (with
    none, Emerald's line already says so). A shut door in his Gym says what opens it: talk to your father (the
    entrance's two), or beat the room's trainer. [p] He also gives the Vs. Seeker. Mentor scene 4 in Mauville (a TM against the rival's
    type). Second trial. [m t]
17. **Route 119.** Team Aqua at the Weather Institute (Next Step says so, and that their admin Shelly is on its
    top floor). Its scientist upstairs gives Castform; a player of any other type than Normal then hears that the
    exchange aide takes it, with two more from the PC, for one of the type. [p] Rival fight 4 (no Center lies
    between it and the Institute's). [r]
18. **Fortree.** Next Step points to Steven on Route 120 until he gives the Devon Scope, then to the unseen thing before the Gym. Wally rests in the Center and talks about the type (no battle). [p]
19. **Lilycove.** Mentor scene 5 after Badge 6 (names the legendary); rival fight 5 (Lv40, lead 42); a type quest. [m r p]
20. **Mt. Pyre, Magma Hideout, the Harbor, Aqua Hideout.** As Emerald, speeches rewritten (Maxie has type lines of his own
    in the hideout, not those of Mt. Chimney again); at Mt. Pyre both
    leaders later apologise. Next Step gives the way to Mt. Pyre and lists the other three in the game's order; for the Magma Hideout it says the
    cable car, Jagged Pass, that the Magma Emblem opens it, and to stop Maxie on its lowest floor; for the Harbor,
    that it is in Slateport's north-east; for the Aqua Hideout, that it is a cave in Lilycove's north-east and that
    their Wailmer bars the sea until it is beaten. [b p]
21. **Mossdeep.** The Gym guide explains the switches. Wally rests in the Center; a type quest. Third trial after
    Badge 7. [p t] Next Step names the Space Center (Steven against Maxie), then Steven's house (HM Dive), and only
    then the Seafloor Cavern: a grunt bars its door until both are done. For the Cavern it says to come up beside
    the sunken submarine, and inside its rooms that Archie is in the farthest one.
22. **Seafloor Cavern.** No Strength boulder can block a room any more (two floor tiles, two Rock Smash rocks).
    Archie's speech rewritten. [b]
23. **Sootopolis.** Norman, Winona, Flannery, Wattson and the mentor hold the east shore. Next Step says where to dive
    into the city, then to talk to Steven, who takes the player to the Cave of Origin and Wallace. [s]
24. **Sky Pillar.** The summit is silent until the three trials are done. Then the player's legendary wakes,
    flies to Sootopolis (the line says it is headed there), and Groudon and Kyogre back away. The storm lasts until
    the legendary has been met (Next Step: go back to Sootopolis). [s]
25. **Sootopolis after the storm.** Maxie and Archie stay by the Gym until both are heard out (Next Step says so). Wallace
    then stands before the Gym's door until he is spoken to (Next Step again) and gives HM Waterfall. The legendary waits on the Sky Pillar at Lv50; the quest log says the
    cracked floors need the Mach Bike. [s]

## After Badge 8: the road to the League
26. **Juan** says what the League now asks. The quest log counts both parts and names the Leaders still to beat; a
    new entry, Legends, listed right under Next Step (which says to press Down for it), names the places still open
    (the ruins with their routes, the storm, and, while their doors are shut, how to open the ruins).
27. **Six legendary spots**, each with a legendary of the player's type (strong regular Pokémon where a type
    runs out): Cave of Origin (Lv50), Desert Ruins (51), Island Cave (52), Ancient Tomb (53), Terra Cave (54),
    Marine Cave (55). The three ruins' doors open from the Sealed Chamber: Dive in the calm water amid Route 134's
    currents, come up at the far end by the braille, use Dig at the far wall, and read the back wall of the next
    room with two Pokémon in the party (any two of the type). The weather caves are found
    through the Weather Institute (its scientist upstairs names the route from Badge 8, not only after the
    credits, and says the storm waits until what is inside is caught or beaten [p]). The old man at the Cave of Origin's door steps aside at Badge 8 ("Something stirs inside once
    more."). The Cave of Origin's legendary rests where Wallace stood, at the edge of the pit (the pit itself can't
    be walked into). A spot counts once its Pokémon is caught or beaten. [l]
28. **Grunts who did not give up**: two at each spot (Team Magma in Terra Cave, the Desert Ruins and the Ancient
    Tomb; Team Aqua in Marine Cave, the Island Cave and the Cave of Origin), Lv48 to 54. They are the experience
    for the League. [l]
29. **Maxie in Terra Cave (ace Lv53) and Archie in Marine Cave (ace Lv55)**, each a last time, then they leave the
    legendary to the player and call their grunts back. [l]
30. **Gym Leader rematches** (six Pokémon, Lv60, ace 62, one per Leader a day): four must be won. Wattson is back
    in the Gym from Badge 8, New Mauville done or not. A win's last words say that the mentor at the Totem Den on Route 118
    can train a Pokémon with the Bottle Cap. [x]
31. **The League official** at Victory Road's door in Ever Grande lets the player through after three spots and
    four rematches, and then says to stock up on REVIVES and potions in the lobby's shop. [l]
32. **Victory Road.** Trainers Lv54 to 57; Wally Lv62 with a Mega, a shift per type. [r]
33. **Ever Grande.** Mentor scene 6 (a send-off). The rival stands at the League's door and
    fights with five Pokémon and a Mega (Lv64, lead 66, a shift per type; five since the owner's Dec 29). [m r]
34. **The League.** Six Pokémon each, the last a Mega: Elite Four aces Lv67, 68, 71, 70, Wallace Lv72. The party is healed after each
    of the Elite Four's rooms. [b]

## After the credits
35. **Littleroot.** The mentor says goodbye between the houses. Birch closes the study, then offers to start it
    again with another type: **New Game+** (the Pokédex, the finished types, play time and trainer ID carry over;
    the party, boxes, bag, money and Badges do not). The trainer card's back counts the finished types and
    Birch's list marks them. [p n]
36. **The rival** offers a rematch in the lab. The Leaders' daily rematches, the Totem Den (Lv66), the Battle
    Frontier, Trainer Hill and Steven at Meteor Falls are open. Next Step goes on: Dad's S.S. Ticket at home, the
    mentor's goodbye, Birch's study (the rival is there), Wally at Victory Road's exit, the eight rematches and the six
    legendary spots (both counted), the type's legendary on the Sky Pillar, Steven, Scott on the ferry and the Battle
    Frontier. Then the entry is done and says what can be played again, and that Birch can start a new study.

## Things that are the same everywhere
- **Exchange aides** in every Pokémon Center: three Pokémon that are not the type for one that is, chosen from a
  list. One exchange from the start, one more per Badge; after the ninth the aide says the Professor is done. [x]
- **Emerald's four in-game trades** ask for an early catch of the type and give one found later.
- **Quest log**: QUESTS in the start menu (SELECT there opens it too). Its Mentor entry names the next meeting from Oldale
  to the goodbye in Littleroot: who, where, when and what for (the order is in `GetMentorMeeting`, `mentor.c`). **DexNav**: R on the Pokédex list.
- **Field moves** need only their Badge; no Pokémon has to learn an HM: Cut 1, Flash 2, Rock Smash and Fly 3, Strength 4,
  Surf 5, Dive 7, Waterfall 8 (with eight, Dig too; Secret Power needs only its gift on Route 111). The HMs are handed
  over where Emerald has them, to teach the move for battle. The quest log's **Field Moves** entry, there from the
  start, names the next Badge's moves first, says that the Badge alone is enough, and where the HMs within reach are.
- **A lost boss fight costs no money:** Gym Leaders, the rival, Wally, the villains' leaders and admins, the League.
  Every other loss costs what it does in the base game.

## What the agents' tools know (`agents/mcp/play/story.py`)
`state` prints the quest log's Next Step (read from the built ROM's `sStorySteps`; Petalburg's gift with it, while it waits) and adds: the story steps still in the way (`story`), the mentor's advice
before the next Gym (`gym_tip`, which also says what follows a lost Gym or rival fight), a Rustboro rival fight still
waiting (`rival_waits`), the open trial, and after Badge 8 the League's two counts with how to reach the
spots, the grunts and the rematches. `fly` works from Badge 3. Change this file and those hints together.
