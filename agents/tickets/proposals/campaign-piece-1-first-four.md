# The engineering lead, campaign piece 1

## Every count of Badges reads one list, in road order
team: bugs
owner_team: engineering
size: hard
needs_owner: yes
evidence: agents/work/ideas-1/campaign-piece-1.md, part 2 and CAMP-1; agents/work/ideas-1/reviews/story-1-v4-second-reading.md, "Wrong", 1
paths: app/include/constants/flags.h, app/include/event_data.h, app/include/monotype.h, app/src/event_data.c, app/src/field_move.c, app/src/shop_criteria.c, app/src/menu.c, app/src/main_menu.c, app/src/trainer_card.c, app/src/tv.c, app/src/battle_script_commands.c, app/src/monotype/aura.c, app/src/monotype/mentor.c, app/src/monotype/monotype.c, app/src/monotype/quest_log.c, app/src/monotype/sim.c, app/src/monotype/trials.c, app/src/monotype/data/bosses.h, app/src/monotype/data/places.h, tests/unit/battle/capture.c, tests/unit/monotype/monotype_test.h, tests/unit/monotype/rules.c, tests/unit/monotype/exchange.c, tests/unit/monotype/mentor.c, tests/unit/monotype/quests.c, tests/unit/monotype/screens.c, tests/unit/monotype/shops.c, tests/unit/monotype/trials.c, tests/unit/monotype/wild.c, docs/ARCHITECTURE.md
tests: make check -j4 TESTS="test/monotype/rules.c"; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4

### What
Campaign piece 1, draft CAMP-1 (agents/work/ideas-1/campaign-piece-1.md). The next version gets more than eight Badges. Their flags cannot stand behind today's eight, because the towns' flags follow at once (app/include/constants/flags.h, lines 1359 to 1370). A table of the Badge flags exists (gBadgeFlags, app/src/event_data.c, line 39), but 17 places in 13 files do not use it. They count from the first flag and would miss a ninth Badge.

Files in app/src/, today's lines:
- Counters: battle_script_commands.c 5759, main_menu.c 2283, menu.c 1864, shop_criteria.c 115, trainer_card.c 879, tv.c 1683; in monotype/: aura.c 145, mentor.c 112, 280, 900, 905, monotype.c 319, quest_log.c 333, sim.c 330, trials.c 68 and 265.
- Field moves: field_move.c 24 and 46; monotype/mentor.c 817 reads the same distance as the Badge's number.
- The number of Badges itself: flags.h 1367, last flag minus first.
- The unit tests: 32 lines in 9 files.

Waits for: the approved tickets that hold the same files, so that two builders never share one. BAL-038 to BAL-046 (tests/unit/monotype/, tests/unit/battle; BAL-038 also trials.c), BAL-050 (app/src/monotype/, tests/unit/monotype/), TXT-046 (tests/unit/monotype/), BAL-047 and TLS-305 (shops.c of the tests), TXT-044 (exchange.c of the tests). Order in the piece: this one is first; "What follows a Leader today" and "The players' tools and the play checks" come after it.

### Expected outcome
One table says which Badge is which. One function counts them, one finds the first that is missing. There are still eight Badges, and the game plays as it did.

### Proposed change
- Use gBadgeFlags everywhere. Name six of the unused flags (FLAG_UNUSED_0x881 and on, flags.h lines 1390 to 1396) as Badge flags; nothing sets them yet.
- A field move names its Badge's place in the table; the flag and the number shown ("SURF (BADGE 5)") are looked up. The field that holds it has 8 bits (app/include/field_move.h, line 27), so a flag's number does not fit.
- Keep the two kinds apart. Places that stop at the first missing Badge keep doing so (mentor.c 280 and 905, match_call.c 1835); the others count. A player can win Badges out of order, so mixing them would be noticed.
- A table with one row a Badge stops the build when a row is missing: sNextAces, sGymLevelShifts, sStretchPlaces, gMonotypeGymTypes, sGymLeaders, sDenLevels, sGymRematches, sWhiteOutBadgeMoney, sBadgeLevel. Exceptions, held by a unit test: the three tables that go by type first (wild_lists.h, gym_tms.h, gym_advice.h) and gTMsForSaleByBadges, whose line app/dev_scripts/monotype_gym_advice.py (line 266) reads word for word.
- gMonotypeHarnessInfo (monotype.c 903) goes on giving the first flag to the tools.

