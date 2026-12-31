---
id: TXT-043
team: text
owner_team: player-experience
title: Three more lines call the type's legendary a flying or a Dragon-type Pokémon
status: implementing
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
reviewer: -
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
