---
id: BUG-025
team: bugs
owner_team: engineering
title: Every count of Badges reads one list, in road order
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Yes build those tickets of campaign piece 1 that a player cannot see and that need no choice, art, map or words from you [the owner's own words, Jan 1, 2027, about 18:00 UTC; which tickets those are was taken from the corrected table of agents/work/ideas-1/campaign-piece-1.md]
size: hard
seen: 1
found_by: The engineering lead, campaign piece 1
evidence: agents/work/ideas-1/campaign-piece-1.md, part 2 and CAMP-1; agents/work/ideas-1/reviews/story-1-v4-second-reading.md, "Wrong", 1
depends_on: -
paths: app/include/constants/flags.h, app/include/event_data.h, app/include/monotype.h, app/src/event_data.c, app/src/field_move.c, app/src/shop_criteria.c, app/src/menu.c, app/src/main_menu.c, app/src/trainer_card.c, app/src/tv.c, app/src/battle_script_commands.c, app/src/monotype/aura.c, app/src/monotype/mentor.c, app/src/monotype/monotype.c, app/src/monotype/quest_log.c, app/src/monotype/sim.c, app/src/monotype/trials.c, app/src/monotype/data/bosses.h, app/src/monotype/data/places.h, tests/unit/battle/capture.c, tests/unit/monotype/monotype_test.h, tests/unit/monotype/rules.c, tests/unit/monotype/exchange.c, tests/unit/monotype/mentor.c, tests/unit/monotype/quests.c, tests/unit/monotype/screens.c, tests/unit/monotype/shops.c, tests/unit/monotype/trials.c, tests/unit/monotype/wild.c, docs/ARCHITECTURE.md
assignee: senior-coder-7
reviewer: merge.reviewer-4
tests: make check -j4 TESTS="test/monotype/rules.c"; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Campaign piece 1, draft CAMP-1 (agents/work/ideas-1/campaign-piece-1.md). The next version gets more than eight Badges. Their flags cannot stand behind today's eight, because the towns' flags follow at once (app/include/constants/flags.h, lines 1359 to 1370). A table of the Badge flags exists (gBadgeFlags, app/src/event_data.c, line 39), but 17 places in 13 files do not use it. They count from the first flag and would miss a ninth Badge.

Files in app/src/, today's lines:
- Counters: battle_script_commands.c 5759, main_menu.c 2283, menu.c 1864, shop_criteria.c 115, trainer_card.c 879, tv.c 1683; in monotype/: aura.c 145, mentor.c 112, 280, 900, 905, monotype.c 319, quest_log.c 333, sim.c 330, trials.c 68 and 265.
- Field moves: field_move.c 24 and 46; monotype/mentor.c 817 reads the same distance as the Badge's number.
- The number of Badges itself: flags.h 1367, last flag minus first.
- The unit tests: 32 lines in 9 files.

Waits for: the approved tickets that hold the same files, so that two builders never share one. BAL-038 to BAL-046 (tests/unit/monotype/, tests/unit/battle; BAL-038 also trials.c), BAL-050 (app/src/monotype/, tests/unit/monotype/), TXT-046 (tests/unit/monotype/), BAL-047 and TLS-305 (shops.c of the tests), TXT-044 (exchange.c of the tests). Order in the piece: this one is first; "What follows a Leader today" and "The players' tools and the play checks" come after it.

## Expected outcome
One table says which Badge is which. One function counts them, one finds the first that is missing. There are still eight Badges, and the game plays as it did.

## Proposed change
- Use gBadgeFlags everywhere. Name six of the unused flags (FLAG_UNUSED_0x881 and on, flags.h lines 1390 to 1396) as Badge flags; nothing sets them yet.
- A field move names its Badge's place in the table; the flag and the number shown ("SURF (BADGE 5)") are looked up. The field that holds it has 8 bits (app/include/field_move.h, line 27), so a flag's number does not fit.
- Keep the two kinds apart. Places that stop at the first missing Badge keep doing so (mentor.c 280 and 905, match_call.c 1835); the others count. A player can win Badges out of order, so mixing them would be noticed.
- A table with one row a Badge stops the build when a row is missing: sNextAces, sGymLevelShifts, sStretchPlaces, gMonotypeGymTypes, sGymLeaders, sDenLevels, sGymRematches, sWhiteOutBadgeMoney, sBadgeLevel. Exceptions, held by a unit test: the three tables that go by type first (wild_lists.h, gym_tms.h, gym_advice.h) and gTMsForSaleByBadges, whose line app/dev_scripts/monotype_gym_advice.py (line 266) reads word for word.
- gMonotypeHarnessInfo (monotype.c 903) goes on giving the first flag to the tools.

## Accepted when
- A new test in tests/unit/monotype/rules.c sets each Badge of the table alone. Every counter a test can call (shop, wild level rule, exchanges, aura, trials, mentor, quest log) says one. It calls the new function, so it does not build without the change.
- The same test file shows that each of the eight field moves works with its own Badge alone and with none of the others, and that with Badges 1 and 3 the count is two and the first missing is Badge 2.
- A test finds no empty row in the three tables by type, and gTMsForSaleByBadges never falling.
- grep -rnE "FLAG_BADGE0[1-8]_GET *[-+]|[-+] *FLAG_BADGE0[1-8]_GET" app/src app/include tests/unit finds one line, in app/include/constants/flags_frlg.h (FireRed's flags, not in this game). On the base of Jan 1, 2027 it finds 53.
- One table made a row short stops the build: tried once, the message shown in the builder's report, undone.
- An old save loads and shows no difference to a player: no flag, variable or place in the save changes its number (the diff of flags.h renames unused flags only), and the smoke test and the whole story check pass unchanged.

## Decided
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.


## Log
- 2027-01-01, the orchestrator: filed as proposed from campaign-piece-1-first-four.md.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Yes build those tickets of campaign piece 1 that a player cannot see and that need no choice, art, map or words from you [the owner's own words, Jan 1, 2027, about 18:00 UTC; which tickets those are was taken from the corrected table of agents/work/ideas-1/campaign-piece-1.md]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: assignee set to 'senior-coder-7' (it was '-').
- 2027-01-02, the orchestrator: approved to implementing.
- 2027-01-02, the orchestrator: reviewer set to 'bugs.reviewer-34' (it was '-').
- 2027-01-02, senior-coder-7: Built on a builder machine (slot 1, senior coder) in 145 minutes: every count of Badges inside the paths reads one list, gBadgeFlags, in road order, through CountBadges() and GetFirstMissingBadge() (event_data.h); nothing a player sees changes. Nine tables with a row per Badge or Gym, gBadgeFlags and two lists in mentor.c stop the build when a row is missing (each tried one row short). Flags 0x881 to 0x886 are named FLAG_BADGE09_GET to FLAG_BADGE14_GET; no number moved. Whole unit suite 5869 of 6307 passed, 0 failed; story check 18 of 18 types clean in 4540 s; smoke 55 of 55 in 11 of 12 runs (one first battle fled: the known fault BUG-030 has since fixed). Not done: no old save loaded; the counts of the main menu, Trainer Card, TV and white-out money have no unit test. Report: agents/results/builds/BUG-025.from-dbb1d40e.json.
- 2027-01-02, bugs.reviewer-34: verdict accept for commit 8b7c18a42e9d936516901ad86f49cd9409064a74: Accept, no fix round by the ticket tool's count (two sentences that claimed too much were corrected before the verdict). Open, outside the ticket: the play tools still count badge_flag + i (TLS-313); app/src/caps.c has lists per Badge with no guard (those caps are off); AI_FirstBattle makes the first wild Pokémon flee when the starter has 20% HP or less and smoke.py counts that as a fault; monotype_gym_advice.py rewrites 21 lines of gym_advice.h on the base too.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit 714776401b2818053574364479414a91d94dfc1c: QA: suite 0 failed, story 4/4 types, asserts tried, flag numbers unmoved; old save not loaded
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-4' (it was 'bugs.reviewer-34').
- 2027-01-02, merge.reviewer-4: verdict accept for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: Merge review at the landed commit: accept, with the known exception: app/src/monotype/sim.c sets the first eight flags by number again (BUG-032), so the ticket's grep finds three lines here; docs/ARCHITECTURE.md records it until BUG-031.
- 2027-01-02, qa-release: verdict ready for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: QA at landed commit: grep also finds sim.c's two lines (BUG-032, until BUG-031); old save not loaded
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.
