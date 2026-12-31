# Review of campaign direction C, The Long Weather: on the evidence

*Round `ideas-1`, seat engineering.code-reviewer, Dec 31, 2026, 20:20 to 20:32 UTC, one agent in the script's step `review`. It read the writer's final text ([`proposals-campaign-c.md`](proposals-campaign-c.md) as it stood at that hour) and wrote none of it. Its words:*

## Summary

Verdict: revise. The spine (keepers, the midpoint clash, a Hoenn that keeps marks, the League last) hangs together and asks for no drawing. It is not yet fit to decide on.

The largest faults:
1. Level 100 is not met in the only model of this plan. level_curve.py on final-plan-c.txt puts a medium-fast six at 96 with everything fought, 93 with three quarters and a slow six at 91. The paper says a medium-fast six reaches 100.
2. Many level and gap figures come from the balance seat's model of the first plan.
3. The three guardians join the player's party, so they cannot return as the hall's test.
4. The six legendary spots and the storm caves do not fit the ending.
5. The premise fails for Mewtwo and Genesect.
6. Route trainers raised to about 82 can be met from about Badge 6.
7. The League says nothing about what each fight asks; the Totem is missing; no current map sketch or sample dialogue exists.

The answers' points: Mirage Tower, underwater people, art, islands, Aqua rooms, Trench/Furnace order and League ceilings are put right. Level 100, the forced gap, Birch's first asking, the mentor scene and recounted costs are not, or only partly.

New unchecked claims: guardians in the hall, "the two sleep in their caves", Route132-134 raised in place, "99 to 96", and the 93-97 League.

I wrote nothing in the repository. I read the main checkout, not a worktree, because no commit was given, and ran only level_curve.py and map_table.py to standard output.

## Verdict

- **revise**, Campaign direction C: The Long Weather (final text): The approach is sound as one campaign for 18 types, but its main level goal is not shown, several figures describe the first plan, the hall's test and the spot legendaries contradict the game as built, and parts the owner and brief ask for are missing. All of this can be put right in one pass of the paper and its plan file.

## Findings

- **must-fix**: Level 100 before the League, the owner's choice A, is claimed but not met. The paper says 'a medium-fast six reaches 100 with nearly all fought' and repeats it in the three closing sentences. The stored plan says 96 with everything fought.
  - Evidence: `python3 agents/orchestrator/level_curve.py --plan agents/work/ideas-1/campaign/final-plan-c.txt`: row 'to SIDNEY' gives six = 96 (share 1, medium-fast), 93 (--share 0.75), 91 (--growth slow), and 92 at Juan. --need 100 asks 19 more par trainers at share 1 (32 at 0.75, 53 at level 62). The paper's '99 to 96' compares with plan-c-new-only.txt (99); plan-c-bal.txt and plan-c-with-raised.txt give 100. So the cut costs 3 to 4 levels, and raising 57 Route124-131 trainers to win back '3' is not fitted. '48 taking turns reach about 62' is 57 in this run.
  - Proposal: Either add enough to final-plan-c.txt (named places, levels, ids, hours) that the tool shows 100 for a medium-fast six, or say plainly that C as cut stops at 96 (91 slow) and put that to the owner as a question with three choices. Correct the closing sentences and the roster figure.
- **must-fix**: The level table's column 'Full six over the boss (BAL, first paper)' and the forced-team figures belong to a plan that no longer exists. That plan had other League aces, a Furnace at 76, a hall at 83, S.S. Tidal and the islands. The forced gap at the League is understated or hidden.
  - Evidence: answer-balance.md tables C with League 94,95,97,96,98. The paper's column reads 'Sidney +6 at 94' (now 93), 'the second +13 at 76' (now 81), 'hall +10 at 83' (now 85) and 'Juan +10'. LC on the final plan with all fought gives about +3 at the Furnace and hall, +2 at Juan and +3 at Sidney. LC --share 0 on the final plan gives 8 to 10 under from Norman to the hall, 12 under Juan, 12 under Sidney and about 16 under Wallace, not '6 to 8 under every boss from Norman to Juan'. 'At one in ten ... meets C's League at 73' is BAL's first-plan figure, which is 20 to 24 under 93-97, and the paper does not say so. 'BAL's model is not stored: no figure for this plan comes from it' confirms the numbers are old.
  - Proposal: Recompute the column and the forced row from final-plan-c.txt and name the run. State the forced team's gap at each League room. Say what closes it without grinding, because a camp and the way back to the door do not. Fix or drop the three-measured-points sentence: weak hands were measured at only two points (at level and eight above, per campaign-facts part 2).
- **must-fix**: The hall's test and the 'Guardians' line are impossible as the game stands, for all 18 types. A guardian that is beaten or caught joins the player, so it cannot 'guard the type's old post and return in the hall'. The mentor scene it reuses also depends on a fight the paper cut.
  - Evidence: app/data/scripts/monotype_trials.inc: outcome WON goes to Common_EventScript_TrialGuardianJoins, which calls GiveMonotypeTrialMon; CAUGHT keeps the mon. docs/STORY.md step 14: 'beaten or caught, it joins'. The paper says the mentor 'Does not fight' and uses 'TEXT's scene ... without its box 8', but answer-text.md boxes 9 to 12 are 'Show me it was you!', '(the fight)', 'Full marks' and 'We had the same fire. Only one of us knew what to do with it.'
  - Proposal: Name who the fourth trial is (team, size, level) without the player's own guardians, or have the mentor fight with a class picture. Then rewrite the scene's boxes to match, and include the sample lines in the paper.
