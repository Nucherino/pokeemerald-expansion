# Check of "The Fourteen", version 3

*Second reader: player-experience.research-analyst, Jan 1, 2027. Read only. Nothing was built, simulated or played. "v3" is story-1-campaign-v3.md with its line number. Code paths are under app/.*

## Verdict

**Not yet sound to build from as a whole campaign.** The level figures reproduce and the places exist. Seven points must be put right first. The largest: the story's ending is missing, and the sleepers clash with Groudon and Kyogre. Part 1 (Gym 5) is less touched, by points 4, 5 and 7.

## Must fix

1. **The climax is gone.** v3 never says when the storm over Sootopolis happens or how it ends. It does not place Wallace or HM Waterfall, or what the type's legendary does. Today that legendary ends the storm (docs/STORY.md:114-118). Version 2 had the storm at Gym 12 (story-1-campaign-v2.md:27). v3:26 only says Mote gives the Sky Pillar's key.
2. **For two types a sleeper is Groudon or Kyogre.** v3:7 says the sleepers are the locks on Groudon and Kyogre. A Ground player's sleeper at Terra Cave is Groudon (src/monotype/data/legendary_spots.h:16). A Water player's sleeper at Marine Cave is Kyogre (:22). v3:36 has Archie wake Kyogre, then sleeper 5 runs loose. The Water player then meets Kyogre as the lock on Kyogre.
3. **Two loose sleepers, one storm.** v3:36 and :45 set loose sleeper 4 at Badge 10 and sleeper 5 at 11, each with a storm. The game holds one storm at one place (include/constants/vars.h:81). A new one starts only when none is up (data/maps/Route119_WeatherInstitute_2F/scripts.inc, TryStartAbnormalWeather). It stays until its legendary is met (src/field_specials.c:3577). It picks Terra or Marine by chance (:3517). v3 says neither that sleeper 4 must be met first nor that this code changes. This was engineering must-fix 3.
4. **The rematches and the old League demands vanish.** v3:30 asks fourteen Badges and both orbs. Today the gate asks three spots and four rematches (src/monotype/monotype.c:890-897; docs/STORY.md:139-145). v3 does not say they go. It does not say what the rematches (ace 62) become after Juan at 90. The script leaves them out (campaign/ladder_v3.py.txt, its first lines). Version 2 answered this (story-1-campaign-v2.md:47). It was part of balance must-fix 4.
5. **The variety goal is out of date.** v3:177 says 40 families a type. The owner's goal is now 45 to 50 (ledger.md:174). "This road adds seven legendaries" is wrong as variety: the six spot legendaries and the Sky Pillar one are in today's game and already counted (variety-study.md:18 says "All" adds legendary and six spots). The variety plan says no addition has to wait for a new map.
6. **The six watch Gyms both lapsed and did not.** v3:7: "The six lapsed." v3:32 says Juan holds mark 6 and "his watch never lapsed."
7. **Locks and legendaries do not add up.** v3:36 says three locks break, at 5, 10 and 11. At 5 the player reaches the ruin first, so no lock is shown breaking there. Only two break. If the player holds sleeper 1 by then, v3:38 "none at Tabitha 42" is also wrong. Say whether the ruin comes before or after Tabitha.

## Should fix

1. **Brandon is a Frontier head.** v3:19 and :78 keep him as the Ground Leader. The owner's recorded words remove Greta, Spenser and Anabel (ledger.md:151, :157). The brief allows characters of the games who are not mentors (story-1-brief.md:22). If the owner meant no Frontier character at all, v3 breaks that. I found no record of such a rule. Ask.
2. **32 named fights, not 30** (v3:110). "The rival" counts once, but three rival fights are raised: in Winona's, Tate and Liza's and the League's stretches (the ladder script's trainer lists). The hours become about 39 to 67.
3. **The League does not fit "98 to 100"** (v3:30, :108). Raised by 31, today's 67, 68, 71, 70 and 72 give 98, 99, 102, 101 and 103 (docs/DESIGN.md:259-260). The script cuts three of them to 100. Say that the five aces are set by hand, and to what.
4. **Some fights sit well under the Gym before them.** Winona's stretch holds 87 raised trainers at 29 to 54, median 41, against Koga's 50. Shelly is at 46 (v3:34). Shelly 75 in the cavern is under Tate and Liza's 76. Juan's stretch has a median of 65 against 76. My run of ladder_v3.py. Today's game has the same shape, but v3:128 promises only that Gyms rise.
5. **The fossil is not in the Underpass at Badge 4** (v3:55). It goes there when the tower falls (data/maps/Route111/scripts.inc:121), which is after Gym 5. The piece-1 drafts already say this.
6. **Wrong line** (v3:45). The Juan-flag test is at src/party_menu.c:3196, not 3182. The fact holds.
7. **Wrong count** (v3:47). I count 56 files under app/ that name a Badge flag, not 66. "28 files" for NUM_BADGES holds.
8. **Flags** (v3:47). Nothing has to move. Seven unused flags stand in a row (include/constants/flags.h:1390-1396). A table is still needed, since they do not follow the first eight.
9. **Marine Cave is not only Mossdeep's sea** (v3:32). Its storm can be on Route 105, 125, 127 or 129 (src/field_specials.c:3555-3562). Route 105 is on the far side of Hoenn.
10. **Not every sleeper is a legendary** (v3:32, :38). Some types have strong regular Pokémon, such as Slaking, Wyrdeer, Scizor and Yanmega (src/monotype/data/legendary_spots.h:12, :18).
11. **Navel Rock meets two types' legendary twice** (v3:74). It holds Ho-Oh and Lugia at 70 (data/maps/NavelRock_Top/scripts.inc:58; NavelRock_Bottom/scripts.inc:54). They are Fire's and Flying's Sky Pillar legendaries (src/monotype/data/starters.h). v3:73 removes the old script only for Southern Island.
12. **Walls** (v3:120-123). Steel also resists Grass, so Gym 14 belongs in Grass's list. Bug is resisted at Gyms 2, 4, 7, 8, 10 and 14 and is not named. The first balance review raised it (reviews/story-1-review-balance.md:42).
13. **Level 100 is not shown** (v3:102). A six that fights everything reaches the door at 99, a slow one at 94. The later pieces have no trainer or level figures. Decision 6 (v3:150) advises building none at first.
14. **Beaten is not caught** (v3:9). A spot counts when caught or beaten (docs/STORY.md:133). Say who keeps the lock if the player beats the sleeper.
15. **Parts** (v3:128-141). v3 does not say what the League door asks while the game has nine to thirteen Badges. The story-check stops are not listed part by part.
16. **One place used twice** (v3:21). Gym 7 takes the wreck's decks. The second trial for Poison, Water and Dark waits on that deck (src/monotype/trials.c:46, :53, :59).
17. **Map sprites** (v3:82-83). aroma_lady and lady exist as battle pictures only. No map sprite has those names (graphics/object_events/pics/people). Name the map stand-ins.
18. **Meteor Falls' far side** holds 5 of the 12 fights at Gym 14 (v3:104), but v3 names it nowhere else.

