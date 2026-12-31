# Text audit, part 2: the words a player needs to play (round ideas-1)

*Paper of the round `ideas-1`, audit, seat `player-experience.playtest-coordinator`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Audit, seat `player-experience.playtest-coordinator`, Dec 31, 2026. Not a proposal. Nothing was built, run or changed. Sources: the scripts and C tables, `docs/DESIGN.md`, `r4-text.txt`, and keyword searches of round 4's `bugs.md`, `interview.md` and `hints.md`. Keyword counts are rough: matched words, mostly not read one by one.*

## How far round 4 goes

`r4-text.txt` holds 74 reports and no interview answers, mostly about screens. The players were AI, read instantly, and **their tools showed them the Next Step line**. So round 4 cannot tell whether a person finds the quest log or understands a rule. No interview asked.

## Inventory: each rule and where the game tells it

| Rule | Where and when | The words | Round 4 | Verdict |
|---|---|---|---|---|
| One type a run | Birch's speech | "Which type will you train? You can only choose once!" | No confusion seen | Told |
| Only that type stays in the party | At the first off-type catch; on evolving | "X isn't Y type, so it was sent to someone's PC"; "If it evolves, it will leave your party." | 29 games touch it; 16 of 32 entries read, none misread the rule; one found dual types "blurry" | Told when it bites |
| Exchange aides, one plus one a Badge | An aide in each Center, if spoken to; Petalburg gift in Next Step (5 types); loss talk | "Send him three of those, and he'll raise one..." | 40 games name it, often praising it | Easy to miss |
| The mentor | Birch in the lab; Oldale; Mentor entry in QUESTS | "Look for them in OLDALE TOWN's POKéMON CENTER" | 13 of 112 reviewing games name the mentor (story-1) | Told |
| Advice before a Gym | Mentor scenes, Centers | TM and Pokémon by name | 6 entries match "advice" wording | Told; may be stale |
| After a loss | Mentor in the Center | "NAME: LEADER's team is X-type." | 2 games took it for a wrong-leader bug | Speaker unclear |
| Field moves need only the Badge | Mentor after Badge 1; on getting an HM | "No POKéMON has to learn this HM." | Not found misread | Told well |
| Exp. Share on | Lab, with the Pokédex | "It is already switched on." | Noticed and liked | Told well |
| Scaled experience | Nowhere | - | Not asked | Never |
| Wild levels follow the team | Nowhere | - | Not asked | Never |
| No level cap | Nowhere | - | - | Never |
| Level to aim for | Gym guide; loss talk (Gyms, rival) | "Their strongest is Lv N." | - | Never for the League |
| Trials exist | Phone after Badge 3, 5, 7 | "A guardian has appeared... That is your trial." | 77 games mention trials | Told, no reason |
| Trials are required | Wallace and Next Step, after Badge 7 | "The PILLAR stays silent until you have passed them all." | 10 hints on trials or Sky Pillar | Late |
| Mega Evolution | Trial 2, practice fight, START MEGA tab | "press START when you pick a move" | Not found misread | Told well |
| Totem Den, Bottle Caps | Phone after Badge 3; sign; mentor there; rematches | "A totem comes out once a day" | 25 games mention it | Told |
| League's demands | Juan and the official, after Badge 8 | "three of HOENN's legendary POKéMON... four of us GYM LEADERS" | Largest hint group: about 69 of 206 | Late; places unclear |
| Quest log, Next Step | Badge-3 call ("Your QUESTS list has the details"); a side quest's notice | - | Masked by tools | Never introduced |
| DexNav | "received the POKéDEX and the DEXNAV!" | no how-to line | 24 games mention it | Thin |
| Vs. Seeker | When given | explained in three boxes | - | Told |
| Lost boss fight costs no money | Nowhere (the money line is left out) | - | - | Never |
| Off-type catches twice as easy; type shinies doubled | Nowhere | - | - | Never |
| Changed types and stats | Nowhere; Pokédex and summary show the result | - | A few surprises | Never announced |

"Nowhere" means: not found by keyword search of the hack's scripts, C strings and dialogue generators.

## What is weak

**1. Planning rules are missing.** What happens to the player is explained at that moment. What a player needs to plan is not: levels, experience, wild scaling, the exchange, what the trials are for, what the League will ask.

**2. The quest log carries much of the explaining, and nothing points to it.** It holds Next Step (64 rows), the mentor, field moves, trials and legends. No early scene names it.

**3. Late telling.** Trials become a requirement after Badge 7. The League's gate appears after Badge 8. `story-1-plot.md` reports that neither has a character reason; I agree, and add that the player also learns of both too late to plan.

