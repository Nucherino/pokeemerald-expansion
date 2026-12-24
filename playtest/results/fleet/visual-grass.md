# Visual faults, fleet 2 (Grass, Electric, Ice), album of Dec 24 06:00 UTC

Runs are `*-average-1-sonnet`; pictures are `playtest/runs/RUN/album/NNNN.png`. All 206 new sheets looked at.

1. **Party screen: a solid magenta bar above CANCEL**, right of the Ball, under the sixth row. Grass 2530 and 1978,
   Electric 1038 (using a Potion). Not on every six-member party screen; trigger not found. `vis-magenta.png`
2. **Party screen: the message box covers the sixth row**, often the very Pokemon it is about ("Rotom wants to learn",
   Rotom unseen; also Grass 1970). A sliver of the CANCEL Ball shows under the box. Ice 2330. `vis-sixth.png`
3. **"a ICE type", "a ELECTRIC type"**: the Nurse's and Birch's aide's lines, Oldale and Dewford. Ice 0028 and
   0110-0121, Electric 0041. `a {T} type` in `dev_scripts/monotype_boss_text.py` (about lines 345-349). `vis-a-ice.png`
4. **Pokedex info page: "Weak to:" is still drawn over the foot of tall pictures** when it takes two lines (what is
   left of the Dec 23 fault): Golem (Alola), Electric 2307; Exeggutor (Alola), Grass 1502. `vis-dex.png`
5. Small: in the party screen's narrow font "Meowscarada" reads as "Neouscarada". Grass 2530.

## Second look, 08:10 UTC (50 more sheets)

6. **Forgetting an HM move: the refusal's second line runs into "A: REPLACE  B: KEEP OLD MOVES"** at the foot of the
   move screen. Ice (average, starter 0) 0977, Crabominable and Rock Slide. `vis-hm.png`
7. Small: Ludicolo's flower covers "No0272" on the summary's Info and Skills pages (not checked whether the expansion
   does the same). Grass (novice) 1162, 1163. `vis-dexno.png`
