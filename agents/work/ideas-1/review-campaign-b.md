# Review of campaign direction B, The Mending: on the evidence

*Round `ideas-1`, seat engineering.code-reviewer, Dec 31, 2026, 20:20 to 20:32 UTC, one agent in the script's step `review`. It read the writer's final text ([`proposals-campaign-b.md`](proposals-campaign-b.md) as it stood at that hour) and wrote none of it. Its words:*

## Summary

Verdict: revise. Direction B's frame holds: arc 1 stays, a second arc uses existing places, and its sums (91 ids, 42 flags, about 6 hours, 20 of 30 League Pokémon holding an item) add up. Keeping Juan fixes the Badge 8 gate problems the answers raised.

It is not yet fit to decide on. Must-fixes:
1. TABITHA is male; the paper and its sample say "her" and "She".
2. Level 100 does not come "through the story". Without four tiers of Leader rematches, a medium-fast six that fights everything reaches about 93.
3. Those tiers are not specified or costed: one rematch per Leader per real day today, one rematch team per Leader in the boss table, no row, team work, measurement or text.
4. The villains' goal and what open seals would cost are never said.
5. The six seals and "each chapter is led by the type's guardian" do not match the chapter table.

Should-fixes cover the named-fight count, repeated admin fights, missing levels, the slow team 17 under, the Desert walk, the Champion's ending, boss bands and the trainer limit.

I ran level_curve.py on final-plan-b.txt: 100/98 all fought, 96/91 without tiers, 82/78 blocking fights only (medium-fast/slow, with the double count). The paper's figures agree within 3 levels, but come from balance's model of the earlier plan.

Nothing was built or played, and nothing in the repository was written.

## Verdict

- **revise**, Campaign direction B: one Hoenn, two arcs (The Mending): The approach works on existing maps and gates, but it has five must-fixes: TABITHA misgendered; level 100 rests on rematch tiers, not on the story; the tiers are unspecified and uncosted; the villains' goal and the seals' stakes are missing; the seal and guardian structure does not match the chapter table. All can be put right in one writing pass.

## Findings

- **must-fix**: TABITHA is written as a woman, in the paper and in its sample dialogue.
  - Evidence: proposals-campaign-b.md line 61: "Tabitha's partner leaves her". campaign/writer-sample-b.md, 'Maxie, afterwards', said of TABITHA: "She measured everything except how sorry I am." app/src/data/trainers.party has Gender: Male and Pic: Magma Admin for all three TRAINER_TABITHA_* entries. The first text already had line 61's wording and none of the five answers caught it.
  - Proposal: Write 'his' and 'He' in both places. If 'partner' means a Pokémon or a person, say which.
- **must-fix**: Level 100 comes from repeating Gym rematches, not through the story, yet the paper says B meets the owner's goal for a medium-fast six.
  - Evidence: The owner's choice (docs/DESIGN.md, 'Where the game is going'): the six 'get there through the story'. The paper's own figures: 100 with all fought, 93 and 88 'without the rematch tiers'; 392 of 422 optional fights (about 93%) are needed. My run of level_curve.py on final-plan-b.txt at share 1: medium-fast 100, and 96 without the four 'Leaders tier' rows (the tool counts about 2 levels twice); slow 98 and 91. The tiers are 32 optional fights against the same eight Leaders.
  - Proposal: Say plainly in the levels section, the closing paragraph and an owner question that story and road fights alone reach about 93 (slow 88), and that the rest needs 32 rematches. Then either move those levels onto new story fights, or ask the owner to choose between: more road and story fights (usual), a mix with fewer tiers, or a lower target.
- **must-fix**: The four rematch tiers, which carry about 7 levels, are not specified or costed, and today's rules block them.
  - Evidence: Every Gym script uses one FLAG_DAILY_GYM_REMATCH_n (app/data/maps/RustboroCity_Gym/scripts.inc lines 7 and 38); docs/DESIGN.md: 'Gym rematches once a day after Badge 8'; docs/STORY.md step 30: one per Leader a day. So four tiers against one Leader need four real days, and 'two more daily rounds' two more. sMonotypeBosses (app/src/monotype/data/bosses.h) holds one rematchId per Leader (the _5 team), so tiers on ids _2 to _4 would get no type pairs, shifts or rematch handling. The tiers have no chapter row, no hours, no unlock rule, no boss measurement ('nine trainer fights') and no text. Their levels (66, 74, 82, 88) stand above the story boss of the same stage. Each rematch win also gives a Bottle Cap (Common_EventScript_GymRematchWon).
  - Proposal: Add a row or short section for the tiers: when each opens, whether the daily limit is lifted, whether a skipped tier stays open, team size, whether teams are fitted to 18 types and measured (with the cost), the Bottle Cap reward, and their hours. 'Leaders' rematches open as today' must then be reworded.