**4. Words that may no longer be true.**
- Mentor advice (`gym_advice.h`) was deliberately not remade after the Dec 29 boss changes (DESIGN). Three Leaders changed which Pokémon they send. Which boxes are now wrong is not checked.
- Emerald's HM lines remain: in Dewford, a fainted Pokémon can still use a move "learned from a HIDDEN MACHINE"; HM-forgetting lines in Lilycove and Sootopolis.
- Rayquaza's green lines for 17 types (`story-1-plot.md`; not re-read).
- One game saw kana in Lydia's match call where an item name belongs.
- Six moves got new accuracy or power. I did not read their descriptions.

**5. The rest of Hoenn is Emerald's.** No route trainer speaks of the player's type. Their lines still fit: of 486 trainers with a battle script, 3 name a species they do not send. Towns have type lines (`typeline`), routes have none.

**What works:** the off-type and evolution warnings, the field-move and Exp. Share lines, the Mega practice, the Gym guide's level and the loss talk's content.

## What a longer campaign would have to explain anew

- **The level to reach**, chapter by chapter and for a League near 90. Today only Gyms and the rival have a number.
- **How levels come** above level 60: scaled experience, wild levels stopping at a table of nine values (`sNextAces`), where to train. None is told now.
- **What stands between Badge 8 and the League, and why**, said before the player gets there.
- **New places in Next Step.** Its rows are grouped by Badge count; new non-Badge chapters would all sit inside one group. The quest ids have 9 spare "seen" bits (23 of 32 used).
- **The mentor's part.** Six scenes and eight Gym advices, times 18 types. Every added scene or boss multiplies.
- **Anything required** (a trial, a key item, a rematch count): say it when the first piece appears, not when the door is shut.
- **Replay.** Explanations add text a second-run player has read.

A proposal would have to answer: which rules must be told, where, in how many boxes, whether it can be skipped, and whether it is one text or eighteen.

## Questions for the researcher

1. How do monotype and challenge hacks state their own rules at the start (a person, a menu page, a tutorial)? What do players say they learned too late?
2. How do long Gen 3 hacks tell the target level, above all after the eighth Badge? Do players praise it or call it a cap?
3. Where wild levels scale or experience is limited, is it explained, and what do players complain of?
4. When do hacks with a mission or quest log introduce it, and do players use it?
5. How are changed types, stats and moves disclosed in-game?
6. How do hacks tell the player where optional legendaries or gate requirements are?
7. How much route and NPC text do well-liked hacks rewrite for a chosen identity, and is it noticed?
8. How do hacks with a mentor or companion make clear who is speaking?

## Open

