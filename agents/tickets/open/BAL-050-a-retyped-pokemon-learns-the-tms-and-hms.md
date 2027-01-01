---
id: BAL-050
team: balance
owner_team: balance
title: A retyped Pokemon learns the TMs and HMs of its new type, and items that go by the holder's type work for it
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Also make sure any changed pokemon types also changes the TM/HMs they can learn and how type specific held items work. [the owner's own words, Jan 1, 2027, about 18:00 UTC]
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: app/src/data/pokemon/all_learnables.json, app/src/data/pokemon/special_movesets.json, app/src/monotype/, tests/unit/monotype/, docs/DESIGN.md
assignee: coder-45
reviewer: balance.reviewer-31
tests: make check -j4 TESTS="Monotype"
tokens: 0
---

## What
The owner, Jan 1, 2027: 'Also make sure any changed pokemon types also changes the TM/HMs they can learn and how type specific held items work.' The variety tickets (BAL-038 to BAL-046) give second types to catchable species, retype nine and add four; each got two attacks of its new type by level. Whether its list of teachable moves (app/src/data/pokemon/all_learnables.json, from which teachable_learnsets.h is made at build) follows the new type, and whether every item or rule that looks at the holder's type (for example Black Sludge, the type's seal or plate if the hack has one, the Gym TM and exchange rules, the monotype rule itself) treats the new type rightly, has not been looked at.

## Expected outcome


## Proposed change
Step 1, an analyst's list (no game change): every species the variety tickets retyped, with the TMs, HMs and tutor moves of its new type it cannot learn today, and every place in the game's code and the hack's that reads a holder's or a Pokemon's type for an item or a rule, with whether the retyped species is handled. Step 2, built from that list: the teachable moves of the new type are added in all_learnables.json by one stated rule (the list names it and the exceptions), any type-keyed item or rule that misses a retyped species is put right, and a test in tests/unit/monotype/ holds both.

