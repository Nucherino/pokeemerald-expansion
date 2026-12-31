---
id: TLS-267
team: tools
owner_team: art
title: One table of every map, and a map drawn as a picture
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: the picture of the rounds after the owner's answers of Dec 31, and follow-ups that reviewers and builders passed on
evidence: `agents/teams/maps.md` ("No script puts them in one table yet, and none draws a map as a picture: neither is built"); `agents/saved_runs/*/status.json` holds the places each game entered (125 for one full game of round 4)
depends_on: -
paths: agents/orchestrator/map_table.py, agents/orchestrator/tests/test_map_table.py, agents/teams/maps.md
assignee: coder
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_map_table
tokens: 0
---

## What
The Maps team has no inventory to audit: a map's size, its connections, doors, people, signs and wild lists
live in a folder a map under `app/data/maps/`, and nothing puts them side by side. And nobody can look at a
map without a player having walked it: pictures of places exist only on the machine that played.

## Expected outcome
The Maps team starts an audit from one table of every map and from a picture of any map it asks for, made by
scripts that cost no tokens and change nothing under `app/`.

## Proposed change
A script that reads `app/data/maps/` and writes one table (a row a map: its group, size, connections, doors,
people, signs, whether a wild list names it, and how many games of a named round entered it). A second step,
its own ticket if it proves large: a map drawn as a picture from its layout and tilesets, or, where that is
out of reach, taken in the emulator from a saved game by a script.

## Accepted when
- The table's count of maps is the count of `app/data/maps/map_groups.json`; five rows checked by hand
  against the maps' own files agree.
- Nothing under `app/` is written; `git status --short` shows nothing new after a run.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bh.md.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: needs_owner is now yes: this ticket is in point 69 of agents/results/audit-dec30/owner-questions-4.md. On Dec 31 two reviewers that had approved none of the audit's follow-ups held them against the owner's rule of Dec 30 (the ledger, O29: a follow-up that brings a new fault of a check, a new guarded file or a new refusal of a tool is asked first). They found that this one changes a check, the push gate or a refusal, or could not rule it out. It is approved only on the owner's recorded yes.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:26 UTC
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built today on the owner's yes, in a worktree of its own
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 6633666dbea4c7bab66edf8640594769ffb324f8: The games column is now described as a floor in the script's opening text, entered's docstring and maps.md, and the merged wild lists are said. Columns matched the sources on all 519 maps; pictures and app/ refusals held.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. The first look (12:56 UTC) had one must-fix: the count of games was described as maps entered, and it misses maps only walked through. The orchestrator typed the reviewer's words in, and at the merge 'a tool call' for 'a step', as the reviewer's last note asks.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 6633666dbea4c7bab66edf8640594769ffb324f8: QA at 5bffbd48: 519 rows match map_groups.json, six rows match their own files, games column matches 126 saved runs, pictures look right, app/ untouched. Should-fix: the people column also counts statues, ships, trucks and boxes.
- 2026-12-31, orchestrator: The line above: QA's own words. Closed on QA's word at 5bffbd48, where the ticket's files are those of its own commit. The should-fix (the people column and the blue squares count statues, ships, boats, trucks and boxes, 21 of 36 in Mossdeep's Gym) becomes a follow-up ticket; the round's checks page says it to the leads.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
