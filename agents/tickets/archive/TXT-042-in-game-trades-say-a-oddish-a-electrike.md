---
id: TXT-042
team: text
owner_team: player-experience
title: In-game trades say "a ODDISH", "a ELECTRIKE" and "a EKANS"
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'
size: small
seen: 1
found_by: The orchestrator, round ideas-1: follow-ups found by the reviewers of Dec 31
evidence: agents/results/ideas-1/review-player-experience.md, the finding on the line check; app/data/maps/RustboroCity_House1/scripts.inc, lines 39 and 47
depends_on: -
paths: app/data/maps/RustboroCity_House1/scripts.inc, app/data/maps/FortreeCity_House1/scripts.inc, app/data/maps/PacifidlogTown_House3/scripts.inc, app/data/maps/BattleFrontier_Lounge6/scripts.inc, app/dev_scripts/, tests/unit/monotype.c
assignee: coder-1
reviewer: merge.reviewer
tests: make -j4; make check -j4 with a test that fails without the change; python3 tests/docs_check.py; a picture of one trade line looked at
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
2027-01-01: complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer on its own branch, confirmed whole in the merged state by a second reviewer, found ready by QA at the batch's tip, every check of the push gate passed.


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-follow-ups.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, the orchestrator: assignee set to 'coder-1' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, orchestrator: implementing to approved. back for a moment to name its tests; the builder's work stands
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'make -j4; make check -j4 with a test that fails without the change; python3 tests/docs_check.py; a picture of one trade line looked at' (it was '-').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-1: built on t/TXT-042 as 047ac2a3: four hand-written scripts.inc and one test. No article stands before a trade's species any more: Rustboro 'your {wanted} if' and '{wanted} to me'; Fortree 'get me {wanted}', 'isn't {wanted}'; Pacifidlog 'for your {wanted}', 'is {wanted}?', 'like {given}'; Lounge 6 'is {given}', 'trade me your {wanted} for my {given}?', 'but {wanted}'. The new test fails on the old text (17 lines found) and passes on the new. make -j4 passed; the Monotype test file 152 of 152; docs_check and tools_check clean. Not run: the whole make check, smoke, the story check. Two pictures looked at (Rustboro as Grass, Lounge 6 as Ice). Outside the ticket, read and not seen: lines after a trade still name Emerald's species (VOLBEAT, PLUSLE, BAGON, SKITTY).
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer-4' (it was '-').
- 2026-12-31, code-reviewer-4: verdict accept for commit 047ac2a32c04e268a280cdc9bfb7e8daa3d6ec97: accept, no must-fix. All 11 lines with a placeholder in the four files are covered and fit the box for every type (the 208-pixel test). 'your {wanted}' reads true (Emerald's own Fortree line does it). The global labels are needed for the test to link and each is defined once. Own run: the test fails on the old scripts (17 found) and passes on the new; the worktree left clean. The Monotype file holds 152 tests; the name filter gives 158 (dev's 157 and this one). Should-fix: the picture named in Accepted when is not in the diff. Notes: the test reads a hand list, so a new trade line could slip past, and it does not catch a wrong 'an'. Outside the ticket, confirmed: lines after a trade name Emerald's species in FortreeCity_House1 (lines 67, 69), PacifidlogTown_House3 (61), BattleFrontier_Lounge6 (57).
- 2026-12-31, orchestrator: testing to review. the reviewer accepted 047ac2a3; it waits for QA with its batch
- 2026-12-31, inspector: Two pictures looked at by an inspector that built nothing: Rustboro as Grass reads 'I'll trade you my Skiddo for / your Oddish if you want.', Lounge 6 as Ice reads 'Would you like to trade me your / Smoochum for my Arctovish?'. Nothing cut, nothing at the edge, no article before a species, no raw placeholder.
- 2027-01-01, qa-release: verdict ready for commit 5d3430c91a0303080e16f25e7802a43552a73856: ready, in a checkout of its own at the batch's commit 5d3430c9 (on dev d09b3cd7): build ok; make check 5835 passed, 0 failed, 18 known failing, 18 assumptions failed, 393 to do; docs_check and tools_check clean; smoke 55 of 55; the lab's scene of the story check for Fire and Water 2 of 2. Not run: the whole story check, which is the landing's. The report of the batch's QA holds each ticket's own points.
- 2027-01-01, the orchestrator: reviewer set to 'merge.reviewer' (it was 'code-reviewer-4').
- 2027-01-01, merge.reviewer: verdict accept for commit 5d3430c91a0303080e16f25e7802a43552a73856: Review of the merged state QA checked (5d3430c91a): the change its first reviewer accepted is there whole and unaltered; every other hunk on the ticket's paths is another ticket's: the first commit of TXT-038 (Birch's box in the text script and its test). No merge between the accepted commit and this one has a combined hunk. Read only; no test was run for this word.
- 2027-01-01, the orchestrator: review to complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer on its own branch, confirmed whole in the merged state by a second reviewer, found ready by QA at the batch's tip, every check of the push gate passed.
