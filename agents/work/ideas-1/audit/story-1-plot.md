# Story audit, part 1: the plot and its people (round ideas-1)

*Paper of the round `ideas-1`, audit, seat `player-experience.playtest-coordinator`. Handed in on Dec 31, 2026, 13:00 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

This is an audit, not a proposal. Nothing was built or run. Sources: the scripts, `docs/STORY.md`, and round 4's story digest (253 reviews from 112 of 126 games). Short names: **BT** = `app/dev_scripts/monotype_boss_text.py`, **MT** = `app/dev_scripts/monotype_mentor_text.py`; map names mean `app/data/maps/<name>/scripts.inc`.

## Inventory

| Arc | Begins / turns / ends | Wants, and why | Cost to anybody | Weak, missing or contradictory |
|---|---|---|---|---|
| Frame: Birch's study | Birch's speech (type choice) / mentor introduced in the lab / "BirchClosesStudy", after the credits | What happens when a Trainer gives everything to one type | None | No midpoint. Nothing about the study at the Champion. The conclusion is 5/6 identical boxes |
| Rival | Littleroot, Route 103 / picks the counter type; Lilycove "I'm going home to train" / Ever Grande door, then a lab rematch | The Champion's seat ("I've wanted it for years", BT) | Pride only | Same beat repeated ("built to beat yours"). Route 104 opens a change, never followed. Absent from the crisis |
| Wally | Catch lesson / Mauville loss, Fortree and Mossdeep rests / Victory Road | To be strong despite frailty | His health; he left without telling his uncle | The best-received person. Absent from the crisis. Little after Victory Road |
| Mentor | Lab, then Oldale / six scenes; trial calls; practice fight / Ever Grande send-off, Littleroot goodbye | Helps because Birch asked | None | No part in the villain plot or the legend; no arc of their own across the scenes |
| Norman | Petalburg / gate at 4 Badges, fight at 5 / Sootopolis shore | To test his child | A Badge | Short, and it works. "you are the TRAINER HOENN needs. Not me." (`monotype_story.inc`) |
| Steven | Granite Cave / Scope, Space Center, Dive / Cave of Origin, Meteor Falls | Rare stones; helps in the crisis | None | Almost all Emerald; one new line on the one-type team |
| Wallace | Cave of Origin after Badge 7 / names the trials / Champion | "Elegance" | His title | Tells the legend's rule late; no earlier presence |
| Team Magma (Maxie, Tabitha) | Road to Lavaridge / Mt. Chimney, Hideout, Space Center / apology; last fight in Terra Cave | More land: "room to live, for everyone" (BT) | Nothing lasting | See below |
| Team Aqua (Archie, Shelly, Matt) | Rustboro theft / Museum, Weather Institute, Mt. Pyre, Seafloor / apology; Marine Cave | A wider sea for Pokémon | Nothing lasting | See below |
| Three trials, guardians | Phone call after Badge 3 / Badges 5 (Mega) and 7 / Sky Pillar opens | "guarding something old" | None; guardian joins | Purpose stated only after Badge 7 |
| Totem Den | Badge 3 / daily totem / Bottle Caps | Training | None | A system, not story |
| Type's legendary | Named at Lilycove / wakes on Sky Pillar / catch at Lv50 | None given | None | Sprite and name swap in Rayquaza's scene |
| Six spots | Badge 8 / grunts, two boss fights / 3 needed | League's demand | None | A checklist; ordinary species in 6 cells |
| League and ending | Juan and the official / Elite Four, Wallace / Hall of Fame | "know HOENN's legends first-hand" | None | Champion scene is Emerald's apart from one type line |

## What carries the game today

Games naming the element in a review, then those with a praise word in the same sentence: Wally 52/47, Norman as Dad 39/37, Magma/Aqua 50/41, legends and storm 44/35, trials 41/33, Steven 23/21, Wallace 27/21, rival as a person 10/10. Samples: "the story beats (Wallace, Maxie, Archie, the storm) land well" (dark-average-2-r4f); "The optional Poison trials ... gave the type its own story" (poison-average-1-r4s).

Limits: these are Haiku agents, the count is word matching, and scores take only two values (194 eights, 59 sixes). No interview question asked about the story.

## What is weak

### 1. Leftover Rayquaza (17 of 18 types)
- `MtPyre_Summit`, the new legend: "The POKéMON, shining a vivid green".
- `data/text/match_call.inc`, rival's call after the Space Center: "I saw a giant green POKéMON".
- `SootopolisCity`: "What is that green POKéMON?!"

Read in the files, not seen on screen. A game/`STORY.md` disagreement is a bug or text fault under the team's brief.