### Accepted when
- A new test in tests/unit/monotype/rules.c sets each Badge of the table alone. Every counter a test can call (shop, wild level rule, exchanges, aura, trials, mentor, quest log) says one. It calls the new function, so it does not build without the change.
- The same test file shows that each of the eight field moves works with its own Badge alone and with none of the others, and that with Badges 1 and 3 the count is two and the first missing is Badge 2.
- A test finds no empty row in the three tables by type, and gTMsForSaleByBadges never falling.
- grep -rnE "FLAG_BADGE0[1-8]_GET *[-+]|[-+] *FLAG_BADGE0[1-8]_GET" app/src app/include tests/unit finds one line, in app/include/constants/flags_frlg.h (FireRed's flags, not in this game). On the base of Jan 1, 2027 it finds 53.
- One table made a row short stops the build: tried once, the message shown in the builder's report, undone.
- An old save loads and shows no difference to a player: no flag, variable or place in the save changes its number (the diff of flags.h renames unused flags only), and the smoke test and the whole story check pass unchanged.

## What follows a Leader today keeps following that Leader when a Gym is added
team: bugs
owner_team: engineering
size: hard
needs_owner: yes
evidence: agents/work/ideas-1/campaign-piece-1.md, part 2 and CAMP-4; agents/work/ideas-1/reviews/story-1-v4-second-reading.md, "Wrong", 2
paths: app/include/constants/vars.h, app/include/monotype.h, app/src/monotype/trials.c, app/src/monotype/mentor.c, app/src/monotype/loss.c, app/src/monotype/revenge.c, app/src/monotype/monotype.c, app/src/monotype/data/quests.h, app/src/monotype/data/places.h, tests/unit/monotype/trials.c, tests/unit/monotype/mentor.c, tests/unit/monotype/quests.c, tests/unit/monotype/boss_talk.c, tests/unit/monotype/wild.c
tests: make check -j4 TESTS="test/monotype/trials.c"; make check -j4 TESTS="test/monotype/mentor.c"; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4

### What
Campaign piece 1, draft CAMP-4 (agents/work/ideas-1/campaign-piece-1.md). Many things in the game come "after Norman" or "before Juan" but are written as bare numbers of Badges. With a new Gym in the middle every later number would be wrong by one. Files in app/src/monotype/, today's lines: the trials at 3, 5 and 7 (trials.c 34), the mentor's visits (mentor.c 52 and 615 to 635), the wild level rule (monotype.c 343) and the rare Pokemon (monotype.c 958), the wild stretches (data/places.h) and Next Step (data/quests.h).

The mentor's memory of the Gyms is full too: 16 bits for eight Gyms (VAR_MONOTYPE_GYM_TIPS, app/include/constants/vars.h, line 187), and the "beaten by" records have eight places (lines 273 to 280).

Waits for: the ticket "Every count of Badges reads one list, in road order" of this same piece, which must have landed (it changes trials.c, mentor.c, monotype.c, places.h and the same tests). Also for the approved tickets that hold the same files: BAL-038 (trials.c), BAL-050 (app/src/monotype/, tests/unit/monotype/), BAL-039 to BAL-046 and TXT-046 (tests/unit/monotype/). It shares no file with "The players' tools and the play checks" and can be built beside it.

### Expected outcome
The trials stay after Wattson, Norman and Tate and Liza, the mentor's visits after their Leaders, the wild lists on their maps, whatever Gym is added between them. With today's eight Gyms nothing is different.

### Proposed change
- Ask for the same number of Badges as today, but read the number from the Leader's place on the road (Norman: 5 today). Do not ask for that Leader's own Badge: a player can beat Wattson before Brawly or leave Winona out, and would then notice a change.
- A Gym says which wild stretch it belongs to; each of the eight keeps its own. The rows of data/quests.h keep their form and, in the built game, their numbers: agents/mcp/play/story.py reads them there. The wording of sStretchPlaces stays readable for app/dev_scripts/monotype_gym_advice.py (line 140).
- The save keeps its layout. Today's eight Leaders keep their bits in VAR_MONOTYPE_GYM_TIPS and their places in VAR_MONOTYPE_BEATEN_BY_1 to _8. The six later Gyms get seven variables that are marked unused and named nowhere else: VAR_DEWFORD_TOWN_STATE, VAR_VERDANTURF_TOWN_STATE, VAR_PACIFIDLOG_TOWN_STATE, VAR_MAUVILLE_CITY_STATE, VAR_FORTREE_CITY_STATE, VAR_LILYCOVE_CITY_STATE, VAR_EVER_GRANDE_CITY_STATE (new names, same numbers). A place belongs to a Leader, never to a number on the road.
- The record shared by the rival, Maxie, Archie and the League (vars.h 281) counts its people from the rival, not from the number of Badges (revenge.c 68 and 77).
- Left alone, because a choice of the owner's or a later ticket decides it: the aura's stages, the Totem Den's levels, the simulator's own numbers, and the wild list of a new stretch.

### Accepted when
- Tests in tests/unit/monotype/trials.c and mentor.c hand in a made-up road with one more Gym between Flannery and Norman. The trials open and the mentor's visits come at the place of the same Leaders, one Badge later from Norman on. They fail with the bare numbers.
- A test for all 256 sets of today's eight Badges (so also out of order) finds the open trial, the mentor's visit, the wild level, the pool and Next Step the same as a copy of today's numbers written into the test gives.
- A test writes the variables as today's game does (both bits and the record of each of the eight Leaders, then the record of each of the eight others) and reads every one back. It then writes the places of six later Gyms and finds the first ones unchanged.
- An old save loads and shows no difference to a player: no variable in vars.h changes its number, the layout test above passes, and the smoke test and the whole story check pass unchanged.

## The players' tools and the play checks read the Badges from the built game
team: tools
owner_team: engineering
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-5; agents/mcp/play/game.py, line 226
paths: agents/mcp/play/common.py, agents/mcp/play/game.py, agents/mcp/play/books.py, agents/mcp/play/looking.py, agents/mcp/play/maps.py, agents/mcp/play/services.py, agents/mcp/play/story.py, agents/mcp/play/travel.py, tests/play/check_play.py, tests/play/story_check.py, tests/play/smoke.py, tests/play/screens.py, tests/README.md
tests: python3 tests/tools_check.py; uv run tests/play/smoke.py; uv run tests/play/check_server.py; uv run tests/play/check_play.py; uv run tests/play/check_harness.py; uv run tests/play/check_double_ko.py; python3 agents/sim/check_sets.py; uv run tests/play/story_check.py -j 4

### What
Campaign piece 1, draft CAMP-5 (agents/work/ideas-1/campaign-piece-1.md). The tools count the Badges as the first flag plus 0 to 7 (agents/mcp/play/game.py, line 226; also looking.py, services.py, story.py and the checks in tests/play/). They would not see a ninth Badge. They also write flags behind the trainers' as fixed numbers (0x864 for "the credits were seen", 0x871 to 0x87E for visited towns, 0x8AF to 0x8B2 for the ruins, 0x940 and on for daily rematches). Those numbers move as soon as the game gets room for more trainers, and the tools would then read a wrong flag without saying so.

Waits for: the ticket "Every count of Badges reads one list, in road order" of this same piece, which must have landed; and TLS-311, which is being built in tests/play/story_check.py and tests/play/check_harness.py and holds tests/README.md. It shares no file with "What follows a Leader today" and can be built beside it.

### Expected outcome
The tools and the play checks take the Badges, their order and the flags' places from the built game and its sources. Today they say exactly what they said before.

### Proposed change
- One helper reads the table gBadgeFlags from the built ROM. All users go through it: the count, the first missing one, each field move's Badge.
- Flag numbers from 0x860 up become names, worked out from app/include/constants/flags.h (common.py reads only plain hex values today). The trainers' range takes its start and its end from there too (tests/play/story_check.py, line 555, writes 0x500 to 0x860).
- "8" as "all Badges" becomes the table's length. The default end of a game (PLAY_UNTIL_BADGES, 9, common.py line 119) stays one past the last Badge.
- Nothing in what a run must show to pass is changed, and no step is skipped or softened.

### Accepted when
- tests/play/check_play.py has a case on a copy of the built game whose table's fifth row points at another, unused flag. With that flag set and Norman's own clear, the tools count the fifth Badge and name Winona's Gym next. It fails without the change.
- grep -nE "0x8[6-9A-F][0-9A-F]|0x9[0-9A-F]{2}" over the files in the paths finds no flag's number any more; the builder lists what is left and what it is.
- story_check.py's list of steps and what each step judges are the same before and after (the diff shows it), and it passes for all 18 types.
- An old save loads and shows no difference to a player: no file of the game under app/ changes, so the ROM is the same byte for byte.

## A script raises all trainers of a stretch by a number of levels
team: tools
owner_team: engineering
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-3; agents/work/ideas-1/story-1-campaign-v4.md, "The ladder"
paths: agents/orchestrator/raise_stretch.py, agents/orchestrator/tests/test_raise_stretch.py, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/commands.md
tests: python3 -m unittest agents/orchestrator/tests/test_raise_stretch.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py

### What
Campaign piece 1, draft CAMP-3 (agents/work/ideas-1/campaign-piece-1.md). A new Gym in the middle of the road makes the player stronger, so everyone after it must rise. The plan's model raises 294 trainers, and each later piece does it again. By hand that is slow and easy to get wrong. This ticket builds the tool only; it raises nobody. Every real use is a balance change and needs the owner's own yes.

Waits for: nothing of this piece, and it can be built first or beside the others. It shares docs/WORKFLOWS.md with DOC-038, TLS-238, TLS-242, TLS-252, TLS-253 and TLS-307, and TLS-307 holds agents/orchestrator/ as a whole: build it when none of these is in a builder's hands.

### Expected outcome
One command names a stretch of the road (from one Leader to the next) and the levels to add. It prints each trainer with the old and the new levels, and writes only when told to.

### Proposed change
- A script beside agents/orchestrator/level_curve.py that uses its list of stretches, so both mean the same trainers.
- It changes only the lines "Level: N" of the chosen trainers in app/src/data/trainers.party. Without the word to write it changes nothing.
- The caller says which level the stretch's Leader has now. If the file says another, the script refuses: so a second run does nothing.
- Rematches and trainers placed elsewhere (the grunts at the legendary spots) are left out unless named, and the list says so. The rival and Wally are not in that file (app/src/monotype/data/rivals.h); the script names them as not raised.
- A level above 100 is refused with the trainer's name.

### Accepted when
- agents/orchestrator/tests/test_raise_stretch.py works on a small made-up copy, never on the game's file, and shows: the right trainers, the right levels, every other byte untouched; nothing written without the word; a second run refused; a level above 100 refused; a rematch left out and, when named, raised. It fails without the script.
- The command stands in docs/WORKFLOWS.md, in agents/orchestrator/README.md and on the reference page that reference.py writes.
- An old save loads and shows no difference to a player: no file under app/ changes in this ticket.