- **must-fix**: The ending does not fit the six legendary spots, the Cave of Origin or the weather caves.
  - Evidence: legendary_spots.h: the six spots hold type legendaries. Terra Cave and Marine Cave hold Groudon and Kyogre only for Ground (spot 0) and Water (spot 1); for Fire they are Heatran and Volcanion. So 'the two sleep in their caves' is wrong for 16 types, and Ground and Water players catch the sleeper after the lock is mended. Cave of Origin is the sixth spot (MONOTYPE_SPOT_CAVE_OF_ORIGIN, 5): chapter 11 shuts the cave and chapter 12 lists only five places. Chapter 11 also uses rooms behind the Cave of Origin before Badge 8, while docs/STORY.md step 27 says the old man steps aside at Badge 8. Today Maxie (Terra, 53) and Archie (Marine, 55) are fought there, with two hold-out grunts at each spot (steps 28 and 29); in C the two villains are allies and the paper says nothing of either.
  - Proposal: Say what stands at each of the six spots, including the Cave of Origin. Say what Ground and Water meet where Groudon and Kyogre were, what replaces the Maxie and Archie cave fights and the grunts (or that they go, and rerun LC), and how the cave door opens before Badge 8. Add the door to the stage key.
- **must-fix**: The premise does not hold for all 18. 'Each kind's legendary answered its keepers' long ago cannot be true of Mewtwo (Psychic) or Genesect (Bug), which people made recently. The paper claims it holds for all 18.
  - Evidence: app/src/monotype/data/starters.h gMonotypeLegendaries: TYPE_BUG = SPECIES_GENESECT, TYPE_PSYCHIC = SPECIES_MEWTWO. campaign-facts part 4: 'Mewtwo and Genesect are made by people'. The text answer checked only HO-OH and KYUREM.
  - Proposal: Give Bug and Psychic their own passage (the answer came to the keepers' line later, or it is a different legendary, which needs the owner's yes), or word the premise so it claims nothing about age. Say which.
- **must-fix**: Raising route trainers in place makes a wall that can be walked into long before the chapter. This applies to Route132-134 (about 82, chapter 10) and to the offered Route124-131 option.
  - Evidence: map.json connections: PacifidlogTown joins Route131, which runs through to Route124 and Lilycove; Route132-134 (8+7+9 = 24 trainers with sight) run west from Pacifidlog. docs/STORY.md step 20 says the sea is barred only until the Aqua Hideout is beaten, which is chapter 4. So a party of about 55 to 65 at Badge 6 or 7 can meet level-82 trainers. Read from files, not walked.
  - Proposal: Change these trainers' teams only when the stage is reached (a stage-keyed level, as for the Watch), or add new trainers hidden by a flag with ids. Cost it, and check the same for every other 'raised in place' trainer.
- **must-fix**: Levels that must move with a League of 93-97 are not stated: the type's legendary (50 today), the six spots (50-55), hold-out grunts (48-54), Victory Road (54-57), guardians and Totem Den. The Totem is absent from the paper.
  - Evidence: legendary_spots.h sSpotLevels {54,55,51,52,53,50}; monotype.c line 833 CreateScriptedWildMon(species, 50); trials.c sDenLevels tops at 46. With Juan at 90 the post-Badge-8 content is 35 to 45 levels under the party unless moved. 'Guardians and Totem' names only the guardians; 'TotemDen' appears once, in the stage key. The campaign brief asks for lines on the Totem and a level for each stretch.
  - Proposal: Add rows to the level table for these, with today's and proposed levels, and one line on the Totem Den's part in the story or that it keeps its role.
- **must-fix**: The League section gives only ace levels and arithmetic. It does not say what any of the five fights asks of the player, so it does not answer 'a level-100 team must still need good decisions'.
  - Evidence: campaign-brief.md: 'say which of the five fights asks what of the player (teams, sets, items, order, a turn that punishes the obvious move), at which level its aces stand beside the player's team, and what a player may do who loses'. The paper's only design statement is 'Phoebe ... gets no added length'. Levels 90, 95 and higher are not shown with their costs.
  - Proposal: Add one line a room: what it asks, the aces' level, and what a loser can change. Add one line comparing 90, 95 and 97 or 98 with the trainers each needs, and say which parts need the owner's yes.
- **must-fix**: The owner asked to see a map sketch and sample dialogue with each direction, and C has neither for the final plan.
  - Evidence: direction.md: 'One table that compares them, and for each a map sketch and a few lines of sample dialogue.' The paper's header says the sketch and sample lines 'were not redone and show places the final text has cut'. The maps and text answers' C sketch and scene use Navel Rock.
  - Proposal: Redo the sketch from the final chapter list and include a few lines of dialogue placed in SealedChamber_OuterRoom or another kept place.
