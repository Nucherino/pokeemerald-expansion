# Second reading of the campaign plan (v4) and its first piece

Jan 1, 2027. By a reader who wrote neither paper. "v4" is `agents/work/ideas-1/story-1-campaign-v4.md`, "P1" is
`agents/work/ideas-1/campaign-piece-1.md`. Nothing was run: no build, emulator, simulator or ladder script.

**Verdict: sound with corrections.** The code facts sampled hold: line references, free flags, the counts of 28 and
56 files, 16 places that count Badges, Brandon's two pictures, the storm variable, today's League gate.

## Wrong

1. **CAMP-1 cannot meet its own acceptance (P1, lines 91 to 95; must fix).** It says a search for code that adds to
   the first Badge's flag finds none. `app/src/field_move.c` line 24 does exactly that (`arg + FLAG_BADGE01_GET`,
   with offsets made at line 46), and that file is not in CAMP-1's paths.
2. **"Nothing for the player changes" (P1, lines 136 to 142; should fix).** CAMP-4 moves the mentor's memory and the
   "beaten by" records to new variables. If the layout moves, an existing save loses that memory. The ticket lands
   before the trainer limit that forces a new game, and says nothing about old saves.
3. **CAMP-8 leaves a document false (P1, lines 210 to 223).** `docs/DESIGN.md` line 486 says the Underpass opens at
   Badge 8. `docs/DESIGN.md` is not in its paths.

## Disagrees with itself

1. **The League door in part 1.** v4 line 268 says it asks all nine Badges; line 368 says it stays as today. No P1
   ticket changes or tests the gate (`app/src/monotype/monotype.c`, `CheckMonotypeLeagueGate`).
2. **What decision 13 holds up.** v4 line 363 says CAMP-7, 9 and 13 wait. CAMP-8 depends on 7, and 10 to 14 and 16
   follow, so most of the piece waits.
3. **What reaches `master`.** P1 line 80 holds back CAMP-10 to 14 only. CAMP-8 and 9 could land alone, with Lv. 37
   trainers and a Lv. 41 Brandon (no Badge) before a Lv. 34 Norman.
4. **P1 is still written on v3.** P1 line 309 puts the sleeper in the team from Gym 6; v4 line 367 says from
   Tabitha. v4 declares this, but the drafts are unchanged.
5. v4 line 39 counts 6 open decisions. Thirteen are listed, and 1, 2 and 3 block CAMP-6, 1 and 10.

## Missing for the owner's six decisions

No option has a ticket count or build time, and none a win rate.

- **Storm after 11, ended after 12 (v4 line 295):** what happens if sleeper 4's storm is still up, and how many new
  scenes the recommended option needs.
- **Groudon and Kyogre (v4 line 299):** said plainly, these players get Sandy Shocks or Suicune at Badge 10 or 11
  and their giant only after Juan. Whether the figure fits the cave is not verified.
- **One storm at a time (v4 line 303):** today a storm starts only when the player talks to the Institute's
  scientist (`app/data/maps/Route119_WeatherInstitute_2F/scripts.inc`, lines 144 and 157). One that is not met never
  ends (`app/src/field_specials.c`, line 3577). So a skipped sleeper 4 leaves its storm up through the finale and
  after the credits. The owner is not told, nor what mark 5 means then.
- **The League door (v4 line 307):** whether the six new Leaders have rematches. Rematches also move from after
  Juan (today's Badge 8) to after Badge 14.
- **Brandon (v4 line 311):** that the player can meet him again as the Pyramid's head after he has led a Gym, and
  how that reads.
- **The League's aces (v4 line 287; should fix):** `docs/DESIGN.md` lines 29 and 30, the owner's direction, say 90,
  95 and higher are compared before one is chosen. No option offers 90 or 95, and no reason is given. Also, type
  shifts of up to +2 cannot apply to an ace at 100: that touches Wallace in the recommended option and all five in
  "Other".

## Not checked

- The tower's cracked floors, room on any map, free save space, the spare trainer entries, the "13 tables", the
  Navel Rock legendaries. The earlier readings were only skimmed.
- **No reading so far has covered:** the levels of the other five sleepers and the Totem in the nine-Badge piece
  (sleepers stay 50 to 55 while Juan rises to 65); New Game+ with fourteen Badges; whether a save from one built
  part loads in the next; the showcase's data, which reads `legendary_spots.h`.
