---
id: TLS-062
team: tools
owner_team: engineering
title: Small faults of the players' tools from round 2: catch with no name takes any type, braille signs print as garbage, dropped or doubled battle lines
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 12
found_by: bugs-lead
evidence: reports of r2x54: catch with no name takes the nearest wild of any type (bug-0, bug-2, psychic-0); braille signs print as garbage (grass-2, poison-0, poison-1); battle lines dropped (ghost-2 6:12; electric-0 about 2:00: 'badly poisoned' with no source shown) or repeated on move learning (dark-1 1:48); a route Littleroot to Mauville gives up (dark-2 3:38); the naming screen filled with A's (fighting-2); look does not show the Wailmer at Lilycove (fire-2 6:47); catch knocks the target out before a Ball (dragon-1, dragon-2, fire-1, grass-0, grass-1, poison-2, psychic-1, psychic-2: see TLS-029 and TLS-057).
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 40000
---

## What


## Proposed change


## Log

2026-12-26, builder, branch t/TLS-061. Lab games were copies (`-lab`) of the r2x54 runs.

- `catch` with no name: fixed. With no battle on it walks only into a wild one of the run's type in view (one not owned
  first), else says who is in view. The LAIRON and WINGULL reports were this too: the battle on the picture was over.
- Braille signs: fixed; "(In braille) GO UP HERE." (poison-average-0 bug-13, at the sign).
- "Learned X over Y" twice (dark-average-1 bug-3, TM25): fixed. The DOWNs went before the summary screen took any,
  so `forget` could miss and the question came twice; the line also came again on a later trip.
- Littleroot to Mauville (dark-average-2): fixed. Reproduced; `go` stepped on Littleroot's triggers as if they were a
  Gym's floor switches, 60 legs, and never tried Mr. Briney. Switches are tried indoors only now.
- Naming screen full of A's: the reply now says it is the naming screen and how to leave it with the old name.
- WAILMER at Lilycove: they are map tiles, not a sprite, and `look` drew sea. Tiles `maps.SHUT` closes are X, named.
- `catch` knocks out: partly fixed. Most of the eight reports have no "knocked it out" reply (older code, or the
  player's own `battle`). r2x54 has 11 such replies; Payback, Revenge and Venoshock are doubled by the fight and are
  never the weakening hit now. The other eight moves hit harder than worked out (Ability, item, critical hit,
  weather): `damage` still doesn't see those, and the reply says so when it happens.
- A dropped battle line (ghost-average-2): not reproduced. Two set-up battles there (foe faster and slower, immune
  type) read both lines whole.
- "Badly poisoned" with no source (electric-average-0, May's rematch): not reproduced, nothing changed.
- Seen in the lab, not changed: right after CONTINUE the first walk can read a leftover "BADGES" as a line, which
  stops a `go(fight=false)`.
- Each fix has an assertion in check_tools or check_weaken (check_play.py).
- Checks on the branch: check_play.py (whole, exit 0, first run), check_server.py, check_harness.py, docs_check.py all passed.
- coder, Dec 27: the three leftovers.
  - The dropped battle line: found. ghost-average-2's reply held exactly six boxes; a reply kept the last six, so the
    foe's "used ..." fell off the front. A reply with battle lines now keeps 16.
  - "Badly poisoned" with no source: Emolga brought it out of an earlier fight that `auto` told in one line. That line,
    and the count of wild battles, now end with "Status now: EMOLGA badly poisoned."
  - "BADGES" after CONTINUE (the menu's label, still in the text's buffer) is no line any more.
  - `catch` knocking out from an Ability, item, critical hit or weather: not changed. The estimate can't see them without
    the game's own damage routine; the reply says it when it happens.
  - Checks: parts in check_replies (the eight-line turn, BADGES) and check_faint (the status).
- coder, Dec 27: on branch t/TLS-tools: check_play.py whole, twice in a row, both exit 0; check_server.py, check_harness.py, smoke.py (55/55) and docs_check.py passed.
