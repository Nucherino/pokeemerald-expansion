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

## New build (tag sonnet2), 12:30 UTC

Pictures of the `*-sonnet2` runs only.

- Still there: 1 (magenta bar; grass-0 2047), 2 (message box hides the sixth row; ice-0 1051), 4 ("Weak to:" over
  tall pictures; grass-1 1703 and 2056, grass-0 2185, ice-0 2344; `vis2-dex.png`).
- Gone: 3 ("a ICE type"). Not seen: 5, 6, 7.
- New: in the Bag's TM facts line the last digit of "Acc 100" lands on the box's right frame (electric-0 1793,
  grass-0 2067; `PrintItemDescription` in `src/item_menu.c`). `vis2-tm-acc.png`
- "A: REPLACE  B: KEEP OLD MOVES" is squeezed against the bottom edge, letter feet clipped (electric-0 0727).
- Move relearner: the scroll-down arrow is drawn over the last move name (grass-1 0780; may be stock).
- Wording: "he'll raise one of the ELECTRIC type for you" reads awkwardly (electric-0 0178).

## Build d8a7ac2a9a (tag sonnet3), 15:50 UTC

Small: (a) Bag TM facts: "FightingPow" has no space, and the description's first line collides with "Acc" (electric-0 0725,
ice-0 1294). (b) Move-replace screen: descenders of "Bayleef"/"Lileep" clipped by the EFFECT panel (grass-0 0463, 0800).
(c) Party screen with the message box at the top: slivers of the first row show around it (electric-0 1375, 1954, 2421).
Gone: the older faults that could be seen. Trial guardian fights: none in the pictures.