- **must-fix**: The second arc's villains have no stated goal and the seals no stated stakes.
  - Evidence: Lines 9 and 61: the admins were 'promised a new world and dismissed by letter' and do not mend; line 30: frames 'force a seal's power into Pokémon'. Nowhere does the paper say what the Holdouts want the power for, what happens if the player fails, or what an open seal does to Hoenn. SHELLY's and TABITHA's aims are absent; only the sample's captain says 'I am finishing what he started'. The owner asks for meaningful stakes, motivations and stronger villain motivations (direction.md, 'Tone and existing plot').
  - Proposal: In 'People and powers', add two or three lines: what the seals hold, what breaks and for whom if they stay open, what the Holdouts mean to do, and each of TABITHA's, SHELLY's and MATT's reason. Say how it rises from chapter S to chapter 6.
- **must-fix**: The six seals and the 18 journeys do not match the chapter table.
  - Evidence: Line 90 says 'Each chapter ends on the player's own type, is led by the type's guardian and read by the type's mentor'. In the table, chapters 4b, 0, 4, 5 and 6 name no guardian, chapter 0 has no boss, and chapter 4 ends on MATT; there are three guardians for six seals. Only the Desert row names the ruin's Pokémon: the Dewford and Fortree rows end at the captain, although the first text had 'then the cave's Pokémon' for Dewford, and the Terra Cave and Marine Cave Pokémon are not mentioned in chapter 5. 'Three seals' in chapter 4 and 'six old seals' are never counted out. The difference between types is mostly today's spot species (legendary_spots.h), captain shifts and a box or two in four mentor scenes.
  - Proposal: List the six seals with chapter, place and what closes each, put the spot Pokémon back in the Dewford, Fortree and storm cave rows, name the guardian's part in each ruin chapter, and reword line 90 to what the table really does. Give one concrete thing per chapter that differs by type, or say that it does not.
- **should-fix**: The count of named fights is wrong.
  - Evidence: '10 named fights' (lines 17 and 86) and 'for all ten' (question 5) against 'nine trainer fights' (line 80) and 'nine bosses' (line 127). The table and final-plan-b.txt give nine: three captains, the rival, MATT, TABITHA twice and SHELLY twice. If the tenth is the Mirage Tower Totem, it cannot be among those that 'carry 37 levels after the last Badge'.
  - Proposal: Say nine trainer fights, and count the Totem fights separately.
- **should-fix**: Chapter 6 fights the same two admins as chapter 5, four levels higher.
  - Evidence: Line 31: TABITHA (80) and SHELLY (80). Line 32: SHELLY (84) and TABITHA (84). The brief asks what each chapter gives that the one before did not; chapter 6's new things are a tale and 'a loss that stays', which is never named.
  - Proposal: Make chapter 6 a different opponent or one fight with a different shape, or say why the repeat earns its place, and name the loss.
- **should-fix**: Levels and fates of existing fights are missing.
  - Evidence: The level table gives only 'spot 50' as today's spot level; legendary_spots.h has 54, 55, 51, 52, 53, 50. No new level is given for any of the six spot Pokémon or Totem fights after chapter 4b, nor for the Totem Den (46, then 66) or the wild limit in arc 2. The paper does not say what becomes of the 12 spot grunts (48 to 54) or of the MAXIE and ARCHIE weather cave bosses that sMonotypeBosses holds today.
  - Proposal: Add a row for the spot and Totem levels and one line each for the grunts, the two old cave fights, the Den and the wild limit.
- **should-fix**: The statements about too low and too high teams are partial or wrong at the ends.
  - Evidence: 'Sidney 13 under' is the medium-fast figure; the paper's own slow figure is 75 against 92, 17 under, and the brief says to plan for slow growers. '7 to 10 over from the third captain on' does not hold at Wallace: 100 against 96 is 4 (my run: the same).
  - Proposal: Give both growth rates, and say the lead falls to 4 at Wallace.
- **should-fix**: The Desert chapter puts two unconnected places together and counts the walk as one map.
  - Evidence: DesertUnderpass has one warp, to Route114_FossilManiacsTunnel (map.json); DesertRuins is on Route111. The first text's link from below was rightly removed, but line 27 still says 'walked again: one map' and does not say why the camp and the ruin belong together. 'Roxanne at the door' does not say which door.
  - Proposal: Say which fight stands where, what is walked again after each loss, and what ties the camp to the ruin.
- **should-fix**: The Champion's ending is no longer told.
  - Evidence: The brief asks for it. Lines 67 and 73 say only that BIRCH's question is 'answered in the Champion's room'; the answer (the first text: 'the trainer, not the type') was dropped. The sample's 'I watched it close six doors' does not say what 'it' is. Today that question first appears after the credits with New Game+ (answer-text.md).
  - Proposal: Give the Champion's scene in two or three lines, with BIRCH's answer and what happens to the after-credits offer.
