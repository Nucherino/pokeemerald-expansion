# The Fourteen, piece 1: nine Badges and Gym 5, as ticket drafts

*Corrected on Jan 1, 2027 after the second reading: brought onto version 4; CAMP-1 covers every counting place; CAMP-4
keeps old saves whole; CAMP-8 corrects the design document; holds, `master` group and League door settled; a closing table added.*

For the owner. The plan is `agents/work/ideas-1/story-1-campaign-v4.md` ("the plan"). Its part 1 ("Built in parts") is this
piece. Nothing here is built, drawn or filed. The last table (part 7) says which tickets wait for you and which do not.
"Decision 12" is a number of the plan, "question 4" one of part 5 below.

The numbers CAMP-1 to CAMP-16 are working names. Real ids come at filing. "File:12" means line 12 of that file.

## 1. The piece in ten lines

1. A game from start to credits with **nine** Badges. Today it has eight.
2. After Flannery the road goes into the desert. The Mirage Tower always stands there.
3. The tower is the new Gym 5: Ground type, four floors, Leader Brandon, ace Lv. 41.
4. He gives the new fifth Badge and the first seal mark. The tower falls after him. The League's door asks for all nine Badges.
5. The mark opens the Desert Ruins. Your type's sleeper there wakes at Lv. 40, not after Badge 8.
6. The Desert Underpass opens after Flannery, not after Juan. It has five trainers.
7. Norman is Gym 6. His doors open at five Badges, not four. Everyone after Gym 5 is stronger.
8. The Trainer Card and the counters show nine Badges, and are ready for fourteen.
9. If you say yes to the map: the Ember Dig, under the fallen tower, with Magma's Tabitha at Lv. 42.
10. **Later pieces:** Gyms 7, 9, 10, 12 and 14, marks 2 to 6, the storms, the other new maps, the League near Lv. 100.

**Sorrel is not in this piece.** The plan puts her at Gym 9 (plan, "The road and the fourteen Badges"). See part 3.

## 2. How Badges work today, and the choices

### What the code does

|Question|Today|
|-|-|
|Stored|Eight flags in a row (`app/include/constants/flags.h`:1359 to 1366). The town flags follow at once, so a ninth cannot stand right behind them. There is already a table of the flags (`app/src/event_data.c`:39), but 17 places in 13 files do not use it: they count from the first flag (CAMP-1 lists them).|
|Shown|On the Trainer Card only. I met no Badge case. Eight pictures fill the card's row from edge to edge (`app/src/trainer_card.c`:1587). Three counters write one digit: the Continue screen, the save window and the quest log. Nine works, ten does not.|
|Field moves|Each asks for its own Gym's flag, kept as a distance from the first one (`app/src/field_move.c`:24 and 46). If Norman keeps his flag, Surf stays with Norman. What the player has does not change.|
|Rock Smash and Dig from the party menu|An unlearned one is offered only with Juan's Badge (`app/src/party_menu.c`:3196).|
|Obedience|Your own catches always obey (`app/include/config/battle.h`:398). No change.|
|Level caps|Off. `app/src/caps.c` lists the eight flags but is not used. Wild Pokémon do have a cap by Badge count (`app/src/monotype/monotype.c`:312).|
|The League|The gate asks for three legends and four Leaders' rematches, not for a count (`CheckMonotypeLeagueGate`). The guards inside ask only for Winona's Badge, the one Badge that can be skipped (`app/data/maps/EverGrandeCity_PokemonLeague_1F/scripts.inc`:46).|

### What the plan does not say

Version 4 took over this paper's corrections (56 files, seven free flags, line 3196). One difference is left: of the tower's
two cracked floors only 2F must change. On 3F there is a way round once two rocks are smashed (Badge 3).

- **A silent trap.** About 13 tables have one row a Badge. If the number rises and a row is missing, the game builds and the row
  is zero: no wild cap, no mentor gift. Two more are read past their end: the money lost after a defeat at nine Badges
  (`app/src/battle_script_commands.c`:318), the catch rule at ten (line 5709). CAMP-1 makes the build stop instead.
- **A count that never fills.** "All rematches won" is compared with the number of Badges (`app/src/monotype/trials.c`:398,
  `app/src/monotype/mentor.c`:782). Brandon has no rematch, so at nine the Gold Bottle Cap would never come. CAMP-10 mends it.
- **Full variables.** The mentor's memory of Gyms has 16 bits for eight Gyms (`app/include/constants/vars.h`:187). There is no
  room for a ninth. CAMP-4 makes room for fourteen.

### How Badges nine to fourteen are stored

One table in road order that points at the flags. Norman keeps his flag, Surf too. A new Gym is one new row. CAMP-1 is written for
this. It is not a question for you (decision 2): on Dec 31 you said that the Gyms give new Badges, which rules out marks alone. The
other way, fourteen flags in a row with all later flags moved, looks the same in play and would break every saved game.

## 3. The tickets, in build order

Every ticket that touches the game ends with the same checks, written below as **the game's checks**: `make -j4`,
`make check -j4`, `uv run tests/play/smoke.py`, `uv run tests/play/story_check.py -j 4`. Documents change in the same commit.

