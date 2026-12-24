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

## To pick from: suggestions after the 18 finished games (Dec 24; nothing here is approved yet)

The user picks by number; screens are built in one batch (Dec 23). To check in the game first: a second potion showing the first one's
"restored by" line (Poison), and HMs apart from TMs in the Bag (Psychic).

**The game**
- **G1 Roxanne and Brawly one level lower.** Won on the first try by 3 of 7 and 4 of 7 players since the last change. Wild battles before them fell from 50 to 28 and from 32 to 14, so this is a small last step.
- **G2 Flannery and Norman one to two levels higher.** 9 of 9 and 8 of 9 won on the first try: easier than the first three Gyms.
- **G3 Tate & Liza and Juan two levels higher.** 9 of 9 and 9 of 10 won on the first try, arriving 2 and 5 levels over the ace. Winona and Wattson stay: 6 of 9 and 7 of 9 is the target.
- **G4 Full heal between the League's rooms.** Drake and Wallace won about half their fights, and teams enter each room with only what the last one left them. This keeps the fights hard but removes the wear.
- **G5 Sidney two levels higher.** 91 of 92 tries won, so the first room is a walkover. Measure Drake again after G4 before touching his level.
- **G6 Legends before the League: two instead of three.** Badge 8 to the League's first room is the longest stretch: about 3 h 45 min, against 2 h 15 for the next longest. All 18 players asked for help here.
- **G7 The League official tells you to stock up.** Several players never saw the shop in the League's hall and went in without Revives.
- **G8 Wattson back in his Gym after Badge 8.** Six players looked for his rematch in an empty Gym. He only returns after New Mauville, and nothing says so.
- **G9 First two rival fights a little easier for some types.** Route 103 was lost on the first try by 8 of 18. On Route 110 Dragon lost 5 times and Fighting 3.
- **G10 Steven's gift fits your type.** Everyone gets Smart Strike, a Steel move many types can't use well. Give a TM of the player's type instead.

**Quest wording**
- **Q1 Trials:** "a guardian CHIMECHO has appeared at MT. PYRE." becomes "a guardian CHIMECHO has appeared at MT. PYRE (on ROUTE 122)." The same for every place without its own name on the map, such as Granite Cave, Meteor Falls and Shoal Cave.
- **Q2 Legends, cave:** "One rests in the CAVE OF ORIGIN." becomes "One rests in the CAVE OF ORIGIN in SOOTOPOLIS CITY."
- **Q3 Legends, storms:** "The WEATHER INSTITUTE on ROUTE 119 tracks such storms." becomes "Ask the scientist upstairs in the WEATHER INSTITUTE on ROUTE 119 where the storm is. At sea, DIVE at the dark patch."
- **Q4 Devon's Goods:** "CAPT. STERN in SLATEPORT CITY waits for DEVON's GOODS." becomes "CAPT. STERN is in SLATEPORT's OCEANIC MUSEUM. Bring him DEVON's GOODS." 15 of 18 players asked for help about Stern.
- **Q5 The League:** "Cross VICTORY ROAD in EVER GRANDE CITY and challenge the POKéMON LEAGUE." becomes "The same, plus: The LEAGUE's hall has a shop. Stock up on REVIVES first."

**Screens** (one batch)
- **S1 Catching with a full party.** The question doesn't name the new catch, and one wrong button sends a team member to the PC at once. 8 players hit this. Change: "X was caught! Your party is full. Send X to the PC?" Yes sends the catch; No lets you pick who leaves, then asks once more.
- **S2 Start menu.** QUESTS sits in its own box, and the Trainer Card is listed under your name ("Aaa"). Change: Put QUESTS in the list and call the card TRAINER CARD.
- **S3 Summary screen.** Section labels hang off their dark bars, DESCRIPTION is empty until you pick a move, and the nature's colours aren't explained. Change: Centre labels on their bars, show the first move's text at once, and mark raised and lowered stats with arrows.
- **S4 PokéNav menu.** Not redrawn like the other menus: heading, tab and SWITCH OFF look alike. Change: Same frame and accent colour as the new menus, with the chosen line clearly lit.
- **S5 Trainer Card.** BADGES is squeezed under TIME and its lower edge is cut off. The Pokédex is a bare number. Change: Move the label clear of the TIME row, and write the count as "15/386".
- **S6 Bag.** The pocket is shown only by tiny dots, the bag can open on an empty pocket, and the X in "X Attack" reads like an N. Change: Pocket icons instead of dots, open on a pocket that holds something, and redraw the X.
- **S7 PC box.** An empty panel until the cursor is on a Pokémon. Change: A short hint in the empty panel, such as "Choose a POKéMON".
- **S8 Passing a trial.** The win looks like any wild battle. Change: A clear "TRIAL PASSED" message with the reward.
- **S9 Learning a move.** Nothing says which button keeps the old moves. Change: A line at the bottom: "A: replace, B: keep old moves".
- **S10 Fly and Flash in the party menu.** Shown in blue without a reason, even where they can't be used. Change: Grey them out where they don't work.
- **S11 Credits.** Long to skip. Change: Hold B to skip.
