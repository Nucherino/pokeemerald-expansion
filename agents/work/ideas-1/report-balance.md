# The balance lead's report (round ideas-1, step proposals, Dec 31, 2026)

The agent's own words, as it handed them in with its proposals file ([`proposals-balance.md`](proposals-balance.md)).

## Report

BALANCE (one team). Turn 14 of 45; no script run, nothing written, nothing started.
1. Read: both audits, both research papers, the owner's paper (summary, 1.1, 1.2, 5, 6, 7), campaign facts 1, 2, 6 to 8, forced-fights parts 1 and 2, checks.md, open.md (balance rows), next-steps "Measured already". Tickets: no open balance ticket; 34 archived, 7 read at the head, the rest by title.
2. The League: levels alone do not hold a team at 100. Today's five teams, average hands, single fights won at the first try: 85 of 100 at the aces' level, 94 four above, 98 eight above (4,140 simulated fights; no person played). At the aces' level play is worth 29 points; eight above, any hands win 90. No number exists for a League with other teams. Seven proposals follow; the first is the owner's pick among three Leagues.
3. Today's bosses: of 542 cells 261 stand inside their band, 185 above, 96 below; only 90 are settled (61 too easy, 5 inside, 24 too hard). Settled too hard: teams that are behind at Gyms 1 to 3, weak types at Wally in Mauville and at Phoebe, Grass at Winona. Too easy (Drake for strong types, Winona, Tate and Liza) is not proposed: every direction moves those levels.
4. The owner's four measures. Experience on the way: countable today (`agents/orchestrator/level_curve.py`, and the forced-fights answer): it changes two decisions (the first three Gyms, the League's ace level), so it is step 1 of two proposals. Kinds of team that win: in part (every stored fight has `team`, `shape`, `pair`; nobody counted them): proposed only for Grass. What is replayed after a loss: in part and only from games before Dec 29 (558 of 2,490 rows of `agents/results/bosses_r5b.csv`): it changes no decision today, so no proposal, one question for players. Battle length: countable (`turns`, `frames` in every row; League median 16 turns at level, Phoebe 20, longest 43): no boss stands out, so no proposal; it is reported beside every League what-if.
5. Advice from Gym 4: the evidence speaks against making it weaker. It is worth 8 to 14 points at level from Flannery to Juan and 16 to 28 to a team that is behind; the size of a roster does not explain it (a script that was not stored); no hack was found that fades its help (0 of about 10 read).
6. Sheets for an inspector (nobody looked): `agents/results/calibration_bal034/heatmap_partial_at.png`, `heatmap_none_below_3_4.png`, `difficulty_at.png`. Look for: the Grass row, the Wally Mauville column, the first three Gyms below level, Phoebe's split between neutral and weak types.
7. Simulator jobs named in the proposals, none started, each on the owner's dated yes and never beside a build: League above its aces (about 1,800 fights, lines written by hand as the four `league-above` jobs were); `python3 agents/sim/calibration/plan.py --lever boss_spread=-2 --first 20 --bosses ROXANNE_1 BRAWLY_1 WATTSON_1 BRENDAN_ROUTE_110_MUDKIP`; `... --lever boss_pair=2 --first 20 --types GRASS --bosses WINONA_1 WALLY_MAUVILLE`; `... --lever advised=1 --first 20 --bosses FLANNERY_1 NORMAN_1 WINONA_1 TATE_AND_LIZA_1 JUAN_1`; each with its base on the same build. The calls are written from the planner's head and were not run.
8. Players: none asked for. The next play round is the first on today's bosses; four questions are handed in for it.
9. Voices: what I take from the evening's paper (not yet checked by a second agent) rests on one fan site for three hacks' teams and rules, and on single posts for opinion; the proposals say so where they use it.
10. Needs the owner: seven questions below; the first two (which League, which band above the ace) decide the most.
11. Next: the two League numbers that need no build (about 15 minutes of the simulator, no tokens), the classes read again from stored fights (no cost), then one what-if a lever family. A League with changed teams needs a build on a branch and the story's plan first.
12. Not shown by any of this: how people play today's bosses, hours, a League with other teams, five rooms fought in a row.

## What this owner team needs from another

