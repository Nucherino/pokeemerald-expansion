---
id: TXT-042
team: text
owner_team: player-experience
title: In-game trades say "a ODDISH", "a ELECTRIKE" and "a EKANS"
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064
size: small
seen: 1
found_by: The orchestrator, round ideas-1: follow-ups found by the reviewers of Dec 31
evidence: agents/results/ideas-1/review-player-experience.md, the finding on the line check; app/data/maps/RustboroCity_House1/scripts.inc, lines 39 and 47
depends_on: -
paths: app/data/maps/RustboroCity_House1/scripts.inc, app/data/maps/FortreeCity_House1/scripts.inc, app/data/maps/PacifidlogTown_House3/scripts.inc, app/data/maps/BattleFrontier_Lounge6/scripts.inc, app/dev_scripts/, tests/unit/monotype.c
assignee: coder-1
reviewer: -
tests: -
tokens: 0
---

## What
The people who offer a trade speak the species' name after a fixed "a": "a {STR_VAR_1}". Since the trades were given a species for each type, the name can begin with a vowel, and the game then prints "a ODDISH", "a ELECTRIKE" or "a EKANS". Read in the scripts by the reviewer of the text proposals on Dec 31; not seen on screen.

## Expected outcome
No trade line prints "a" before a name that begins with a vowel, for any type's trade.

## Proposed change
Reword the lines so that no article stands before the placeholder (as TXT-035 did for the boss lines), in the script that makes them where one makes them.

## Accepted when
A test in tests/unit/monotype.c or a step of the line check fails on "a " before a trade species that begins with a vowel and passes after; a picture of one such line was looked at.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-follow-ups.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, the orchestrator: assignee set to 'coder-1' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