### 2. The mentor is a coach, not a character in the plot
In 108 scenes there is no Magma, Aqua or trial. At the storm, all 18 say the same words: "The GYM LEADERS and I will keep these people safe." (BT). Each does have a voice and a hook: Falkner's father, Janine wanting to surpass Koga, Morty's visions failing at the League, Jasmine's lighthouse, Clair's loss to Ice, Koga's daughter's line "Father stood in a hall like this one". None develops.

13 of 112 reviewing games name a mentor. One complaint: Karen's gift that "most of my Pokémon can't learn" (dark-average-0-r4f).

### 3. The legendary arrives thinly explained
- Trials start at Badge 3 with no reason why a guardian appears.
- Lilycove: each mentor gives one box of lore taken from another region, with no link to Hoenn or the trials.
- Cave of Origin: "There is one that answers to you." (`CaveOfOrigin_B1F`).
- Wallace then asks where it is, and Emerald's quiz ends at the Sky Pillar, Rayquaza's tower, for all 18.
- Clashes with "old stories": Sabrina's "MEWTWO was made by people"; Bugsy's "Scientists rebuilt GENESECT" (MT).
- Why a destroyer (Yveltal) or a poisoner (Eternatus) would calm the clash is not said.
- 7 games call the Sky Pillar moment abrupt, thin, confusing or faulty: "Dialga just leaves before I can see much" (steel-average-1-r4s).

### 4. The villains
Strong part: the rewritten speeches give each a reason ("That is not cruelty. It is arithmetic."; "Every living thing came out of the sea."). The late notes are good: "I measured everything except how small we are."

Weak:
- The harm they answer is told, not shown. A few NPC lines speak of pollution.
- Untouched lines break the tone: "Fufufu… Now we can bring our ultimate objective to fruition!" (`MtPyre_Summit`).
- Maxie's Space Center plan, erupting Mt. Chimney, clashes with "room to live, for everyone".
- The turn to remorse comes from the weather alone; no person is shown hurt.
- Admins have no motive ("Hehehe", "Ahahahaha").
- No arrest, loss or damage follows. The theft, the Institute seizure and the Orbs are forgiven.

Note: critical player lines here are mostly about walking and repeated interruptions ("Team Magma/Aqua raids that felt repetitive", fairy-average-0-r4e), not motives.

### 5. After Badge 8
The gate is a rule, not a want. The reason given is on `DESIGN.md`'s list of orchestrator defaults. The plot is 12 grunts and two short finales, plus rematches. A rough count finds 24 games pairing "long/backtracking" with legends, rematches or caves.

### 6. Smaller
- Normal, Bug and Ice have ordinary species in spots whose lines speak of legends ("It has waited for someone who listens" before a Slaking).
- Norman's four-Badge gate confused one game's next-step line.
- The frame resolves after the credits. The owner allows no required story after the Champion, so any payoff that matters has to come before.

## The 18 types: does the story hold?

It holds mechanically for all 18: each has a mentor (6 scenes, about 366 words), a legendary, three guardians, and Mom, Birch, goodbye, rival, Wally and Champion lines.

It is written for the type in: mentor scenes and practice lines; the rival's Rustboro line; Wally's Victory Road line; Wallace's opening line; Mom; one box of Birch's conclusion; the goodbye.

It is only a name swapped in: 45 of 56 story lines (BT, `STORY`); 8 more vary by matchup; every boss line; the storm lines; trial calls; the Sky Pillar and Sootopolis scenes; villain speeches; League demands.

Where it is weakest by type:
- **All but Dragon:** the green-Pokémon lines and Rayquaza's tower.
- **Psychic, Bug:** legend origin clashes with "old stories".
- **Normal, Bug, Ice:** ordinary species as "legends".
- **Water, Ground:** the player catches Kyogre or Groudon at a spot after stopping the clash; no line marks that for these types. Not verified beyond the table.
- No legendary except Rayquaza has any tie to Groudon and Kyogre in the text.

## Open threads already in the game

A longer, slightly darker campaign could pick these up. None is a proposal.

| Thread | Line | Where |
|---|---|---|
| A broken promise inside Magma | "I say he forgot what we promised each other!" | BT, TerraCave grunt |
| Disbanded by letter | "I wanted to hear it from him." | BT, DesertRuins |
| Kindness in Lavaridge | "I never knew what to do with that." | BT, AncientTomb |
| Mending | "I shall return to the work of mending." | BT, Maxie |
| Aqua's honest way | "A slower one." / "an honest boat crew?" | BT |
| The Orbs' true owner | "It could be a human, or perhaps a POKéMON" | `MtPyre_Summit` (Emerald) |
| The rival's doubt | "I'll think about it." | Route 104 |
| Wally's secret departure | Parents do not believe he reached Ever Grande | `PetalburgCity_WallysHouse` |
| Birch's question | "Was it the type that made a CHAMPION, or the TRAINER?" | `monotype_story.inc` |
| A mentor's past in Hoenn | "I hear {M} started out the same way." | BT, Fallarbor |
| Man-made power | Mewtwo "did not thank them" | MT |
| Steven's soul-searching | letter in his house (after the game today) | `MossdeepCity_StevensHouse` |

