# Review of campaign direction A, the same Hoenn at full weight: on the evidence

*Round `ideas-1`, seat engineering.code-reviewer, Dec 31, 2026, 20:20 to 20:32 UTC, one agent in the script's step `review`. It read the writer's final text ([`proposals-campaign-a.md`](proposals-campaign-a.md) as it stood at that hour) and wrote none of it. Its words:*

## Summary

Verdict: revise. The campaign hangs together as a direction: it keeps Hoenn, adds no Gym or map, works for all 18 types by one rule and keeps the League last. Most points from the five answers are put right: Mirage Tower's floor, the guardian's deck, Steven, Pacifidlog, Phoebe's voice, Birch's first asking, about 750 teams, and higher League aces. Matt's refusal is only half fixed.

The final text is not yet fit to be decided on. Five must-fixes:
1. After Juan the required fights jump to 88 and 92, while the paper's own table puts the team at 74 to 78 (58 with few fights).
2. The level-100 and low-team figures belong to the replaced ladder. My scratch model reproduces the balance seat's figures for the old ladder. On the final one, three quarters of the optional fights give 100 (not 97), and a story-only team meets Sidney about 10 under (not 20).
3. The new level table dropped the villains, the type's legendary, the spots and the cave fights.
4. The League's per-room demands were deleted, yet chapter 6 still has members "say what their room asks". The level gap alone does not make a level-100 team think.
5. Matt walks out on Archie, then stands in Archie's place.

I changed nothing in the repository; my model is in /tmp/claude-0/s/935132296579/scratchpad/rv/.

## Verdict

- **revise**, Campaign direction A: the same Hoenn, at full weight: The approach is sound and most answers were taken in. The final text has a level wall after Juan, headline figures from the replaced ladder, a level table with rows missing, no answer for how the League asks for decisions, and a contradiction about Matt. All five can be put right in one writing pass.

## Findings

- **must-fix**: There is a level wall after Juan. Every named required fight in the paper stands at 88 or higher (4 Leaders at ace 88, Wally 89, rival 91), and the two required places hold trainers at a flat 92. Nothing named lies between Juan's 74 and 88.
  - Evidence: The paper's own table has the party at Juan at 58 / 74 / 78, so the first Leader is 30 / 14 / 10 above it and chapter 6's trainers 34 / 18 / 14 above it. campaign/final-plan-a.txt has one row, 'Four places of the League, 8, 46, 4, 92, 0.5'. Today a normal team meets the Gym rematches (ace 62) about 4 to 5 above its level at Juan. The team that 'fights only what it must' reaches the levels my model prints only if it can win fights 30 levels up. The owner's own retention research names a boss above what the way gives as a reason players stop.
  - Proposal: Give a rising ladder after Juan, with a level for each rung: legendary spots and their grunts, the rematch tiers (the three unused Leader teams exist), chapter 6 place by place, Victory Road, Wally, rival. State the order or make the levels follow the order, and show the party level at each rung.
- **must-fix**: The level-100 figures and the low-team claim are from the first ladder (League 86 to 90, chapter 6 optional), not from the final one. The wrong claim is repeated in the three sentences for the owner.
  - Evidence: I re-levelled with level_curve.py's own classes, the same stand-in as answer-balance (tops at boss minus 3). On the first ladder with chapter 6 optional it gives exactly the balance seat's 100 / 97 (all) and 97 / 92 (three quarters). On the final ladder with chapter 6 half required, at the League door: medium-fast 100 all, 100 at three quarters, 95 at half, 82 story-required only; slow 99, 95, 90, 78; fluctuating 93, 89, 85, 75. So 'only with about 356 of 420 optional fights', 'six slow growers stop at 97' and 'Without chapter 6: 91 and 86' (now 93 and 88) are stale. '20 under' is a subtraction that leaves out the newly required places. Story-required gives 82 against Sidney 92, about 10 under, and today the same row is 56 against 67. The model counts only story-required trainers, not those that block the road, so it is if anything low. Nobody has run this column with the project's tool.
  - Proposal: Re-run the balance seat's model on the final ladder (free, no build) and replace every figure in 'Levels', the third risk section and the three sentences. Say whether A still has a low-team problem and whether the slow growers still stop short.
