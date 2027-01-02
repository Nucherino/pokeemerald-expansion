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
The lines, in play order, are the rows of `sStorySteps` (`app/src/monotype/data/quests.h`). What it shows before and
inside the League is under [the quest log](DESIGN.md#systems). Only the points that need explaining are
named below. Where one line covers more than one moment, because no flag that has to be set tells them apart: crossing Route
118 and reaching the Weather Institute; Wally and the way through Victory Road. The rival's rematch in the lab leaves no
flag either, so Birch's line and the mentor's goodbye speak of it.

## Before Badge 1
1. **New game.** Birch's speech asks for the type (18 choices) after the name. [n]
2. **Littleroot.** As Emerald. On a New Game+ the player steps off the truck with the clock set and the house
   tour, clock and TV scenes skipped. [n]
3. **Route 101.** Birch's bag holds three starters of the type. Back in the LAB, after he sends the player to the
   rival, Birch introduces the mentor (on a New Game+ too): a friend of his who has trained the type all their life
   and will be waiting in Oldale's Center. Until the first meeting the quest log's Mentor entry says the same. Then
   Birch tells a lost player to open QUESTS in the menu and read its Next Step. [m]
4. **Route 103, rival fight 1.** A lesson: the rival's starter holds back its super effective attacks, and it is one or
   two levels under yours (Lv3 to 5, by type) where the test players lost most. This and every later fight
   with the rival or with Wally opens with [the team's heal](DESIGN.md#bosses-and-balance). [r]
5. **Oldale Center, mentor scene 1.** The introduction, the rival on Route 103 and the advice for Roxanne in one, with
   the first of [the mentor's gifts](DESIGN.md#systems). Before the gift the mentor names TEXT SPEED and BATTLE SPEED
   under OPTION. [m]
   - A visit walked past is not played late: once the Badges open a later one, the mentor waits
     there instead and hands over the missed gifts first.
   - Once a visit's rival fight is won the mentor says less: Oldale drops its Route 103 lines, the later ones
     keep the greeting and the gift.
6. **Petalburg.** Before Wally's catching lesson the game asks whether to watch. Wally catches one of the type's
   early Pokémon. [p] Until then the west exit walks you back; Next Step sends you to Dad's Gym, and after it through Petalburg
   Woods to Rustboro.
   - The exchange aide in the Center says "A TRAINER like you? Take this one!" where
     [Petalburg's gift](DESIGN.md#systems) waits; Next Step tells of it, after Dad's Gym, while it waits, with
     the way to Rustboro (there, with Roxanne's Gym). [x]
7. **The first routes.** The grass has [the early wild kinds](DESIGN.md#pokémon-and-moves) of the player's type.
8. **Rustboro's Gym.** No mentor before it (Oldale's scene had the advice). Before Gyms 2 to 8 the mentor waits in the Gym
   town's Center until that Badge is won, with [the advice before a Gym](DESIGN.md#systems). [x] **A lost Gym or rival
   fight** brings the mentor too, and after a Gym he asks "Straight back to the LEADER?"
   ([a loss teaches](DESIGN.md#systems)). [d] **The next try** against a boss who won brings
   [the one that beat you](DESIGN.md#bosses-and-balance).

## Badges 1 to 4
9. **Rustboro.** Mentor scene 2 after Badge 1 (a gift; says that field moves need only the Badge).
   Rival fight 2: lost or declined, the rival waits at the same spot until beaten once, however far the story has
   gone; beaten after the player has reached Dewford, the rival leaves (no boat hint). [d] A type quest in the Center (three different Pokémon of the type: 5 Great Balls). [m r p]
10. **Devon goods.** As Emerald; the "goods recovered" flag is set with the item. The quest log's Next Step names
    the trouble in Rustboro (by Roxanne's Gym, where the theft starts), the chase into Rusturf Tunnel, the worker who waits in Rustboro's north-east, Mr. Stone (and the sailor he
    knows), Briney's boat from his cottage on Route 104, Steven's letter in Granite Cave after Badge 2 (Briney sails to
    Slateport only then; Steven's thanks is a TM of the player's type, not Steel Wing: `sStevenTms`), the boat to Slateport, Dock, Capt. Stern
    upstairs in the Oceanic Museum (Team Aqua blocks Route 110 until he has the goods; Dock too says he is at the
    Museum), then the road Team Magma shuts to Lavaridge (their crew: Fiery Path, Fallarbor, Meteor Falls) and Mt.
    Chimney by the cable car in turn.
11. **Slateport.** Mentor scene 3 after Badge 2 (a gift). In the Oceanic Museum the
    villain's speech is rewritten: wrong but sincere. [m b]
12. **Route 110, rival fight 3.** From here the rival uses TM moves and items. **Mauville:** Wally's fight (his
    team is the player's type); a type quest in the Center. [r p]
13. **Badge 3 (Wattson).** Fly works from this Badge (Emerald: Badge 6). The mentor phones as each trial opens, the first now, and
    nobody speaks of trials before this (the quest log's Three Trials entry appears when the trial opens). The
    [Totem Den](DESIGN.md#systems) opens. [t x]
14. **The three trials.** Each is a guardian to fight or catch, which then joins and leaves a reward
    ([the trials](DESIGN.md#systems)). The second trial's line says to have the guardian hold its stone and to
    press START when picking a move. Straight after it the mentor appears for [the practice fight](DESIGN.md#systems)
    and calls out to press START. Where the place is New Mauville, the quest log says that Wattson has its key. The quest
    log names the place of the next trial, and so does Wallace (Cave of Origin, Sky Pillar) while one is missing. A
    passed trial says "TRIAL PASSED!", with the count and the reward. [t]
15. **Mt. Chimney.** Maxie's speech rewritten. [b] In Route 111's desert, which Flannery's Badge opens with the
    Go-Goggles, **the Mirage Tower** always stands until a fossil is taken from it (Emerald: a coin toss at each visit).
    Its floors need no Mach Bike, for a solid way crosses the second floor's cracks; the third and fourth need Rock
    Smash. The hiker's line no longer says that the tower comes and goes. [x]

## Badges 5 to 7
16. **Badge 5 (Norman).** With one to three Badges he only talks, and ends on his doors opening at four (with
    none, Emerald's line already says so). A shut door in his Gym says what opens it: talk to your father (the
    entrance's two), or beat the room's trainer. [p] He also gives the Vs. Seeker. Mentor scene 4 in Mauville (a gift).
    Second trial. [m t]
17. **Route 119.** Team Aqua at the Weather Institute (Next Step says so, and that their admin Shelly is on its
    top floor). Its scientist upstairs gives Castform; a player of any other type than Normal then hears that the
    exchange aide takes it, with two more from the PC, for one of the type. [p] Rival fight 4 (no Center lies
    between it and the Institute's). [r]
18. **Fortree.** Next Step points to Steven on Route 120 until he gives the Devon Scope, then to the unseen thing before the Gym. Wally rests in the Center and talks about the type (no battle). [p]
19. **Lilycove.** Mentor scene 5 after Badge 6 (names the legendary); rival fight 5; a type quest. [m r p]
20. **Mt. Pyre, Magma Hideout, the Harbor, Aqua Hideout.** As Emerald, speeches rewritten (Maxie has type lines of his own
    in the hideout, not those of Mt. Chimney again); at Mt. Pyre both
    leaders later apologise. Next Step gives the way to Mt. Pyre and lists the other three in the game's order; for the Magma Hideout it says the
    cable car, Jagged Pass, that the Magma Emblem opens it, and to stop Maxie on its lowest floor; for the Harbor,
    that it is in Slateport's north-east; for the Aqua Hideout, that it is a cave in Lilycove's north-east and that
    their Wailmer bars the sea until it is beaten. [b p]
21. **Mossdeep.** The Gym guide explains the switches. Wally rests in the Center; a type quest. Third trial. [p t] Next Step names the Space Center (Steven against
    Maxie), then Steven's house (HM Dive), and only then the Seafloor Cavern: a grunt bars its door until both are done. For the Cavern it says to come up beside
    the sunken submarine, and inside its rooms that Archie is in the farthest one. From the seventh Badge the Marts' TM
    clerk also sells the [Focus Sash](DESIGN.md#systems), one only, and the mentor's advice before Juan says so.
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
The levels from here on are under [Bosses and balance](DESIGN.md#bosses-and-balance).

26. **Juan** says what the League now asks, and [the quest log](DESIGN.md#systems) takes it up.
27. **Six legendary spots**, each with a legendary of the player's type (strong regular Pokémon where a type
    runs out): Cave of Origin, Desert Ruins, Island Cave, Ancient Tomb, Terra Cave,
    Marine Cave. The three ruins' doors open from the Sealed Chamber: Dive in the calm water amid Route 134's
    currents, come up at the far end by the braille, use Dig at the far wall, and read the back wall of the next
    room with two Pokémon in the party (any two of the type). The weather caves are found
    through the Weather Institute (its scientist upstairs names the route from Badge 8, not only after the
    credits, and says the storm waits until what is inside is caught or beaten [p]). The old man at the Cave of Origin's door steps aside at Badge 8 ("Something stirs inside once
    more."). The Cave of Origin's legendary rests where Wallace stood, at the edge of the pit (the pit itself can't
    be walked into). A spot counts once its Pokémon is caught or beaten. [l]
28. **Grunts who did not give up**: two at each spot (Team Magma in Terra Cave, the Desert Ruins and the Ancient
    Tomb; Team Aqua in Marine Cave, the Island Cave and the Cave of Origin). They are the experience
    for the League. [l]
29. **Maxie in Terra Cave and Archie in Marine Cave**, each a last time, then they leave the
    legendary to the player and call their grunts back. [l]
30. **Gym Leader rematches**: four must be won. Wattson is back
    in the Gym from Badge 8, New Mauville done or not. A win's last words say that the mentor at the Totem Den on Route 118
    can train a Pokémon with the Bottle Cap. [x]
31. **The League official** at Victory Road's door in Ever Grande lets the player through after three spots and
    four rematches, and then says to stock up on REVIVES and potions in the lobby's shop. [l]
32. **Victory Road.** Its trainers, then Wally. [r]
33. **Ever Grande.** Mentor scene 6 (a send-off), and after it the mentor hands over a
    [Mega Stone](DESIGN.md#systems) for a Pokémon of the player's type (a player who walks past, or has no room, gets it
    at the Totem Den). The rival stands at the League's door and fights once more. [m r]
34. **The League.** The Elite Four's rooms, then Wallace. [b]

## After the credits
35. **Littleroot.** The mentor says goodbye between the houses. Birch closes the study, then offers to start it
    again with another type: **New Game+** (the Pokédex, the finished types, play time and trainer ID carry over;
    the party, boxes, bag, money and Badges do not). The trainer card's back counts the finished types and
    Birch's list marks them. [p n]
36. **The rival** offers a rematch in the lab. The Leaders' daily rematches, the Totem Den, the Battle
    Frontier, Trainer Hill and Steven at Meteor Falls are open. Next Step goes on: Dad's S.S. Ticket at home, the
    mentor's goodbye, Birch's study (the rival is there), Wally at Victory Road's exit, the eight rematches and the six
    legendary spots (both counted), the type's legendary on the Sky Pillar, Steven, Scott on the ferry and the Battle
    Frontier. Then the entry is done and says what can be played again, and that Birch can start a new study.

## Things that are the same everywhere
- **Exchange aides** stand in every Pokémon Center ([how they trade](DESIGN.md#systems)); after the last exchange the
  aide says the Professor is done. [x]
- **Emerald's four in-game trades** ask for an early catch of the type and give one found later.
- **Quest log**: what it holds is under [Systems](DESIGN.md#systems). **DexNav**: R on the Pokédex list.
- **Field moves** need no HM learned: [the rule and each move's Badge](DESIGN.md#core-rules).
- **A lost boss fight** has [its own rule for money](DESIGN.md#bosses-and-balance).

## What the agents' tools know (`agents/mcp/play/story.py`)
`state` prints the quest log's Next Step (read from the built ROM's `sStorySteps`; Petalburg's gift with it, while it waits) and adds: the story steps still in the way (`story`), the mentor's advice
before the next Gym (`gym_tip`, which also says what follows a lost Gym or rival fight), a Rustboro rival fight still
waiting (`rival_waits`), the open trial, and after Badge 8 the League's two counts with how to reach the
spots, the grunts and the rematches. `fly` works from Badge 3. Change this file and those hints together.