|Step|Side by side (no shared files)|Waits for|
|-|-|-|
|A|CAMP-1, CAMP-3; CAMP-2 after question 11|nothing|
|B|CAMP-4, CAMP-5; CAMP-6 after you picked a card|CAMP-1|
|C|CAMP-7|CAMP-5|
|D|CAMP-8, then CAMP-9, then CAMP-10, one after another|CAMP-7; CAMP-9 also CAMP-2|
|E|CAMP-11, CAMP-12, CAMP-13|CAMP-10; CAMP-11 also CAMP-3|
|F|CAMP-14, then CAMP-16, one after another|step E; CAMP-16 also your yes to a map|
|Any time|CAMP-15 (pictures only)|your yes|

If CAMP-7 waits, CAMP-8 to 14 and 16 wait with it. CAMP-2 and CAMP-5 both touch the story check: whichever is second takes over the other's change.

**CAMP-7 to CAMP-14 reach `master` together, none of them alone.** CAMP-7 moves the saved flags. CAMP-8 brings Lv. 37 trainers and CAMP-9
a Lv. 41 Brandon who gives no Badge yet, while Norman stands at 34 until CAMP-11. CAMP-1 to 6 may go alone, CAMP-16 after the group.

### CAMP-1. One list of Badges, in road order

- **Team, size:** bugs (engineering), hard. Nothing for the player changes.
- **What:** A new Badge would be missed wherever the code counts from the first flag (`FLAG_BADGE01_GET`). A search for every such
  place (files in `app/src/`) finds:
  - Counters, 16 places in 12 files: `battle_script_commands.c`:5759, `main_menu.c`:2283, `menu.c`:1864, `shop_criteria.c`:115,
    `trainer_card.c`:879, `tv.c`:1683, and in `monotype/`: `aura.c`:145, `mentor.c`:112, 280, 900 and 905, `monotype.c`:319,
    `quest_log.c`:333, `sim.c`:330, `trials.c`:68 and 265.
  - Field moves: `field_move.c`:24 adds a distance to the first flag, line 46 makes it. `mentor.c`:817 reads the same distance as
    the Badge's number ("SURF (BADGE 5)").
  - The number of Badges itself, last flag minus first (`app/include/constants/flags.h`:1367), and the first flag handed to the
    tools (`monotype.c`:903; CAMP-5 takes it from there).
  - Already right, they use the table: `battle_setup.c`:2111, `battle_script_commands.c`:3633, `debug.c`:1594 and 3062,
    `match_call.c`:1835. No script under `app/data/` counts from the flag.
  - The tests: 32 lines in 9 files of `tests/unit/`.
- **Expected outcome:** One table says which Badge is which. One function counts them, one finds the first missing. Still eight Badges. The same game.
- **Proposed change:** Use the existing table everywhere. Name six of the unused flags as Badge flags, unused for now. A field move names
  its Leader's Badge, and the flag and the number shown are looked up (the field holds 8 bits, a flag's number does not fit). Places that stop at the
  first missing Badge keep doing so (`mentor.c`:280 and 905, `match_call.c`:1835). Give each table that has a row per Badge a check at build
  time, and the two short lists their missing rows.