## Accepted when
For every retyped species a test shows it can be taught the TMs and HMs of its new type that the rule names; for each item or rule that goes by type a test shows a retyped holder gets its effect. The list of what was added is in the ticket's Log for the owner to read.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'app/src/data/pokemon/all_learnables.json, app/src/data/pokemon/special_movesets.json, app/src/monotype/, tests/unit/monotype/, docs/DESIGN.md' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'make check -j4 TESTS="Monotype"' (it was '-').
- 2027-01-01, the orchestrator: needs_owner set to 'yes' (it was 'no').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Also make sure any changed pokemon types also changes the TM/HMs they can learn and how type specific held items work. [the owner's own words, Jan 1, 2027, about 18:00 UTC]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, balance.analyst-9: Step 1 is done: the list is in agents/work/ideas-1/variety/bal-050-retyped-teachables.md (read on land/variety at 1ff1f89b, no build, no emulator). Rule proposed: a retyped line gains, on every stage and form, each TM, HM and tutor move of its new type that at least half of that type's Pokemon can learn in the official games, plus any such move it learns by level here; 187 additions over 35 lines; no HM is added. Body exceptions: no Dragon Claw for Lapras, Dondozo, Tropius; no Metal Claw for Falinks, Mudbray, Mudsdale; no Bug Buzz for Zangoose; Tynamo only Dragon Claw. What reads a type: every item and rule reads the species table, so nothing to change there; hand lists that miss are inside BAL-038, BAL-042 and BAL-044 (exchange list rerun, wild list, Leader teams, guardians). Asked of the owner: all 187, or without Dragon Dance, or without Dragon Dance and Draco Meteor. To build after BAL-038, BAL-042 and Mudbray are joined; do not run make clean-teachables (it loses the additions); rerun monotype_gym_tms.py after (spare TMs of six Gyms change, no first choice). Rival and Wally draw TMs from these lists: unmeasured.
- 2027-01-01, orchestrator: The owner's pick (Jan 1, 2027, 'BAL-050 option 2'): every addition of the list but Dragon Dance for the lines that became Dragon (the Ekans, Clauncher, Tynamo and Aron lines, Dondozo). Draco Meteor stays in. Lapras and Tropius learn Dragon Dance today and keep it. That makes 187 less the Dragon Dance rows: the builder counts them from the paper.
- 2027-01-01, the orchestrator: assignee set to 'coder-45' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-45: Step 2 built on a machine (slot 1, from a93f8e40, 16 minutes) and merged into the session branch at 296d604c. 177 additions in all_learnables.json: the list's 187 less 10 Dragon Dance rows (Ekans, Arbok, Eelektrik, Eelektross, Aron, Lairon, Aggron, Dondozo, Clauncher, Clawitzer; Tynamo had none in the list). Draco Meteor is in; Lapras and Tropius keep Dragon Dance. The list agrees with the game at the start commit in every type and entry. By learnset: the new Dragons get Breaking Swipe, Dragon Claw, Dragon Pulse, Outrage, Draco Meteor (each where the list names it); the new Steels Iron Head, Flash Cannon, Heavy Slam, Metal Claw; the new Ice types Snowscape, Ice Fang, Icy Wind, Ice Beam, Blizzard, Icicle Crash, Ice Punch; the new Fire types Flame Charge, Will-O-Wisp, Overheat; the new Electric types Volt Switch, Electric Terrain, Wild Charge, Thunder; the new Bug types Struggle Bug, Bug Bite, Bug Buzz; Cherubi Play Rough and Misty Terrain (the whole list by species is in agents/results/builds/BAL-050.from-a93f8e40.json). monotype_gym_tms.py changed gym_tms.h (spare TMs only: Fighting Gym 8, Electric 4 and 5, Psychic 8, Ice 6, Dark 8); the exchange script changed nothing. No item or rule needed a code change. New: tests/unit/monotype/items.c (6 tests), a move test in rules.c, a paragraph in docs/DESIGN.md. make check TESTS=Monotype: 180 of 180. Not run: the whole make check, the story check.
- 2027-01-01, coder-45: Fix round built on the machine (one commit, tests only, moved onto d7332b7d; 29 minutes) and merged: three tests in tests/unit/monotype/items.c: a sandstorm does not hurt Falinks; a Net Ball gets its bonus on Zangoose (and on Krabby as before); Porygon, Klink and Elgyem cannot be paralysed. Each fails with the old types put back. make check TESTS=Monotype: 183 of 183; items.c 9 of 9. No Net Ball case for Fomantis. To know: the machine could not publish the fix round over its own first report and waited from 21:01 to 21:44 UTC for the orchestrator's answer.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'balance.reviewer-31' (it was '-').
- 2027-01-01, balance.reviewer-31: verdict accept for commit 0bb479995b4098e9a811b9cb3facde378a9e7b1e: Review on the machine: fix at 606703fc with no must-fix (should fix: tests for sandstorm, Net Ball and paralysis on retyped lines), then accept at b7f79cb5 after the fix round. Open, none must-fix: the move test checks only the added moves; the item tests guard the behaviour and also pass at the start commit, where the types were already changed; rival and Wally teams draw TMs from these lists, unmeasured; a comment in items.c about Glare and the type chart is inexact.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 3104a1930d4b2589ddeab252acc46253b0ee6d89: QA at 3104a193 (agents/work/ideas-1/reviews/qa-variety15.md): ready. make exit 0; make check 6300 tests, 5862 passed, no FAILED; smoke 55/55; story check DRAGON STEEL GROUND 3/3 clean; types and claimed moves read from the built ROM. Not met and kept open: the simulator lines under 'Accepted when', where this ticket names them.
- 2027-01-01, orchestrator: The list by species, from the builder's report (agents/results/builds/BAL-050.from-a93f8e40.json), as QA asked before closing. The added moves, by learnset:; EKANS, EELEKTRIK, ARON, LAIRON: BREAKING_SWIPE, DRAGON_CLAW, DRAGON_PULSE, OUTRAGE, DRACO_METEOR; ARBOK: DRAGON_CLAW, DRAGON_PULSE, OUTRAGE, DRACO_METEOR; DONDOZO: BREAKING_SWIPE, DRAGON_PULSE, DRACO_METEOR; CLAUNCHER, CLAWITZER: BREAKING_SWIPE, DRAGON_CLAW, OUTRAGE, DRACO_METEOR; TYNAMO: DRAGON_CLAW; EELEKTROSS, AGGRON, LAPRAS, TROPIUS: BREAKING_SWIPE, DRACO_METEOR; SANDSHREW, SANDSLASH: IRON_HEAD, FLASH_CANNON, HEAVY_SLAM; PHANPY, DONPHAN: METAL_CLAW, FLASH_CANNON; FALINKS: FLASH_CANNON, HEAVY_SLAM; MUDBRAY, MUDSDALE: FLASH_CANNON; KRABBY, KINGLER, PALAFIN: SNOWSCAPE, ICE_FANG; REMORAID, OCTILLERY, FINNEON, LUMINEON, BUIZEL, FLOATZEL: SNOWSCAPE; ARROKUDA: ICY_WIND, SNOWSCAPE, ICE_BEAM, BLIZZARD, ICICLE_CRASH; BARRASKEWDA: ICY_WIND, SNOWSCAPE, ICICLE_CRASH; FINIZEN: SNOWSCAPE, ICE_FANG, ICE_PUNCH; CUBONE, MAROWAK: FLAME_CHARGE, WILL_O_WISP, OVERHEAT; SNUBBULL, GRANBULL: FLAME_CHARGE, WILL_O_WISP; PORYGON, PORYGON2, PORYGON_Z: VOLT_SWITCH, ELECTRIC_TERRAIN, WILD_CHARGE; KLINK, KLANG: THUNDER, ELECTRIC_TERRAIN; ELGYEM, BEHEEYEM: VOLT_SWITCH, THUNDER, ELECTRIC_TERRAIN, WILD_CHARGE; ZANGOOSE: STRUGGLE_BUG, BUG_BITE; FOMANTIS, LURANTIS: STRUGGLE_BUG, BUG_BUZZ; CHERUBI: PLAY_ROUGH, MISTY_TERRAIN; CHERRIM: MISTY_TERRAIN; GOSSIFLEUR, ELDEGOSS: DRAINING_KISS, DAZZLING_GLEAM, PLAY_ROUGH, MISTY_TERRAIN; ALOMOMOLA: DRAINING_KISS, DAZZLING_GLEAM; PANSAGE, SIMISAGE, PANPOUR, SIMIPOUR: BULK_UP, DRAIN_PUNCH, CLOSE_COMBAT, COUNTER; PATRAT: SNARL, THIEF, TAUNT, KNOCK_OFF, DARK_PULSE; WATCHOG: SNARL, THIEF, TAUNT, DARK_PULSE; YUNGOOS: SNARL, KNOCK_OFF, NASTY_PLOT, DARK_PULSE; GUMSHOOS: SNARL, NASTY_PLOT, DARK_PULSE; BASCULIN: SNARL, THIEF, KNOCK_OFF, NASTY_PLOT, DARK_PULSE; TANGELA: VENOSHOCK, POISON_JAB, GUNK_SHOT; TANGROWTH: VENOSHOCK, GUNK_SHOT; SHELMET, ACCELGOR: POISON_JAB, GUNK_SHOT