- {"team": "story", "from_team": "balance", "what": "For each of the directions A, B and C: the table for `level_curve.py --plan` (new trainers, Pokemon each, their level, the share that must be fought), so that the level of a six at the League can be given twice, fighting only what cannot be walked past and fighting everything. Today the two lie 14 levels apart at Sidney (57 and 71). That gap decides which ace level is fair; without it the pick among the three Leagues cannot be tested."}
- {"team": "story", "from_team": "balance", "what": "For each direction's League: where the player heals and saves before each of the five rooms and what is fought again after a loss (today: healed after each room, a loss costs no money and the rooms are fought again). The three Leagues of the first proposal all keep today's answer; a direction that changes it must say so."}
- {"team": "tools", "from_team": "balance", "what": "A way to simulate a League with other teams and levels than today's: a switch for a boss's level, or a branch build with changed teams that the queue accepts. And one try of a level above the ace in the controlled mode with full, partial and no advice (a checker read that it should work; nobody ran it), and whether five rooms can be fought in a row with one team."}
- {"team": "docs", "from_team": "balance", "what": "`docs/DESIGN.md`, Win targets: the sentence that advice is worth 6 to 9 points from Flannery to Juan dates from before Dec 29; `checks.md` lines 217 to 221 give the words for the game as it is (2 to 16 for neutral types). And the rival and Wally fights win nearly alike at most fights, not at all (`checks.md` lines 520 to 523)."}
- {"team": "text", "from_team": "balance", "what": "Only if the owner picks a weaker form of advice from Gym 4, or the line on the type screen that names a hard type: the lines themselves. Nothing is needed before that pick."}

## Seen again (tickets that exist)

- {"ticket": "BAL-014", "evidence": "Grass at Winona wins 17% of 60 first tries at ace level against a band of 60 to 75 in agents/results/calibration_bal034/report.csv (audit balance-2-bosses.md, line 101 and findings row 4). The ticket's fix was simulated at 88% on Dec 27; it does not hold on the game since the bosses were rebuilt on Dec 29. Weak types at Winona without advice are settled too hard."}
- {"ticket": "BAL-013", "evidence": "Wally in Mauville on the game since Dec 29: Psychic 13% of 60 at ace level and 0 of 60 one or two levels under, Grass 32% of 60, band 60 to 75; every weak type's cells lie below the band, four of them settled (audit balance-2-bosses.md, table of part 2, row Wally Mauville, and line 101). The ticket took levels off for Grass and Dragon and named Psychic as still open."}

## For the owner