- **should-fix**: Which win band judges the new fights is gone, and the trainer limit is missing from what it touches.
  - Evidence: The first text gave captains, the rival and Wally the partial-advice band; the final line 80 names no band for any of the nine fights, and no mentor advice exists for them. Line 82 says only 'a new game (O132)'; 91 new ids against 0 free means the limit goes from 864 to 955 (answer-engineering.md), which the first text said.
  - Proposal: Name the band for each new boss and whether the mentor advises on it; add the trainer limit and the remade test saves to 'What it touches'.
- **note**: What the five answers raised, and whether the final text puts it right.
  - Evidence: Put right: the four Badge 8 gates (Juan kept); the step of 12; no passage from the Underpass to the ruin or from Shoal Cave to Marine Cave; 'all at 100' past level 100; Full Restores kept; seal levels by place; one Aqua room without pads (UnusedRubyMap1 has no warp events today); Mirage Tower 2F (11 cracked squares confirmed; 3F has a way round its 3, by my collision walk); 42 flags, 1 layout; MATT's boat contradiction; BIRCH's 'read' study; a first asking of his question; flood shown as flood; Holdout colours. Stated but not solved: forced teams far under new bosses; the stage key; nine new bosses built for 18 types. Not put right: TABITHA's gender (not raised). Partly: balance and engineering numbers were not worked again with Juan kept (the paper says so under 'Not verified', while the body presents them as the findings).
  - Proposal: Mark the levels as balance's model of the earlier plan where they are stated, or rerun its model on the final plan.
- **note**: New claims that no answer checked: the figures for the Juan-kept plan, the four tiers as 'open as today', 'two more daily rounds', '2F made plain' and 'Birch at the door'.
  - Evidence: level_curve.py --plan final-plan-b.txt: medium-fast/slow 100/98 (all), 99/94 (three quarters), 96/91 (no tiers, all), 82/78 (only required); the paper's 100/95, 96/91, 93/88, 79/75 are within 3 levels, so that sentence holds. 392 of 422 was not recomputed by anyone. Making 2F plain is a second layout change that '1 changed layout' does not count. Phoebe's room is given no ask, though the brief wants one for each of the five.
  - Proposal: Count the 2F layout and say what Phoebe's room asks, or that it is unknown until measured.
- **note**: For the merge and the owner's page.
  - Evidence: The paper's header and line 5 name map-sketch-b-final.png, sample-dialogue-b.md and plan-b-final.txt; the stored files are campaign/writer-sketch-b-final.png, writer-sample-b.md and final-plan-b.txt (the header comment maps them). answer-text.md's sample scene B still has MATT rowing ARCHIE's boat, against the final 'a Holdout from the first day'. The risk 'BUG-021's cause is put right first' is out of date: commit 0215e978 is in review.
  - Proposal: Show the writer's sample, not answer-text's scene B, beside this direction.

## Own research

Its rows are in `sources.csv`.

- A big flaw of HeartGold/SoulSilver compared to other Gen 3 onward games (Bulbagarden thread), <https://bulbagarden.net/threads/a-big-flaw-of-heartgold-soulsilver-compared-to-other-gen-3-onward-pokemon-games.310176/post-7954398> (search): Another community's view on late levels that depend on timed Gym rematches. One poster calls reaching the rematches a real pain (place, weekday and time); a reply calls the level curve complaint overblown because rematches can be repeated in their window. Limits: The site refused a direct read, so only a search summary was seen. About two voices, an official game, a weekly window and not this hack's daily one.
- Pokemon HeartGold Rebalanced thread (PokeCommunity), <https://www.pokecommunity.com/threads/pokemon-heartgold-rebalanced.544613/post-11017299> (search): A hack that removes the day and time limit on Gym rematches so they can serve as a level source. Not read. Limits: Direct read refused. A search summary only; which post states the change was not checked.
- Pokemon Uranium, YMMV page (TV Tropes) and related search results, <https://tvtropes.org/pmwiki/pmwiki.php/YMMV/PokemonUranium> (search): Looking for complaints about a level jump between the eighth Gym and the League. The search returned complaints of arriving near 60 against a League at 70. Limits: Direct read refused (403). The search summary did not show which of its pages said what, so treat it as a pointer only. No hack with a second arc after the eighth Gym was found by my searches.

## Rights

- no piece of outside art is proposed for use

## Not checked

- Nothing was built, played or simulated, so no win rate at any level and no walk of any place. Balance's model for B was not rerun; 392 of 422 optional fights is unverified. The League level ceilings (99 and 98) with shifts by type were not recomputed. The Flash rooms in the Cave of Origin, the Aqua Hideout's way in after the storm, the tile needed for the new B2F door, Next Step's room for 25 more rows and the Holdouts' palette slots were not looked at. Directions A and C and their answers were read only where they bear on B. The places-ready, story-lines, walk-model, forced-fights and doubtful-faults answer papers were not reread beyond what answers/checks.md says. The writer's map sketch was viewed and showed no new fault. My research found no nearer hack than the researchers' own; the web pages that mattered refused a direct read and were not forced.
