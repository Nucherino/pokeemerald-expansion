# The art lead (ui, sprites, animation), round ideas-1

## The quest log shows the campaign in chapters
team: ui
priority: high
size: hard
needs_owner: yes
evidence: agents/work/ideas-1/audit/ui-every-screen.md, finding 1 and "What a longer campaign and a bigger cast would need answered"; agents/work/ideas-1/research/ui-quests-map-roster.md, parts 1 and 2; agents/work/ideas-1/checks.md, "ui-every-screen.md"
paths: app/src/monotype/quest_log.c, app/include/constants/monotype_quests.h

### What
The quest log is the screen that breaks first when the campaign grows. It is one flat list of 5 rows with 4 lines of text a page. Its header counts only Badges, and Next Step is chosen by the Badge count, so whatever a longer story puts between two Badges becomes more rows with no sign of progress. Read in the code; the list and its pages were seen on 10 pictures of one Water save past the League. The seen marks hold 32 entries and 23 are used.
It holds under A, B and C: each puts more between the Badges (A rewrites about 13 scenes, B adds a second arc, C reorders the great events; campaign-brief.md).
What other hacks do: Pokémon Unbound's mission log, rebuilt for Emerald's source by psf <https://github.com/PokemonSanFran/pokeemerald/wiki/Unbound-Quest-Menu> and ported to pokeemerald-expansion by Belle (lienne) <https://github.com/lienne/pokeemerald-expansion/wiki/Unbound-Quest-Menu>, has parent quests with children, a state of its own for "done, reward not collected" and a filter by state. Emerald Legacy has no log; its makers' checklist groups about 80 goals by milestone in play order <https://mryakobo.github.io/poke-emerald-legacy-docs/>. No log the researcher read about groups by chapter: that use is an inference.
What players say, few voices and most of them search extracts: one reviewer calls Unbound's log a thoughtful touch and missed one in Gaia; one Lazarus player asks for a list that shows finished quests; one Rejuvenation player says a log helps after a break, another that a list turns play into ticking boxes. In this game's round 4 (126 games by AI players) 24 entries in 23 games wrote of the quest list or its text box being small (a keyword floor, praise included). The owner's research paper names an unclear objective as a repeated reason to drop a long hack (its part 1.4).
Not shown: whether a person misses chapters in this game, and how the log looks early in a game.

### Expected outcome
A player who opens the log, at any point and with any of the 18 types, sees which chapter they are in, how far it has come, and the next step first. The steps speak in the player's type as today (mentor, guardian, legendary), from one table for all types, so no type gets a poorer log. It carries whichever chapters the story team writes. Nothing in it changes a fight, so no win target moves. NEW stays as the owner decided (UI-012).