- Which League should a team at level 100 meet: a ladder of aces from 95 up to Wallace at 100 (my pick), all five at 95 with an item on every Pokemon, effort values and no healing from a bag for either side, or all five at 90 with the same and Wallace as a double battle?
- Which band judges a team that stands above the League's aces: none, the numbers are only reported (as the targets file says today); the run of all five at the first try, with your earlier aim that about half of average players clear it (my pick); or a new band for single fights four above the ace, set after the numbers are in?
- May the simulator fight about 1,800 League fights on today's game (weak and strong hands four levels above the aces, and the League without its held items), about 15 minutes and no tokens, before you pick a League?
- May strong, neutral and weak be read again from today's fights? 85 of 360 cells would change class, so some verdicts of too hard and too easy change with them; the rule itself stays yours.
- Should the first three Gyms be made milder only for a team that is behind (the boss's other Pokemon two levels lower, the ace as it is), after a free table has shown how many optional trainers a player must skip to be that far behind?
- May one type have a much harder game than the others? Grass is the weak side at 13 of 20 bosses. Leave it and say so on the type screen, add one count beside the bands (no type weak at more than half of the bosses; my pick), or ease single bosses for Grass again?
- Should the mentor's advice stay as strong as it is from Gym 4 (my pick), or name one Pokemon only, or name no TM? The two weaker forms can be simulated before you decide.
- If the check confirms that Galarian Slowpoke and the counterfeit Poltchageist cannot evolve, may the clerk sell their three evolution items?

## Not reached

- The papers of the three directions A, B and C themselves: they were not among my papers. Holds under A, B and C is judged from the campaign brief's description of them only.
- No script was run: the plan.py calls are written from the planner's head and its list of boss names, and whether it prints them as written (boss_pair for Wally, --matchup-fights, a level above the ace) is not tried.
- The count of team kinds in the stored fights (`team`, `shape`, `pair` of agents/results/sim_bal034.csv.gz) and the level_curve.py table by share: named as first steps, not done, since a lead does no audit.
- Villain, weather-cave, rematch and trial fights: no banded measurement exists, so nothing is proposed for them; the 94 to 99% lost by villains comes from games before Dec 29.
- Two far-off pairs without a proposal: Steel at the Lilycove rival (30% of 60, an optional fight) and Flying at Roxanne (45% of 20). One cell each; more fights first.
- Too-easy bosses (Drake for strong types at every step, Winona, Tate and Liza, Phoebe for neutral types): not proposed, because every direction moves the levels from Gym 6 on; they need a look once a direction is picked.
- The heatmaps and difficulty pictures of agents/results/calibration_bal034/: not looked at; an inspector's work.
- The owner's paper, parts 1.3 to 1.8, 2 to 4, 8 and 9, and part 3 of balance-level-and-league.md (the level ladder) beyond its table row; sources.csv; the 27 archived balance tickets read by title only.
- Whether the trainer file really has no effort values and whether the simulator's player uses bag items: taken from the research paper, not looked up.
- The League's own advice (there is none) and advice above the ace: no proposal, since both wait for the League's new teams.

## Questions for the next play round

- {"proposal": "The League a team at level 100 meets: the owner picks one of three", "team": "balance", "topic": "fight", "question": "After the last fight you lost, what did you do before you tried it again?"}
- {"proposal": "Gyms 1 to 3 punish a team that is behind more than the bands ask", "team": "balance", "topic": "training", "question": "How did your team's levels stand beside the last boss you fought, and how did they get there?"}
- {"proposal": "Grass loses about six bosses at the first try where Rock loses two, and the 27 cells do not see it", "team": "balance", "topic": "team", "question": "What has your team lacked so far, and where did you notice it?"}
- {"proposal": "The mentor's advice stays as strong as it is from Gym 4; its two weaker forms are measured only if the owner wants one", "team": "balance", "topic": "team", "question": "What did you do with the mentor's advice before the last Gym you fought?"}

## After the review: the one correction (Dec 31, 2026, about 20:00 UTC)

A fresh agent on the same seat corrected the proposals file once by its review; [`proposals-balance.md`](proposals-balance.md) is now that corrected file, and the first version is the file's earlier state in the repository's history. Its words:

### Report

BALANCE (one team), the one correction after review. Turn 14 of 45. Nothing written in the repository, nothing started; three planner calls were run, which only print.
1. Looked up before writing: the League's shifts (app/src/monotype/data/bosses.h, lines 116 to 125), the five's levels in app/src/data/trainers.party (tops 67, 68, 71, 70, 72), the shift added without a limit (app/src/battle_setup.c, line 2293), the item switch (app/src/monotype/sim.c, lines 233 to 234), the save tool's 150 fights (agents/sim/calibration/matchup.py, line 76), the stored jobs' records under agents/results/rounds/league-above/jobs/, the played-games table agents/results/bosses_r5b.csv (my own count), the three items and Winona's rule in the code, and the tickets (no repeat found; BAL-028 and BAL-031 set the classes' rule and are cited).
2. Taken out: 'Gyms 1 to 3 punish a team that is behind'. Rejected by the evidence review: its lever (the boss's other Pokemon two levels lower) also eased teams at level by up to 26 points in the old run, and three of those cells already stand at or above their band, so its own test could not be met. No second try. The played games add: few players stood 3 or 4 under there (3, 7 and 11 of 54 by my count, the party's median level; the second review counts 5, 8 and 16).
3. League (changed most): every option is now named by the highest level any type meets, so none is above 100 once the shifts are added (top at 100, 95 or 90; today's League 26, 21 or 16 levels higher). New fact from the two files: a team at 100 stands on average 4 above a League whose top is 100, and 9 above one whose top is 95. Each option says what a loser may do and what is fought again; 'Accepted when' names three stands of the player's team; the bag lock is replaced by the milder form; the doubles sentence, the hacks' bag rule and the paths are corrected; the story's condition is under 'Accepted when'.
4. League, the pick: I defend the top at 100, corrected. The second reviewer's point holds in full for an ace at 100 for every type, which is no longer offered; with the shifts kept downward it holds for two types at Wallace, and the League then asks for about 95, not 100. Said as the cost, with the two cases in which I would change to the top at 95.
5. The number (was two numbers): now one, with the real lines in the form of the stored job league-above-weak: 720 fights, about 13 to 15 minutes (the stored jobs ran 51 to 60 fights a minute; the first file's 15 minutes for 1,800 fights was wrong). The items number is taken out: it cannot be had without a tool change, since the switch empties the Mega Stones too. The played games' League losses stand beside it.
6. Classes: the save tool needs 150 fights a pair and the store has 60, so the proposal now says what must be simulated (about 32,000 to 45,000 fights without advice, one night on four cores) between a free list in scratch and the owner's yes; the 5-point hold is gone (it changed the rule); the loop with relief is named.
7. Advice (accepted by both): unchanged but for the sample (a first pass of 60, 48,600 fights as the planner prints, judged by pools) and the second reason from the played games; the fourth idea stays on the owner's list.
8. Evolution items: three types, not two; priority normal; Prism Scale and Oval Stone named with the other ways the files show; the test covers other ways and party conditions.
9. Grass: retitled and moved last. It waits for the classes; the count is given both ways (13 and 14 of 20); 5.9 losses is said to be the weak band at work; telling the player is for all 18 types by one count; the softer pair at Winona is out (it would reverse the owner's rule of Dec 29); the test no longer has an 'or'; my pick changed from a limit to telling it.
10. Sheets for an inspector (nobody looked): agents/results/calibration_bal034/heatmap_partial_at.png, heatmap_none_below_3_4.png, difficulty_at.png: the Grass row, the Wally Mauville column, Phoebe's split between neutral and weak types.
11. Simulator jobs named, none started, each on the owner's dated yes and never beside a build: the two League lines (720 fights); the classes' fights without advice; only on the owner's pick: `python3 agents/sim/calibration/plan.py --lever advised=1 --first 60 --bosses FLANNERY_1 NORMAN_1 WINONA_1 TATE_AND_LIZA_1 JUAN_1` and `... --lever tm_moves=1 --first 20 --types GRASS` (both printed today).
12. Players: none asked for; four questions for the next play round.
13. Needs the owner: seven questions; the League and the band above the ace decide the most.
14. Not shown by any of this: how people play today's bosses, a League with other teams, five rooms in a row, what construction is worth today.

### Needs

- team: story; from_team: balance; what: For each of the directions A, B and C: the table for `level_curve.py --plan` (new trainers, Pokemon each, their level, the share that must be fought), so that the level of a six at the League can be given twice: fighting only what cannot be walked past, and fighting everything. The League I pick (top at 100) stands only if the first of the two lies within four levels of the aces a type meets (about 92 or more); below that the League whose top is 95 is the fit.
- team: story; from_team: balance; what: For each direction's League: where the player heals and saves before each of the five rooms, what is fought again after a loss, and where a player trains between a loss and the next try. Wild levels end at 61 today; all three Leagues keep today's rule (healed after each room, a loss sends the player back to the first room).
- team: bugs; from_team: balance; what: Two things looked up in the game. Can a player save between the League's rooms and so replay only the lost room (base Emerald allows it; not checked here)? And a limit at level 100 where a boss's shift by type is added (app/src/battle_setup.c, line 2293: no limit today; by the first review's reading a level above 100 reads past the experience table).
- team: tools; from_team: balance; what: Four things the simulator cannot do today: fight a League with other levels or teams than today's (a switch for a boss's level, or a branch build the queue accepts); take the held items away and leave the Mega Stones (`boss_items=0` empties both: app/src/monotype/sim.c, lines 233 to 234); fight five rooms in a row with one team; and a planner that prints a line for one advice alone, for weak or strong hands, or for a step above the ace (such lines are written by hand today).
- team: docs; from_team: balance; what: `docs/DESIGN.md`, Win targets: the sentence that advice is worth 6 to 9 points from Flannery to Juan dates from before Dec 29; `checks.md` lines 217 to 221 give the words for the game as it is. And the rival and Wally fights win nearly alike at most fights, not at all (`checks.md` lines 520 to 523).
- team: text; from_team: balance; what: Only after the owner's pick: the line at the choice of the type that tells how hard each type's road is, in the story's voice and for all 18 types from one count; or the lines of a weaker form of advice from Gym 4. Nothing is needed before.
- team: ui; from_team: balance; what: Only if the owner wants each type's rating on the type screen and not in the story's voice: three pictures of that screen with a rating for all 18 types.

### Seen again

- ticket: BAL-014; evidence: Grass at Winona wins 10 of 60 first tries at ace level against a band of 60 to 75 in agents/results/calibration_bal034/report.csv; the first review counts all nine of its cells there as settled below the band (agents/work/ideas-1/review-balance.md, finding on the Grass proposal; audit balance-2-bosses.md, line 101 and findings row 4). The ticket's fix was simulated at 88% on Dec 27 and does not hold since the bosses were rebuilt on Dec 29. Carried over from the first report; I did not recount the cells.
- ticket: BAL-013; evidence: Wally in Mauville on the game since Dec 29: Psychic 13% of 60 at ace level and 0 of 60 one or two levels under, Grass 32% of 60, band 60 to 75; every weak type's cells lie below the band, four of them settled (audit balance-2-bosses.md, table of part 2, row Wally Mauville, and line 101). In the played games of round r5b (before Dec 29) the fight has 101 rows for 54 games, the second most of any boss (agents/results/bosses_r5b.csv, my count). Carried over from the first report; I did not recount the cells.

### For the owner

- Which League should a team at level 100 meet? Top at 100 (no ace above 100 for any type; a team at 100 stands on average 4 above, and a six must reach about 95 to stand level; my pick), top at 95 with an item on every Pokemon, effort values and no Full Restore for the five (a team at 100 stands on average 9 above, and levels alone then win 98 of 100 fights), or top at 90 with the same and Wallace as a double battle?
- Which band judges a team that stands above the League's aces: none, the numbers are only reported (as the targets file says today); the run of all five at the first try, with your earlier aim that about half of average players clear it; or a band for single fights above the ace, set after the missing number is in?
- May the simulator fight 720 League fights on today's game (weak and strong hands four levels above the aces), about 15 minutes and no tokens, before you pick a League?
- May strong, neutral and weak be read again from today's bosses? First a free list of the 85 to 92 cells that would change class, then one night of the simulator (about 32,000 to 45,000 fights, no tokens), then your yes for the new classes; the rule itself stays yours.
- Should the mentor's advice stay as strong as it is from Gym 4 (my pick), or name one Pokemon only, or name no TM? A fourth idea is unmeasured: he names the danger, not the answer. The two weaker forms can be simulated before you decide.
- May the clerk sell the Galarica Cuff, the Galarica Wreath and the Unremarkable Teacup, so that Galarian Slowpoke and the counterfeit Poltchageist can evolve, and the Prism Scale and the Oval Stone too if a look in the game finds no other way?
- May one type be the weak side at most bosses? Grass is at 13 or 14 of 20. Leave it and tell the player how hard each of the 18 types is (my pick, as a line in the story), set a limit and widen that type's catches or moves, or ease single bosses for Grass again?

### Questions for players

- proposal: The League a team at level 100 meets: the owner picks one of three; team: balance; topic: fight; question: After the last fight you lost, what did you do before you tried it again?
- proposal: The mentor's advice stays as strong as it is from Gym 4; its two weaker forms are measured only if the owner wants one; team: balance; topic: team; question: What did you do with the mentor's advice before the last Gym you fought?
- proposal: Two wild picks of three types cannot reach their last form: Galarian Slowpoke and the counterfeit Poltchageist; team: balance; topic: team; question: Which of your Pokemon have not evolved, and what do you think each of them still needs?
- proposal: One type may be the weak side at most bosses: the report counts it for all 18 types, and the owner says how many is too many; team: balance; topic: team; question: What has your team lacked so far, and where did you notice it?

### Not reached

- The audit balance-2-bosses.md and the research paper balance-2-difficulty-hacks.md were read only where the reviews cite them (the research paper's summary and part 3, the audit's rows on items and construction); balance-1-rosters-and-growth.md and balance-level-and-league.md were not opened, and the lines of them in the evidence are carried over from the first file.
- The papers of the directions A, B and C were not read: 'holds under A, B and C' is judged from the campaign brief alone.
- The first review's figures were not recomputed by me: the run of five by type (28, 33, 42), the 92 cells that change class, the levels 101 and 102 reading past the experience table (I read only that the shift is added without a limit), and the scan of 42 evolution items.
- `report.py --matchups none --matchup-fights 60` was not run; the option's name was checked in matchup.py only. The two League lines were not run through the queue's form check; they copy the stored record of league-above-weak.
- How many fights without advice the save tool counts for a boss and type across the level steps, and so whether 90 or 120 more are needed for each pair: given as a range, not settled. The run time of that job is an estimate between the planner's own rate and the League jobs' pace.
- Whether this game lets a player save between the League's rooms, whether a loss in the League costs money (campaign-facts.md says it does, the first report said it does not), and which of the 70 teams marked as doubles the game really fields.
- Whether Feebas's beauty, a wild Chansey's Oval Stone or the mining game can be used in this game, and whether any wild pick needs an evolution a one-type party cannot meet.
- My counts from agents/results/bosses_r5b.csv differ a little from the second review's (three or more under at Flannery 44 against 48, at Winona 38 against 41; League losses at Sidney 17 against 20): I count by the party's median level and by the table's rows, and did not find which rule the review used. Both are given in the proposals.
- Which types have three or fewer answers at Gyms 4, 6 and 8: the audit's script is not stored, so the advice proposal's test names them only by that rule.
- Too-easy bosses, the villain and weather-cave fights, and the two far-off single cells (Steel at the Lilycove rival, Flying at Roxanne): no proposal, as in the first report.
- The heat maps and difficulty pictures of agents/results/calibration_bal034/: not looked at; an inspector's work.
