---
id: BAL-052
team: balance
owner_team: balance
title: The mentor gives a battle item or a Mega Stone after every Badge from the seventh on
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: balance.lead
evidence: agents/work/ideas-1/late-game-gifts-table.md
depends_on: BUG-025
paths: app/src/monotype/power_ups.c, app/src/monotype/data/power_ups.h, app/src/monotype/mentor.c, app/include/monotype.h, app/include/constants/vars.h, app/data/specials.inc, app/data/scripts/monotype_mentor.inc, app/data/scripts/monotype_trials.inc, tests/unit/monotype/power_ups.c, tests/play/story_check.py, agents/mcp/play/story.py, docs/DESIGN.md, docs/STORY.md
assignee: -
reviewer: -
tests: make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
A player's team gains nothing new late in the game. The second trial gives one Mega Stone; only Rock gets another (Diancite). Items such as Life Orb cannot be had before the League. The owner chose more Mega Stones and battle items on Jan 2, 2027 (agents/work/ideas-1/ledger.md; the study is agents/work/ideas-1/late-game-power-ups.md). The table by type, the four items and the mentor as giver are the Balance lead's proposal and wait for the owner's yes.

## Expected outcome
After Badges 7, 9, 11 and 13 the mentor gives Focus Sash, Assault Vest, Life Orb and Choice Scarf, one copy each. After 8, 10 and 12 the mentor gives a Mega Stone for a family of the player's type, as tabled in agents/work/ideas-1/late-game-gifts-table.md. Today's game gives the gifts of 7 and 8; the others begin as Badges are added, with no new code.

## Proposed change
app/src/monotype/data/power_ups.h: the four items, and 18 rows of three {stone, species} pairs from the lead's table; the seven Badge counts are 7 to 13. app/src/monotype/power_ups.c: GetMonotypePowerUp(type, step), CountMonotypePowerUpsDue(badges), and a special that buffers the next owed gift or returns FALSE; Badges are counted with the game's one counter (BUG-025 makes it: build after it). An unused variable becomes VAR_MONOTYPE_POWER_UPS, the number of gifts given: one that agents/work/ideas-1/answers/places-ready.md does not list for the campaign, or the builder says which it took. A script Common_EventScript_PowerUps gives every owed gift, one after another, and counts one only when giveitem succeeded; it is called beside each of the three calls of Common_EventScript_MegaPracticeOffer (monotype_mentor.inc, monotype_trials.inc). Words: a stone's line names the Pokémon that holds it and says 'one Mega Evolution a battle'; without a Mega Ring it adds that the second trial gives one; an item's line says what it does. Quest log (GetMentorMeeting): a waiting visit says 'and a gift' when one is owed; with no visit waiting, it names the Totem Den. docs/DESIGN.md and docs/STORY.md say the rule; the hints in agents/mcp/play/story.py follow.

## Accepted when
tests/unit/monotype/power_ups.c fails without the change. For all 18 types and each stone: the item is a Mega Stone its species can use; base and Mega have the type; the three families differ and none is the second guardian's; the family comes from GetMonotypePool at that count, the starters, the Egg or a guardian whose Badge is reached. The same file: nothing is due at 6 Badges, one gift at 7, two at 8, seven at 13; with eight Badges both come in order, and a second talk gives nothing; a full Bag keeps the gift owed. Every line fits the message box for all types. The story check takes the gift of 7 in Sootopolis's Center and the gift of 8 at Ever Grande; pictures of both were looked at by an inspector. make check -j4, the smoke test and the story check pass. Simulations are not asked here (the owner: 'wait on balance simulation for option 1'); they follow once the simulator's switch exists.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/src/monotype/power_ups.c, app/src/monotype/data/power_ups.h, app/src/monotype/mentor.c, app/include/monotype.h, app/include/constants/vars.h, app/data/specials.inc, app/data/scripts/monotype_mentor.inc, app/data/scripts/monotype_trials.inc, tests/unit/monotype/power_ups.c, tests/play/story_check.py, agents/mcp/play/story.py, docs/DESIGN.md, docs/STORY.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'BUG-025' (it was '-').
- 2027-01-02, the orchestrator: discovered to analyzed.
- 2027-01-02, the orchestrator: analyzed to proposed.
