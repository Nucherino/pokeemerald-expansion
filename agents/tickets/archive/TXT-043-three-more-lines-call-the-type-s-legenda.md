---
id: TXT-043
team: text
owner_team: player-experience
title: Three more lines call the type's legendary a flying or a Dragon-type Pokémon
status: complete
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'
size: small
seen: 1
found_by: The orchestrator, round ideas-1: follow-ups found by the reviewers of Dec 31
evidence: agents/tickets/open/TXT-034-characters-call-the-type-s-legendary-an-a.md, the reviewer's notes in its Log; app/data/maps/SootopolisCity/scripts.inc, lines 1658 and 1681; app/data/maps/LilycoveCity/scripts.inc, line 732; agents/results/ideas-1/audit/text-1-story-words.md, "Emerald lines that no longer fit"
depends_on: -
paths: app/data/maps/SootopolisCity/scripts.inc, app/data/maps/LilycoveCity/scripts.inc, app/data/maps/PacifidlogTown_House4/scripts.inc
assignee: coder-4
reviewer: code-reviewer-5
tests: make -j4; make check -j4; python3 tests/docs_check.py; a picture of each changed line looked at
tokens: 0
---

## What
TXT-034 took "ancient" and "sky" out of the lines about the type's legendary in four files. Its reviewer found lines outside them that still fit only Rayquaza: "that flying POKéMON" and "flew down" in Sootopolis, "a DRAGON-type POKéMON flying way up" in Lilycove, and a house in Pacifidlog that speaks of a sky POKéMON. None was seen on screen.

## Expected outcome
No character describes the type's legendary by something that is true of Rayquaza only.

## Proposed change


## Accepted when
The owner has said yes to the new words; each changed line fits its box (a picture was looked at) and reads true for the legendaries of at least Fire, Ice and Dragon.

## Decided
2027-01-01: complete. On dev with the tenth landing (Jan 1, 2027): accepted by its reviewer, found ready by QA, every check of the push gate passed at 07fefe21.


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-follow-ups.md.
- 2026-12-31, the orchestrator: QA of the ninth landing (Dec 31) saw one more line of the same kind: app/data/maps/SootopolisCity/scripts.inc line 1681 still says 'that flying POKéMON'. Its reviewer also noted, not verified, that the Cave of Origin grunt's 'One will wake here' can follow the catch.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'make -j4; make check -j4; python3 tests/docs_check.py; a picture of each changed line looked at' (it was '-').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, the orchestrator: assignee set to 'coder-4' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-4: built on t/TXT-043 as 1c27f875, wording only; the owner's yes to the words is still needed. Sootopolis: 'flew down' to 'came down', 'that flying POKéMON here?' to 'that third POKéMON here?'. Lilycove: 'see a DRAGON-type POKéMON flying way up in the sky.' to 'see a very rare POKéMON on our way here.'. Pacifidlog House 4: 'flying high above HOENN.' to 'roaming all over HOENN.', 'Is it flying around' to 'Is it roaming around', 'A sky POKéMON!' twice to 'A rare POKéMON!'. make -j4 passed; make check -j4 exit 0; docs_check clean; no width test covers these lines; a sheet of all changed boxes was looked at by the builder. Not run: smoke, the story check. Outside the three files, unchanged: FortreeCity scripts.inc lines 96 to 97, match_call.inc lines 2316 and 2330, MtPyre_Summit scripts.inc lines 633 to 638, event_scripts.s line 1117.
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer-5' (it was '-').
- 2026-12-31, inspector: A sheet of all six changed boxes looked at by an inspector that built nothing: each matches the new words, nothing runs out of its box, touches an edge or is cut, no raw placeholder.
- 2026-12-31, code-reviewer-5: verdict accept for commit 1c27f87567239670080c5771f8fad91d611f091a: accept, no must-fix and no should-fix. The old lines were false for Zamazenta, Zarude and Diancie; the new ones fit them and Rayquaza; 'came down' matches the scene for every type. Changed lines are 34 characters or fewer, no new scroll, labels and control codes intact. The Lilycove and Pacifidlog lines are hints one can hear at any time and point at nothing definite, as before. For the landing the owner's yes to the words is still needed. Outside the ticket, the same fault: FortreeCity scripts.inc lines 96 to 97, match_call.inc lines 2316 and 2330, MtPyre_Summit scripts.inc lines 635 to 638, and event_scripts.s line 1117 as SkyPillar_Top uses it.
- 2026-12-31, orchestrator: testing to review. the reviewer accepted 1c27f875; it waits for the owner's yes to the words and for QA
- 2026-12-31, orchestrator: The owner's yes to the new words, Dec 31, 2026: 'TXT-043 has my approval', in answer to the five changed lines shown with old and new words ('came down', 'that third POKéMON', 'a very rare POKéMON on our way here', 'roaming', 'A rare POKéMON!').
- 2027-01-01, qa-release: verdict ready for commit 5d3430c91a0303080e16f25e7802a43552a73856: ready, in a checkout of its own at the batch's commit 5d3430c9 (on dev d09b3cd7): build ok; make check 5835 passed, 0 failed, 18 known failing, 18 assumptions failed, 393 to do; docs_check and tools_check clean; smoke 55 of 55; the lab's scene of the story check for Fire and Water 2 of 2. Not run: the whole story check, which is the landing's. The report of the batch's QA holds each ticket's own points.
- 2027-01-01, orchestrator: QA's note: this ticket has no unit test of its own; its lines were read and measured (widest 183 of 208 px).
- 2027-01-01, the orchestrator: review to complete. On dev with the tenth landing (Jan 1, 2027): accepted by its reviewer, found ready by QA, every check of the push gate passed at 07fefe21.
