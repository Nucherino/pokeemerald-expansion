# Ideas

Emptied on Dec 18 2026. What is built and decided is in `DESIGN.md`, the story's changes in `STORY.md`, the older
history in git (`git show f386a0277b:IDEAS.md`). New ideas and the user's decisions on them go below.

- **Ghost and Psychic starters blocked on Route 102** (Dec 20): Gastly's only attack (Lick) does nothing to Allen's
  Normal types, and Abra's, Hatenna's and Solosis's (Confusion) nothing to Calvin's Poochyena. Options: a weak move of
  another type at level 1 / move the two trainers / leave it. **User chose a weak move of another type** (Dec 20):
  Gastly gets Smog, Abra, Hatenna and Solosis get Pound, all at level 1.
- **After the bigger wild lists** (built Dec 23, `DESIGN.md`): the rival, Wally and the sim's player draw from the new
  lists, guardians and retypes, so the balance bands are out of date. The mentor's Gym TMs were regenerated Dec 23
  (user approved).
- **Stantler as Normal/Ice** (LeafGreen Balanced Edition, and fans): left out, because it evolves into Wyrdeer
  (Normal/Psychic) and would leave an Ice team, after 20 uses of Psyshield Bash. The user kept Raichu as
  Ice's 30th family (Dec 23).
- **From the pilot players** (Dec 23, not decided): the quest log should name the real next step at
  Dad's Gym in Petalburg, Mr. Stone before Mr. Briney's boat, the Devon Scope before Fortree's Gym and the Cycling Road
  gate (Route 103 and the road to Mossdeep it has already). Easier healing near training
  spots, or less need to train, before Roxanne and Brawly. The phone call box and the shop in the player's colour.
- **Difficulty curve** (user, Dec 23: **the Leaders' levels and early
  experience only, no cap**; point 3, the League, is open). Wish: Gyms 1 to 3 a little easier with less
  grinding, Gyms 4 to 8 as hard as those will then be, start weak and grow strong, but not 10 levels over. Measured on 12 runs
  at the first try (highest level, the Leader's ace, first-try wins): Roxanne 14 / 15, 2 of 12; Brawly 19 / 20, 2 of 11; Wattson 26 / 24,
  7 of 9; Flannery 32 / 30, 7 of 9; Norman 35 / 32, 5 of 9; Winona 43 / 35, 9 of 9; Tate & Liza 52 / 42, 8 of 8; Juan 58 / 47,
  7 of 7; the League 72 to 76 / 60 to 70. From Badge 5 to 7 trainers alone give 3 to 4.5 levels a Pokemon per
  stretch (31 to 46 fights) and the aces rise 3 and 7 while players rise 8 and 9.
  1. Early: Roxanne's ace 15 to 13, Brawly's 20 to 18 (17 if still hard), more experience while under the next ace
     (`B_LEVEL_CAP_EXP_UP`), a third early catch pointed out (losers brought 1 to 4 Pokemon). Wattson as he is.
  2. Late: Winona's ace 35 to 40, Tate & Liza 42 to 48, Juan 47 to 54; a soft cap (`EXP_CAP_SOFT`) at the next ace +2
     early, +4 late. This overturns "no level caps" in `DESIGN.md`: the user's call. Target: 65 to 70% first-try wins at every Gym.
  3. League: measure again with players who know the shop. Then: a full heal between rooms, and 85% a fight at the level players
     arrive. The floors now (about 62% a fight) multiply to 9% for five in a row; 85% gives 44%. Look at Drake first (16 losses, Glacia 11).
- **Screens and menus** (user, Dec 23): players now file kind "ui" after each Badge, one screen each in turn
  (`UI_SCREENS` in `play_tools.py`); the list is in `agent_reports.md`, "Screens and menus".

## After the 18 finished games (Dec 24): what the user picked

Built the same day (`DESIGN.md`, "Look" and "Bosses"; `STORY.md`): G2 to G5, G7 to G10, all of Q, S1, S3 to S9, S11 (texts:
`git show bead25da63:IDEAS.md`). HMs already stand apart from TMs in the Bag. Poison's report of a second potion was
the party screen losing the maximum HP ("160/"): fixed. **Not picked, so left as they are:**

- **G1 Roxanne and Brawly one level lower.** Won on the first try by 3 of 7 and 4 of 7 players since the last change. Wild battles before them fell from 50 to 28 and from 32 to 14, so this is a small last step.
- **G6 Legends before the League: two instead of three.** Badge 8 to the League's first room is the longest stretch: about 3 h 45 min, against 2 h 15 for the next longest. All 18 players asked for help here.
- **S2 Start menu.** QUESTS sits in its own box, and the Trainer Card is listed under your name ("Aaa"). Change: Put QUESTS in the list and call the card TRAINER CARD.
- **S10 Fly and Flash in the party menu.** Shown in blue without a reason, even where they can't be used. Change: Grey them out where they don't work.
