---
id: TXT-004
team: text
owner_team: player-experience
title: The weather scientist's storm line reads as cut off
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 8
found_by: players, night 1 (18 fresh games), second half
evidence: app/data/maps/Route119_WeatherInstitute_2F/scripts.inc:309-320; notes of normal, poison, ground, dragon, ghost, fairy
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 68722
---

## What
After the eighth Badge the scientist says 'a drought has been recorded in ROUTE 115. Could that mean, somewhere near ROUTE 115...' and stops (the base game's line). The route is the whole clue, but since the League now asks for three legends, six players waited for a next line, repeated the talk and called it a broken dialogue.

## Proposed change
Add one box to both lines, e.g. 'A cave might have opened there. Go and look!' (owner's yes: dialogue).

## Log

- Night 1 bugs round: script read; the line is complete as written.
- The owner picked C (the longer box: no hurry, the storm stays until what is inside is caught or beaten).
- Built: the longer box in both storm texts (Route119_WeatherInstitute_2F/scripts.inc, hand-written there). Checked in
  the code: only a caught or beaten legendary sets VAR_SHOULD_END_ABNORMAL_WEATHER (TerraCave_End, MarineCave_End);
  running leaves it, losing whites out, and AbnormalWeatherHasExpired is always FALSE. story_check.py, scene p, asks
  for a land and a sea storm; both steps fail without the box. STORY.md and the hint in play/story.py say the same.
