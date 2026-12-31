# Voices, boxes and costs: read this before you write a scene

A page for whoever writes lines. It says how people talk **today**. It decides nothing about how they should talk.
The [text team's brief](text.md) says when it changes.

How to read the quotes. Each is a piece of a line as the source has it, with the line breaks taken out. The last column
names the file:

- **boss**: `app/dev_scripts/monotype_boss_text.py`
- **mentor**: `app/dev_scripts/monotype_mentor_text.py`
- **story**: `app/data/scripts/monotype_story.inc` (written by hand, but for two of Wally's lines)
- any other name is a map: its `scripts.inc` in `app/data/maps/`

`{T}` is the player's type, `{PLAYER}` the player, `{RIVAL}` the rival.

## The voices

### The player's side

| Who | Talks like this | Two lines | File |
|---|---|---|---|
| Rival (May or Brendan, same words) | short, cocky, plans ahead; wants the Champion's seat. Lighter and joking on the phone | "You know what I want? The CHAMPION's seat at the POKéMON LEAGUE." / "But I planned for everything!" | boss |
| Wally | health, distance, trust | "A year ago, I couldn't cross PETALBURG without stopping to rest." / "That's the kind of strong I want to be!" | story, boss |
| Norman (DAD) | a terse father | "I'd call that stubborn, but I know where you get it." / "you are the TRAINER HOENN needs. Not me." | boss, story |
| Mom | warm, household jokes about the type | "NORMAL types are such good company. No fuss, no surprises." / "I've told everyone in LITTLEROOT. Some of them twice." | boss |
| Prof. Birch, the hack's lines | a researcher who thinks about his study | "One type is not a limit. It is a bond." / "Was it the type that made a CHAMPION, or the TRAINER?" | boss, story |

Birch also has Emerald's breezy voice: "Anyways, congratulations!" (EverGrandeCity_ChampionsRoom).

### The villains

| Who | Talks like this | Two lines | File |
|---|---|---|---|
| Maxie | measures and calculates; calls the player "child" | "That is not cruelty. It is arithmetic." / "I measured everything except how small we are." | MtChimney, SootopolisCity |
| Archie, in speeches | sober; calls the player "kid" | "Every living thing came out of the sea." / "Don't look at me like that, kid. I know." | SlateportCity_OceanicMuseum_2F, MtPyre_Summit |
| Archie, in fights | loud; "Bwahaha", "scamp" | "Smart, scamp! Won't save you, though!" / "The tide's coming in, scamp, and you can't swim!" | boss |
| Tabitha | laughs, needles | "Hehehe! Only {T} types? What a strange child." / "I'm only buying time anyway!" | boss |
| Shelly | laughs, looks down on the player | "So the meddling child did some homework." / "Are you that devoted, or that foolish?" | boss |
| Matt | laughs, likes a brawl | "{T} types! That's gonna sting!" / "All {T} types? You're as hardheaded as me!" | boss |
| Grunts who did not give up | plain, tired, a little funny | "MAXIE disbanded us by letter. A letter!" / "You think the boss'd take me on for an honest boat crew?" | DesertRuins, MarineCave_Entrance |

All nine lines the three admins say before a fight open with a laugh. None says why they serve their team.

Emerald's cackle still stands beside the new sober lines, for example:

- Archie at Mt. Pyre: "Fufufu… Now we can bring our ultimate objective to fruition!" (MtPyre_Summit).
- Archie in the Seafloor Cavern, before and after his new speech: "Fufufu…" (SeafloorCavern_Room9).
- Maxie at the Space Center: "It will be savage!" (MossdeepCity_SpaceCenter_2F).
- Maxie after he loses at Mt. Chimney: "Fufufu…" (MtChimney).

### The Champion, Steven and the Gym Leaders

| Who | Talks like this | Two lines | File |
|---|---|---|---|
| Wallace, as Champion | flowery | "There is no purer elegance than that." / "Then this is a duet. Let us see who leads." | boss |
| Wallace, in the Cave of Origin | plain telling of the story | "There is one that answers to you." / "But even I have no clue as to..." | CaveOfOrigin_B1F |
| Steven | calm. Almost all of it is Emerald's: the first line is the one with a new voice | "I can see the care in it." / "I'm interested in rare stones," (Emerald's) | GraniteCave_StevensRoom |
| Juan | theatre and painting | "You chose the one brush that can smear my watercolors." / "return whenever you wish. I shall not go easy." | boss, SootopolisCity_Gym_1F |
| Roxanne | a student and teacher | "I studied that matchup. On paper, I lose." / "Then today's lesson is how you plan to win at all." | boss |
| Brawly | surfer | "Sweet! I'll ride it anyway!" / "That's paddling out in a storm, dude." | boss |
| Wattson | a laughing old man, grave in the storm | "That's the setup for a good joke!" / "Even I can't laugh at this one." | boss, story |
| Flannery | nervous, puts on a grand voice | "I'm not worried! Not at all!" / "But a GYM LEADER stands her ground." | boss, story |
| Winona | formal, sky and grace | "The sky has its storms, and you have brought one." / "No bird POKéMON can fly in this sky." | boss, story |
| Tate and Liza | finish each other's thought | "We read your mind, though." / "We're two minds, one type." | boss |

### The Elite Four

| Who | Talks like this | Two lines | File |
|---|---|---|---|
| Sidney | relaxed, enjoys nerve | "I like that look you're giving me!" / "That's the kind of crazy I like!" | boss |
| Phoebe | laughing, speaks of bonds | "My GHOST POKéMON are shivering. That hardly ever happens!" / "You and your {T} types have a real bond." | boss |
| Glacia | cool and formal | "I had begun to grow bored here." / "Do show me it isn't so." | boss |
| Drake | an old sailor | "You've sailed in on the one wind a DRAGON fears." / "a crew that trusts its captain can weather anything." | boss |

### The mentors

One mentor a type. Their voices are in the six written scenes, the practice fight and the goodbye.

| Mentor | Two lines (file: mentor) |
|---|---|
| Whitney (Normal) | "NORMAL types are the cutest." / "I'm not crying! You're crying!" |
| Chuck (Fighting) | "FIGHTING types don't need tricks. They need training!" / "like a waterfall hits a fool. I should know!" |
| Falkner (Flying) | "My father had a saying." / "Take these. Now soar." |
| Janine (Poison) | "Behind you, {PLAYER}! Fwahaha!" / "Father had six at your age. I asked." |
| Clay (Ground) | "Ain't much to look at, are ya." / "Time's money, kid." |
| Brock (Rock) | "Have you eaten?" / "Do the job right, once." |
| Bugsy (Bug) | "Take notes! I always do." / "I tested it forty times." |
| Morty (Ghost) | "I saw this meeting some time ago." / "With you, I'd rather just watch." |
| Jasmine (Steel) | "…Um. Are you {PLAYER}?" / "I asked my STEELIX what to do. It… dropped a boulder." |
| Blaine (Fire) | "What burns without a match and never needs a rest?" / "A BADGE! Correct answer!" |
| Misty (Water) | "He lied a little." / "Serves them right!" |
| Erika (Grass) | "Forgive me, I had dozed off." / "Rather elegant, I think." |
| Lt. Surge (Electric) | "electric POKéMON saved me during the war!" / "Light 'em up, baby!" |
| Sabrina (Psychic) | "You are four minutes early." / "They got it. It did not thank them." |
| Pryce (Ice) | "I, too, have suffered much." / "Old men appreciate that." |
| Clair (Dragon) | "Don't thank me." / "before I change my mind." |
| Karen (Dark) | "People call that evil. I call it honest." / "telling everyone they'll be CHAMPION. Cute." |
| Valerie (Fairy) | "I have always wished to be a POKéMON myself." / "Delicate, no?" |

**What the player hears most is not in these voices.** The advice before a Gym (`app/src/monotype/mentor.c`), the talk
after a lost fight (`app/data/scripts/monotype_mentor.inc`) and the trial calls
(`app/data/scripts/monotype_trials.inc`) are one text for all 18, with the name filled in: "Good, I caught you before
the GYM.", "{PLAYER}, it's me."

### Other people with lines of the hack

| Who | Two lines | File |
|---|---|---|
| Scott | "Are those all {T} types?" / "A TRAINER with a theme! I like that." | boss |
| Mr. Stone | "It suits a TRAINER like you." / "it is no ordinary POKéMON." | RustboroCity_DevonCorp_3F |
| The League's official | "VICTORY ROAD is closed to you for now." / "The LEAGUE has nothing more to ask." | EverGrandeCity |
| Birch's exchange aide | "I'm one of PROF. BIRCH's aides." / "You choose which!" | boss |
| People with an errand | "I just love {T} types! I keep a scrapbook of them." / "Humor an old TRAINER." | boss |
| Townspeople | "At least you're not as badly off as I am against all that ROCK." / "Do your {T} types like the water?" | boss |

## What a box holds

1. Two lines show at once, about 34 characters each (208 pixels).
2. Count the longest thing a slot can become: `{PLAYER}` and `{RIVAL}` 7 characters, `{T}` and `{W}` (a type that beats
   it) 8, `{M}` (the mentor) 9, `{WM}` (Wally's Pokémon) 10.
3. In the generators `|` starts a new box. Every line past the second scrolls and costs one more button press.
4. A line during a fight is one box of two lines at most.
5. A whole text is built in a buffer of 1,000 bytes. The longest mentor scene is about 600.
6. A mentor has six scenes, each ending just before a gift. Once that scene's rival fight is won, Oldale's scene drops
   its fourth box and the others keep only the first and the last: those must make sense alone. Oldale's fifth box names
   exactly the Pokémon and TMs of the advice table.
7. One line serves all 18 types. Never write "a {T}": it gives "a ICE".
8. Edit the generator and run it, never what it writes. The unit tests (`tests/unit/monotype.c`) measure the fit of
   the mentors', bosses', type, quest and some other lines. They check no grammar and no truth, and a line written by
   hand in a map may have no test at all.
9. Emerald's lines around a rewritten scene stay unless you rewrite them too. Check the whole scene and what later
   lines say about it (below).
10. A changed scene or a new line of story needs the owner's yes. A typo, an overflow or a wrong fact does not.

## What a line costs in versions

| Written | When | Examples |
|---|---|---|
| once | the same words for every type | a map's line, a grunt, a rewritten speech (`SCENES`). The rival's map lines are written once for May and Brendan |
| 3 times | by matchup: the player's type has the edge, neither has, the boss's has | a boss before the fight (`BOSSES`), each moment in it (`SLIDES`), a townsperson of a Gym town |
| 18 times | one per type | the Champion's, rival's and Wally's `BY_TYPE` lines, Mom, Birch's conclusion, the goodbye |
| 18 voices | one per mentor | one more box in one mentor scene is 18 boxes, each in its own voice |

The rival's lines during a fight go by the fight (five fights), not by matchup.

## Naming the type

Today 58 of 60 boss lines before a fight and 100 of 122 during one say "{T} types" in those words. All 122 put the type
in. A fight can so name it three or four times in the same shape.

**For a new boss: name the type once, where it matters.** Today's lines stay.

## How long a scene is today

A measure, not a limit. Lines are the lines of text on screen.

| Scene | Boxes | Lines |
|---|---|---|
| Archie at the Oceanic Museum | 12 | 28 |
| Maxie on Mt. Chimney | 12 | 26 |
| Wallace in the Cave of Origin (part Emerald's) | 11 | 22 |
| Maxie after Groudon flees | 7 | 14 |
| Birch's conclusion of the study | 6 | 16 |
| The rival at home, first meeting | 6 | 14 |
| Wally in Fortree | 6 | 13 |
| Juan, or the official, on what the League asks | 5 | 15 |
| Mentor in Oldale (middle value) | 6 | 20 |
| Mentor at the later five meetings (middle values) | 4 or 5 | 9 to 14 |

The two longest are the two speeches that AI players of play round 4 quoted with praise. So nothing here argues for a
hard limit.

## Before you hand a scene in

List what stands around it, with [`base_lines.py`](base_lines.py). `DIR` is a folder with the base project at the
release the hack is frozen on; the orchestrator fetches it.

- `python3 agents/teams/base_lines.py MtPyre_Summit --base DIR`: every text of the map, marked Emerald's or the hack's.
  Name every map of the scene.
- `python3 agents/teams/base_lines.py --words green ORB --base DIR`: the phone calls and shared scripts that speak of
  the same thing. Nothing ties a call to a map, so search for the colours, names and places your change touches.

## Open, for the owner

The owner chose campaign direction B on Dec 31, 2026. Its story is still open. This page decides none of these:

- **What the admins want.** No line of theirs says it today.
- **Which Archie stays:** the sober one of the speeches, or the "scamp" of the fights.
- **Whether the mentors' comedy sits beside a darker last act:** "Tee hee!", "Waaah!", "Light 'em up, baby!".
- **Wallace, Birch and Steven:** whether the two voices become one, and whether Steven gets more than one line.
