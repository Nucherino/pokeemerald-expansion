---
id: TLS-083
team: tools
owner_team: engineering
title: Two battles back to back are booked as one: the first one's end is missed, so a loss to the second may be booked wrongly
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: coder, Dec 27 (TLS-079)
evidence: books.poll misses the end of the first of two back-to-back battles; battles.csv merges them (seen while testing a catch followed by a battle)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 38608
---

## What


## Proposed change


## Log
- coder, Dec 28: cause: the books were written only by `poll`, at the end of a tool (and of each `battle`). Of two battles with no `poll` between, the first's record stayed open and took the second's end and outcome; a battle over in one turn had no `poll` while it was on and got no row at all. Now `books.book` opens and writes the record, and `screen.advance` calls it where a battle waits for a choice and where the map comes back. `check_next_battle` fails on the old books on both (no row for the one-turn battle; the catch before another battle never booked). Round 4 (126 games, replies against `battles.csv`): 8,788 of 37,735 trainer battles that `auto` told of have no row, 8,248 of them one-turn. Boss tries: 4 mandatory wins are missing, booked inside a wild battle's row (MAY Route 110 in dark-average-0-r4f and ghost-average-1-r4e, MAY Ever Grande in fighting-average-1-r4e, SHELLY Seafloor Cavern in ice-average-1-r4e); a lost try or a rematch merged the same way can't be told from the file. So round 4's boss results stand but for these, while its "wild/trainers before" columns and teams_r4's trainer-battle counts are low. The walkover after five losses now applies before the first turn, not after it.
  Checks at the branch's head, all passed: check_play whole, check_server, check_harness, smoke (55/55), check_sets, docs_check.