## What any later proposal would have to answer
- Why does this type's legendary care about Groudon and Kyogre, for each of 18?
- What is lost, and does it stay lost?
- Where does the player see the villains' reason before hearing it?
- What does the mentor want for themselves, without writing 18 separate campaigns?
- Which new payoffs land before the Champion?
- How much new text is per type, and who keeps it consistent?

## Questions for the researcher
1. How do hacks with a chosen starting identity (type, faction, mentor) make the story react to it without writing it N times? What share of text do players notice?
2. How do longer Gen 3 hacks motivate a level climb after the eighth Badge and before the League? Which of these do players praise, and which do they call padding?
3. How do successful Hoenn retellings deepen Magma and Aqua, and what do players say when the tone darkens (praise and "too grim" alike)?
4. How do hacks give consequences that persist on the map within GBA limits?
5. What do players say about mentor or companion characters: too much talk, or wanted?
6. How do hacks that swap a box legendary by player choice give each one a reason to be there?
7. What do monotype and challenge hacks, the nearest relatives, do for story at all?
8. How long do players accept text scenes on a replay with another type, and which skip options do they ask for?

## Not checked
Emerald NPC text at large, Elite Four speeches, Scott, the Devon chain, Norman's battle lines, pictures of any scene, and full interview answers.

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | For 17 of 18 types, Emerald's Rayquaza lines remain although the type's own legendary ends the crisis: the Mt. Pyre old man's 'new legend' tells of a vivid green sky Pokémon; the rival phones about a giant green Pokémon over Pacifidlog; a Sootopolis boy asks what the green Pokémon is. | app/data/maps/MtPyre_Summit/scripts.inc (HoennTrioTale, about line 621); app/data/text/match_call.inc about lines 2305-2332 with MossdeepCity_SpaceCenter_2F/scripts.inc 322-331; app/data/maps/SootopolisCity/scripts.inc about line 952 and 1518 | "The POKéMON, shining a vivid green"; "I saw a giant green POKéMON"; "What is that green POKéMON?!". No branch by type at these call sites; Steven's line in the same map was changed to take the type's legendary. | 3 call sites read; all non-Dragon types (17). A fourth text, GreenOneSettlesThings, exists but its use was not checked. Not seen on screen. | high |
| 2 | The mentor stands outside the main plot. The six scenes are about the rival's counter type, the next Gym and a gift. The only crisis lines are shared by all 18 mentors, word for word apart from the name and type. | app/dev_scripts/monotype_mentor_text.py; monotype_boss_text.py STORY keys MENTOR_STORM, MENTOR_CALM, DEN_MENTOR | A search of all scene text finds no MAGMA, AQUA, MAXIE, ARCHIE, trial or guardian. 'Your rival' appears in 103 boxes across the 18 mentors. MENTOR_STORM: "The GYM LEADERS and I will keep these people safe." | 108 scenes (18 x 6) searched; 13 of 112 reviewing games name the mentor by role or name. | high |
| 3 | The type's legendary arrives late and thinly explained. It takes Rayquaza's scene as a sprite and name swap. Its only per-type lore is one box in the Lilycove mentor scene, which does not connect it to the trials. The first two trials state no purpose. | app/data/maps/SkyPillar_Top/scripts.inc; CaveOfOrigin_B1F/scripts.inc WallaceStory; app/data/scripts/monotype_trials.inc Common_Text_MentorTrialCall | Trial call: "It's guarding something old." Wallace, after Badge 7: "The old stories say a TRAINER who passes three trials can wake {legend}." At the summit: "The awakened X is headed for SOOTOPOLIS CITY!", then it flies off. Sabrina: "MEWTWO was made by people"; Bugsy: "Scientists rebuilt GENESECT". | Scripts read for all types; 2 clear lore clashes (Psychic, Bug). 7 games report the Sky Pillar moment as abrupt, thin, confusing or a fault. | high |
| 4 | The villains' new sincere motives live in a few rewritten speeches. Untouched Emerald lines around them still play cackling villains, and Maxie's Space Center plan to erupt Mt. Chimney clashes with 'room to live for everyone'. No scene shows the claimed harm; nothing is permanently lost; admins have no motive. | MtChimney, MossdeepCity_SpaceCenter_2F, MtPyre_Summit, SeafloorCavern_Room9, AquaHideout_B2F scripts.inc; SCENES in monotype_boss_text.py | Rewritten: "HOENN is drowning in sea." Left: "we'll use the fuel's power to make the volcano erupt!", "Fufufu… Now we can bring our ultimate objective to fruition!" Endings: apology, then both walk away. | 7 rewritten villain speeches in SCENES plus 2 cave finales and 2 apologies, against Emerald lines in 5 maps. A few NPC lines mention pollution (Route 109); not all NPC text was read. | high |
| 5 | Beyond the mentor, rival, Wally and Champion lines, the 18-type story is mostly a name swap. | app/dev_scripts/monotype_boss_text.py (STORY, BOSSES, SLIDES, BY_TYPE) | Of 56 STORY keys, 45 are one string, 8 are picked by matchup and 3 are written per type (Mom, Birch's conclusion, mentor goodbye). Birch's conclusion has 6 boxes, 5 identical for every type. Boss lines are 3 per boss by matchup with {T} inserted. | Counted by script over all 56 keys and 18 types. | normal |
| 6 | After Badge 8 the League's two demands (3 legends, 4 rematches) have no character reason and little plot: 12 grunts and two short last fights. | SootopolisCity_Gym_1F JuanLeagueAsks; EverGrandeCity scripts.inc OfficialNotYet; docs/STORY.md steps 26-31 | "the LEAGUE wants its challengers to know HOENN's legends first-hand." The reason is listed in DESIGN.md as a default the orchestrator chose. Reviews mention backtracking and long walks. | A rough word match finds 24 games pairing long or backtracking with legend, rematch, ruin or cave (it may include earlier caves). | normal |
| 7 | Normal, Bug and Ice have ordinary species in some 'legendary' spots, while the lines there treat what sleeps as a legend. | app/src/monotype/data/legendary_spots.h; TerraCave, MarineCave, AncientTomb texts in monotype_boss_text.py | Terra Cave for Normal holds Slaking; Maxie says "It has waited for someone who listens." Ancient Tomb: "A legend of the land is shut in here." Also Wyrdeer, Golisopod, Scizor, Yanmega, Baxcalibur. | 3 types, 6 cells of 108. | low |
| 8 | The frame and the personal arcs close weakly before the Champion. Birch's conclusion and the mentor's goodbye come after the credits; the Champion room keeps Emerald's speeches; the rival and Wally are not in the Sootopolis crisis; a rival turn is opened and never picked up. | LittlerootTown_ProfessorBirchsLab (FLAG_BIRCH_CLOSED_STUDY); EverGrandeCity_ChampionsRoom; docs/STORY.md steps 23, 35; Route104 rival PostBattle | "Maybe that's what your team has that mine doesn't.\|…I'll think about it." No later rival line returns to it. | Each arc read once in the scripts. | normal |
| 9 | What carries the story today, by player reviews: Wally, Norman as father, the Magma/Aqua chase, the trials with the Mega handover, Steven and Wallace. | agents/work/ideas-1/evidence/r4-story.txt, with the full entries in agents/saved_runs/*r4*/bugs.md | Games naming the element / with a praise word in the same sentence: Wally 52/47, Norman-Dad 39/37, Magma-Aqua 50/41, legend-storm 44/35, trials 41/33, Steven 23/21, Wallace 27/21, rival as a person 10/10. | 253 reviews from 112 games; scores only 6 (59) or 8 (194). Word matching; Haiku agent players, not people. | normal |

## Not known (as handed in)

- Whether the players read the story at all: their tools can auto-advance text, and no interview question was about the story (959 answers, 0 on it). Way to find out: a story topic for the interviewer in a later play round (needs the owner's yes; costs a round of players and interview tokens).
- Whether the green-Pokemon lines really show for a non-Dragon type. Way to find out: engineering adds or runs a story-check scene for those three places and an inspector reads the boxes (one story-check run, no players).
- Whether the Sky Pillar reports (Diancie 'vanished' at a Master Ball; Landorus not caught) are a fault or a misunderstanding. Hand to the bugs team; a script read of the battle setup or one story-check scene.
- Whether the Seafloor Cavern fight cut off by the Kyogre scene (2 reports) is a fault or Emerald's loss handling. For the bugs team.
- How long the post-Badge-8 road takes and how much of it is walking. The maps team's stops and places data could measure it; no player needed.
- How real people, not agents, judge this story. Only the owner or testers can say.

## Not reached (as handed in)

- Emerald NPC, grunt and sign text across all maps (beyond the villain leaders, Wally, Steven, Wallace and the legend tellers)
- Elite Four room speeches, Scott, the Devon and Capt. Stern chain, Norman's pre- and post-battle lines, the in-game trades' text
- app/data/scripts/monotype_mentor.inc, monotype_quests.inc and monotype_systems.inc beyond a glance at the mentor's loss lines
- the full interview answers (only counted and spot-read), agent_reports.md, gym_attempts.md, tests/play/story_check.py beyond a search
- pictures of any scene
