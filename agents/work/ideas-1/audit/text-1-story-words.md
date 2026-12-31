# Audit, text: the words of the story and its people (round ideas-1, part 1 of 2)

*Paper of the round `ideas-1`, audit, seat `player-experience.playtest-coordinator`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

Audit only: nothing here is a proposal. Nothing was built or run; all counts are from scripts that only read. No line was seen on screen. Player evidence is round 4's AI players (126 games, instant text), before the Dec 29 boss changes.

## Short answer

The words carry the story where the hack wrote new scenes: Wally, Norman, the villains' two mission speeches and cave finales, the grunts who did not give up, and the mentors' written scenes. They work against it where the same formula repeats, where the mentor drops to a template, where a line is no longer true, and where untouched Emerald lines cackle or speak of Rayquaza beside the new ones.

## Inventory

| Source | Strings | Boxes | Lines | Words |
|---|---|---|---|---|
| Boss pre-fight (3 per boss by matchup) | 60 | 120 | 237 | 1,087 |
| Champion, rival, Wally, one per type | 54 | 108 | 203 | 911 |
| Lines during a fight, and revenge | 149 | 149 | 298 | 1,530 |
| Rival's map texts (both rivals counted once) | 54 | 126 | 247 | 1,192 |
| Rival's house and phone, Wally, the League gate | 42 | 125 | 268 | 1,258 |
| People's lines about the type (56 keys) | 123 | 293 | 744 | 3,701 |
| Rewritten map scenes | 58 | 137 | 303 | 1,566 |
| Mentor scenes (18 x 6) | 108 scenes | 486 | 1,309 | 366 a type |

With the hack's `.inc` and C strings the corpus is 1,464 strings and about 23,000 words. One playthrough sees one type's share.

## Voices

| Who | Two lines | One person? |
|---|---|---|
| Rival | "You know what I want? The CHAMPION's seat at the POKéMON LEAGUE. I've wanted it for years." / "What?! But I planned for everything!" | Yes in battle scenes: short, cocky, a planner. Phone calls are a lighter, joking child; one wants to lead a Slateport Gym |
| Wally | "I had to rest a lot on the way. But I didn't turn back once." / "That's the kind of strong I want to be!" | Yes. The clearest arc: health, distance, trust |
| Maxie | "That is not cruelty. It is arithmetic." / "I measured everything except how small we are." | New lines yes (measure, calculation, "child"). Emerald's "Fufufu… It will be savage!" is another man |
| Archie | "Every living thing came out of the sea." / "Smart, scamp! Won't save you, though!" | Two registers: sober "kid" in speeches, "Bwahaha, scamp" in battle |
| Steven | "You raise a team of one type, don't you? I can see the care in it." (new) / "I'm interested in rare stones, so I travel here and there." (Emerald) | Consistent, but almost no new voice |
| Wallace | "There is no purer elegance than that." / "There is one that answers to you. The old stories say…" | Champion lines flowery; Cave of Origin lines plain exposition |
| Norman | "I'd call that stubborn, but I know where you get it." / "You are the TRAINER HOENN needs. Not me." | Yes: terse father |
| Birch | "Was it the type that made a CHAMPION, or the TRAINER?" / "I'm joking. Mostly." | The new Birch is a reflective researcher; Emerald's is breezy ("Anyways, congratulations!") |
| Jasmine | "…Um. Are you {PLAYER}?" / "I asked my STEELIX what to do. It… dropped a boulder." | Strong |
| Karen | "People call that evil. I call it honest." / "Your rival's here, telling everyone they'll be CHAMPION. Cute." | Strong |
| Lt. Surge | "Electric POKéMON saved me during the war!" / "Light 'em up, baby!" | Strong, broad |
| Sabrina | "{PLAYER}. You are four minutes early." / "They got it. It did not thank them." | Strong |