### Proposed change
Three looks. Each is drawn as a picture with the longest text before the owner picks; the old options script is gone, so each needs a drawing of its own.
A, the usual practice (Unbound's parents and children): the rows are chapters; the A button opens a chapter to its steps; a finished chapter shows a tick and folds. The header names the chapter and counts chapters and Badges.
B, my pick: today's page, grouped. The open chapter stands first with its steps under it, and Next Step is always the first row. Finished chapters are one grey line each at the bottom; opened, each retells itself in two or three lines (a light story journal). The header counts the chapter's steps. A reward that waits is marked on its row and no longer takes the first place.
C, the least change: the flat list as today; only the header names the chapter and counts its steps, and Next Step follows the story step and not the Badge count.
Why B: it answers both complaints found (no list of what is done; ticking boxes) on the page the hack already has, adds no second level of menu, and gives a returning player the story so far. A is proven elsewhere but adds presses; its code states no licence, so it is a reference only, and here the idea is worth more than the code. C is cheap and leaves the list to grow past its 5 rows.
Cost: hard for A and B (the page, the table of chapters, pictures in several type colours), normal for C. The next version starts as a new game (the owner, O132), so the marks and ids may be laid out anew.
Risks: a log that says something other than the person in the scene (seen once in Rejuvenation after its rebuild), so one table feeds both; text that overflows with the longest type and place names.
First: the story team's list of chapters for the direction the owner picks, and the text team's chapter names and retelling lines.

### Accepted when
Pictures of the log at three points of a game (first hour, middle, before the League) in four type colours have been looked at with the longest chapter and place names. A unit test fails when a story step has no log entry or no place. Each step of the story check finds its Next Step in the log.

## Each type's mentor is one person you can pick out, and so are the three admins
team: sprites
priority: high
size: hard
needs_owner: yes
evidence: agents/work/ideas-1/audit/sprites-2-people-and-items.md, findings 2 to 7; agents/work/ideas-1/research/sprites-faces-and-sets.md, parts 1, 2 and 6; agents/work/ideas-1/checks.md, "sprites-2-people-and-items.md" and "sprites-faces-and-sets.md"
paths: app/src/monotype/mentor.c, app/graphics/object_events/pics/people

### What
The mentor is the one companion of every run, and the text box shows no face, so the small map sprite is the face. All 18 mentors wear a stock townsperson or trainer sprite that 9 (Bug) to 53 (Flying, Fire) other map people also wear. Fire's mentor is the same sprite as the exchange aide, who stands a few steps away in every Center; the mentors of Ground, Fairy, Electric and Steel also share a room with a look-alike. At least 5 of the 18 contradict the character they are named for (Karen as an old woman, Janine as a small boy, Valerie as a child). Tabitha, Shelly and Matt stand on the map as ordinary grunts, which is Emerald's own behaviour. All of this was read in the files and seen in the picture files; nothing was seen in the running game.
The files hold official FireRed art for 6 mentors (Brock, Misty, Lt. Surge, Erika, Sabrina, Blaine): their battle pictures are compiled in and unused, their map sprites are not built into this game. The other 12 have none.
It holds under A, B and C: each keeps the mentor and deepens the villains.
What other hacks do: Pokémon Heart & Soul (Lil Dill and team) <https://github.com/PokemonHnS-Development/pokemonHnS> holds map sprites for 16 of the 18 by file name; no licence is stated, several artists drew them, and no picture was viewed. DiegoWT's Unova pack <https://eeveeexpo.com/resources/370/> forbids passing on. No set was found that covers the twelve and may be passed on; Clay and Valerie have nothing.
What players say: nothing was found for or against portraits, name boxes or companion sprites; treat it as unknown. One Emerald Seaglass player complained that grunts and admins look alike (1 voice, from a paper not yet checked by a second agent). One of this game's 126 round-4 games took the name LT. SURGE for a text mix-up.

### Expected outcome
In every scene a player can tell the mentor from everyone else in the room, in all 18 types by the same rule, so that no type has a companion with a face while another has a passer-by. The admins can be told from their grunts where the story gives them lines. No art from outside enters the repository without its rights.

### Proposed change
Three whole options.
A, the usual practice: ask the artists of an existing set for the sprites they drew, and have Clay and Valerie drawn. The best faces. It rests on the yes of several artists, who may refuse a project built with AI agents, and two types wait for a drawing. Nothing is used before its row in the rights list says yes three times.
B, my pick: all 18 by one script from what the repository holds. Each mentor gets a stock sprite that nobody else on the mentor's maps wears, and a palette of its own with one mark in the type's colour (coat, scarf or hair): the one in my type's colour. The three admins the same way, with their team's colour. The six FireRed sprites come in only if the owner wants the known characters and a trial shows that their palettes fit.
C, the least: keep the sprites, re-dress only the look-alikes in the mentor's rooms (the aide beside Fire's mentor first), and show the speaker's name in the engine's name box, which exists and is unused.
Why B: it treats 18 types alike, depends on nobody's permission, is work a script can do (a recolour, not new pixel art), and can be shown as 18 pictures before any yes. A leaves the types unequal until every answer is in. C names the mentor but the eye still finds a stranger.
Cost: hard. One script, 21 pictures, and a read of the palette slots on the busiest maps (a map has 4 for people; whether the engine's dynamic palettes cover it was not checked).
Risks: a recolour can look cheap, so pictures come first; palette slots; six official faces beside twelve recolours would be uneven, which is why B uses one rule for all.
First: the owner's answer to "known character, or one recognisable person"; engineering's read of the palette slots; the story team's list of who recurs. SPR-013 (Water's mentor drawn as a swimmer) is decided together with this, so that Water is not dressed twice.

