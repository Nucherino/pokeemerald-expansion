---
id: TXT-044
team: text
owner_team: player-experience
title: After an in-game trade four people still name Emerald's species, not the one the type received
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: orchestrator
evidence: -
depends_on: -
paths: app/data/maps/FortreeCity_House1/scripts.inc, app/data/maps/PacifidlogTown_House3/scripts.inc, app/data/maps/BattleFrontier_Lounge6/scripts.inc, tests/unit/monotype/exchange.c
assignee: coder-84
reviewer: -
tests: make check -j4, uv run tests/play/smoke.py, uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Read by the builder and the reviewer of TXT-042 on Dec 31, 2026, not seen on screen: the lines a trader speaks after the trade name Emerald's own species, whatever the player's type was given or gave. FortreeCity_House1 scripts.inc lines 67 and 69 (VOLBEAT, PLUSLE), PacifidlogTown_House3 line 61 (BAGON), BattleFrontier_Lounge6 line 57 (SKITTY). Since the trades have a species for each type, the names are wrong for most types.

## Expected outcome
After each trade the speaker names the species that was traded, for every type.

## Proposed change
Confirmed. Three speakers, four names, all typed as text: app/data/maps/FortreeCity_House1/scripts.inc lines 67 and 69 (VOLBEAT, PLUSLE), PacifidlogTown_House3/scripts.inc line 61 (BAGON), BattleFrontier_Lounge6/scripts.inc line 57 (SKITTY). The trade's two species come from GetMonotypeTrade (app/src/monotype/monotype.c, lines 430 to 445). GetInGameTradeSpeciesInfo (app/src/trade.c, lines 4564 to 4570) puts the asked-for species in STR_VAR_1 and the given one in STR_VAR_2. Rustboro's after line names none.

A. The three after-trade scripts do not fill the names. In each ..._EventScript_TradeCompleted, before its msgbox, add (INGAME_TRADE_PLUSLE in Fortree, INGAME_TRADE_HORSEA in Pacifidlog, INGAME_TRADE_MEOWTH in the Lounge):
	setvar VAR_0x8005, INGAME_TRADE_PLUSLE
	specialvar VAR_0x8009, GetInGameTradeSpeciesInfo

B. New words. Make each of the three text labels global (two colons) for the test.

FortreeCity_House1_Text_GoingToMakeVolbeatStrong:
	.string "I'm going to make {STR_VAR_1} super\n"
	.string "strong from this moment on!\p"
	.string "I hope you do the same with {STR_VAR_2}!$"

PacifidlogTown_House3_Text_ReallyWantedToGetBagon:
	.string "I know I could go looking for {STR_VAR_1}\n"
	.string "on my own, but…\p"
	.string "But I really wanted one that another\n"
	.string "TRAINER caught…$"

BattleFrontier_Lounge6_Text_SkittySoMuchCuterThanImagined:
	.string "Giggle!\n"
	.string "{STR_VAR_1} is so much cuter than I had\l"
	.string "imagined. I'm delighted!$"

Width rule: every line at most 208 pixels in the normal font with the names filled in (TextFits, tests/unit/monotype/monotype_test.h). Measured from app/src/fonts.c with each of the 18 types' own trade species: the widest lines are 202, 204 and 198 pixels. No "a" stands before a name.

## Accepted when
In tests/unit/monotype/exchange.c: the three after-trade texts are added to `lines` of the test "no in-game trade line says a before a vowel, and each fits the message box" (INGAME_TRADE_PLUSLE, HORSEA, MEOWTH), and a new test, for every type with a mentor, calls GetInGameTradeSpeciesInfo with each trade's id, expands its after text and expects it to contain the name in gStringVar1 (Fortree's also the one in gStringVar2). The new test fails on the old words. make check -j4, the smoke test and the story check pass. The unit tests do not run the map scripts, so a picture of one such line is looked at, taken by talking to the trader a second time after the trade.

## Decided


## Log
- 2026-12-31, the orchestrator: section 'What' written.
- 2026-12-31, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Expected outcome' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'app/data/maps/FortreeCity_House1/scripts.inc, app/data/maps/PacifidlogTown_House3/scripts.inc, app/data/maps/BattleFrontier_Lounge6/scripts.inc, tests/unit/monotype/exchange.c' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'make check -j4, uv run tests/play/smoke.py, uv run tests/play/story_check.py -j 4' (it was '-').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: assignee set to 'coder-84' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