- **must-fix**: The level table no longer says what levels many fights have. The villain bosses, the type's legendary, the legendary spots and grunts, Victory Road, the Totem Den and Steven are missing. The cave fight with Matt has neither a level nor a plan row.
  - Evidence: The diff against b562f545^ shows the 'Why' column was dropped, and with it 'Maxie 28 to 32', 'Shelly 31 to 44', 'hideouts 38 to 40 become 55 to 56', 'Maxie 66, Archie 68; the legendary 70'. Chapter 5 also dropped 'Maxie 81, Matt 82'. monotype.c still creates the type's legendary at Lv50 (SetMonotypeLegendaryBattle), against a Juan of 74. Spots are 50 to 55 and Victory Road 54 to 57 (DESIGN.md). Steven is at 77 to 78 in trainers.party, under every League ace of 92 to 96. The brief asks for verified current and proposed levels per stretch.
  - Proposal: Restore one row for each named fight and fixed encounter, today and proposed, with what is added there. Say whether Steven and the other after-credits fights move or stay under the League.
- **must-fix**: The League has no answer to 'a level-100 team must still need good decisions'. The per-room demands were deleted, but chapter 6 still has each member 'say what their room asks' and the chapter table lists that as what it gives.
  - Evidence: The first text had 'Sidney the opening turn, Phoebe patience, Glacia a screen to break, Drake a sweeper to stop, Wallace all four'. The final has no demand anywhere. The brief asks which fight asks what of the player, and what a loser may do. The only answer is level: the gap for a six at 100 is 2 to 12 with shifts. answer-balance says eight above even weak hands win 90% of single fights, and Sidney, Phoebe and Drake's aces stand 6 to 8 under 100 before shifts. The paper's claim that 92 to 96 fixes what 86 to 90 did not is unmeasured.
  - Proposal: Say per room what it asks (teams, sets, items or order) and at what cost, or say plainly that A relies on level alone, that the goal is not shown met, and which simulator job would settle it.
- **must-fix**: Matt's arc contradicts itself. In chapter 4 he tears up Archie's letter and walks out. In chapter 5 he stands in Archie's place at Marine Cave 'for who chooses it'. Archie's own ending is gone.
  - Evidence: Chapter table rows 4 and 5. STORY.md step 29 has Archie in Marine Cave a last time. answer-maps and the writer's first text put the refusal in Marine Cave; the fix moved the refusal but kept the replacement. The first text's ending for Aqua (boats ferry Pacifidlog) was removed and nothing replaced it.
  - Proposal: Choose one: Archie stays at the cave and Matt is not there, or Matt goes to the cave for a stated reason after leaving. Say whether that is a fight, at what level, and what becomes of Archie and Aqua.
- **should-fix**: No chapter before chapter 5 names what makes the player go there. 'Next Step sends' is a hint, not a gate, so the first visible harm may never be seen and the required shares in the plan have no door behind them.
  - Evidence: answer-maps: nothing sends the player back and Fallarbor has no required step. answer-text says the same. The plan marks Tabitha and Matt with share 1.0, but the table names no flag or door that waits on either. A main story that is 'substantially longer' depends on this.
  - Proposal: For chapters 1 to 4 name the door or step that waits on each, or mark the chapter optional and count the story's added length without it.
- **should-fix**: The trainer ids are two short: 63 new trainers plus the Tabitha and Matt fights are 65.
  - Evidence: final-plan-a.txt sums to 10+1+7+1+46 = 65. The table's id column gives chapter 2 '10' and chapter 3 '7'. TRAINERS_COUNT_EMERALD is 864 with none free, and TRAINER_TABITHA_* and TRAINER_MATT are used by existing fights. answer-engineering counted 63 from the first table and missed them.
  - Proposal: Write 65 ids and a limit of 929, or say which of the 6 unused ids are taken.
- **should-fix**: The measurement sentence joins two different sums with 'or', and the paper names no level-100 stress test and no 'what must not change'.
  - Evidence: '17 of today's 21 bosses and the two new ones ... 3,240 fights a boss a pass' is the balance seat's count in bosses (about 61,600 fights). '632,000 ... of 39 teams' is engineering's first fitting in teams, with Steven, at 16,200 each. direction.md requires a separate League level-100 stress analysis; answer-balance names it (4,140 fights, about 30 minutes).
  - Proposal: State both sums with what each is for, without Steven. Add the stress job as the missing number, the 27 targets as unchanged, and the one unit test for the level-100 ceiling.