- **Accepted when:** a unit test in `tests/unit/monotype/rules.c` sets each Badge of the table alone and every counter (shop, save
  window, aura, trials, mentor, quest log) says one; and each of the eight field moves works with its own Badge alone and with no other. It calls
  the new function, so it does not build without the change. `grep -rnE "FLAG_BADGE0[1-8]_GET *[-+]|[-+] *FLAG_BADGE0[1-8]_GET" app/src
  app/include tests/unit` finds one line only, in `app/include/constants/flags_frlg.h` (FireRed's own flags, not in this game); today it
  finds 53. One table made a row short stops the build (tried once, shown, undone).
- **Paths:** `app/include/constants/flags.h`, `app/include/event_data.h`, `app/src/event_data.c`, `app/src/field_move.c`, `app/src/shop_criteria.c`,
  `app/src/menu.c`, `app/src/main_menu.c`, `app/src/trainer_card.c`, `app/src/tv.c`, `app/src/battle_script_commands.c`, `app/src/monotype/`,
  `app/include/monotype.h`, `tests/unit/monotype/`, `tests/unit/battle/capture.c`, `docs/ARCHITECTURE.md`.
- **Tests:** `make check -j4 TESTS="test/monotype/rules.c"`, then the game's checks.
- **Depends on:** nothing. **The owner decides:** nothing (decision 2 is settled, see part 2).

### CAMP-2. The Mirage Tower always stands, and can be climbed on foot

- **Team, size:** maps (art), normal.
- **What:** The tower is there or not by a coin toss. Its second floor cracks under anyone without the Mach Bike.
- **Expected outcome:** Whoever can enter the desert (Go-Goggles, after Flannery) finds the tower, until it falls. All four
  floors can be walked. Rock Smash is still needed on the third, as today. The fossils and the fall stay as they are.
- **Proposed change:** Drop the coin toss. Put solid floor on the cracked squares of the second floor's path. Correct the
  hiker's lines on Route 111 that speak of a tower that comes and goes.
- **Accepted when:** a unit test in `tests/unit/monotype/story.c` asks 20 times and the tower stands each time, and is gone
  after the fall. A new stop of the story check walks from the door to the fossils without the bike.
- **Paths:** `app/src/mirage_tower.c`, `app/data/layouts/MirageTower_2F`, `app/data/maps/MirageTower_2F`, `app/data/maps/Route111`,
  `app/data/maps/Route113`, `tests/unit/monotype/story.c`, `tests/play/story_check.py`, `docs/STORY.md`,
  `agents/mcp/play/story.py`.
- **Tests:** `python3 agents/orchestrator/map_check.py MirageTower_2F MirageTower_3F`, a picture of the floor that was looked
  at, the game's checks.
- **Depends on:** nothing. It is good on its own even if the campaign stops here.
- **The owner decides** (question 11): is the bike still asked, and does the tower always stand? **Usual and best fit, heavily recommended:** no, a Gym on the main road is for everyone.
  **Another:** the bike opens a side room with an item. **A third:** the bike is asked and the game says so at the door.

### CAMP-3. A script that raises the trainers of a stretch

- **Team, size:** tools (engineering), normal.
- **What:** A Gym in the middle of the road makes the player stronger. The plan's model raises 294 later trainers. By hand that
  is slow and easy to get wrong, and each later piece does it again.
- **Expected outcome:** One command raises all trainers between two Gyms by a number, shows the list first, and changes nothing
  without being told to.
- **Proposed change:** A script beside `agents/orchestrator/level_curve.py`. It reads the stretches the same way. It leaves out
  trainers that are placed elsewhere, such as rematches, unless named.
- **Accepted when:** its own tests, in `agents/orchestrator/tests`, raise a small made-up file and show: right trainers, right
  levels, others untouched, a second run refused. They fail without the script.
- **Paths:** `agents/orchestrator/` (one new script, one new test file), `docs/WORKFLOWS.md`.
- **Tests:** `python3 -m unittest discover -s agents/orchestrator/tests`, `python3 agents/orchestrator/check_config.py`,
  `python3 tests/docs_check.py`.
- **Depends on:** nothing. **The owner decides:** nothing. It changes no level by itself.

### CAMP-4. What follows a Leader today keeps following that Leader

- **Team, size:** bugs (engineering), hard. Nothing for the player changes, in an old save either (see "Old saves").
- **What:** Trials come at Badges 3, 5 and 7 as bare numbers (`app/src/monotype/trials.c`:34). The mentor's scenes (`mentor.c`:52 and 615 to 635), the
  wild level rule (`monotype.c`:343), the wild lists and Next Step do the same. With a new Gym 5 every later number would be wrong by one, and
  wrong again at each new Gym.
- **Expected outcome:** The trials stay after Wattson, Norman and Tate and Liza, the scenes after their Leaders, the wild lists
  on their maps. Later Gyms need no new numbers.
- **Proposed change:** Ask for the same number of Badges as today, but read it from the Leader's place on the road. Not for that Leader's own
  Badge: Wattson can fall before Brawly and Winona can be left out, and such a player would notice. Let a Gym say which wild stretch it belongs to; with eight Gyms each keeps its
  own. Make room for fourteen Gyms in the mentor's memory and the "beaten by" records.
- **Old saves:** the layout stays. Today's eight Leaders keep their bits in `VAR_MONOTYPE_GYM_TIPS` (`app/include/constants/vars.h`:187) and their
  places in `VAR_MONOTYPE_BEATEN_BY_1` to `_8` (lines 273 to 280). Only the six new Gyms get new places: one more variable for the mentor's
  twelve bits and six for the records, from those marked unused. So a place belongs to a Leader, never to a number on the road. The shared record
  (line 281) counts its people from the rival, not from the number of Badges (`app/src/monotype/revenge.c`:68 and 77).
- **Accepted when:** tests in `tests/unit/monotype/trials.c` and `tests/unit/monotype/mentor.c` give a made-up road with one more
  Gym in the middle, and the trials and scenes still come after the same Leaders. They fail with the bare numbers. A third test writes the
  variables as today's game does (each Leader's two bits and record, then the rival's) and reads the same back with the longer road.
- **Paths:** `app/src/monotype/trials.c`, `app/src/monotype/mentor.c`, `app/src/monotype/loss.c`, `app/src/monotype/revenge.c`,
  `app/src/monotype/monotype.c`, `app/src/monotype/data/quests.h`, `app/src/monotype/data/places.h`, `app/include/monotype.h`,
  `app/include/constants/vars.h`, `tests/unit/monotype/trials.c`, `tests/unit/monotype/mentor.c`, `tests/unit/monotype/quests.c`.
- **Tests:** `make check -j4 TESTS="test/monotype/trials.c"`, the same for `mentor.c`, then the game's checks.
- **Depends on:** CAMP-1. **The owner decides:** nothing here. The wild list of the new stretch is asked with CAMP-10, where the stretch first exists.

### CAMP-5. The players' tools and the play checks read the Badges from the game

- **Team, size:** tools (engineering), normal.
- **What:** The tools and checks add 0 to 7 to the first flag and write trainer flags as fixed numbers
  (`game.py`, `looking.py`, `story.py` and `travel.py` in `agents/mcp/play/`; `check_play.py` and `story_check.py` in `tests/play/`). They would not see a ninth Badge, and
  would go wrong when the trainer limit rises.
- **Expected outcome:** They read the Badge table and the start of the flags from the built game.
- **Proposed change:** One helper that reads the table. All users go through it. Fixed flag numbers become names or sums.
- **Accepted when:** `uv run tests/play/check_play.py` has a case on a copy of the game whose table's fifth row points at another
  flag, and the tools still name the right next Gym. It fails today.
- **Paths:** `agents/mcp/play/`, `tests/play/`, `docs/WORKFLOWS.md` if a command changes.
- **Tests:** `make -j4`, `python3 tests/tools_check.py`, `uv run tests/play/smoke.py`, `uv run tests/play/check_server.py`,
  `uv run tests/play/check_play.py`, `uv run tests/play/check_harness.py`, `uv run tests/play/check_double_ko.py`,
  `uv run tests/play/story_check.py -j 4`.
- **Depends on:** CAMP-1. **The owner decides:** nothing. What a run must show to pass stays the same.

### CAMP-6. The Trainer Card and the counters for fourteen Badges

- **Team, size:** ui (art), hard. A redrawn screen: three pictures come first, then your pick, then the work.
- **What:** Eight Badges fill the card's row. A ninth has no place, and a count of ten breaks three other screens.
- **Expected outcome:** The card shows as many places as the game has Gyms, from eight to fourteen. Counts read right at ten and more.
- **Proposed change:** Redraw the card's two sides by their script. The best-times side has one ink colour a Gym. Nine fit,
  fourteen need shared inks (`app/src/monotype/trainer_card.c`). Widen the count on the Continue screen, in the save window and in
  the quest log.
- **Accepted when:** a test in `tests/unit/monotype/screens.c` finds a place on the card for 8, 9 and 14 Badges, none outside the
  screen and none on another. A second writes counts of 9, 10 and 14. Both fail today. Pictures of the card at 8, 9 and
  14 were looked at.
- **Paths:** `app/src/trainer_card.c`, `app/src/monotype/trainer_card.c`, `app/src/monotype/quest_log.c`, `app/src/menu.c`,
  `app/src/main_menu.c`, `app/graphics/trainer_card`, `app/dev_scripts/monotype_card_gfx.py`, `tests/unit/monotype/screens.c`,
  `docs/DESIGN.md`.
- **Tests:** `uv run --with pillow app/dev_scripts/monotype_card_gfx.py`, `make check -j4 TESTS="test/monotype/screens.c"`,
  `uv run tests/play/screens.py OUT --run RUN`, the game's checks.
- **Depends on:** CAMP-1.
- **The owner decides:** which card (decision 1). **Usual:** two rows of seven. **Best fit:** a row of
  eight and a row of six, the six marks between them. **Other:** two pages. Also: in this piece, does the card show nine places, or
  fourteen with five empty? Best fit: nine, as five empty places promise Gyms that are not there.

### CAMP-7. Room for the new trainers, and their teams

- **Team, size:** balance, normal. Nobody new is met yet, but a save from before does not load rightly after it.
- **What:** All 864 trainer places are taken. This piece needs 20, the whole road 107 (plan, "The ladder").
- **Expected outcome:** 20 new trainers stand ready in the files, not yet placed: 5 in the Underpass, 4 on the tower's
  floors, 4 of the Gym, Brandon, 5 in the Ember Dig, Tabitha.
- **Proposed change:** Raise the limit once, for the whole campaign. Levels by the plan's model: Underpass and floors 37, Gym trainers
  39, Brandon's ace 41, Dig 38, Tabitha 42. Brandon gets a new entry as a Leader. The one he has is the Battle Frontier's. His
  team starts from Claydol, Golurk and Flygon (plan, "The six Leaders").
- **Accepted when:** a test in `tests/unit/monotype/bosses.c` finds all 20 with legal teams and the levels above, and Brandon
  with the class of a Leader and a team for every type. It fails without them.
- **Paths:** `app/include/constants/opponents.h`, `app/src/data/trainers.party`, `app/src/monotype/data/bosses.h`,
  `tests/unit/monotype/bosses.c`.
- **Tests:** `make check -j4 TESTS="test/monotype/bosses.c"`, `python3 agents/sim/check_sets.py`, the game's checks.
- **Depends on:** CAMP-5 (a higher limit moves all later flags, and the tools must follow).
- **The owner decides:** Brandon's team and the twenty levels. Who leads is answered (decision 13: Brandon). Raising the limit is settled too: today's
  saved games need not load, "which makes room for many more trainers" (`docs/DESIGN.md`:41). It is raised once, for the whole campaign,
  because later it would break saves in the middle of it.

### CAMP-8. The Desert Underpass opens after Flannery

- **Team, size:** maps (art), normal.
- **What:** The long tunnel under the desert opens after Juan, when nobody needs it.
- **Expected outcome:** After Flannery's Badge the Fossil Maniac lets the player in. Five trainers stand inside. The fossil
  not taken in the tower lies at the far end once the tower has fallen, as today.
- **Proposed change:** Ask for Badge 4 in the maniac's two checks. Place the five trainers. Give the maniac words for a player who
  comes before the tower fell. Correct the hint after the credits that points here, and the sentence in `docs/DESIGN.md` (line 486)
  that the Underpass opens at Badge 8.
- **Accepted when:** a new stop of `tests/play/story_check.py` enters with four Badges, is stopped with three, and meets the five
  trainers. It fails today.
- **Paths:** `app/data/maps/Route114_FossilManiacsTunnel`, `app/data/maps/DesertUnderpass`, `app/data/scripts/hall_of_fame.inc`,
  `tests/play/story_check.py`, `docs/STORY.md`, `docs/DESIGN.md`, `agents/mcp/play/story.py`.
- **Tests:** `python3 agents/orchestrator/map_check.py DesertUnderpass Route114_FossilManiacsTunnel`, the game's checks.
- **Depends on:** CAMP-7.
- **The owner decides** (question 12): which Pokémon live there. **Usual:** own lists per type now. **Best fit:** the stretch's list until the
  variety study sets one. **Other:** none yet, trainers only.

### CAMP-9. Brandon and eight trainers in the Mirage Tower

- **Team, size:** maps (art), hard.
- **What:** The tower is empty but for two fossils.
- **Expected outcome:** Four trainers on the way up, four of the Gym, and Brandon on the top floor in front of the fossils.
  No way past him without the fight. After it, one fossil may be taken, and the tower falls as today. This ticket gives no Badge yet.
- **Proposed change:** Place the nine people. His words, before and after: his Gym was one of four whose watch had
  lapsed (plan, "Premise"). At the Battle Pyramid after the credits he greets a stranger today; give him a second greeting for a player who beat him. The fall stays tied to the fossil, which now lies
  behind him, so the scene that exists is used as it is. His VS screen and music, as for the other Leaders. His pictures exist
  (part 4).
- **Accepted when:** a new stop of `tests/play/story_check.py` climbs the tower, cannot reach the fossils before the fight, wins,
  takes one and sees the fall. It fails today. A picture of each floor and of the VS screen was looked at.
- **Paths:** `app/data/maps/MirageTower_1F`, `app/data/maps/MirageTower_2F`, `app/data/maps/MirageTower_3F`,
  `app/data/maps/MirageTower_4F`, `app/data/maps/BattleFrontier_BattlePyramidTop`, `app/src/monotype/lines.c`, `tests/play/story_check.py`, `docs/STORY.md`,
  `agents/mcp/play/story.py`.
- **Tests:** `python3 agents/orchestrator/map_check.py MirageTower_4F`, the game's checks.
- **Depends on:** CAMP-2, CAMP-7, CAMP-8 (shared story files).
- **The owner decides** (question 7, decision 4): when the tower falls. **Usual:** right after the Leader, on its own (the plan). **Best fit:** when the
  fossil behind him is taken, so nobody loses a fossil. **Other:** it never falls, and a rematch is possible. The Ember Dig then needs another way in.

### CAMP-10. The fifth Badge counts

- **Team, size:** bugs (engineering), hard. The heart of the piece.
- **What:** Brandon's fight gives nothing and the game still counts eight.
- **Expected outcome:** Brandon gives the Badge of Gym 5 and a TM. Norman is Gym 6, his doors open at five Badges. Shops, the
  wild cap, the card, Next Step, the quest log and the credits count nine. The League's door asks for all nine, and as today for three
  legends and four rematches.
- **Proposed change:** One row in the Badge table of CAMP-1, and one in each table the build then asks for. Norman's doors count
  wins: the step Flannery's win gives today moves to Brandon's (`app/data/maps/LavaridgeTown_Gym_1F/scripts.inc`:64).
  `CheckMonotypeLeagueGate` (`app/src/monotype/monotype.c`:890) also asks for every Badge in the table, so later Gyms need nothing there; the official
  gets a line for a missing Badge. Today a player without Winona's walks through Victory Road and is stopped behind it. The count of all rematches
  goes by the Leaders who have one, still eight (part 2, "A count that never fills").
  Correct the lines that say "four GYM BADGES", and those that send the player from Flannery straight to Petalburg.
- **Accepted when:** a test in `tests/unit/monotype/rules.c` sets only the new Badge and every counter says one, and nine Badges give no empty
  row. A test in `tests/unit/monotype/story.c` has Next Step name the tower after Flannery and Norman after Brandon. The story check's
  stop at Norman's doors finds them shut at four and open at five. The door's test in the same file (line 463) gets its Badges: with three legends and four
  rematches it is shut when any one Badge is missing and open with nine; a Champion's old save still walks through. A test in
  `tests/unit/monotype/trials.c` wins eight rematches and gets the Gold Bottle Cap. New Game+ (a unit test, or a stop if it cannot run there) starts with no Badge. All but the last two fail today.
- **Paths:** `app/src/event_data.c`, `app/include/constants/flags.h`, `app/src/monotype/`, `app/src/shop_criteria.c`,
  `app/src/battle_script_commands.c`, `app/graphics/trainer_card`, `app/data/maps/MirageTower_4F`,
  `app/data/maps/LavaridgeTown_Gym_1F`, `app/data/maps/PetalburgCity_Gym`, `app/data/maps/EverGrandeCity`, `app/data/text/match_call.inc`,
  `app/dev_scripts/monotype_gym_tms.py`, `app/dev_scripts/monotype_card_gfx.py`, `tests/unit/monotype/`,
  `tests/play/story_check.py`, `docs/STORY.md`, `docs/DESIGN.md`, `agents/mcp/play/story.py`.
- **Tests:** `python3 app/dev_scripts/monotype_gym_tms.py`, `uv run tests/play/check_play.py`, the game's checks.
- **Depends on:** CAMP-1, 4, 5, 6, 9.
- **The owner decides:** the Badge's name and picture (part 4), and four things. (The door is answered: every option of decision 12 counts Badges.)
  - Must Gym 5 come before Norman? **Usual and best fit, heavily recommended:** yes, his doors ask for five. **Another:** either order. Then
    Surf comes early and the levels cannot fit both. **A third:** Gym 5 is optional. Then it gives no Badge that counts.
  - The wild list of the new stretch (question 12). **Usual:** a ninth list for all 18 types. **Best fit:** Gym 5 shares
    the list of Norman's stretch until the variety study gives it one. **Other:** it repeats Flannery's.
  - Exchanges (decision 3). **Usual:** one more a Badge, ten now. **Best fit:** decided with the variety study,
    ten until then. **Other:** nine, as today.
  - The aura (question 13) grows at Badges 3 and 6 of 8 (`app/src/monotype/aura.c`:145). **Usual:** the same numbers. **Best fit:** it grows after Wattson and after
    Winona, as today, at every later piece too. **Other:** a fourth, stronger stage when there are fourteen.

### CAMP-11. Everyone after Gym 5 is raised

- **Team, size:** balance, normal.
- **What:** With 20 more fights the six reach Norman at about Lv. 46. He stands at 34.
- **Expected outcome:** Each Gym is above the last. The model for nine Badges says:

|Leader|Ace today|The six arrive at|Ace with nine Badges|
|-|-|-|-|
|Brandon|new|41|41|
|Norman|34|46|46|
|Winona|42|53|53|
|Tate and Liza|50|61|60|
|Juan|59|66|65|
|Sidney, first of the League|67|79|78|

  With the same 11 levels the League stands at 78, 79, 82, 81 and 83. Nobody passes 100 here, so the five aces set by hand (decision 5)
  come later. Today the six stand four levels above Sidney (71 to 67). To keep that distance he would be 74 to 75. The simulation should settle it.

- **Proposed change:** Use CAMP-3's script on the trainers of each stretch (294 in the model). Raise the villains, the
  rival, Wally and the wild cap with them. The Leaders' rematches stand at 60 to 62, under Juan's new first fight, so raise them too: the
  door still asks for four (the aces at 95 of decision 12 come with part 6). Say what the other five sleepers (Lv. 50 to 55) and the Totem Den (46 at eight Badges) become beside
  a Juan at 65. No reading has covered them.
- **Accepted when:** a test in `tests/unit/monotype/bosses.c` walks the road and every Leader's ace is above the last, and each
  rematch is above that Leader's first fight and above Juan. It fails before. `python3 agents/orchestrator/level_curve.py` shows each
  Leader within one level of the six.
- **Paths:** `app/src/data/trainers.party`, `app/src/monotype/monotype.c`, `app/src/monotype/data/bosses.h`,
  `app/src/monotype/data/rivals.h`, `app/src/monotype/data/legendary_spots.h`, `app/src/monotype/trials.c`, `tests/unit/monotype/bosses.c`,
  `tests/unit/monotype/wild.c`, `docs/DESIGN.md`.
- **Tests:** `python3 agents/orchestrator/level_curve.py`, `python3 agents/sim/check_sets.py`, the game's checks. Then a simulation, on your dated yes.
- **Depends on:** CAMP-3, CAMP-10.
- **The owner decides:** raise now, or wait? **Usual and best fit, heavily recommended:** now, for nine Badges. Each later piece raises again by script.
  **Another:** now for fourteen Badges at once. Norman fits, but the League near 98 would be far above the player.
  **A third:** not yet. Norman is then twelve levels too weak.

### CAMP-12. The simulator knows nine Badges

- **Team, size:** tools (engineering), normal.
- **What:** The simulator builds the player's team by Badge count. It gives the type's legendary at seven Badges, and guardians at 3, 5
  and 7 (`app/src/monotype/teams.c`).
- **Expected outcome:** Brandon and Tabitha can be measured, and every later boss meets the team a player has at nine Badges. The
  Desert Ruins' sleeper may be in the team from Tabitha on (Lv. 42): mark 1 comes first, then ruin and Dig are open in any order.
- **Proposed change:** Tie these to Leaders as in CAMP-4. Add Brandon to the list of bosses and move the Badge counts of the later ones.
- **Accepted when:** a test in `tests/unit/monotype/sim.c` builds a team before Brandon, at Tabitha with and without the
  sleeper, before Norman and before Winona, and finds
  the guardians and the sleeper where the road gives them. It fails before.
- **Paths:** `app/src/monotype/teams.c`, `app/src/monotype/sim.c`, `app/include/monotype_sim.h`, `agents/sim/`, `tests/unit/monotype/sim.c`.
- **Tests:** `make check -j4 TESTS="test/monotype/sim.c"`, `python3 -m unittest discover -s agents/sim/tests`,
  `python3 tests/evidence_check.py`, the game's checks.
- **Depends on:** CAMP-10.
- **The owner decides:** nothing to build it. Each measuring run needs its own dated yes: first Brandon, then Norman to the League.

### CAMP-13. The mentor at Gym 5

- **Team, size:** text (player-experience), normal.
- **What:** Before each Gym from the second on, the mentor names two Pokémon and two TMs for your type, and helps after a
  loss. Gym 5 has none of it.
- **Expected outcome:** The mentor speaks about Ground and Brandon for all 18 types, gives the TM after a loss, and offers the way
  back to the tower. Electric, the worst match, gets a TM of another type and a catch that helps (plan, "Walls").
- **Proposed change:** Add Gym 5 to the script that writes the advice and run it. It also changes other cells when run
  again, so those are compared and kept as they are. Write the lines, and the mentor's new place. The tools' hint reads Gym 5's new bit (`agents/mcp/play/story.py`:154).
- **Accepted when:** the tests in `tests/unit/monotype/mentor.c` that hold for every Gym (catchable by then, on sale by then, learnable,
  fits the box) run over Gym 5 too, with no empty row. They fail without the new rows.
- **Paths:** `app/dev_scripts/monotype_gym_advice.py`, `app/dev_scripts/monotype_mentor_text.py`,
  `app/src/monotype/data/gym_advice.h`, `app/src/monotype/data/mentor_text.h`, `app/src/monotype/mentor.c`,
  `app/src/monotype/loss.c`, the chosen place's map, `tests/unit/monotype/mentor.c`, `tests/play/story_check.py`,
  `docs/STORY.md`, `agents/mcp/play/story.py`.
- **Tests:** `python3 app/dev_scripts/monotype_gym_advice.py`, `make check -j4 TESTS="test/monotype/mentor.c"`, the game's checks.
- **Depends on:** CAMP-10.
- **The owner decides** (question 9): where the mentor waits, as the tower has no town. **Usual:** Lavaridge's Pokémon Center, where the
  Go-Goggles are given. **Best fit:** the Old Lady's Rest Stop on Route 111, the last roof before the desert. **Other:** Mauville's Center.

### CAMP-14. The first seal mark opens the Desert Ruins

- **Team, size:** story (player-experience), hard.
- **What:** The ruins open after Juan, all three together, by a puzzle under the sea. The sleeper is Lv. 51, and Rock Smash, which the
  inner wall asks for, is offered in the party menu only after Juan.
- **Expected outcome:** Brandon gives the mark. The Desert Ruins open, the other two stay shut. Rock Smash is offered from its own
  Badge (Wattson's) on. Your type's sleeper wakes at Lv. 40. It counts for the League, as today, caught or beaten, and the
  words say so: the mark makes the keeper, not the catch.
- **Proposed change:** A flag of its own for this door. Dig keeps its late Badge. The two Magma grunts there go down to 39 and get new words, as today's
  speak of Maxie's letter, which is not written yet at this point.
- **Accepted when:** a test in `tests/unit/monotype/story.c`: with the mark alone this door is open and the other two are shut, and the
  LEGENDS page says so. A test in `tests/unit/monotype/screens.c`: Rock Smash is offered with Badge 3, Dig is not. A stop of the
  story check goes from the tower to the sleeper. All fail today.
- **Paths:** `app/src/party_menu.c`, `app/include/constants/flags.h`, `app/src/monotype/data/legendary_spots.h`, `app/src/monotype/quest_log.c`,
  `app/src/monotype/monotype.c`, `app/src/data/trainers.party`, `app/data/maps/Route111`, `app/data/maps/DesertRuins`,
  `app/data/maps/MirageTower_4F`, `tests/unit/monotype/story.c`, `tests/unit/monotype/screens.c`, `tests/play/story_check.py`,
  `docs/STORY.md`, `docs/DESIGN.md`, `agents/mcp/play/story.py`.
- **Tests:** `make check -j4 TESTS="test/monotype/story.c"`, the game's checks.
- **Depends on:** CAMP-10, 11, 13 (shared files).
- **The owner decides** (question 5): a legendary at Lv. 40, before Norman. Some types get a very strong one here. **Usual:** yes, and nothing else changes.
  **Best fit:** yes, and the bosses after it are measured with it in the team. **Other:** it wakes only when Norman is beaten.

### CAMP-15. Plan and pictures of the Ember Dig

- **Team, size:** maps (art), small. Pictures only, nothing in the game.
- **What:** The plan puts Magma's dig under the fallen tower. No map exists. An older sketch names 40 by 50 squares
  (`agents/work/ideas-1/campaign/variant-b2.md`, "The places") for 16 people. Here it holds six.
- **Expected outcome:** Three plans as pictures, made of tiles the game has, checked for a way through, for you to pick from.
- **Proposed change:** Draw them with the sketch tool. Say for each where the door in the desert is, who stands where, and what the map costs.
- **Accepted when:** the three pictures were looked at, each plan passes the map check's rules, and you picked one or none.
- **Paths:** a new folder under `agents/work/`. **Tests:** `python3 agents/orchestrator/check_config.py`, `python3 tests/docs_check.py`.
- **Depends on:** your yes to this ticket. It can run at any time, also beside step A.
- **The owner decides:** the size. **Usual:** the 40 by 50 of the older sketch. **Best fit:** one small cave for six
  people, about as big as a tower floor, twice. **Other:** no new map. Tabitha stands in the Underpass.

### CAMP-16. The Ember Dig, and Tabitha

- **Team, size:** maps (art), hard.
- **What:** Nothing explains the tower's fall, and Magma is not seen between the volcano and the hideouts.
- **Expected outcome:** Where the tower stood there is a pit. Below, five Magma grunts and Tabitha (Lv. 42) dig for the seal and fail: the lock
  holds. Her words fit a player with and without the sleeper. Beaten, they leave. It is optional. Norman does not wait for it.
- **Proposed change:** Build the picked plan as a new map at the end of its group, with the pit as its door. The scene, the quest log's line,
  the spot on the region map.
- **Accepted when:** a new stop of `tests/play/story_check.py` enters after the fall, cannot enter before, beats Tabitha and
  finds the cave empty after. It fails without the map.
- **Paths:** `app/data/maps/map_groups.json`, `app/data/layouts/layouts.json`, `app/data/maps/Route111`, a new map folder,
  `app/src/monotype/data/places.h`, `app/src/monotype/data/quests.h`, `app/dev_scripts/monotype_boss_text.py`,
  `app/src/monotype/data/boss_text.h`, `tests/play/story_check.py`, `docs/STORY.md`, `agents/mcp/play/story.py`.
- **Tests:** `python3 agents/orchestrator/map_check.py` with the new map's name, pictures looked at, `uv run tests/play/check_harness.py`,
  `uv run tests/play/check_double_ko.py`, the game's checks.
- **Depends on:** CAMP-7, 9, 14, 15, and your yes to a picture.
- **The owner decides** (question 6): in this piece or a later one? **Usual:** in it, as the plan says. **Best fit:** last. The piece is whole without it,
  and it can land after. The five trainers and Tabitha are then left out of CAMP-11's sum. **Other:** not at all.

## 4. New art and new maps, each on its own yes

Nothing below is drawn or built by a yes to a ticket above.

|What|Ticket|What you would choose from|
|-|-|-|
|The Trainer Card's new front and back|CAMP-6|three pictures: two rows of seven; eight and six with the marks between; two pages|
|The fifth Badge, 16 by 16 pixels, its name, and a small digit 9|CAMP-10|three Badge pictures. Names to start from: Dune, Mirage, Pillar|
|The first seal mark, if the card shows marks|CAMP-6|drawn together with the card's three pictures|
|The Ember Dig, a new map|CAMP-15, 16|three plans made of the game's own tiles|

**Gym 5's Leader needs no new art: it is Brandon.** His battle picture (`app/graphics/trainers/front_pics/pyramid_king_brandon.png`) and his
walking figure are in the game.

**Sorrel** leads Gym 9 (Grass, Canopy Camp), in part 3 of the plan. Her pictures do not hold up this piece. You have asked
for new designs. They should show three takes on the plan's words: about sixty, wiry, a rope-walker, a patched green rain cape, a coil of rope with a wooden
pulley. One in an upright pose, one on the rope, one built from the stand-in the plan names. For each: the battle
picture at real size, and the walking figure from the front. Her name and colours are picked with it.

## 5. Questions for the owner, most important first

1. Who leads Gym 5: **answered** on Jan 1 (decision 13): Brandon.
2. **What does the card look like?** (CAMP-6, decision 1.) Best fit: eight and six. You pick it from three pictures. How Badges are stored is no longer asked.
3. **Are all later levels raised now, for nine Badges?** (CAMP-11.) Recommended: yes. Norman goes from 34 to 46, the
   League's first from 67 to between 74 and 78.
4. Must Gym 5 be won before Norman? (CAMP-10.) Recommended: yes.
5. Is a legendary at Lv. 40 right, before Norman? (CAMP-14.)
6. The Ember Dig: in this piece, later, or not at all? (CAMP-15 and 16.)
7. When does the tower fall, and is it right that Brandon has no rematch after it? (CAMP-9, decision 4.)
8. The trainer limit: **settled** by your word of Dec 31 that today's saves need not load.
9. Where does the mentor wait for Gym 5? (CAMP-13.)
10. Exchanges: ten for now? (CAMP-10, decision 3.)
11. Does the tower always stand, and can it be climbed without the bike? (CAMP-2.) Recommended: yes.
12. Which wild Pokémon live in the Underpass and on the new stretch? (CAMP-8, CAMP-10.) Best fit: the lists of Norman's stretch for now.
13. Does the aura grow after Wattson and Winona, as today? (CAMP-10.) Recommended: yes.

## 6. What I could not verify

- Nothing was built, walked or simulated. The facts are read from the files. The two tower floors were checked by a small script
  that reads which squares block.
- Win rates against Brandon, Tabitha, and Norman at 46. The plan fears Electric at Brandon. Only a simulation tells. The plan's
  reviewers reckon 74 to 125 minutes a boss. Nobody has measured it.
- The levels come from the plan's model with only Gym 5 in it. It leaves out wild battles. It lifts the League up to the player,
  while today's League stands a little under. It counts the Ember Dig. Without the Dig the numbers are a little lower.
- Whether the tower's top floor (13 by 10 squares) has room for Brandon in front of the fossils with no way past him.
- Whether the save has room for the higher trainer limit together with the other new flags. The facts paper counts 128 free bytes in that
  block (`agents/work/ideas-1/campaign-facts.md`, part 5). 160 more trainers take 20.
- Whether the 30 spare trainer entries are really free. I took that from the same paper.
- Whether the seven unused flags and CAMP-4's seven unused variables are free in every tool. Names and numbers were searched for; no use was found.
- The Underpass's and the Dig's wild lists, and whether the pit can be a door on Route 111 where the tower's picture changes.
- How long the builds take. No estimate is given.

## 7. What waits for what

"D" is a decision of the plan, "Q" a question of part 5. "May be built now" is strict: yes only if nothing of it is a choice, art, a map or
words of yours and no player can notice it, in an old save either.

|Ticket|A player can see it|Waits for|Depends on|May be built now|
|-|-|-|-|-|
|CAMP-1 one list of Badges|no|none|none|**yes**|
|CAMP-2 the tower stands|yes|Q11|none|no|
|CAMP-3 level script|no|none|none|**yes**|
|CAMP-4 tied to Leaders|no|none|1|**yes**, after 1|
|CAMP-5 tools read the table|no|none|1|**yes**, after 1|
|CAMP-6 the card|yes|D1|1|no|
|CAMP-7 trainers|yes (old saves)|the teams and levels|5|no|
|CAMP-8 Underpass|yes|Q12|7|no|
|CAMP-9 Brandon's tower|yes|Q7 (D4)|2, 7, 8|no|
|CAMP-10 the fifth Badge|yes|Q4, Q10 (D3), Q12, Q13, Badge picture|1, 4, 5, 6, 9|no|
|CAMP-11 levels|yes|Q3|3, 10|no|
|CAMP-12 simulator|no|none of its own|10|no: 10 waits|
|CAMP-13 mentor|yes|Q9|10|no|
|CAMP-14 the first mark|yes|Q5|10, 11, 13|no|
|CAMP-15 three map plans|no, pictures only|Q6|none|no: a new map|
|CAMP-16 Ember Dig|yes|Q6, a picked plan|7, 9, 14, 15|no|