## What holds

- The ladder: my run of campaign/ladder_v3.py.txt gives every cell of v3:90-96, 107 new fights, 294 raised and the rises of 12, 15, 26, 31 and 31.
- The tool: level_curve.py on the plan file gives v3:100 exactly, and today's 34 against 50 (v3:98).
- The bands at v3:98. The per-Gym counts at v3:104 add to 107, and 4.5 hours follows from 2.5 minutes a fight.
- Badge 8 flag in 25 files, the exchange line, the obedience line, the no-bag switch, the Safari line 16, the Underpass lines 7 and 16.
- Only Steven exists as a partner. All 864 trainer ids are the limit. The simulator gives the legendary at seven Badges.
- 85% and 94% (next-steps.md:42). Southern Island has two maps, Navel Rock 22, Faraway Island two. None of the maps named is missing.
- Rising order: the Leaders' aces and the seven legendaries (40, 49, 62, 67, 80, 85, 91) rise.
- Keys and HMs: I found no place that needs one before it is had, on the code read. Rock Smash at the Desert Ruins is solved by v3:45.
- Decisions followed: Sorrel, Lumi and Mote; new Gyms give Badges; four marks on new Gyms and two on today's; all seventeen places of B1 and B2; legendaries at seven Gyms (none at 1 to 4).

## What changed from version 2

- New Gyms give Badges: fourteen. Version 2 kept eight and six marks beside them.
- Marks moved from Gyms 5, 7, 9, 10, 12, 14 to 5, 7, 9, 10, 11, 13. Mote and Steven give keys instead.
- Legendaries 4 and 5 moved from Gym 14 to Badges 10 and 11. This brings point 3.
- The last fight with Maxie and Archie moved from the caves to the S.S. Tidal.
- The storm over Sootopolis fell out. This is point 1.
- All seventeen places are in (twelve on the road, five later). Version 2 left nine out.
- Aces now 41, 46, 50, 57, 63, 68, 76, 86, 90, 93 (were 39 to 92). League 98 to 100 (was 96 to 100).
- 107 new fights (were 109), 30 named fights by v3's count (were 28). Version 2's open decision on rematches is gone.

## The earlier checks' must-fix points

|Point|In v3|
|-|-|
|Balance 1 motive, 2 loss|met; see point 7|
|Balance 3 legendaries and villains|met as a plan to measure|
|Balance 4 Badge 8 and the League gate|**part**: point 4|
|Balance 5 mentor and walls|part: should-fix 12|
|Balance 6 Shedinja, Toxic|met|
|Balance 7 ladder and bands|met in the writer's own model; should-fix 3|
|Engineering 1 Dig, 2 storm caves, 4 Safari and ferry|met|
|Engineering 3 two storms|**not met**: point 3|
|Engineering 5 League gate|part: point 4|
|Engineering 6 simulator, 8 ids and saves|met|
|Engineering 7 boss rows|part: should-fix 2|
|Engineering 9 playable parts|mostly: should-fix 15|
|Version 2 QA: Mach Bike, Rock Smash, door figures, 91, 16 under, 4.5 hours, the grunts in the script|met|
|Version 2 QA: nine places left out, legendaries bunched, missing costs|met|

## What I could not check

- No place was walked. Room on the wreck, in Mt. Pyre and in Steven's cave is not checked. Canopy Camp's way in is not checked.
- No win rate, no machine hour and no 2.5 minutes a fight was measured.
- The ladder is a model. I re-ran it; I did not test its assumptions against play.
- The cracked floors on the tower's 2F and 3F and the ship at the pier were not looked at on screen.
- The new Leaders' looks and teams, and Koga's palette fix, were not judged. Brandon's map sprite was not looked for.
- Whether "B1: hard" costs are right.
