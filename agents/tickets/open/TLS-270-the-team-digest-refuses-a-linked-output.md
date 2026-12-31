---
id: TLS-270
team: tools
owner_team: engineering
title: The team digest refuses a linked output file and reads a damaged game file as damaged
status: proposed
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups that reviewers passed on (the interviewer between two sessions, the team digest, a proposal round's guide, one sentence on the standing yes)
evidence: the reviewers of TLS-262 on Dec 31 (that ticket's Log, the orchestrator's line after the second look, and the look at the merged commit 8a2b1206); `agents/orchestrator/team_digest.py`, `MAPS_WORDS`, the screen row "the quest log (START, QUESTS)" with the pattern `quest`, and the lines that write `teams.json`
depends_on: -
paths: agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py
assignee: -
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests -p "test_team_digest.py"
tokens: 0
---

## What
Six small faults of the script that sorts a play round by team, none of them met in round 4's stored games.
With `--out FOLDER` the script refuses a folder among the stored results, but a `teams.json` in another
folder that is a hard link to a stored file is written through, so a stored result could change. A game's
`status.json` whose list of places is a single string is read letter by letter. The screen "the quest log"
is found by the letters `quest`, which also match "question". The script ends with an error when its output
is piped into a command that stops reading early. Two phrases of the maps' words ("way through", "ladder")
match reports that are not about a place. The test of the maps' words does not hold each phrase.

## Expected outcome
The script cannot write through a link into the stored results, says so when a game's file is not in the
form it reads, and counts neither "question" as the quest log nor an unrelated report as a place.

## Proposed change
`team_digest.py` refuses an output file that is a link (hard or symbolic) or has more than one name; treats
a `status.json` whose places are not a list as a file not read (counted under "lines and files not read");
matches the quest log by whole words; ends quietly when its reader stops; the two noisy phrases are taken
out or narrowed. One test for each in `test_team_digest.py`, and the test of the maps' words names every
phrase.

## Accepted when
- A test with a `teams.json` that is a hard link to a file in a made-up stored folder: the script refuses and
  the file is unchanged.
- A test with a `status.json` whose places are one string: the game is counted as not read, no place of one
  letter appears.
- A test: a report that says "question" is not counted for the quest log.
- The script piped into `head -1` ends without an error.
- On round 4 (`python3 agents/orchestrator/team_digest.py r4`) the first line still reads 126 games and
  "lines and files not read: 0"; the ticket's Log names every count that changed and why.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bi.md.