Mentor voices differ in punctuation as much as words (exclamation marks in about 74% of Lt. Surge's sentence ends and 62% of Chuck's, none for Morty, Clay, Falkner). But this holds only for the six written scenes. The Gym tips before Gyms 2 to 8 and the talk after a lost fight are one template for all 18 ("Good, I caught you before the GYM… Good luck!"), and these are what the player meets most. The trial phone calls and the storm lines are shared too. I disagree with story-1-plot.md only in this: the mentors have voices, but not in most of their appearances. Five of 126 games reported the name prefix on the loss talk as a wrong name.

## Tone against "slightly darker, more mature"

Already there:
- The two villain speeches, the two apologies at Mt. Pyre and the two cave finales.
- The grunts: "MAXIE disbanded us by letter. A letter! I wanted to hear it from him."; "People in LAVARIDGE were kind to me. I never knew what to do with that."
- Mentor asides: Sabrina on MEWTWO, Karen on YVELTAL, Pryce's "I, too, have suffered much."
- Norman at Sootopolis; Watson's "Even I can't laugh at this one."

Childish or cackling:
- The admins: all nine hack-written pre-fight lines of Tabitha, Shelly and Matt open with a laugh. None states a motive.
- Laughs in hack strings: 50 (Wattson 10, Chuck 8, Janine 6, Phoebe 6, Archie 6, the admins 9, others 5).
- Mentor comedy: "Tee hee!", "I'm not crying! You're crying!", "baby!", "Waaah!". It fits those people; it sits uneasily if the last act darkens.
- Emerald lines left beside the rewrites (Mt. Chimney, Mt. Pyre, Space Center).

The boss lines are cheerful by design and formulaic: 58 of 60 pre-fight and 122 of 122 in-battle strings say "{T} types".

## Lines that are no longer true

| Line | Why | Weight |
|---|---|---|
| Totem Den mentor: "Once you're CHAMPION, the GYM LEADERS give them for rematches" | Rematches give a Bottle Cap from Badge 8 | high |
| Mentor after the League: "the GYM LEADERS want rematches… Each win earns a BOTTLE CAP" | Told as news; the player needed four to get in | high |
| Grunt in the Cave of Origin: "This cave woke the big ones once." | They woke elsewhere | normal |
| Birch and quest log: the mentor has trained the type "all their life" / "a lifetime" | Whitney says she got into it because others did | low |
| Rival's call: "When they build one, I'll be its LEADER." | Against the Champion ambition | low |
| "A {T}-type TRAINER", "a {W} type" | Gives "A ICE-type", "a ELECTRIC type" (6 cases by code) | normal |

For an owner or writer to judge, not clear faults: Falkner's father is told about and "would have wanted to meet you"; Clair "should have been CHAMPION here" in a region not hers; Clair says RAYQUAZA answers to no one while the story says it answers the player.

## Emerald lines that no longer fit