- **should-fix**: Evidence from other hacks and players is almost gone, the other view is missing, and the one maker named has no link.
  - Evidence: The only support is 'One maker claims level 100 from fights alone that way (Dio Vento; no player measured it)'. The maker's page https://diovento.wordpress.com/snspum/ confirms the claim and adds that the game is balanced around the Exp. Share. The round's own research (story-1) holds players' views of that maker's other hack (hard but fair; low-level catches very hard to raise), which bears on A's 'others reach about 61'. A Smogon thread argues that raising trainer levels makes a game longer, not harder. CLAUDE.md asks for a link with a maker's name.
  - Proposal: Add the link, the players' view from the story-1 research and the counter-view, and say what they mean for re-levelling about 750 teams.
- **should-fix**: What the owner is to see is incomplete: no total of added hours, no cost beside the 86 to 90, 92 to 96 and ceiling choices, and a sketch and sample lines that are out of date.
  - Evidence: The header says the writer's sketch and sample were not redone. The hours column lists chapters only (about 4.5 h by my sum, 3 h of it chapter 6, against 11.0 today), and chapters 1 and 4 have no fight. The brief asks for estimated added gameplay and for what 90, 95 and higher each cost; direction.md promises a map sketch and sample lines.
  - Proposal: Add the total, a cost line for each League choice, and redo the sketch and a few lines for the final text.
- **note**: 'Mark two towns for good' disagrees with the chapter table, where both marks last 'to the credits'. A flooded lower ring must also leave the Gym and the Cave of Origin spot reachable.
  - Evidence: Premise against chapter rows 1 and 4. The layout was not tried by anyone (answer-maps).
  - Proposal: Say whether the marks stay after the credits, and name the doors that must stay dry.
- **note**: Removing the 23 boxes on a green Pokémon is no longer part of A: the lines are already changed on this branch as TXT-034, which is in review.
  - Evidence: Commit 36be59df; SootopolisCity/scripts.inc now reads 'What is that new POKéMON?!'. I checked only some of the boxes.
  - Proposal: Drop the item from 'Changes' or mark it as done by TXT-034.
- **note**: Status of the answers' points on A in the final text.
  - Evidence: Put right: Mirage Tower's Mach Bike (2F laid again; 3F and 4F not tried) and its fall; the deck shared with the guardian; Pacifidlog; Steven's shut cave; Shoal Cave's tides (a claim, not placed); Tabitha in two places; Fallarbor's household; Phoebe's voice; Birch's first asking; the admins' laughing lines; 750 evolved teams climbing by map; the border strip; the text count; VS screen and music put to the owner; League under the ceilings. Partly: the player being sent back to Fallarbor (hint only); Matt at Marine Cave; League too low (raised, not shown enough); the low team (restated with wrong figures). Checked by no answer: aces 92 to 96, Winona 54, Tate and Liza 64, two places required, MeteorFalls_B1F_2R, Matt in the captain's office, the Sootopolis walk-out. MeteorFalls_B1F_2R has one warp, from B1F_1R; I did not check what gates the way there.
  - Proposal: No change beyond the findings above.

## Own research

Its rows are in `sources.csv`.

- Let's talk about the gameplay design of Pokemon (Smogon thread), <https://www.smogon.com/forums/threads/lets-talk-about-the-gameplay-design-of-pokemon.3504008/> (direct): the counter-view to making a game harder by raising trainer levels raising opposing levels makes a game longer, not harder, and can be answered with more grinding Limits: a few voices, an old general thread, not about hacks with re-levelled route trainers; read through a summarising fetch tool
- Pokémon Supernova Sun & Penumbra Moon, <https://diovento.wordpress.com/snspum/> (direct): checking the one claim direction A rests on  Limits: the maker's claim; the page says the curve is balanced around the Exp. Share and does not speak of optional trainers; another console's rules; read through a summarising fetch tool

## Rights

- no piece of outside art is proposed for use

## Not checked

- No build, emulator or simulation was run, so no win rate is checked. My level figures are a model with the balance seat's stand-in, not the project's tool and not the forced-fights list. I did not check: Shoal Cave's rooms at both tides beyond the layout swap in the entrance script; what gates the way to MeteorFalls_B1F_2R; Mirage Tower 3F and 4F collision; whether 46 trainers fit their rooms; the text, flag, hour and coder-ticket counts, which I took from the answers; the audit's 6 to 20 level gap; the writer's old sketch and sample. gbatemp.net refused my fetch and was not read. I searched for another hack that puts League members into side dungeons before the League and for players' views on it, and found none; that is not evidence that none exists.