- Whether people understand any of this: needs human players or an interview topic, both on the owner's yes.
- Stale advice boxes: a read-only recomputation would settle it.
- Not reached: match calls as a whole, Pokédex rating calls, map NPC and sign text beyond searches, item and ability descriptions, text-box sheets and pictures.

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | No scene introduces the quest log or Next Step. The word QUESTS is spoken only in the Badge-3 trial call, by the League's official after Badge 8, and in the 'Added to QUESTS' notice of a side quest the player happens to accept. | app/data/scripts/monotype_trials.inc (Common_Text_MentorTrialCallDen); app/data/maps/EverGrandeCity/scripts.inc:76; app/data/scripts/monotype_quests.inc:20; app/src/start_menu.c:369 | Search of the .inc strings for QUEST outside FRLG and Frontier files; no hit in Birch's speech, the lab or the mentor's scene text. The menu line exists from the first Pokemon. | 3 strings found. Round 4 cannot test discovery: its players' tools read Next Step from the ROM (data/quests.h header). | high |
| 2 | Several of the hack's rules are told nowhere: wild levels follow the team, experience is scaled, there is no level cap, off-type Pokemon are twice as easy to catch, shinies of the type are doubled, a lost boss fight costs no money, types of some species were changed. | docs/DESIGN.md 'Core rules', 'Pokemon and moves', 'Bosses and balance'; the dialogue files and app/dev_scripts text generators | Keyword searches of monotype scripts, the two dialogue generators and the monotype C strings found no line on these. Exp. Share, field moves and Mega are told. | 7 rules; a search, not a reading of every string in the game. | high |
| 3 | That the three trials are required for the story is first said after Badge 7, although the first trial opens at Badge 3. The phone call gives an order and no reason or consequence. | monotype_trials.inc Common_Text_MentorTrialCall and Common_Text_WallaceNextTrial; data/quests.h STEP_TRIALS (badges 7) | Call: 'It's guarding something old. That is your trial.' Wallace: 'The PILLAR stays silent until you have passed them all.' Agrees with audit/story-1-plot.md finding 3. | All 18 types. The code comment in quests.h records an earlier run of two hours at a Gym door with 2 of 3 trials; round 4: 10 of 206 hints matched trial or Sky Pillar words. | high |
| 4 | The League's demands (3 of 6 legendary spots, 4 Gym rematches) arrive all at once after Badge 8, and the player then asks where things are. | SootopolisCity_Gym_1F JuanLeagueAsks; EverGrandeCity OfficialNotYet; mentor.c QUEST_LEGENDS | r4 hints.md sorted by keyword: the largest group is legends and the gate. Code comment in quest_log.c: the LEGENDS entry was moved up because 52 playtest games missed it. | About 69 of 206 hints, from 55 of 91 games that asked (rough, first keyword match). Played before later quest-log changes, not verified which. | high |
| 5 | The level to aim for is told for Gyms (guide) and after a lost Gym or rival fight, never for the League. | monotype_mentor.inc Common_Text_LossFoe and line 330; app/src/monotype/loss.c; mentor.c hall text | 'Their strongest is Lv X' and 'Aim for Lv X' are the only level lines found; the League hall says only to stock up on REVIVES. | 5 League fights, 18 types. Matters more with a level 90 League. | normal |
| 6 | The exchange, the hack's main way to widen a team, is explained only by the aide when spoken to. The off-type catch message does not mention it. | monotype_systems.inc EventScript_ExchangeAide; battle_message.c STRINGID_PKMNOFFTYPE*; data/quests.h gift steps | Pointers found: the Petalburg gift step in Next Step (Dragon, Fairy, Fire, Ice, Steel only) and the mentor's loss talk (Common_Text_LossTrade). | Round 4: 61 entries in 40 of 126 games name the aide or exchange, several as praise. How many never used it was not counted. | normal |
| 7 | The mentor's loss talk was taken for a fault: players did not connect the speaker's name with their mentor. | app/data/scripts/monotype_mentor.inc Common_Text_LossBoss; saved runs bug-average-1-r4f and normal-average-1-r4e bugs.md | Reports: after losing to Norman the text was 'Bugsy's'; after losing to Brawly 'WHITNEY: BRAWLY's team is FIGHTING-type ... looks like a wrong name'. | 2 games of 126, both AI players. | normal |
| 8 | The mentor's Gym advice was not remade after the Dec 29 boss changes, so it may be rated against teams the Leaders no longer send. | app/src/monotype/data/gym_advice.h; app/dev_scripts/monotype_gym_advice.py; docs/DESIGN.md 'The second combined measurement' | DESIGN says a rerun would read the new teams and change some of it. Roxanne, Winona and Tate & Liza now send their own first two against every type. | Up to 3 Gyms x 18 types touched by the roster change; which boxes are wrong was not checked. The owner or orchestrator kept it on purpose (the measured teams followed it). | normal |
| 9 | Route trainers, signs and match calls are largely Emerald's: no line on a route answers the player's type, though trainers' lines still fit their teams. | app/data/maps/Route*/scripts.inc; app/data/text/match_call.inc | No typeline call in any route map. A script found 3 of 486 trainers with a battle script naming a species not in their team (Route111 Branden; two Magma Hideout lines naming GROUDON). | 486 trainers checked for species names only. | low |
| 10 | A few Emerald lines are irrelevant or false under the hack's rules. | DewfordTown_PokemonCenter_1F_Text_FaintedMonCanUseHM; LilycoveCity and SootopolisCity Gym HM-forget lines; green-Pokemon lines (story-1-plot.md finding 1); match call of LYDIA | Dewford: a fainted Pokemon can still use a move 'learned from a HIDDEN MACHINE', which no Pokemon needs to now. One game saw kana in Lydia's call where an item name should be (match_call.inc:1226, {POKEBLOCK}). | 2-3 HM lines read; green lines not re-read by me; garbled call 1 game, not seen by me. | low |

## Not known (as handed in)

- Whether a human finds QUESTS and Next Step without being told. Round 4's players got the line from their tools. Way: a small owner-approved study with first-time human players, or a later player round whose state tool hides Next (needs the owner's yes; costs player tokens and a tool change).
- Which players understood each rule: no interview question asked, and r4-text.txt holds 0 answers. Way: an interview topic on rules learned and missed in a later round (owner's yes; a round's cost).
- Which Gym advice boxes are now wrong. Way: engineering runs the advice computation without writing and compares it with gym_advice.h (no players, no simulation).
- Whether the green-Pokemon lines and Lydia's garbled call show on screen. Way: a story-check scene and an inspector's look.
- How many round 4 games never used an exchange. Way: a read-only script over the stored saves' records or journals.
- How every hack line sits in its box for all 18 types. Way: the story check's sheets and an inspector (not run here).

## Not reached (as handed in)

- match_call.inc read as a whole (only searched); Birch's Pokedex rating calls in a one-type run
- NPC and sign text across all maps beyond keyword searches
- Item and ability descriptions, and the texts of the six changed moves, read one by one; Pokedex entries of retyped species
- start_menu.c, mega_tab.c and practice.c words beyond searches
- Full interview answers and most of the 300 matched reports on descriptions
- The story-check text sheets and any picture
