# The orchestrator, the audit of Dec 31: the picture of the rounds after the owner's answers of Dec 31, and follow-ups that reviewers and builders passed on

## The picture of the rounds shows the cycle, an idea round and what each team reads from a play test
team: docs
owner_team: documentation
priority: normal
size: small
seen: 1
needs_owner: no
evidence: `docs/team-setup.html`, its head ("As round 4 ran it") and its band "Reading the round" ("One per team"; an interviewer that asks "about bosses, team and fun"); the owner's request of Dec 31, 04:12 UTC, for the updated diagram, and their four answers of 04:18 UTC (the audit's ledger, rows O91 to O95)
paths: docs/team-setup.html, docs/team-setup.png, docs/README.md
tests: python3 tests/docs_check.py

### What
The one picture of how the play testers and the teams fit together shows round 4 as it ran. Since then the
owner set the order of rounds (an idea round, their picks, a build, the simulator, a play test, each team
reading its part), grouped the teams under four leads, chose eight topics for the interviewer and asked that a
play test be read team by team. The owner asked for the updated picture on Dec 31 and was shown it in the chat.

### Expected outcome
One picture, readable on a phone, that shows the cycle, an idea round and a play test from the inside, what
each team gets from a play test and what play cannot show it, and how a change is built.

### Proposed change
`docs/team-setup.html` is redrawn and `docs/team-setup.png` taken again with the command in
`docs/WORKFLOWS.md`. Its row in `docs/README.md` says what it shows now. It is committed only when the two
scripts it shows (the interviewer's topics, the round sorted by team) are merged, so that it is true on its
day; what the owner approved for the next session is marked as such.

### Accepted when
- An inspector has looked at the picture: nothing is cut off, runs over its box or cannot be read at the
  phone's width.
- A reviewer has compared every statement of the picture with the repository at its commit (the teams and
  their leads, the seats' model families in `agents/config/models.yaml`, the steps of a proposal round, the
  eight topics, the owner's four answers as the ledger holds them).
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## The simulator's guide of level shifts says what the script rewrites
team: tools
owner_team: balance
priority: low
size: small
seen: 1
needs_owner: no
evidence: `agents/sim/rival_shift.py`, the first line of its docstring ("Set the rival's, Wally's and the League's level shifts"), against `agents/sim/README.md`, the row of `rival_shift.py` ("rewrite the League's level shifts, not the rival's or Wally's"); found by the reviewer of DOC-024 on Dec 31
paths: agents/sim/rival_shift.py
tests: python3 agents/sim/check_sets.py

### What
The script's own first line says it sets the rival's, Wally's and the League's shifts; the simulator's guide
and the commands document say it rewrites the League's only. One of the two is out of date. The file belongs
to the simulator; the audit of Dec 30 and 31 changed none of its files.

### Expected outcome
The script's first line and the guides say the same, and it is what the code does.

### Proposed change
Read what the script rewrites, correct the docstring (or the guides, if they are the ones that are wrong),
together with the next change of the simulator that moves its fingerprint anyway (the owner's choice of Dec
30 for such changes).

### Accepted when
- The docstring, the guide's row and the commands document agree with what the code rewrites; a reviewer has
  read the code path that writes.

## The row of checks for a balance change no longer says to delete a results file
team: docs
owner_team: documentation
priority: low
size: small
seen: 1
needs_owner: no
evidence: `docs/WORKFLOWS.md`, "Which checks for which change", the row "teams, moves, stats, levels" ("delete `agents/results/sim.csv`"), against "Balance" of the same document (a job writes into its own folder; `sim.csv` and `summary.csv` are written by no job); found by the reviewer of DOC-024 on Dec 31
paths: docs/WORKFLOWS.md
tests: python3 tests/docs_check.py

### What
The table of checks tells whoever changes a team, a move, a stat or a level to delete
`agents/results/sim.csv`. Since the owner's rule of Dec 30 every simulation is a job that writes into its own
folder, and stored results are held to their bytes by the evidence check: the instruction is out of date and
asks for something the check would fault.

### Expected outcome
The row names what is done today after a balance change: the sets check and a simulator job for the fights
touched.

### Proposed change
Rewrite the row's last part after "Balance" of the same document. No other row changes.

### Accepted when
- The row names only commands and files that exist and agrees with "Balance"; `python3 tests/docs_check.py`
  finds 0 missing paths and 0 stale commands.

## One table of every map, and a map drawn as a picture
team: tools
owner_team: art
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: `agents/teams/maps.md` ("No script puts them in one table yet, and none draws a map as a picture: neither is built"); `agents/saved_runs/*/status.json` holds the places each game entered (125 for one full game of round 4)
paths: agents/orchestrator/map_table.py, agents/orchestrator/tests/test_map_table.py, agents/teams/maps.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_map_table

### What
The Maps team has no inventory to audit: a map's size, its connections, doors, people, signs and wild lists
live in a folder a map under `app/data/maps/`, and nothing puts them side by side. And nobody can look at a
map without a player having walked it: pictures of places exist only on the machine that played.

### Expected outcome
The Maps team starts an audit from one table of every map and from a picture of any map it asks for, made by
scripts that cost no tokens and change nothing under `app/`.

### Proposed change
A script that reads `app/data/maps/` and writes one table (a row a map: its group, size, connections, doors,
people, signs, whether a wild list names it, and how many games of a named round entered it). A second step,
its own ticket if it proves large: a map drawn as a picture from its layout and tilesets, or, where that is
out of reach, taken in the emulator from a saved game by a script.

### Accepted when
- The table's count of maps is the count of `app/data/maps/map_groups.json`; five rows checked by hand
  against the maps' own files agree.
- Nothing under `app/` is written; `git status --short` shows nothing new after a run.

## A check of a round's source list and rights list
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: `agents/teams/research.md` (the columns of `sources.csv` and `rights.csv`; "No file of a piece enters the repository before its row says yes to all three"): the rule is held by nobody but the reader
paths: agents/orchestrator/research_check.py, agents/orchestrator/tests/test_research_check.py, agents/teams/research.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_research_check

### What
A proposal round keeps a list of its sources and a list of rights for art from outside. Their columns and
their rule (no piece enters before its row says yes three times) are written in the research guide, and no
script checks either: a proposal can cite a source that has no row, and a row can lack its day or its link.

### Expected outcome
Before proposals are filed, one command says whether every source a proposal cites has a complete row and
whether any piece named for use lacks a yes.

### Proposed change
A script that reads a round's working folder: the two lists against the guide's columns and allowed words,
and every proposals file's citations against the source list. It only reads and ends with 1 on a fault.

### Accepted when
- On a made-up round: a missing column, a row without its day, a cited source without a row and a piece
  named for use whose row does not say yes three times are each named; a clean round ends with 0.
