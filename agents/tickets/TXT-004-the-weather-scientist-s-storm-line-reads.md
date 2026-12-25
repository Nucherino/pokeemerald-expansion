---
id: TXT-004
team: text
title: The weather scientist's storm line reads as cut off
status: open
needs_owner: yes
size: small
seen: 8
found_by: players, night 1 (18 fresh games), second half
evidence: app/data/maps/Route119_WeatherInstitute_2F/scripts.inc:309-320; notes of normal, poison, ground, dragon, ghost, fairy
tokens: 95368
---

## What
After the eighth Badge the scientist says 'a drought has been recorded in ROUTE 115. Could that mean, somewhere near ROUTE 115...' and stops (the base game's line). The route is the whole clue, but since the League now asks for three legends, six players waited for a next line, repeated the talk and called it a broken dialogue.

## Proposed change
Add one box to both lines, e.g. 'A cave might have opened there. Go and look!' (owner's yes: dialogue).

## Log

- Night 1 bugs round: script read; the line is complete as written.
- Sketch (branch t/LOOKS2), pictures only: `LOOK_STORM_LINE` in `app/include/monotype_looks2.h`. A (0) today: three boxes,
  ends on 'somewhere near ROUTE 115...'. B (1) one box of two lines: 'Go there! A cave has opened, and the drought lasts
  until you face what's in it.' C (2) one box of three lines (one more press): 'Go there and look for a cave mouth. No
  hurry: the drought stays until you have caught or beaten what's inside.' Each has a rain wording for the sea (DIVE).
  All lines fit the box (widest 214 of 216 px).
- The rule read in the code: `AbnormalWeatherHasExpired` returns FALSE, and `VAR_SHOULD_END_ABNORMAL_WEATHER` is set
  only when the Pokémon in the cave is caught or beaten; running away or losing leaves the storm.
- Pick: C. It is exact ('face' in B could be read as 'see'), and it says there is no timer.
- The real change: both texts in `Route119_WeatherInstitute_2F/scripts.inc` (hand-written today; the dialogue script
  does not rewrite them, moving them into `TEXTS` of `monotype_boss_text.py` is the alternative), `story_check.py -j 4`,
  `docs/STORY.md` item 27 and the hint in `agents/mcp/play/story.py`. That hint still says a storm 'ends after about a
  thousand steps', which is no longer true: fix it in the same change.