story-1-plot.md names three (Mt. Pyre's new legend, the rival's call after the Space Center, the Sootopolis boy's "green POKéMON"). Found besides:
- Fortree man: it "seemed to squirm as it flew toward ROUTE 131".
- Sootopolis: "it's the green one that settles things!"
- Doubtful: Lilycove's "DRAGON-type POKéMON flying way up", Pacifidlog's "A sky POKéMON!"; "came down from the sky" lines fit only if every type's legendary is shown flying.
- HM lines such as Rusturf's "if a muscular POKéMON were to learn that" are followed by the hack's note that the Badge alone is enough, so they are softened, not wrong.
- Searches for RALTS, "partner" and starter names on the story's way found nothing that clearly misleads. Not a full reading: Emerald's NPC text was searched, not read.

## Length

| Text | Boxes | Lines |
|---|---|---|
| Archie, Oceanic Museum | 12 | 28 |
| Maxie, Mt. Chimney | 12 | 26 |
| Birch's study conclusion | 6 | 16 |
| Juan and the official on the League's demands | 5 each | 15 |
| Maxie after GROUDON flees | 7 | 14 |
| Rival at home; Wally in Fortree | 6 | 13-14 |

Mentor scenes (boxes, median lines): Oldale 6 and 20; Rustboro 5 and 13.5; Slateport 4 and 9; Mauville 4 and 10; Lilycove 4 and 11; Ever Grande 4 and 9. Of 486 boxes, 266 run over two lines and 18 over four; the longest run seven, nearly all in the Roxanne advice.

Whole event scenes with Emerald's lines (upper bounds, branches summed): Seafloor Cavern 41 boxes, Stern at the Museum 31, Devon's office 30, Mt. Chimney 25, Route 128 and Meteor Falls 23, Champion room 23.

Mentor scenes repeat one skeleton (18 of 18 share four beats), which shows on a second run with another type.

## Typing, capitals, names

No misspelled word, double word or spacing fault found; a scan of this kind cannot catch a real word used wrongly. No hack or base line on the story's way measured over the box's 208 pixels with names at seven wide letters (buffer contents not counted). Differences: "TATE AND LIZA" in one list; "Hoenn" in four strings against "HOENN"; "Master Ball"; "Lv" and "Lv."; one "colours".

## What a writer must know first

1. Two lines show at once, about 34 characters each (208 pixels). `{PLAYER}` and `{RIVAL}` count seven, a type name up to eight.
2. In the sources `|` starts a new box. Every line past the second scrolls and costs a button press.
3. A line during a fight is one box of two lines at most.
4. A whole text is built in a 1,000-byte buffer; the longest mentor scene is about 620.
5. Mentor scenes: six a person, each ending before a gift. After that scene's rival fight is won, Oldale loses its fourth box and the others keep only the first and last, so those must stand alone. Oldale's fifth box must name exactly the Pokémon and TMs of the advice table.
6. A single string serves all 18 types; matchup lines come in threes (player ahead, even, behind); per-type sets need 18. A new per-type line costs 18 lines, a mentor line 18 voices.
7. Never write "a {T}".
8. Edit `monotype_boss_text.py` or `monotype_mentor_text.py` and run it; never the generated header or the generated map text. Unit tests check that mentor, type and boss lines fit; they check neither grammar nor truth.
9. Emerald's lines around a rewrite stay unless rewritten too: check the whole scene and later callbacks.
10. A changed scene or new story line needs the owner's yes; typos, overflow and wrong facts do not.

## What player reports say

Maxie's "arithmetic" speech and Archie's are quoted with praise; Gym dialogue is called charming. One game says boss lines went unread on auto battle; one calls "simps" (an untouched Museum line) slang; one finds "LIZA: But we beat {T} types!" odd. These are AI players, matched by words: a hint only. None was asked about the story.

## What a proposal would have to answer

- Which mentor moments get each mentor's own voice, and what 18 versions cost.
- How bosses speak of the type without repeating it every box.
- What the admins want.
- Which Emerald lines around each new scene are rewritten with it.
- How long a new scene may be, and what a replay may skip.

## Questions for the researcher

1. How do hacks with a chosen type, faction or companion make bosses react to it without one formula? What do players say about repeated battle quips?
2. How long are story scenes in well-liked long GBA hacks, and where do players call them too long? Which skip or summary options exist?
3. How do hacks give one companion many voices (18 here) at a manageable writing cost?
4. Which darker Hoenn retellings rewrite the admins, and how is the tone received (too grim, still Pokémon)?
5. How do writers avoid leftover original lines after swapping a legendary or a villain motive? Any published checklist or tool?
6. Do players of replayable challenge hacks want dialogue shortened on later runs?

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | Boss lines repeat one formula: nearly every pre-fight and in-battle string names '{T} types', so a fight says the player's type three or four times in the same shape. | app/dev_scripts/monotype_boss_text.py, BOSSES and SLIDES | Script count of source strings containing {T}: pre-fight 58 of 60, in-battle slides 122 of 122. STORY strings 67 of 123. | 182 boss strings counted. No player report about this repetition was searched out, so its effect on a player is a judgement. | high |
| 2 | The mentor's most frequent talk has no voice: the Gym tips before Gyms 2 to 8 and the lost-fight talk are one template for all 18 mentors, so Jasmine, Karen and Lt. Surge say the same sentences. | app/src/monotype/mentor.c lines 354-393; app/data/scripts/monotype_mentor.inc lines 264-315; trial calls in monotype_trials.inc 266-297 | '{name}: {PLAYER}! Good, I caught you before the GYM.' ... 'It won't win the BADGE for you, but it evens the odds. Good luck!' Only the name is filled in. | 18 mentors; 7 Gym tips plus every boss loss, against 6 written scenes each. | high |
| 3 | Players read the mentor's name before the loss talk as a wrong name in the game. | mentor loss talk after a lost Gym fight | 'LT. SURGE: WINONA's team is FLYING-type' and similar reported as a wrong speaker (electric-average-0-r4f, -1-r4e, -2-r4f, normal-average-1-r4e, bug-average-1-r4f). | 5 of 126 round-4 games. AI players with limited memory; says the speaker is not remembered, not that people would be confused. | normal |
| 4 | Two lines say Bottle Caps and rematches come with the Champion title, but rematches give caps from Badge 8, and the League asks for four of them first. | LINE_DEN_MENTOR (monotype_boss_text.py STORY) and Text_MentorAfterLeague (app/data/scripts/monotype_story.inc:221) | 'Once you're CHAMPION, the GYM LEADERS give them for rematches'; 'Before you go: the GYM LEADERS want rematches... Each win earns a BOTTLE CAP.' Common_EventScript_GymRematchWon gives ITEM_BOTTLE_CAP whether or not FLAG_SYS_GAME_CLEAR is set. | 2 lines, both for all 18 types; read in the scripts, not seen on screen. | high |
| 5 | A wrong article can show: 'A ICE-type TRAINER', 'A ELECTRIC-type TRAINER', 'Now a ICE type has to think twice', 'a ELECTRIC type'. | STORY keys FALLARBOR and QUEST_MOVE_DONE in monotype_boss_text.py; BufferMonotypeStoryLine in app/src/monotype/lines.c | The strings are 'A {T}-type TRAINER' and 'Now a {W} type'; type names are filled in capitals. By the code's order, W is ICE for Ground, Flying and Grass players and ELECTRIC for Water. | 6 type-line combinations (Fallarbor: Ice, Electric; quest: Ground, Flying, Grass, Water). Derived from code, not seen on screen. No fit test catches grammar. | normal |
| 6 | Hack-written lines contradict the game or each other in smaller ways. | CaveOfOrigin_1F Grunt1Intro; STORY BIRCH_MENTOR and mentor.c:609 against Whitney's first scene; MatchCall_Text_May2/Brendan2 against the rival's Route 103 line | 'This cave woke the big ones once' (they woke in the Magma Hideout and the Seafloor Cavern). Birch: the mentor 'has trained {T} types all their life'; Whitney: 'Everybody back home is into POKéMON, so I got into it too.' Rival: 'When they build one, I'll be its LEADER' after 'the CHAMPION's seat... I've wanted it for years'. | 3 contradictions found by reading; not an exhaustive reading of all text. | normal |
| 7 | More Emerald lines that fit Rayquaza only, beyond the three story-1-plot.md names, and Emerald villain lines that cackle beside the rewritten sincere speeches. | FortreeCity SawGiganticPokemonInSky; SootopolisCity GreenOneSettlesThings; MtChimney, MtPyre_Summit, MossdeepCity_SpaceCenter_2F; possibly LilycoveCity Man1 and PacifidlogTown_House4 | 'It seemed to squirm as it flew toward ROUTE 131'; 'it's the green one that settles things!'; 'Fufufu… Now we can bring our ultimate objective to fruition!'; 'It will be savage!' | 2 more clear Rayquaza lines, 2 doubtful (a DRAGON-type / 'sky POKéMON' sighting), 3 villain call sites read. Not seen on screen. | high |
| 8 | Voices: the rival, Wally, Norman, Maxie's new lines and most mentor scenes each sound like one person. Archie, Wallace, Birch and Steven do not fully: two registers or almost no hack lines. | monotype_boss_text.py against map scripts | Archie 'scamp' 8 and 'kid' 5 (battle bluster against sober speeches); Wallace flowery as Champion, plain exposition at the Cave of Origin; Steven has one new line in Granite Cave. | Judgement from reading; word counts for Archie only. | normal |
| 9 | Length: the hack's longest single speeches are the two villain mission speeches; the longest mentor box scrolls seven lines. | SlateportCity_OceanicMuseum_2F ArchieWarning; MtChimney MaxieIntro; Oldale mentor scene | 12 boxes / 28 lines and 12 / 26. Oldale 6 boxes, 19-22 lines; 18 of 486 mentor boxes run over 4 lines. | All hack strings counted by script. Whole event scenes (Emerald lines included, branches summed): Seafloor 41 boxes, Museum 31, Devon office 30, Mt. Chimney 25; upper bounds. | normal |
| 10 | Mentor scenes share one skeleton, which shows on replays with another type. | app/dev_scripts/monotype_mentor_text.py | 18 of 18 have the CUT/BADGE box, 'friendly' Route 103, the Mart sentence and 'five POKéMON and a MEGA STONE'; 17 of 18 'your rival picked' and 'take these'. | 108 scenes counted. | low |
| 11 | Small naming and spelling differences; no misspelled word found. | mentor.c, quest text, monotype_trials.inc, TerraCave_End MaxieLeaves | 'TATE AND LIZA' (mentor.c:218) against 'TATE and LIZA'; 'Hoenn' 4 strings against 'HOENN'; 'Master Ball'; 'Lv' 4 against 'Lv.' 7; one British 'colours' among American spelling. | 1,464 hack strings, about 23,000 words: capitals listed, double words and spacing searched, 575 rare words looked over. | low |
| 12 | What carries: player reports quote the villains' new motives and call Gym dialogue charming. | round-4 reports (agents/saved_runs/*r4*/bugs.md) | 'That is not cruelty. It is arithmetic' or Maxie's speech praised; Archie's speech praised; one report says boss dialogue went unread on auto battle; one calls 'simps' (Museum, not a rewritten text) internet slang; one finds 'LIZA: But we beat {T} types!' odd. | Word match over 126 games: Maxie 4, Archie 2 (narrow patterns; other samples show at least one more), leader dialogue words 24 (not all praise). AI players who read text at once. | normal |

## Not known (as handed in)

- How any line sits on screen: nothing was seen. A story-check run (its sheets of text boxes) plus one inspector would show breaks, lone words and the grammar cases; cost: one story-check run and one inspector.
- Whether the Rayquaza lines, the Bottle Cap lines and 'A ICE-type' really show in play: story-check scenes for those call sites, then an inspector. Engineering time and a run, no players.
- Whether real people read the dialogue, tire of '{T} types', or skip mentor scenes: needs the owner or testers, or interviewer story questions in a later play round (owner's yes; costs a round of players). Round 4 had no story question.
- How long scenes take in seconds at normal text speed: a timed capture by the story check or a tool script; no player needed.
- Whether map-script rewrites that have no fit test can overflow with the longest buffers: my width measure left {STR_VAR} contents out. A unit test over all hack map texts would settle it.
- Which of Emerald's untouched NPC lines a monotype run makes wrong away from the search words used here: a full reading pass of the story-way maps, another agent.

## Not reached (as handed in)

- Full reading of Emerald NPC, grunt, sign and trainer text on the story's way; only searched by words.
- Elite Four room speeches, Scott, the Devon chain, Capt. Stern, Norman's battle texts: not judged for tone or fit.
- Quest log and Next Step text for tone and facts; trial and Totem Den texts beyond the lines quoted.
- The boss_text.py slides for Glacia, Drake, Wallace and rematches were read once, not checked against each boss's real team.
- Pictures of any scene; the story check's sheets (none run).
- Wally's Victory Road script order on screen; rival team sizes against what the rival says.
