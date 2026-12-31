# What the 29 papers left open

Every point the writers of `ideas-1` named themselves as not reached or not known, in their own words: 325 points, by team. A new audit or a new search in the proposals starts from here, and from what the checkers did not check (the last section of [checks.md](checks.md)). The rows of one team: `grep '^| maps ' agents/work/ideas-1/open.md`.

The rows stay as their writers wrote them. Answered since, on the same afternoon: whether today's saves must still load (no: the owner, O132), which team can reach level 100, which closed places can be used, which reported faults are real, which fights cannot be avoided (all in [answers/](answers/checks.md)), the animations of the other 571 moves ([audit/animation-3-every-other-move.md](audit/animation-3-every-other-move.md)), and today's League against a team above its level ([next-steps.md](next-steps.md), "Measured already").

## story

| Team | Paper | Kind | What |
|---|---|---|---|
| story | [story-1-plot](audit/story-1-plot.md) | not known | Whether the players read the story at all: their tools can auto-advance text, and no interview question was about the story (959 answers, 0 on it). Way to find out: a story topic for the interviewer in a later play round (needs the owner's yes; costs a round of players and interview tokens). |
| story | [story-1-plot](audit/story-1-plot.md) | not known | Whether the green-Pokemon lines really show for a non-Dragon type. Way to find out: engineering adds or runs a story-check scene for those three places and an inspector reads the boxes (one story-check run, no players). |
| story | [story-1-plot](audit/story-1-plot.md) | not known | Whether the Sky Pillar reports (Diancie 'vanished' at a Master Ball; Landorus not caught) are a fault or a misunderstanding. Hand to the bugs team; a script read of the battle setup or one story-check scene. |
| story | [story-1-plot](audit/story-1-plot.md) | not known | Whether the Seafloor Cavern fight cut off by the Kyogre scene (2 reports) is a fault or Emerald's loss handling. For the bugs team. |
| story | [story-1-plot](audit/story-1-plot.md) | not known | How long the post-Badge-8 road takes and how much of it is walking. The maps team's stops and places data could measure it; no player needed. |
| story | [story-1-plot](audit/story-1-plot.md) | not known | How real people, not agents, judge this story. Only the owner or testers can say. |
| story | [story-1-plot](audit/story-1-plot.md) | not reached | Emerald NPC, grunt and sign text across all maps (beyond the villain leaders, Wally, Steven, Wallace and the legend tellers) |
| story | [story-1-plot](audit/story-1-plot.md) | not reached | Elite Four room speeches, Scott, the Devon and Capt. Stern chain, Norman's pre- and post-battle lines, the in-game trades' text |
| story | [story-1-plot](audit/story-1-plot.md) | not reached | app/data/scripts/monotype_mentor.inc, monotype_quests.inc and monotype_systems.inc beyond a glance at the mentor's loss lines |
| story | [story-1-plot](audit/story-1-plot.md) | not reached | the full interview answers (only counted and spot-read), agent_reports.md, gym_attempts.md, tests/play/story_check.py beyond a search |
| story | [story-1-plot](audit/story-1-plot.md) | not reached | pictures of any scene |
| story | [story-2-shape](audit/story-2-shape.md) | not known | Which route, dungeon and Gym trainers are forced by sight lines and which are optional. Could be found with a script over map.json sight ranges and collision, or from a story-check trace. |
| story | [story-2-shape](audit/story-2-shape.md) | not known | How many hours a person needs. All hours here are agent game-clock hours (Fly, instant text). Needs an owner-approved study with human players. |
| story | [story-2-shape](audit/story-2-shape.md) | not known | What levels players reach on today's game: round 4 predates the Dec 29 boss changes (e.g. Winona was 45, now 42). Needs a player round (paid, on the owner's yes). |
| story | [story-2-shape](audit/story-2-shape.md) | not known | Win rates at a League of 90, 95 or higher for the 18 types, strong, neutral and weak, and a level-100 party against today's League. Needs simulator jobs on the owner's dated yes; no number exists. |
| story | [story-2-shape](audit/story-2-shape.md) | not known | Experience needs per type: the growth-rate mix of each type's catchable roster (slow needs about 25% more than medium fast). A read-only script over the wild lists and species_info would give it. |
| story | [story-2-shape](audit/story-2-shape.md) | not known | How much friendship (x1.2 experience from 220), Lucky Egg and the Rare Candies on the ground (about 18 map lines name one; not verified obtainable) shorten the way to 90 or 100. Script. |
| story | [story-2-shape](audit/story-2-shape.md) | not known | Whether new trainers, maps and flags fit the save and ROM (trainer ids are at the maximum). Engineering to answer. |
| story | [story-2-shape](audit/story-2-shape.md) | not known | Whether the event islands can be opened in this hack and are usable as they stand. Maps team, with pictures. |
| story | [story-2-shape](audit/story-2-shape.md) | not known | Whether the TotemDen map existed at round 4 (git history begins Dec 29), so its 0 of 126 is not read as unused. |
| story | [story-2-shape](audit/story-2-shape.md) | not known | Time lost to walking against time in fights and scenes. Would need a script over stored session logs, which I did not read. |
| story | [story-2-shape](audit/story-2-shape.md) | not reached | A per-type view of the campaign: trial places and guardians per type, growth-rate mix per type, which types find which stretch thin. |
| story | [story-2-shape](audit/story-2-shape.md) | not reached | The content of the villain, legendary and mentor scenes (whether motives are clear); assumed to be part 1 of this audit. |
| story | [story-2-shape](audit/story-2-shape.md) | not reached | agent_reports.md beyond keyword counts, and reading the story digest's 294 reports one by one; no interview answers exist for round 4 (0). |
| story | [story-2-shape](audit/story-2-shape.md) | not reached | Post-game content beyond its effect on the level curve. |
| story | [story-2-shape](audit/story-2-shape.md) | not reached | Map pictures of the unused places; no emulator or sheet was used. |
| story | [story-1-long-campaigns](research/story-1-long-campaigns.md) | not reached | What players say of gates before the League (catching legendaries, rematches of Leaders): searched twice, only two voices on an official game found |
| story | [story-1-long-campaigns](research/story-1-long-campaigns.md) | not reached | Players' opinion of Black Pearl Emerald's Victory Road |
| story | [story-1-long-campaigns](research/story-1-long-campaigns.md) | not reached | Where Emerald EX and Hoenn's Last Wish put their new Gyms and chapters |
| story | [story-1-long-campaigns](research/story-1-long-campaigns.md) | not reached | Reborn between its eighteenth Badge and the League: the walkthrough's text ends before it |
| story | [story-1-long-campaigns](research/story-1-long-campaigns.md) | not reached | Rejuvenation, Uranium, Xenoverse, Clover, Prism, Light Platinum: no usable source found or not looked for |
| story | [story-1-long-campaigns](research/story-1-long-campaigns.md) | not reached | Pitch Black 2, Ambrosia, SoothingSilver, Heartfelt Gold, Luminescent Platinum, Azure Platinum, Version Violette: known only as names with a highest cap of 100; whether that is the first League was not checked |
| story | [story-1-long-campaigns](research/story-1-long-campaigns.md) | not reached | Sors: Gyms, levels and hours; Soulgold's own guide page |
| story | [story-1-long-campaigns](research/story-1-long-campaigns.md) | not reached | Whether the unused places of Hoenn (Safari Zone, Abandoned Ship, Mirage Tower, event islands) were used for story elsewhere (the audit's question 5) |
| story | [story-1-long-campaigns](research/story-1-long-campaigns.md) | not reached | Reddit: not opened (its robots file allows no automated reader) |
| story | [story-1-long-campaigns](research/story-1-long-campaigns.md) | not reached | How many foe Pokémon stand before the League in Supernova Sun, which would test its maker's claim against our own model |
| story | [story-2-tone-and-villains](research/story-2-tone-and-villains.md) | not reached | Whether players of a GBA hack notice changed towns or changed lines: two searches found no player evidence either way |
| story | [story-2-tone-and-villains](research/story-2-tone-and-villains.md) | not reached | How hacks with a chosen identity (type, faction, mentor) vary their text, audit question 1, and what monotype and challenge hacks do for story, question 7: left to the other story researchers |
| story | [story-2-tone-and-villains](research/story-2-tone-and-villains.md) | not reached | The maker's own words on Unbound's light and dark story mode |
| story | [story-2-tone-and-villains](research/story-2-tone-and-villains.md) | not reached | How the makers of Unbound or Gaia built their changed places |
| story | [story-2-tone-and-villains](research/story-2-tone-and-villains.md) | not reached | What players said about Wallace in any retelling, and more than one voice on Steven |
| story | [story-2-tone-and-villains](research/story-2-tone-and-villains.md) | not reached | Pokemon Bismuth's third team, and whether Bismuth, Mu Magma and Team Magma Edition are still worked on |
| story | [story-2-tone-and-villains](research/story-2-tone-and-villains.md) | not reached | Story details of Pokemon Pisces and Dreamstone Mysteries, both nominated for Best Story |
| story | [story-2-tone-and-villains](research/story-2-tone-and-villains.md) | not reached | The present status of Reborn, Rejuvenation and Insurgence |
| story | [story-2-tone-and-villains](research/story-2-tone-and-villains.md) | not reached | The cost of a short version of scenes on a New Game+ in this game's scripts |
| story | [story-3-nearest-relatives](research/story-3-nearest-relatives.md) | not reached | Emerald Rogue's type quests and rewards: two searches brought no reliable page |
| story | [story-3-nearest-relatives](research/story-3-nearest-relatives.md) | not reached | What Pokémon Unbound's and Radical Red's New Game+ carry over, from their makers' own pages |
| story | [story-3-nearest-relatives](research/story-3-nearest-relatives.md) | not reached | Pokémon Rejuvenation's present state, and why its players voted as they did |
| story | [story-3-nearest-relatives](research/story-3-nearest-relatives.md) | not reached | Fan games in other languages with a monotype mode (one Spanish search found nothing; French, Portuguese and Chinese not tried) |
| story | [story-3-nearest-relatives](research/story-3-nearest-relatives.md) | not reached | Most of This Gym of Mine's thread: 8 of at least 143 pages read, chosen by search and not at random |
| story | [story-3-nearest-relatives](research/story-3-nearest-relatives.md) | not reached | A maker's account of how a story was written for several identities and what it cost |
| story | [story-3-nearest-relatives](research/story-3-nearest-relatives.md) | not reached | Any measure of how much identity text players notice |
| story | [story-3-nearest-relatives](research/story-3-nearest-relatives.md) | not reached | Pokémon Mystery Dungeon's partner as an identity choice: one search, no answer on replays |
| story | [story-3-nearest-relatives](research/story-3-nearest-relatives.md) | not reached | Lists on Hackdex and similar catalogues, which could hold smaller monotype hacks |

## text

| Team | Paper | Kind | What |
|---|---|---|---|
| text | [text-1-story-words](audit/text-1-story-words.md) | not known | How any line sits on screen: nothing was seen. A story-check run (its sheets of text boxes) plus one inspector would show breaks, lone words and the grammar cases; cost: one story-check run and one inspector. |
| text | [text-1-story-words](audit/text-1-story-words.md) | not known | Whether the Rayquaza lines, the Bottle Cap lines and 'A ICE-type' really show in play: story-check scenes for those call sites, then an inspector. Engineering time and a run, no players. |
| text | [text-1-story-words](audit/text-1-story-words.md) | not known | Whether real people read the dialogue, tire of '{T} types', or skip mentor scenes: needs the owner or testers, or interviewer story questions in a later play round (owner's yes; costs a round of players). Round 4 had no story question. |
| text | [text-1-story-words](audit/text-1-story-words.md) | not known | How long scenes take in seconds at normal text speed: a timed capture by the story check or a tool script; no player needed. |
| text | [text-1-story-words](audit/text-1-story-words.md) | not known | Whether map-script rewrites that have no fit test can overflow with the longest buffers: my width measure left {STR_VAR} contents out. A unit test over all hack map texts would settle it. |
| text | [text-1-story-words](audit/text-1-story-words.md) | not known | Which of Emerald's untouched NPC lines a monotype run makes wrong away from the search words used here: a full reading pass of the story-way maps, another agent. |
| text | [text-1-story-words](audit/text-1-story-words.md) | not reached | Full reading of Emerald NPC, grunt, sign and trainer text on the story's way; only searched by words. |
| text | [text-1-story-words](audit/text-1-story-words.md) | not reached | Elite Four room speeches, Scott, the Devon chain, Capt. Stern, Norman's battle texts: not judged for tone or fit. |
| text | [text-1-story-words](audit/text-1-story-words.md) | not reached | Quest log and Next Step text for tone and facts; trial and Totem Den texts beyond the lines quoted. |
| text | [text-1-story-words](audit/text-1-story-words.md) | not reached | The boss_text.py slides for Glacia, Drake, Wallace and rematches were read once, not checked against each boss's real team. |
| text | [text-1-story-words](audit/text-1-story-words.md) | not reached | Pictures of any scene; the story check's sheets (none run). |
| text | [text-1-story-words](audit/text-1-story-words.md) | not reached | Wally's Victory Road script order on screen; rival team sizes against what the rival says. |
| text | [text-2-game-words](audit/text-2-game-words.md) | not known | Whether a human finds QUESTS and Next Step without being told. Round 4's players got the line from their tools. Way: a small owner-approved study with first-time human players, or a later player round whose state tool hides Next (needs the owner's yes; costs player tokens and a tool change). |
| text | [text-2-game-words](audit/text-2-game-words.md) | not known | Which players understood each rule: no interview question asked, and r4-text.txt holds 0 answers. Way: an interview topic on rules learned and missed in a later round (owner's yes; a round's cost). |
| text | [text-2-game-words](audit/text-2-game-words.md) | not known | Which Gym advice boxes are now wrong. Way: engineering runs the advice computation without writing and compares it with gym_advice.h (no players, no simulation). |
| text | [text-2-game-words](audit/text-2-game-words.md) | not known | Whether the green-Pokemon lines and Lydia's garbled call show on screen. Way: a story-check scene and an inspector's look. |
| text | [text-2-game-words](audit/text-2-game-words.md) | not known | How many round 4 games never used an exchange. Way: a read-only script over the stored saves' records or journals. |
| text | [text-2-game-words](audit/text-2-game-words.md) | not known | How every hack line sits in its box for all 18 types. Way: the story check's sheets and an inspector (not run here). |
| text | [text-2-game-words](audit/text-2-game-words.md) | not reached | match_call.inc read as a whole (only searched); Birch's Pokedex rating calls in a one-type run |
| text | [text-2-game-words](audit/text-2-game-words.md) | not reached | NPC and sign text across all maps beyond keyword searches |
| text | [text-2-game-words](audit/text-2-game-words.md) | not reached | Item and ability descriptions, and the texts of the six changed moves, read one by one; Pokedex entries of retyped species |
| text | [text-2-game-words](audit/text-2-game-words.md) | not reached | start_menu.c, mega_tab.c and practice.c words beyond searches |
| text | [text-2-game-words](audit/text-2-game-words.md) | not reached | Full interview answers and most of the 300 matched reports on descriptions |
| text | [text-2-game-words](audit/text-2-game-words.md) | not reached | The story-check text sheets and any picture |
| text | [text-writing](research/text-writing.md) | not reached | Player evidence on the line writing of Emerald Rogue, Odyssey and Lazarus: searched, nothing usable found |
| text | [text-writing](research/text-writing.md) | not reached | Short lines players quote from the named hacks: none found |
| text | [text-writing](research/text-writing.md) | not reached | A rival's or companion's voice over 40 hours in a hack: nothing found; only the official-game case of Hop |
| text | [text-writing](research/text-writing.md) | not reached | How Emerald Rogue teaches its rules in the first hour (quest book, hub people): searched once, nothing found |
| text | [text-writing](research/text-writing.md) | not reached | How GBA hacks disclose changed types, stats and moves inside the game: only Seaglass's notebook (level caps) found |
| text | [text-writing](research/text-writing.md) | not reached | How hacks tell the target level after the eighth Badge, and whether players call it a cap: not found beyond Seaglass and Radical Red |
| text | [text-writing](research/text-writing.md) | not reached | Route and NPC text rewritten for a chosen identity (text-2 question 7): not searched |
| text | [text-writing](research/text-writing.md) | not reached | A published checklist or tool for leftover original lines (text-1 question 5): not searched |
| text | [text-writing](research/text-writing.md) | not reached | Darker Hoenn retellings' admin writing (text-1 question 4): left to story-2, not searched again |
| text | [text-writing](research/text-writing.md) | not reached | Scene length and skip options beyond story-2: not searched again |

## balance

| Team | Paper | Kind | What |
|---|---|---|---|
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not known | Win rates at a League with aces of 90 or 95, and of a level-90 or level-100 party against today's League. Simulator, on the owner's dated yes. Purpose: choose an ace level. Cost in kind: 5 bosses x 18 types x each level setting x 60 fights = 5,400 fights a setting (the last calibration was 64,948 fights on 18 machines). Whether the switches can raise League levels and moves this far is not checked. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not known | What advice is worth above the boss's level: the matrix stops at level and targets.json names 'above the ace' for exploring only. Same simulator request with positive level steps. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not known | What a weaker advice (fewer Pokemon, no TM, or none from Gym 4) would do by type: 'partial' is measured, other forms are not. A simulator what-if, after someone defines the form. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not known | The worth of League advice: there is no League advice table to fight with. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not known | How much of the advice real players follow today. The sim README says older agent games had one of the mentor's Pokemon in 9 of 10 teams at Roxanne, 1 of 4 at Juan, and his TM almost never. Human players could differ: a player study, on the owner's yes. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not known | Levels and hours a person reaches on today's bosses; how many of a 48-family roster a player actually catches and wants to raise (goal B). Only players can say. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not known | Which routes' trainers can be fought again and their experience (Vs. Seeker), not recomputed. A script. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not known | Whether Galarian Slowpoke and counterfeit Poltchageist can evolve (pickup, held items). A script or one look in game. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not known | The showcase's family count includes Safari Zone North-east and South-east, which open at the Hall of Fame; dropping them moved the mean only from 39.28 to 39.22. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not known | Questions for the researcher: (1) which monotype or challenge hacks widen or narrow mentor or boss-prep help as the game goes on, and what players say; (2) which hacks expect the whole box to be raised, and what they give for it (box experience, training places, level services) and what players call grinding; (3) how hacks ending near 90-100 treat slow-growing Pokemon and late catches; (4) how thin types are widened in comparable monotype hacks without off-type help. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not reached | Answers and coverage with exchange-aide choices included (only their number was counted). |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not reached | Move coverage weighed by power, stats and STAB; the Leader's real team per type and its second types; TM prices and money. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not reached | The rival and Wally fights in the answers count and the advice gap. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not reached | Per-type League answers beyond the script's print (in the paper only as a note). |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not reached | Vs. Seeker route rematch experience, the day care, and whether each Rare Candy is reachable. |
| balance | [balance-1-rosters-and-growth](audit/balance-1-rosters-and-growth.md) | not reached | No web reading (not part of this audit). |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not known | First-try win rate at a League of 90, 95 or 100 by type and matchup: simulator job on the owner's dated yes, about 5,400 fights per variant (5 bosses x 18 types x 3 level steps x 20, partial advice), after engineering adds a boss-level switch or a branch with edited teams. |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not known | A level-100 team against today's League (win rate, turns, HP left): simulator job, about 5,400 fights (10,800 with advice on and off), 'played' mode with a --levels file; no code change by my reading, not tried. |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not known | What levels and teams real players bring on today's game: no stored game was played on it; needs a player round (paid, on the owner's yes). |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not known | How the simulator compares with human players: only AI players, on the old bosses (r5b mean gap 6 points per boss, up to 29). |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not known | Today's villain, weather-cave, rematch and trial fights have no banded measurement in calibration_bal034; a script or simulator job would name which the simulator can fight. |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not known | Rival and Wally team coverage, items and Mega: they are built in code; agents/sim/boss_teams.py prints them (only the orchestrator runs it). |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not known | Which band, if any, judges a team above the ace or at level 100: a question for the owner; targets.json gives none. |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not reached | calibration_lev/ADJUSTMENTS.md and most of SENSITIVITY.md: only the run table and totals, plus my own by-stretch sums from levers.csv. |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not reached | The round-4 balance digest (r4-balance.txt) beyond counts and nine matching issue lines; gym_attempts.csv was not re-analysed. |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not reached | Coverage of the pair and spare Pokemon by player type, rematch teams, villain teams, abilities and EVs. |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not reached | The heatmap and difficulty pictures (no inspector). |
| balance | [balance-2-bosses](audit/balance-2-bosses.md) | not reached | agents/results/bosses_r5b.md and teams_r5b.md. |
| balance | [balance-level-and-league](research/balance-level-and-league.md) | not reached | First-hand documents of Renegade Platinum, Blaze Black 2 Redux, Elite Redux and Radical Red: levels and rules come mostly from one fan site |
| balance | [balance-level-and-league](research/balance-level-and-league.md) | not reached | Blaze Black 2 Redux's level ladder: no table found (one page gave 404) |
| balance | [balance-level-and-league](research/balance-level-and-league.md) | not reached | Whether Elite Four fights in these hacks allow healing or team changes between members (one search, no answer) |
| balance | [balance-level-and-league](research/balance-level-and-league.md) | not reached | Player opinion on doubles in the League: nothing found, and no search was made for it alone |
| balance | [balance-level-and-league](research/balance-level-and-league.md) | not reached | Emerald Imperium's AI and documents: one search, nothing on how it behaves |
| balance | [balance-level-and-league](research/balance-level-and-league.md) | not reached | Player views on a boss team that changes with the player's type: one search, no model and no opinion found |
| balance | [balance-level-and-league](research/balance-level-and-league.md) | not reached | Elite Redux's rule that Gym trainers remove a Leader's buffs: one player's account; the maker's document was not read |
| balance | [balance-level-and-league](research/balance-level-and-league.md) | not reached | Win rates by type published by any hack: none seen on the pages read; no search was made for this alone |
| balance | [balance-level-and-league](research/balance-level-and-league.md) | not reached | Finished one-type runs of Radical Red, Inclement Emerald, Lucid or Emerald Kaizo: three searches found none |
| balance | [balance-level-and-league](research/balance-level-and-league.md) | not reached | Videos and Discord servers, where most of this talk probably is |
| balance | [balance-level-and-league](research/balance-level-and-league.md) | not reached | How players feel about slow growers in hacks ending at 90 to 100: only an official-game tier list was found |

