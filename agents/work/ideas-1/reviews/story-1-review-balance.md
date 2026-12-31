revise

# Review of story-1-campaign.md (balance, player's seat)

"paper" is `agents/work/ideas-1/story-1-campaign.md`. Read only. No simulation.

## Must fix

1. **No motive, so no threat.** The paper never says what Maxie or Archie want. Groudon and Kyogre are not in it (paper:5-9). The source had it (b-stories.md:33). This was the owner's complaint.

2. **The loss is not real.** paper:9 and :138 promise a loss that cannot be undone, over four routes. The engine holds one storm at a time on one route. It starts when a scientist is asked, after Badge 8 (Route119_WeatherInstitute_2F/scripts.inc:134,145; field_specials.c:3517). It ends when the sleeper is caught or beaten (TerraCave_End/scripts.inc:53,59). Also, the first break happens off screen (paper:136). Say what is lost for good, what the player sees, and what the new code costs.

3. **It is still two chapters.** Gyms 1 to 7 stay as today. All six new Gyms and all catchable legendaries follow Mossdeep, in one repeated beat (paper:23-33, :94-108). The owner asked for "not in specific chapters" (b-stories-brief.md, owner's words). Villains then meet a player with up to five legendaries, and the paper does not discuss it. The source caught sleepers at the end (b-stories.md:52). The paper changed that without saying. Seals 1 to 3 "hold", yet the player takes the sleeper behind them. Why may a keeper do that?

4. **"Badge 8 still means what it says" is false** (paper:92). The spots arrive before Badge 8 now. The Weather Institute, the Cave of Origin grunts and the Gym rematches still wait for Badge 8. The League door asks for three spots and four rematches (EverGrandeCity/scripts.inc:15). Those rematches have ace 62 (STORY.md:160), after Juan at 92. None of this is handled.

5. **The mentor and type walls are missing.** "Mentor: unchanged" (paper:146). Advice is a table per type per Gym (gym_advice.h:3). Six Gyms need 108 new cells, plus lost-fight TMs and boss lines. Electric meets Ground first, immune and super effective. Dragon meets the same at Fairy. Poison cannot touch Steel with Poison moves. paper:155 names Rock, Grass and Ice and gives no remedy. No word on wild lists.

6. **Two teams break some types.** Shedinja's Wonder Guard stops every own-type move of 13 of the 18 types. Koga's Toxic does nothing to Poison or Steel players. State the swaps (paper:77-78).

7. **The ladder misses the bands** (paper:110-130). Bands are at the ace, 1-2 below and 3-4 below (targets.json:6-9).
   - All fought: 3 to 6 above every new boss.
   - Only forced: 6 to 9 under. A slow forced six is 10 to 12 under Gyms 8 to 13 (my run, not in the paper).
   - Only `--share 0.5` fits: 55, 62, 69, 74, 80, 85, so 0 to 2 under.
   - At the door, 100 against 93 to 98 is 2 to 7 above. Measured with today's teams: average hands win 94% of single fights 4 above and 98% at 8 above (next-steps.md:42, 1,080 fights each). The paper does not cite this. "A League a 100 team must think about" is unproven.

## Should fix

- **Greta: a player would not accept her as Bug.** Her Arena team is Heracross, Umbreon, Shedinja, then Umbreon, Gengar, Breloom. Alternative: a new keeper, `bug_maniac`, no drawing.
- **Anabel: a stretch too far.** Her teams hold no Fairy (frontier_util.c:264-315). Alternative: a new `lady` keeper, or Opal (drawing, owner's yes).
- **Spenser is also weak, and the paper does not say so.** His teams hold no Grass (frontier_util.c:378-430). I found no line that he lives in the woods. Alternative: `aroma_lady`.
- Koga's Crobat, Weezing and Muk repeat Maxie's and Archie's cave teams.
- **Length.** The rows add to 11 hours, the text says 10 (paper:21-38). 129 fights at 2.5 minutes is 5.4 hours. The rest is walking on places nobody walked.
- **Fatigue.** Expect it around Gyms 10 to 12: six times road, Gym, villain, legendary. Research says each added Gym needs its own rule or step (story-5:95). Players fault a weak second half (story-5:81-82). Give each Gym a rule.
- **Density.** The owner said not to overstuff. No count per map is given. Route 108 has 6 trainers today. The Safari road needs a ruling on steps, fee and balls.
- paper:151 wants a rule for old saves. The owner chose a new game (DESIGN.md:41).
- A legendary before Mossdeep is only seen. Offer one catch as the recommended option.
- Decision 4 gives two options, not three (paper:181).

## What holds

- Type counts: 0 (Ghost) to 5 (Rock), today 0 to 3. Rock meets Ground, Steel, Grass, Fighting, Water, and Water in the League. Grass meets four, and six Gym types resist it, with Poison and Bug back to back. Bug is also resisted by six.
- Mirrors exist for all six new types. Ground players will find Flygon and Claydol float over Earthquake. Grass and Steel mirrors are slow.
- Brandon, Koga and Steven fit. All six picks have art in the game (checked by file name).
- The ladder table matches the tool. The 129 adds up.
- The storm comes late. Nothing required follows the Champion.
- Seal marks keep the rule of no new Badge, once must-fix 4 is done.
- The build order gives playable parts, with Gym 9 first.

## Not checked

No place walked. Sprite looks, hours and the new maps' room are not verified.