### Accepted when
A sheet of the 18 mentors and 3 admins, each beside every other person of their maps, has been looked at by an inspector and shows no look-alike in a mentor's room. One screenshot of a mentor scene in each of four types, from the story check, has been looked at. A unit test fails when another person on a mentor's map uses the mentor's sprite and palette.

## A strong move looks stronger than a weak one, by one rule
team: animation
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/animation-1-bug-to-ghost.md, findings 1 and 2; agents/work/ideas-1/audit/animation-2-grass-to-water.md, findings 4, 5 and 10; agents/work/ideas-1/audit/animation-3-every-other-move.md, "What repeats"; agents/work/ideas-1/research/animation-weight-and-pace.md, "Weight of a strong move" and "Comfort"; agents/work/ideas-1/checks.md, "animation-2-grass-to-water.md"
paths: app/data/battle_anim_scripts.s, app/src/monotype/battle_anim.c, app/src/monotype/feel.c

### What
Weight does not follow power. In the nine types of the first audit, 13 of 90 moves shake the ground or the screen, and 10 of those are the hack's own redraws; of 16 moves with power 100 or more only Eruption and Superpower do. Iron Tail (power 100) shakes its target with the very numbers Tackle uses. In the other nine types six strong moves (Stone Edge, Iron Tail, Wood Hammer, Crabhammer, Hydro Pump, Wave Crash) change nothing on the screen beyond the two sprites. Among the other 571 moves the same repeats (Body Slam, Giga Impact, Focus Blast, Water Spout): 46 are classed "impact".
How far this holds: stills of one attacker, one target and one pale field, the player's side, no sound; partly taste. A second reader, without the first one's words, agreed on 33 of 40 moves drawn by lot whether a move stays as it is.
How often these are met (round 4, 126 games, both sides): Stone Edge 369, Outrage 166, Hydro Pump 165, Superpower 153, High Jump Kick 126, Body Slam 120.
It holds under A, B and C: no animation depends on the story, and a longer campaign shows each move more often.
What others do: no hack with a published rule of this kind was found. One developer's note on hit-stop, not about Pokémon <https://note.com/itchie_tatsumi/n/ne288942a96bc?hl=en>, gives stops of 1, 2 and 3 frames for weak, normal and strong hits and says a shake must start with the impact. One players' thread on the official games says weight is the target's reaction. That is all the outside evidence. For comfort, a published guideline <https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118> counts more than three flashes a second over about a fifth of the screen as failing.

### Expected outcome
A player sees at a glance that a 120-power move landed harder than a 60-power one, in every type by the same rule and from the foe's side too. Today Fighting, Dragon, Steel and the strong moves of Water read lightest; one rule lifts them with the rest. Battles get no slower: the rule adds frames, not seconds. Its place beside the jolt of a super effective hit is defined, so two shakes never run at once.