- **should-fix**: Chapter 5 has the Space Center double without the Space Center, and the second foe is unnamed.
  - Evidence: The chapter table lists SeafloorCavern_Room9, SootopolisCity and SkyPillar_Top; the text says 'Tabitha and a second, 58, with Steven'. level_curve.py puts today's double in MossdeepCity_SpaceCenter. Today's Seafloor grunts, Shelly and Archie fights are not accounted for either, although chapter 8 reuses those rooms.
  - Proposal: Name the map and the second foe, and list which of today's villain fights stay, move or go.
- **should-fix**: The harm-first opening and Birch's first question are hung on places the player need not visit, or where Birch is not.
  - Evidence: Chapter 1 is 'SlateportCity, FallarborTown: Lines only ... Birch first asks his question'. Birch is in neither. campaign-facts part 3: Fallarbor is only passed. Chapter 6's payoff ('seller and farmer met again') also sits there, and Badges 1 to 3 gain nothing else.
  - Proposal: Say where and when Birch asks (a required scene), and add a required reason to see Fallarbor before and after, or move the harm to a road the player must take.
- **should-fix**: Costs for the cut plan are missing, so the three directions cannot be compared fairly. The brief's 'what it touches' also omits boss bands.
  - Evidence: The paper gives only uncut figures for bosses, simulator hours, text boxes and tickets (ENG). The 27 cells cover at ace level to 3-4 below, so new forced bosses 8 to 16 under are outside them and nothing is said about which band judges them.
  - Proposal: Recount bosses, boxes, tickets and first-pass simulator hours for the cut plan, or mark each as not counted. Add a line on boss bands and field moves.
- **note**: Each type's own journey is thin: apart from the mentor's lines and one legend passage, the added chapters are the same for all 18. 'Rewards by type' is named and never described.
  - Evidence: 'The 18 types': trial places (today's), mentor, passage, posts (the player's pick, not the type's), rewards by type.
  - Proposal: Say what the rewards are, or remove the phrase, and tie at least one new chapter to the type.
- **note**: The points the five answers raised are partly put right. Put right: Mirage Tower's Mach Bike (tower foot only), places shut until Badge 8 (except the Cave of Origin door), underwater people and drawn art, islands and Aqua rooms cut, Trench/Furnace order, League ceilings at or under 99, the wild-cap sentence, 'wholly one kind', the mentor's two opposite asks. Not or partly put right: the level-100 and forced-gap figures, items and demands at the League, Birch's first asking, the mentor scene without a fight, recounted engineering costs.
  - Evidence: Read answer-maps.md, answer-balance.md, answer-engineering.md, answer-text.md and answer-look.md against the final text. Ids (132), Pokemon (423), flags (60) and hours (6.4) add up.
  - Proposal: No change beyond the items above. 'With seven Badges the wild cap follows Juan' and 'Stage key: wild cap follows it' should be made to agree.

## Own research

Its rows are in `sources.csv`.

- Rejuvenation's quest system is severely flawed, here's why, <https://www.rebornevo.com/forums/topic/56215-rejuvenations-quest-system-is-severely-flawed-heres-why/> (search): A second view on walking between story objectives, for chapter 7's seven posts and the long middle. One poster compares the walk to each sub-objective with a loading screen. Limits: The direct fetch was refused (403). Only a search summary was read; one voice, undated, about another game.
- Pokemon Fool's Gold, YMMV page, <https://tvtropes.org/pmwiki/pmwiki.php/YMMV/PokemonFoolsGold> (search): Sudden level jumps in optional areas, for the raised route trainers. The search summary says an abrupt rise in the Sevii Islands content can put players off. Limits: Search summary only; an editors' page about another game, with no count of voices.
- Reviews of Pokemon Uranium (one review on Backloggd), <https://www.backloggd.com/u/SunlitSonata/review/626660> (search): A darker fan game built on a disaster: how its story and late level curve were received. The search summary reports an uneven second-half level curve. Limits: The direct fetch was refused (403). The summary mixed several results, so the attribution to this review is uncertain. It is not evidence for C's design.

## Rights

- no piece of outside art is proposed for use

## Not checked

- Nothing was built, walked, played or simulated, and no win rate was checked. I did not view the sketch PNGs. I did not recount the engineering answer's totals (29 files, ticket counts, simulator hours, free flags) or the 57 trainers on Route124-131. I did not verify that Mirage Tower 1F, the Abandoned Ship office or the Watch rooms can hold their trainers, or whether the tower script keeps the fossil obtainable. Route132-134 reachability and the Cave of Origin door were read from map connections, one script and docs/STORY.md, not tried. I did not check whether the rematch ids the Watch reuses collide with the after-Badge-8 and after-credits rematches, which is worth a look by engineering. LC is the same lower-bound model the paper uses: it has no wild battles and cannot move Juan. PokeCommunity, Reborn Evolved, TV Tropes and Backloggd refused direct fetches, so my own research is search-only and weak. While I worked, git status showed ticket and board files changing in the main checkout; those changes are not mine.
