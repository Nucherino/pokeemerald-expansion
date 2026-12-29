---
id: TXT-005
team: text
owner_team: player-experience
title: The quest log points to LEGENDS, which is off the screen
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 52
found_by: text lead
evidence: 52 games; Victory Road gate; app/src/monotype/mentor.c (QUEST_STORY, QUEST_LEGENDS), quest_log.c ListEntries
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 307593
---

## What
After Badge 8 Next Step says: 'Legends faced: 0 of 3. The entry LEGENDS in this log says where they are.' The entry exists (QUEST_LEGENDS, shown from Badge 8, opened by moving DOWN the list), but the list shows 5 rows in id order and LEGENDS is the 7th id: it is 5th or 6th, so it is often below the last row (6th while the mentor's entry is open). Players also ask which legends count (Kyogre? Rayquaza?) and which are done. Some of the 'cannot find it' is the tools: `state` prints only Next Step, so a player must open START > QUESTS. agents/results/agent_reports.md, 'Lost, and asked for help' (all54).

## Proposed change
Box: the quest log's text panel (app/src/monotype/quest_log.c): wraps itself at 220 px, about 38 characters a line, 4 lines a page, A turns the page. 
1. quest_log.c ListEntries: list QUEST_LEGENDS directly under Next Step (display order only; keep the ids, the 'seen' bits use them).
2. mentor.c, Next Step: replace 'Legends faced: {STR_VAR_2} of 3. The entry LEGENDS in this log says where they are.' with
   'Legends faced: {STR_VAR_2} of 3. Press DOWN for LEGENDS: it says where they wait.'
3. mentor.c, LEGENDS: replace 'Legends faced: {STR_VAR_2} of 6. The LEAGUE asks for three.' with
   'Legends faced: {STR_VAR_2} of 6. Any three will do. Those still waiting:'
The place lines under it stay. Test: with 8 Badges and the mentor's entry open, LEGENDS is in the first five rows.

## Log

- Built: the log lists LEGENDS right under Next Step (`quest_log.c` `QuestAtPlace`; ids unchanged, so the "seen" bits stay).
  Rewards that wait are still listed above both.
- Next Step: "Legends faced: N of 3. Press DOWN for LEGENDS: it says where they wait."
- LEGENDS: "Legends faced: N of 6. Any three will do. Those still waiting:" with the place lines unchanged.
- The players' tool repeats the new Next Step line (`agents/mcp/play/story.py`).
- Check: `story_check.py` `legends_row` (scene q).
- Run for the batch TXT-005 to 011: `make check` (5746 passed of 6184, no FAILED), `smoke.py` 55/55, `story_check.py FIRE WATER GRASS` 3/3 clean, pictures looked at.