## maps

| Team | Paper | Kind | What |
|---|---|---|---|
| maps | [maps-1-towns](audit/maps-1-towns.md) | not known | Whether people enter the rooms the AI players skipped, and what they value there: needs a study with human testers, or a play round with a brief to explore (owner's yes; cost in kind: player sessions). |
| maps | [maps-1-towns](audit/maps-1-towns.md) | not known | What the talk in the at least 29 talk-only rooms says (lore, hints, jokes): a script that prints each room's msgbox texts, then a reader. |
| maps | [maps-1-towns](audit/maps-1-towns.md) | not known | Whether each town tileset has free tiles and palette slots for a damaged, ashed or flooded state: a read-only script over app/data/tilesets counting unused tiles and metatiles per secondary tileset. |
| maps | [maps-1-towns](audit/maps-1-towns.md) | not known | Whether a town change can be kept in an existing save without new flags or vars: a question for Engineering (trainer flags are full per the story paper; free flags and vars for map states not checked here). |
| maps | [maps-1-towns](audit/maps-1-towns.md) | not known | Which town buildings are walkable free ground for new events: collision was not read, only pictures seen. |
| maps | [maps-1-towns](audit/maps-1-towns.md) | not known | How night tint, weather and music change what a town feels like in motion: no emulator was used. |
| maps | [maps-1-towns](audit/maps-1-towns.md) | not known | Whether the Lilycove Department Store 4F TM stock is the hack's or the base's (not compared with the base). |
| maps | [maps-1-towns](audit/maps-1-towns.md) | not known | git status showed an untracked app/paths.png that I did not make; the orchestrator may want to check whose it is. |
| maps | [maps-1-towns](audit/maps-1-towns.md) | not reached | Buildings on routes (rooms-03 shows many: Briney's house, Trick House, Weather Institute, Seashore House and others): not in my task's list, so not inventoried; check that another part has them. |
| maps | [maps-1-towns](audit/maps-1-towns.md) | not reached | Single full-size maps under scratchpad maps/ were not opened; judgements rest on the sheets. |
| maps | [maps-1-towns](audit/maps-1-towns.md) | not reached | The text inside rooms, music in play, and collision or free-space measurement. |
| maps | [maps-1-towns](audit/maps-1-towns.md) | not reached | The Battle Tent, Contest and Game Corner rooms were counted but not judged one by one. |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not known | How long a sea crossing takes in seconds with its wild battles, and whether a person finds it dull. Needs a timed trace or a study with people or players (owner's yes; cost: a player round in tokens, or a person's time). |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not known | Which scripted stops, NPC blockers and story flags force extra trainers or detours. A story-check trace per type would tell (engineering run, no tokens beyond the run; not started). |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not known | Whether the hack changed any route's layout or item balls against the base. A git diff against the base tag would tell (script). |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not known | How weather (rain on 119, 120, 123, ash on 113, sandstorm on 111, storms) and dive patches look on screen: the sheets show none. Pictures from the built game for an inspector. |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not known | How often Route 130's Mirage Island appears in this build, and whether anyone has ever seen it. |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not known | Whether the four unnamed trainer ids are truly free and what it costs to add flag space (engineering). |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not known | How players with their own feet use these routes: round 4's agents fly, and its game counts are floors. |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not reached | Places inside routes (Trick House, Winstrate house, Seashore House, Weather Institute, Abandoned Ship, caves): other parts' maps; named here only as ways off. |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not reached | A comparison of route maps with the base game's (diff). |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not reached | Album pictures from player runs. |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not reached | A walk-back count along the whole story in steps, including Fly landing points; only per-route crossings were measured. |
| maps | [maps-2-routes-and-sea](audit/maps-2-routes-and-sea.md) | not reached | Night and evening wild lists, and the levels of wild Pokemon per route (the hack raises them to the team). |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not known | Whether the unwired and closed maps are walkable and their old scripts still run: a walk test in the emulator after an owner-approved change, or a read-only collision script for reachability. |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not known | Whether people find the named dungeons weak: round 4 agents travel with Fly and see no motion. A player study on the owner's yes (paid sessions) would answer it. |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not known | Which trainers in a dungeon are forced by sight lines: a script over sight ranges and collision. |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not known | Whether trainer flags, map slots, save and ROM space allow new fights and maps (the story audit reports trainer flags full): engineering. |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not known | What UnusedOutdoorArea holds: it names tileset 0; try drawing it with guessed tilesets. |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not known | Whether secret bases can be opened in this hack (Secret Power source not traced). |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not known | Whether the Route 128 dive spot is visibly marked: a screenshot for an inspector (needs an emulator, on request). |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not known | Which 2 maps make the task's 146 beyond the 144 counted here (109 dungeon-group, 7 Safari, 28 island). |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not reached | Trick House as a dungeon (likely in the rooms part); only its trainer count was read. |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not reached | The underwater maps as ways (they have their own sheets). |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not reached | The Frontier, contest, secret base and link rooms one by one (seen as sheets only). |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not reached | Player reports read one by one per dungeon, and the stops counts beyond their top lines. |
| maps | [maps-3-dungeons-and-unused](audit/maps-3-dungeons-and-unused.md) | not reached | Per-type wild contents of each dungeon. |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | Share of route trainers that long hacks make unavoidable, and what players call too much (two searches, nothing usable) |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | What makes a second visit worth it: new trainers after a story step, rematches, weather, time of day |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | What length and reward make a side path worth it, in players' words |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | Dungeon length, fights per room, items, shortcuts and healing points as numbers |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | Player response to any Hoenn hack that redrew Routes 105 to 109 or 124 to 134, added a sea base, shortened the sea or marked dive spots |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | A hack with a tournament or training town before the League that levels a whole roster (none found in three searches) |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | A hack using event islands, Ruby's unused rooms, the Abandoned Ship or the Frontier's outdoor maps in its main story, with player response |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | Navel Rock reception in Modern Emerald |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | Town tasks from the audit: houses with nothing in them, Gym exteriors, how a monotype hack lets a town speak of the chosen type, signposting optional rooms |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | Whether monotype hacks give every type a catch on water (not searched) |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | The 'Other Tilesets' folder of Team Aqua's repo, credits of the underwater sets, and pictures of any tileset |
| maps | [maps-places-and-dungeons](research/maps-places-and-dungeons.md) | not reached | No picture sheet was made: no art of any piece was downloaded or looked at |

## sprites

| Team | Paper | Kind | What |
|---|---|---|---|
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not known | How any of these pictures looks in battle, with the richer colours, the rim, the shadow and the text box. A script that poses the listed species in the built game and makes a sheet for an inspector would answer it. Only the orchestrator starts an emulator; the cost is emulator time and one inspector pass a sheet. |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not known | Whether players notice one-frame fronts or the plain backs. Round 4's players see still pictures and reported one picture. It would take people or a study with players, on the owner's yes. |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not known | Whether Smoliv floats and Barraskewda sinks in battle: two screenshots. |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not known | Whether pale icons (Togekiss, Tandemaus, Cursola, Silcoon) vanish on the white party cards, and how far icon colours differ from the richer battle colours: screenshots of the party screen. |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not known | Who drew which picture and on what terms (base threads and Gaia's icons): the researcher's question. |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not known | Whether the rival's and Wally's built teams use one-frame fronts: a short script over rivals.h. |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not known | Whether the sheets were drawn with the build's richer palettes. |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not reached | Shiny palettes and female-specific pictures |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not reached | Second animation frames, except for the placement of a few |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not reached | Overworld followers and footprints |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not reached | Icons as they appear on their own screens |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not reached | Front-against-back comparison at more than 1x for anything but the 54 starters and about 40 suspects |
| sprites | [sprites-1-pokemon](audit/sprites-1-pokemon.md) | not reached | Trainer pictures and other art (part 2 of the audit) |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not known | How the mentors look in the running game, above all the Water mentor on a floor and the Fire mentor beside the aide: one screenshot each from a story-check scene, judged by an inspector (needs a build and an emulator, no players). |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not known | Whether building the six Kanto map sprites and their palettes into this ROM causes palette-slot trouble on busy Hoenn maps, and what ROM space it takes: a read and a trial build by engineering. |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not known | Whether players notice or care that mentors look generic: a question in a later play round's interview (needs the owner's yes; costs a round of players). AI players see still pictures only. |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not known | Which background each type's legendary and each guardian really gets: a script over the sites' tiles, or screenshots from story-check scenes. |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not known | Whether the owner wants mentors to look like the known characters, or only to be recognisable as one person: a question for the owner when proposals come. |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not known | Rights for art of the 12 mentors with none in the files: the researcher's rows; maker, source, licence, change and pass on. |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not reached | Battle background pictures themselves: no sheet was provided and none was looked at; only the code that picks them was read. |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not reached | The back pictures beyond one sheet (no fault looked for in battle). |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not reached | Trainer class pictures against their names or trainers (851 script-named trainers), and map sprite against battle picture for ordinary trainers. |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not reached | People seen only in scripts or scenes beyond the story cast (Devon staff, Briney, Elite Four room scenes, credits). |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not reached | Item icons one by one at game size; which of them the hack's players receive. |
| sprites | [sprites-2-people-and-items](audit/sprites-2-people-and-items.md) | not reached | The full text of the 43 player report lines (first 400 characters of each read). |
| sprites | [sprites-faces-and-sets](research/sprites-faces-and-sets.md) | not reached | Sprite or still-picture reception of Pokémon Gaia and Pokémon Sors: searches returned nothing usable |
| sprites | [sprites-faces-and-sets](research/sprites-faces-and-sets.md) | not reached | Player opinion on Lazarus, Unbound or others about cut-off backs or one-frame fronts: nothing found, no thread read |
| sprites | [sprites-faces-and-sets](research/sprites-faces-and-sets.md) | not reached | Most artist folders in Team Aqua's Asset Repo (Overworld Trainer Sprites, Trainer Front Sprites), and each folder's own terms |
| sprites | [sprites-faces-and-sets](research/sprites-faces-and-sets.md) | not reached | Replacement back pictures for Rookidee, Garganacl, Rotom Wash, Mega Manectric, Swinub, Spheal and Solosis: no specific one found |
| sprites | [sprites-faces-and-sets](research/sprites-faces-and-sets.md) | not reached | A GBA-format set of second front frames for Generations 8 and 9, and its ROM cost in other hacks |
| sprites | [sprites-faces-and-sets](research/sprites-faces-and-sets.md) | not reached | Hacks that give villain admins or guardians their own map look: none confirmed |
| sprites | [sprites-faces-and-sets](research/sprites-faces-and-sets.md) | not reached | Makers' own reports on mixing FireRed and Emerald palettes: only one Heart & Soul palette fix seen |
| sprites | [sprites-faces-and-sets](research/sprites-faces-and-sets.md) | not reached | Icon sets for Gen 9 |
| sprites | [sprites-faces-and-sets](research/sprites-faces-and-sets.md) | not reached | Whether any hack draws backs larger than 64x64 |

## animation

Answered the same afternoon: the moves that parts 1 and 2 did not reach ([part 3](audit/animation-3-every-other-move.md)).

| Team | Paper | Kind | What |
|---|---|---|---|
| animation | [animation-1-bug-to-ghost](audit/animation-1-bug-to-ghost.md) | not known | How the moves look in motion to a person at full speed, and whether the drag bothers. Players run with animations off. Could be found by an owner's look at a few GIFs, or a study with human players (the owner's time, no tokens). |
| animation | [animation-1-bug-to-ghost](audit/animation-1-bug-to-ghost.md) | not known | Drill Peck's hit and the fast shakes. Could be found with `uv run tests/play/anim_sheet.py "Drill Peck" --step 1` from the built ROM (one emulator run, then one picture for an inspector). |
| animation | [animation-1-bug-to-ghost](audit/animation-1-bug-to-ghost.md) | not known | The foe's side, double battles and other battlefields (night, cave, Gym backgrounds), where contrast and placement differ. Could be found with `--side foe` sheets (script cost only, then inspector pictures). |
| animation | [animation-1-bug-to-ghost](audit/animation-1-bug-to-ghost.md) | not known | How often the player, not the foe, sees each move: agents/results/moves_r4.md counts both sides. A read-only script over the stored battle text could split them. |
| animation | [animation-1-bug-to-ghost](audit/animation-1-bug-to-ghost.md) | not known | Sound: none of the pictures carries it, and a strong move may carry weight by sound alone. Needs a person listening. |
| animation | [animation-1-bug-to-ghost](audit/animation-1-bug-to-ghost.md) | not known | Whether the pink BG_DARK is Emerald's own look. The researcher can check it against the base games. |
| animation | [animation-1-bug-to-ghost](audit/animation-1-bug-to-ghost.md) | not reached | The release half of Phantom Force in pictures (read in the script only: hit splats, a 2 px shake, a purple flash). |
| animation | [animation-1-bug-to-ghost](audit/animation-1-bug-to-ghost.md) | not reached | Frame-by-frame looks at most moves judged from the seven-moment sheets alone; dense strips were made for about 20 moves. |
| animation | [animation-1-bug-to-ghost](audit/animation-1-bug-to-ghost.md) | not reached | Damaging moves of these nine types outside the sheets, by round 4 use: Bite 524 (reworked, ANI-010), Sucker Punch 141, Hammer Arm 81, Snarl 77, Kowtow Cleave 75, Payback 69, Gust 62, Peck 56, Lava Plume 52, Fire Fang 50. |
| animation | [animation-1-bug-to-ghost](audit/animation-1-bug-to-ghost.md) | not reached | The other nine types (part 2 of the audit). |
| animation | [animation-2-grass-to-water](audit/animation-2-grass-to-water.md) | not known | How the hits feel in motion and with sound: only stills every 4th frame were looked at. The owner can watch the GIFs that tests/play/anim_sheet.py writes. |
| animation | [animation-2-grass-to-water](audit/animation-2-grass-to-water.md) | not known | Whether pale effects and horizontal shakes read on other backgrounds or from the foe's side: only Dragonite against Ampharos on grass. anim_sheet.py with --target and --side foe would show it (an emulator run by the orchestrator, no tokens beyond looking). |
| animation | [animation-2-grass-to-water](audit/animation-2-grass-to-water.md) | not known | Explosion and Self-Destruct: the clip ends at the user's faint (27 frames), so the hit on the target was not captured. A sheet-tool change or a unit of frames past the faint would show it. |
| animation | [animation-2-grass-to-water](audit/animation-2-grass-to-water.md) | not known | Which of these moves players use most: not counted. Players run with animations off and report nothing about them. A study of stored move choices would cost a script and reading; what players think of the look would need the owner's own play or a new study. |
| animation | [animation-2-grass-to-water](audit/animation-2-grass-to-water.md) | not known | Critical hit, miss, faint, level up, Mega Evolution, VS screen: read in code only. A picture sheet of these events needs a new capture script (a tool change) and an inspector or one look. |
| animation | [animation-2-grass-to-water](audit/animation-2-grass-to-water.md) | not known | Whether the owner plays with BATTLE SCENE on and at which text speed: a question for the owner. |
| animation | [animation-2-grass-to-water](audit/animation-2-grass-to-water.md) | not reached | The other nine types (part 1 of this audit). |
| animation | [animation-2-grass-to-water](audit/animation-2-grass-to-water.md) | not reached | Double battles and spread-move versions. |
| animation | [animation-2-grass-to-water](audit/animation-2-grass-to-water.md) | not reached | Stat changes, status conditions, weather, ball throws and send-outs as feedback. |
| animation | [animation-2-grass-to-water](audit/animation-2-grass-to-water.md) | not reached | The GIFs (timing) for any move. |
| animation | [animation-weight-and-pace](research/animation-weight-and-pace.md) | not reached | Animation lengths in seconds in hacks known for good battles: no page read gives any. |
| animation | [animation-weight-and-pace](research/animation-weight-and-pace.md) | not reached | Whether Radical Red, Run and Bun, Emerald Imperium, Elite Redux, Lazarus or Seaglass offer battle speed: searches gave nothing I could confirm. reddit.com is refused by the search tool. |
| animation | [animation-weight-and-pace](research/animation-weight-and-pace.md) | not reached | How hacks or newer official games mark a miss, an immunity or the foe's super effective hit, and where the text stands: nothing found. |
| animation | [animation-weight-and-pace](research/animation-weight-and-pace.md) | not reached | Colour and shape for Dragon, Fighting, Steel and Ice, and hack redraws of the audit's ten weakest moves: nothing found beyond the upstream polish list. |
| animation | [animation-weight-and-pace](research/animation-weight-and-pace.md) | not reached | Staging of a boss's ace falling, and of guardian or totem entrances: nothing found. |
| animation | [animation-weight-and-pace](research/animation-weight-and-pace.md) | not reached | Whether the pink of BG_DARK is the original palette: the GitHub API for pret was refused for this session and no art was downloaded. |
| animation | [animation-weight-and-pace](research/animation-weight-and-pace.md) | not reached | This game's FAST speed was not run: cries, capture fanfare and clip times at 2x are unverified. |

## ui

| Team | Paper | Kind | What |
|---|---|---|---|
| ui | [ui-every-screen](audit/ui-every-screen.md) | not known | Whether the look holds in other type colours (Dark, Electric, Ice, Normal): every picture is a Water game, where the accent is close to the base's blue. Could be found with tests/play/screens.py on saves of other types (an emulator run, by the orchestrator, no players) and an inspector. |
| ui | [ui-every-screen](audit/ui-every-screen.md) | not known | The start menu, dialogue boxes, the PokeNav map and Match Call, the Fly map, options, naming, save prompt, evolution, Hall of Fame, VS screen, the START MEGA tab and the double-battle target choice: not on the 96 pictures (the picture named 'start' shows the room before any menu opens). Needs the screen script extended, or other sheets. |
| ui | [ui-every-screen](audit/ui-every-screen.md) | not known | Early-game states (few quests, few Badges, small box): the save is past the League. |
| ui | [ui-every-screen](audit/ui-every-screen.md) | not known | Whether Lv100 in the battle box and 7-digit experience on the summary fit: not pictured. A screen-script run with edited values would show it. |
| ui | [ui-every-screen](audit/ui-every-screen.md) | not known | Press counts for teaching a TM, buying and a PC swap are estimates; a scripted input trace would count them. |
| ui | [ui-every-screen](audit/ui-every-screen.md) | not known | Whether a person misses the effectiveness arrow or the goal on the map: round 4's players were AI agents that travel by Fly and read a text state. A study with players would cost a paid round; only if a proposal cannot be judged without it. |
| ui | [ui-every-screen](audit/ui-every-screen.md) | not known | How many round-4 keyword hits are wishes and how many praise: a reading of the entries in agents/results/agent_reports.md, 'Screens and menus'. |
| ui | [ui-every-screen](audit/ui-every-screen.md) | not reached | app/src/monotype/mega_tab.c and most of party_grid.c were not read. |
| ui | [ui-every-screen](audit/ui-every-screen.md) | not reached | The older rounds' ui reports were not counted, only round 4's. |
| ui | [ui-every-screen](audit/ui-every-screen.md) | not reached | The single-screen files were not all opened one by one; the sheets were, plus five enlargements. |
| ui | [ui-quests-map-roster](research/ui-quests-map-roster.md) | not reached | Players' views on experience for boxed Pokémon: one search, nothing found |
| ui | [ui-quests-map-roster](research/ui-quests-map-roster.md) | not reached | A hack whose TM screen or box shows which boxed Pokémon learn a move: nothing found, no proof that none exists |
| ui | [ui-quests-map-roster](research/ui-quests-map-roster.md) | not reached | Players' views on name boxes, and any page of people met in a hack: nothing found |
| ui | [ui-quests-map-roster](research/ui-quests-map-roster.md) | not reached | The maker's own words on whether Unbound marks the goal on its map |
| ui | [ui-quests-map-roster](research/ui-quests-map-roster.md) | not reached | Press counts from any source: none gives them |
| ui | [ui-quests-map-roster](research/ui-quests-map-roster.md) | not reached | Moving pictures of the branches (what the storage panel shows): not looked at; a job for an inspector |
| ui | [ui-quests-map-roster](research/ui-quests-map-roster.md) | not reached | The last 25,000 characters of Team Aqua's branch list, and the code of any branch |
| ui | [ui-quests-map-roster](research/ui-quests-map-roster.md) | not reached | The guide of the Field Mugshot branch and RubyRaven6's tutorial on changing quests |
| ui | [ui-quests-map-roster](research/ui-quests-map-roster.md) | not reached | Whether the Box Link works in this game as it is, and whether the type rule holds when it is used outside a Center: needs a build and a test |
| ui | [ui-quests-map-roster](research/ui-quests-map-roster.md) | not reached | Seaglass, Emerald Rogue, R.O.W.E. and Insurgence on these topics: searches gave nothing usable; two Google documents answered 410 |
| ui | [ui-quests-map-roster](research/ui-quests-map-roster.md) | not reached | Reddit: only mirrors of it came up in searches; I opened none and used none |

## bugs

| Team | Paper | Kind | What |
|---|---|---|---|
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not known | Whether an old save loads correctly once new flags live in the third save block. Needs a small trial build and a stored save, or a unit test that writes an old-style sector and reads it. Machine time only, after the owner's word on saves. |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not known | Whether the 30 trainer ids are really out of reach in play. A read-only script that follows every call into the rematch table would settle most of it; one check in the emulator would settle the rest. |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not known | Whether the washed-out storm caves are the base game's fog or the hack's colours. A picture of the same room in plain Emerald beside ours, for an inspector. |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not known | Whether Archie's last Pokemon was really still standing in the two Seafloor reports. The orchestrator can load the stored save of fairy-average-0-r4f (states/bug-11.sav) if it lies before the fight, or play the fight's end once in the emulator. No tokens for players. |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not known | Whether the campaign can be walked from start to end without a player. No script tries. A read-only script could list, for each flag a door waits on, the scripts that set it and the Badge they need. |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not known | How much of the fast RAM the stack really uses at its deepest. 4,772 bytes are left after the fixed data. A measuring build would show it. |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not known | Which link and record features (union room, record mixing, Trainer Hill) a player can still reach. If the owner gave them up, their save bytes could be freed, but switching them off moves later fields and breaks old saves. |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not known | How many people hold saves of the public version. Only the owner can say whether those must keep working. |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not reached | The 103 reports one by one: 28 were read in full, the rest only as first lines, so the share that is settled is a matching by theme. |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not reached | The other packed fields of the save beyond the block sizes (bag, PC, mail, secret bases). |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not reached | The size of text by itself: it is counted together with the scripts. |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not reached | docs/WORKFLOWS.md beyond the parts on checks, and the full bodies of the 151 tests in tests/unit/monotype.c (names only, apart from a few). |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not reached | The object event picture ids (388 in use) and their limit, and how many palettes one map can show at once with the hack's extra colours. |
| bugs | [bugs-engine-room](audit/bugs-engine-room.md) | not reached | Pictures of the 22 unused layouts, which the Maps team would need. |
| bugs | [bugs-engine](research/bugs-engine.md) | not reached | What players feel about broken saves: only a handful of single remarks, all through search. No count or trend can be given. |
| bugs | [bugs-engine](research/bugs-engine.md) | not reached | Reddit: no post on the topic came up in the searches. |
| bugs | [bugs-engine](research/bugs-engine.md) | not reached | The full list of fixes that the released 1.18.1 has and this game's copy lacks; four entries were compared. |
| bugs | [bugs-engine](research/bugs-engine.md) | not reached | Whether Palafin misbehaves in this game, and whether an old save on a changed map shows the stray sprite here. Both need the game to run. |
| bugs | [bugs-engine](research/bugs-engine.md) | not reached | Map and trainer counts of Monomyth, Unbound, Emerald Imperium and Heart & Soul; no maker's number found. |
| bugs | [bugs-engine](research/bugs-engine.md) | not reached | What large projects say about large RAM, second tilesets and palettes: only sprite slots and place names came up. |
| bugs | [bugs-engine](research/bugs-engine.md) | not reached | How R.O.W.E. shows its 16 Badges and how its field moves hang on them. |
| bugs | [bugs-engine](research/bugs-engine.md) | not reached | Field moves taken off the Badges: only search results of forks were seen, so the amount of work is not known. |
| bugs | [bugs-engine](research/bugs-engine.md) | not reached | The white fog in the storm caves: no report about those caves; one unproven guess about fog and sprite colours. |
| bugs | [bugs-engine](research/bugs-engine.md) | not reached | Licences of the code named here. It was read as an example; before any of it is copied, its licence must be read at the source. |

## tools

| Team | Paper | Kind | What |
|---|---|---|---|
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not known | Whether Porymap runs in a cloud session on a hidden display, or whether its files can be written well by script alone. Find out: the researcher reads its documentation; then a trial by a coder on a scratch map (one ticket, no players). |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not known | How good a layout an agent makes with a tile sheet and the map drawer. Find out: one small trial map, its picture shown to an inspector and to the owner. It costs one coder's ticket and needs the owner's yes, since it is a new map. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not known | Whether the four never-named trainer ids and the 33 variables are free in every sense (use by number or offset). Find out: a read-only script over the code that computes ids, such as the Vs. Seeker table. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not known | Whether old saves must keep loading in the next version. This decides whether the trainer limit can be raised simply. A question for the owner. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not known | How long a full build from nothing takes: the stored build records are of trees that were already built (1 to 2 seconds). A timed clean build on a check machine would answer it. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not known | Win rates for a League at 90 or 95, and for a level 100 party: no number exists. It needs simulator jobs on the owner's yes, after a build with changed teams. Cost in kind: about one 2-hour job a boss for a first pass on four cores. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not known | How much longer the story check gets with each new scene or boss. The records keep only totals; a time for each scene group in its output would show it. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not known | Whether the 7 warps outside their maps are the base game's own. Compare those map files with the base project's 1.18.1. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not known | Whether a person sees the drift in the Totem Den's levels as a fault or whether it is meant. A question for the balance team. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not reached | The six art scripts for screens were not read line by line; ticket TLS-161 already asks for a check that redraws them. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not reached | Music and sound for new places: how a track is added and heard was not looked at. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not reached | Wild lists for a new map were read only as far as places.h and wild_encounters.json; the effect on the order of catches was not worked out. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not reached | Walls, tile height and reachability of the 519 maps; only their data links were checked. |
| tools | [tools-making-a-chapter](audit/tools-making-a-chapter.md) | not reached | The web: the researcher answers the questions at the end of the paper. |
| tools | [tools-places-and-scenes](research/tools-places-and-scenes.md) | not reached | Whether any of these tools really runs with this repository at 1.18.1: nothing was installed or run, by the task's rule |
| tools | [tools-places-and-scenes](research/tools-places-and-scenes.md) | not reached | How large hacks on this base divide mapping work between people, and how many hours a town, route or dungeon takes: one search gave no figure |
| tools | [tools-places-and-scenes](research/tools-places-and-scenes.md) | not reached | How another hack went past 864 trainers and what it did about old saves |
| tools | [tools-places-and-scenes](research/tools-places-and-scenes.md) | not reached | Public overworld people and trainer portraits with clear rights: only tilesets were looked at |
| tools | [tools-places-and-scenes](research/tools-places-and-scenes.md) | not reached | Dungeon and cave design in depth, and town guides: only general advice was read |
| tools | [tools-places-and-scenes](research/tools-places-and-scenes.md) | not reached | The pictures of the public tilesets, and the credits of all but one of them |
| tools | [tools-places-and-scenes](research/tools-places-and-scenes.md) | not reached | Whether Porymap runs in a virtual screen on this machine |
| tools | [tools-places-and-scenes](research/tools-places-and-scenes.md) | not reached | The rest of TORCH's and poryrom's guides, and the second half of three long GitHub search lists |
| tools | [tools-places-and-scenes](research/tools-places-and-scenes.md) | not reached | Opinions of users on Porytiles, porymap-mcp and TORCH: one search each for the first two found none, and none was made for TORCH |

## docs

| Team | Paper | Kind | What |
|---|---|---|---|
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not known | DESIGN.md's catch counts (39 families on average, 30 to 60, 15 stretch kinds by Badge 4) and 'every final form has 450 BST or more' were not recomputed. A short read-only script over the wild lists and species_info would settle both. story-2-shape.md builds its level-100 roster figure on the 39. |
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not known | Whether shinies are doubled for the player's type: only the 1/4096 base was checked (SHINY_ODDS). One more code read. |
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not known | Whether the documents' commands run to the end: docs_check.py checks only that paths and options exist. Running them means builds and emulators, which this round forbids. |
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not known | Whether a newcomer can do each kind of work from the pages alone. One fresh agent with one task per kind, counting the files it had to hunt for, would show it; it costs tokens and is the orchestrator's or owner's call. |
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not known | Whether the green-Pokémon lines show on screen for a non-Dragon type: one story-check scene read by an inspector. |
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not known | The dated play figures in DESIGN.md (won first tries, arrival levels, friendship shares) were not recomputed; all predate or describe older boss versions. |
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not reached | docs/WORKFLOWS.md beyond its headings, Build, 'Dialogue and scenes' and 'The look' |
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not reached | docs/ops, docs/learn, docs/HANDOFF.md, docs/NEXT_SESSION.md, and the content of docs/expansion |
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not reached | DESIGN.md's Look section and most of Systems (start menu, Mart, TM pocket, DexNav, New Game+), and its 'Defaults' and 'Open' lists |
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not reached | STORY.md's scene-by-scene facts for steps 9-12, 17-24, 27 and 36 (mentor gift order, type quests, ruin doors) |
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not reached | tests/README.md, agents/README.md, agents/sim/README.md (searched only), and the bugs, tools, release and known_not_faults briefs |
| docs | [docs-for-the-design-phase](audit/docs-for-the-design-phase.md) | not reached | Music and sound: whether any page says how they are changed |
| docs | [docs-for-players-and-makers](research/docs-for-players-and-makers.md) | not reached | The text of r/PokemonROMhacks' posting rules |
| docs | [docs-for-players-and-makers](research/docs-for-players-and-makers.md) | not reached | How hacks are discovered today: video makers and lists, with any numbers |
| docs | [docs-for-players-and-makers](research/docs-for-players-and-makers.md) | not reached | Whether players prefer a page, a sheet or in-game documents: no source measured it |
| docs | [docs-for-players-and-makers](research/docs-for-players-and-makers.md) | not reached | Player requests about colour blindness, font size or menu colours in Pokémon hacks: nothing solid found |
| docs | [docs-for-players-and-makers](research/docs-for-players-and-makers.md) | not reached | A public story bible or map list from a decompilation hack: none found in three searches |
| docs | [docs-for-players-and-makers](research/docs-for-players-and-makers.md) | not reached | The contents of Radical Red's, Inclement Emerald's and Emerald Legacy's own documents |
| docs | [docs-for-players-and-makers](research/docs-for-players-and-makers.md) | not reached | Rules of RomHackPlaza, PokeHarbor and similar listing sites, and of video platforms |
| docs | [docs-for-players-and-makers](research/docs-for-players-and-makers.md) | not reached | The notes of this project's own v1.0 release on GitHub |