### Proposed change
Three options. Before the pick each is shown on the same six moves, before and after, as trial builds by the animation artist (the team's brief): Tackle 40, Body Slam 85, Stone Edge 100, Hydro Pump 110, Outrage 120, High Jump Kick 130.
A, the usual practice here so far: move by move. The ten most-met weak strong moves are reworked one at a time with the hack's recipe (darken, squash the target, a colour flash, a platform shake). The best look for each; ten tickets of work, and the other forty and more stay light.
B, my pick: one rule by power band, at the moment of the hit. Under 60 nothing. From 60 to 89 the target recoils a few pixels. From 90 to 119 the recoil and a hold of 2 to 3 frames. From 120 also a short shake of the platform. No flash in the rule. Left out by a list: moves whose own script already shakes, the 22 moves the hack has redrawn, and the four the owner settled (ANI-012, ANI-019 and ANI-027 kept as they are, ANI-022 declined).
C, both in two steps: B first, then a rework by hand only for those of the ten that still read weak.
Why B: the finding is one pattern and not many faults; it serves all 18 types at once; it is cheap to try and to take out again. A cannot reach the number of moves. C costs the most and its second step can wait for what B shows.
Cost: normal. One piece of code, the list of moves left out, the trial builds.
Risks: moves that hit several times or several targets (first strike only, as the super effective jolt does); double battles; comfort (a shake only in the top band, no flash, nothing with BATTLE SCENE off); a critical or super effective hit at the same moment (the larger effect runs, not both); fast shakes cannot be judged on sheets, so the GIFs and `--step 1` are used.
First: nothing from another team. The owner's look at the six pairs.

### Accepted when
The owner has seen the compare sheets and GIFs of the six moves (`uv run tests/play/anim_sheet.py MOVE --before DIR`), from the player's side and with `--side foe`. A unit test shows that a 120-power hit starts the shake and a 40-power hit does not, and that a turn grows by no more than the hold. The tests "Move Animations don't leak" pass. The frames of each clip before and after are listed.

## The TM screens count the box, and the box can be opened away from a Center
team: ui
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/ui-every-screen.md, finding 2 and "Presses for ten common tasks"; agents/work/ideas-1/research/ui-quests-map-roster.md, part 3; agents/work/ideas-1/research/ui-2-look-and-comfort.md, part 4; agents/work/ideas-1/checks.md, "ui-quests-map-roster.md"
paths: app/src/shop.c, app/src/monotype/tm_facts.c, app/src/item_use.c, app/data/scripts/pc.inc

### What
One type a run means a deep bench of that type, and the audit says the screens stop serving it at 20 to 30. The Mart's TM card and the TM pocket show who can learn a move only among the six in the party ("No one in your party can learn it", seen). The box is reached only at a Center, and a swap of one Pokémon takes about 15 presses once there (an estimate, not pressed).
It holds under A, B and C: the owner chose that six reach level 100 and "the others stay lower", so in every direction the player keeps choosing six from a growing bench.
What other hacks do: a box from anywhere is in Elite Redux, HeartGold Generations, Super Emerald and Platinum Redux, and montmoguri's branch opens it from the party screen <https://github.com/montmoguri/pokeemerald-expansion/tree/party_menu_pc_access> (no licence stated: a reference only). About five players praise it or ask for it, all read as search extracts; none was found against the feature itself. None of Emerald Seaglass, Emerald Legacy and Emerald++ has it. No hack was found that shows which boxed Pokémon learn a TM, which is an absence after a few searches and no proof.
This game's base already holds a Box Link item with its use function and its script; no script gives it to the player. Read, not tested.
What this game's players said: in round 4, 24 entries in 23 of 126 games wrote of the box or the aide (counts, which types); a keyword floor, by AI players. Types in the box were declined (UI-004) and are not asked for here.
Not known: whether the Box Link works in this build, and whether the type rule holds when the box opens outside a Center.

### Expected outcome
A player who gets a TM sees at once whether someone in the box could use it, and can bring that Pokémon in without a walk back to town, where the owner allows it. It works alike for all 18 types and helps most where a type's answers sit on the bench. The rule that only the type is in the party holds wherever the box opens. A change of party between the fights of a row could move the win targets, so where the box stays shut is the balance team's answer.

### Proposed change
Two parts; the first stands alone.
Part 1, screens only: the Mart's TM card and the TM pocket add one line such as "In the box: 4 can learn it", and a press lists them by name and level. Three looks as pictures: a count line under the party's icons; a second row of small icons for the first six of the box; a count on the Mart card alone.
Part 2, three options.
A, the usual practice among the hacks found: the box opens from the party screen anywhere outside a battle.
B, my pick: the Box Link as a key item, given in a scene at a Badge the story names. It opens on routes and in towns and stays shut in Gyms, the League, the villains' hideouts and the trial sites.
C: no box away from a Center; part 1 only.
Why B: it takes away the walk, which the owner's research paper lists among the reasons players drop a long hack, without letting a player choose a new party between the fights of a row. The item is in the base. A is simpler and puts the win targets at risk. C leaves the walk.
Cost: part 1 normal; part 2 small to normal, with its tests.
Risks: the Box Link is untried here; a comfort the player does not find (one Emerald++ player could not find a switch; 1 voice), so it is handed over in a scene with one line.
First: the balance team's answer on where it stays shut and from which Badge; a build that shows the type rule holds.

### Accepted when
Pictures of the Mart card and the TM pocket with a box of 30 and the longest move name have been looked at. A unit test fails when a Pokémon of another type can enter the party through the Box Link, and another when it opens in a place where it is shut. A step of the story check receives the item and uses it.

## A critical hit can be seen and heard when it lands
team: animation
priority: normal
size: small
needs_owner: yes
evidence: agents/work/ideas-1/audit/animation-2-grass-to-water.md, findings 1 to 3 and "The battle's other feedback"; agents/work/ideas-1/research/animation-weight-and-pace.md, "Critical, miss, immunity, foe's super effective"; agents/tickets/archive/BUG-013-at-full-friendship-your-pokemon-crit-eve.md
paths: app/src/monotype/feel.c

### What
A critical hit has no sign of its own: only the line "A critical hit!" after the HP bar has drained. No sound, no flash, no movement. Read in the code and not seen, because the picture sheets use a fixed seed.
It is frequent here. At full friendship a Pokémon of the player's lands one on about every other attack (`docs/DESIGN.md`, "Friendship helps in battle"). Players of two round-4 games counted 7 of 10 and about 10 of 14, and the rule was kept (BUG-013, rejected). So the event that most often decides a turn is the one the battle shows least. The player's super effective hit has had a jolt and a tint since ANI-030; the foe's super effective hit, a miss and an immunity have nothing either.
It holds under A, B and C: it does not depend on the story, and a League that still asks for good decisions at level 100 is read by the player turn by turn.
What others do: nothing solid. Two searches found no hack with a sound or a flash for a critical hit. Pokémon Legends: Arceus adds a hop, which the one article read calls lazy <https://daily.pokecommunity.com/2022/07/10/battle-visuals-analysis-in-pokemon-legends-arceus>. No player's voice was found. So the form is open and a matter of taste.

### Expected outcome
The player knows at the moment of the hit, and not one line later, that it was a critical hit: for their own hits and for the foe's, in all types alike. No new text box and no added second. Off when BATTLE SCENE is off, like the other pieces in `feel.c`.

### Proposed change
Three options, shown as clips.
A, the usual practice in action games: a sharper hit sound and a hold of 3 frames at the impact.
B, my pick: A's sound, and a short burst with a white edge on the target in place of the plain hit mark; the same sign when the foe lands one on the player. No flash of the screen and no shake, so it is never taken for the super effective jolt and adds no flicker.
C: the line "A critical hit!" moves before the HP bar drains, and nothing else changes.
Why B: it differs from the sign that exists, works both ways and takes a few frames. A alone may be missed with the sound off. C only moves text.
Cost: small. `feel.c` already acts on the player's super effective hit; this is one more case.
Risks: at every other attack the sign must be light or it tires; a critical and a super effective hit together (both signs; the pair is looked at for comfort); moves that hit several times (first critical strike only). The team cannot hear: only a person can judge the sound.
First: nothing from another team. Not in this proposal: the same pieces for the foe's super effective hit and for an immunity, once this one is seen.

### Accepted when
A unit test shows that the sign runs on a critical hit, not on a normal one, and not at all with BATTLE SCENE off, and that the turn grows by no more than the hold. The owner has seen and heard a clip of a critical hit, one with a super effective hit at once, and one by the foe.

## Battles keep their pace in a longer game: the fast setting is checked and shown early, and the longest clips are cut
team: animation
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/research/animation-weight-and-pace.md, "Read this first" and "Pace"; agents/work/ideas-1/audit/animation-1-bug-to-ghost.md, finding 4; agents/work/ideas-1/audit/animation-2-grass-to-water.md, finding 7; agents/work/ideas-1/audit/animation-3-every-other-move.md, "What repeats", point 4; agents/work/ideas-1/research/ui-2-look-and-comfort.md, part 5; agents/work/ideas-1/checks.md, "What every lead should know first"
paths: app/src/option_menu.c, app/src/main.c, app/data/battle_anim_scripts.s

### What
Some clips are long for what the move is. Icy Wind runs 5.5 seconds for power 55 and stands 19 times in the mentors' TM lists. Shadow Sneak, a move that strikes first, takes 3.3 seconds (151 uses in round 4). Shock Wave 4.2 (135 uses, an early TM), Draining Kiss 5.4 (99), Flash Cannon 6.3 (165), Blizzard 7.1, Powder Snow 5.8 for power 40. Ten of the first 90 moves run 4.0 seconds or more, and 30 of the other 571 are classed "timing". Measured from the GIFs at normal speed.
It holds under A, B and C: a team of six needs 72 to 105 more trainer fights to reach level 90 (campaign-brief.md), whichever direction, so every second is paid more often.
The game already has BATTLE SPEED: NORMAL or FAST in its options; FAST runs each frame of a battle twice. Neither audit used it and nobody ran it in this round. The same option in Modern Emerald (resetes12's hack, the option by aloven) <https://github.com/resetes12/pokeemerald/pull/142> needed guards against three faults: cries skipped, the capture fanfare out of step, presses counted twice. This game guards the presses; no guard for cries or capture was seen in the lines read. That is a check to make, not a known fault.
What players say is thin: one request for fewer delays in Modern Emerald was closed when its 2x option came (1 voice); a poll of 2011 on the official games had 46 of 58 keep animations on. The owner's research paper counts speed controls among the comforts a long game needs (P1.2). Across the three hacks of the evening's paper, not yet checked by a second agent, the weak point of a comfort is finding it (one Emerald++ player could not find a switch; download pages of Emerald Seaglass still get asked how to turn its options on).

### Expected outcome
A player who wants pace learns of the switch in the first minutes, and it is sound: cries, fanfares and a capture stay in step. At either speed no weak move takes longer than a strong one of its type. All types alike; Ice (median 4.7 seconds a clip) and Steel (4.1) gain most. No fight's result changes.

### Proposed change
Three steps, each of which stands alone.
Step 1, a check: on the built game, at FAST, ten clips, a capture, a level-up fanfare and a Mega Evolution are played and what goes out of step is listed. What it finds are bug tickets.
Step 2, how the player learns of the switch; three options. A, the usual practice: it stays in the options and the showcase names it. B, my pick: the mentor's first meeting gets one sentence that names the options for text and battle speed, written once in the generator script for all 18 types. C: FAST is the setting a new game starts with.
Step 3: dead time is cut from the clips that are still longest for their power at FAST, first Icy Wind, Shadow Sneak, Shock Wave, Draining Kiss and Flash Cannon, by taking out fixed waits (Shadow Sneak holds a `delay 48`). Each with its sheets before and after; the owner picks from the clips.
Why B in step 2: A is what leaves players asking; C changes the feel for everybody on a setting nobody has checked.
Cost: step 1 one pass on the built game by the orchestrator while no other emulator runs; step 2 small; step 3 small for each move.
Risks: a shorter wait can put a sound out of step; the foe's use of the same move changes too, which is meant.
First: step 1 before the others; the text team for the sentence.

### Accepted when
The list of step 1 marks each event as in step or not. The sentence has been seen in its text box in a picture. For each cut move the compare sheet has been looked at, its frames before and after are listed, and the tests "Move Animations don't leak" pass.

## The type's legendary, the guardians and the Totem fight on a ground in the type's colour
team: sprites
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/sprites-2-people-and-items.md, finding 8 and "Battle backgrounds"; agents/work/ideas-1/research/sprites-faces-and-sets.md, part 5; agents/work/ideas-1/campaign-brief.md, "Threads that wait for an answer"
paths: app/src/battle_bg.c, app/src/battle_setup.c, app/dev_scripts

### What
Emerald gives Groudon, Kyogre and Rayquaza battle backgrounds of their own, and the code still knows only those three species. In this hack the legendary of the player's type is, for most types, another species, and it takes the background of whatever ground it stands on. At the top of the Sky Pillar, an outdoor route by its map type, that is the plain one, where Emerald showed the sky. The three trial guardians (54 fights over the types) and the Totem take the ground's background too. Read in the code only: no battle was seen and no background picture was looked at.
The campaign brief lists among the threads that wait: a legendary of the type "that is mostly a change of name", three guardians "that appear nowhere of their own", a Totem Den "without a story". In A, B and C alike the story gives these fights more weight, and the rule goes by who is fought and not where, so it holds wherever a direction moves them.
What others do: Pokémon Heart & Soul fixed the battle backgrounds of Hoenn's box legendaries and added a sunrise palette of a background, a change of palette and no new picture <https://github.com/PokemonHnS-Development/pokemonHnS/releases>. Team Aqua's Asset Repo <https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo> has folders of backgrounds whose own terms were not read: a reference only. No player's praise or complaint was found; of Emerald Seaglass's backgrounds one player said they do not fit the rest and another liked them.
Not known: which background each legendary's site and each guardian's site gives today.

### Expected outcome
When the player meets the legendary of their type, a guardian or the Totem, the field itself says that this is no wild fight, in the type's colour, for all 18 types by one script. No art from outside.

### Proposed change
Three options, each as pictures in four types.
A, the usual practice: the type's legendary takes Emerald's own legendary backgrounds by its site (the sky at the Sky Pillar, the cave elsewhere). No new art; 18 types share them, and guardians and Totem get nothing.
B, my pick: one existing background is recoloured by a script into 18 palettes, one in each type's colour, and the type's legendary, the guardians and the Totem use it. One script, 18 palettes, no new picture.
C: B for the legendary alone.
Why B: one rule for 18 types, work a script can do, and it ties the three kinds of fight to the type, which is what the hack is about. It is the researcher's own idea and was seen in no hack, so the pictures come before any yes.
Cost: normal. The script, the palettes, the choice in `battle_bg.c`, the pictures.
Risks: a recolour can look cheap; pale move effects on a coloured field (the animation audit found pale effects weak on a pale field), so three move sheets are made on the new field.
First: a script or screenshots that say which background each site gives today; from the maps team, where these fights stand in the direction the owner picks.

### Accepted when
A sheet of the 18 backgrounds, each with its type's legendary on it, has been looked at. A unit test shows that the fights with the type's legendary, a guardian and the Totem take the type's background and a wild fight on the same tile does not. Three move sheets on the new field (a pale effect, a dark one, one between) have been looked at.

## The last screens in Emerald's manner get the hack's cards, the tag-battle party first
team: ui
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/ui-every-screen.md, finding 6 and "Does the look hold?"; agents/work/ideas-1/research/ui-2-look-and-comfort.md, part 1 and part 6, point 2; docs/DESIGN.md, "Look"
paths: app/src/monotype/party_grid.c, app/dev_scripts

### What
The hack's look, flat cards in the type's colour, holds on the party cards, the shop, the quest log, the Pokédex header, move learning and the battle boxes. It does not hold on the tag-battle party screen (no type chips; ball and icon drawn over the cards' edges and close against the names; 4 pictures), the PC box (2 pictures), the PokéNav's sub-screens and the credits. `docs/DESIGN.md` records these as still Emerald's. The tag battle at the Space Center is on the story path of every run.
Not known: whether the look holds in any type's colour but Water's. All 96 pictures are one Water save, and Water's colour is near the base's blue.
It holds under A, B and C: the tag battle is on the path in each; B and C may add fights beside a partner, and a longer game shows the box more often.
What others do: Emerald Seaglass (Nemo622) redraws everything toward one manner <https://www.pokeharbor.com/2024/08/pokemon-emerald-seaglass/>. By the evening's paper, not yet checked by a second agent, about 12 voices praise it, and the complaints found mark where its one look slips: backgrounds that do not fit the rest (1 voice), grunts and admins that look alike (1), tiles changed unevenly (1).

### Expected outcome
No screen on the story path looks like another game beside the six-card screen, in any of the 18 type colours.

### Proposed change
Three extents.
A, my pick: first, sheets of the screens in two more type colours (Dark and Electric) to see whether the look holds at all. Then the tag-battle party screen redrawn in the six-card look by the scripts that draw the party screen, with type chips.
B: A, and the box's side panel in the card look with level, item and moves. Not types: UI-004 stays as decided.
C: all four (tag battle, box, PokéNav sub-screens, credits).
Why A: it is the one on the required path, its layout exists already, and the sheets in other colours may show nearer faults that should come first. B is worth it if the proposal on the box is taken. C is the most work for the screens seen least.
Cost: A normal; B hard; C more than twice B.
Risks: the tag layout holds two parties of three, and the partner's cards need a mark of their own; the redrawn art comes from the scripts and is never changed by hand.
First: the sheets (an emulator run by the orchestrator, then an inspector); from the story team, whether more fights beside a partner come.

### Accepted when
Pictures of the tag-battle party screen with the longest names, one fainted Pokémon and one with a status, in four type colours, have been looked at. The smoke test passes.
