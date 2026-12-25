---
id: TXT-003
team: text
title: Norman before four Badges does not say to come back with four
status: open
needs_owner: yes
size: small
seen: 4
found_by: players, night 1 (18 fresh games)
evidence: app/data/maps/PetalburgCity_Gym/scripts.inc:306-316 and 1260-1264; app/src/monotype/data/boss_text.h:237 (LINE_NORMAN_WAIT); notes of grass, psychic, rock, fighting
tokens: 91142
---

## What
With two or three Badges, Norman says 'you have gotten stronger, I can tell by the number of BADGES' (the base game's line) and then the hack's line about one type's weak points. Nothing says he will only battle at four Badges, so four players read the Gym as broken or a dead end and tried its shut doors.

## Proposed change
Add one box after his line, e.g. 'DAD: Come back when you have four BADGES. Then we will battle.' (owner's yes: story text).

## Log

- Night 1 bugs round: filed from the notes; script read.
- Two wordings for the owner, built and pictured, not merged (`LOOK_NORMAN_FOUR` in app/include/monotype_looks.h; 0 is
  today): one more box after his type line with one to three Badges (with none, the base game's line already says
  four). 1: "DAD: Come back when you have four BADGES. Then we will battle." 2: "DAD: Those doors open at four BADGES.
  I'll battle you then." Lines in dev_scripts/monotype_boss_text.py.
- Pick: 2. It also answers the players who tried the shut doors.
- Cost for real: small. Keep one line in the generator and its `typeline` in the Gym script, drop the switch and the
  other line, add the check to tests/play/story_check.py and a sentence to STORY.md.
