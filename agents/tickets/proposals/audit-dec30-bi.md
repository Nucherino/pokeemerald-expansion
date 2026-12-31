# The orchestrator, the audit of Dec 31: the last follow-ups that reviewers passed on (the interviewer between two sessions, the team digest, a proposal round's guide, one sentence on the standing yes)

## The interviewer offers a topic only from what a running session showed, and its tests read the brief as built
team: tools
owner_team: player-experience
priority: high
size: small
seen: 1
needs_owner: no
evidence: the code-reviewer of TLS-158 at the merged commit f7e22ac8 on Dec 31 (two should-fix points and one note, in that ticket's Log) and the reviewers of TLS-261 (an answer that leaves a run out, gives an empty question or holds no JSON counts no miss, in that ticket's Log); `agents/players/interview.py`, `shown_since`, `topic`, `facts` and `ask`; `tests/tools_check.py`, class `Interviewer`, `test_nothing_asks_about_what_a_player_cannot_see_or_hear`
paths: agents/players/interview.py, tests/tools_check.py, agents/mcp/play_tools.py, agents/players/README.md
tests: python3 tests/tools_check.py; uv run tests/play/check_play.py

### What
The owner ruled on Dec 30 that a question about looks is asked only of what a player was shown as a picture.
The script keeps that rule while a session runs. Between two sessions of one run it does not: after a session
has ended and before the run's next one starts, the script still offers the topic of looks (and of a fight)
from the ended session's pictures, and the question then waits for the next session, which was shown none of
them. The test that guards "nothing asks about what a player cannot see or hear" reads the script's fixed
texts, not the brief the script builds for a run, so no test fails when the sentence that forbids questions
on animation and sound is taken out of the built brief or when the facts given to the interviewer gain a line
on animation. Two smaller things: the list of shown pictures is written before the reply has reached the
player; an answer of the interviewer that leaves a run out, gives it an empty question or holds no JSON counts
no miss, so that run is asked the same topic again at the next round. This is to be built before the first
play test of the cycle.

### Expected outcome
No question on looks or on a fight reaches a session that was not shown the pictures or did not have the
fight. A test fails when the built brief loses the forbidding sentence or gains a question on animation or
sound. An answer the script cannot use counts as a miss.

### Proposed change
`agents/players/interview.py`: the topics of looks and of a fight are offered only for a session that is
running now; a question left waiting from a session that has ended is dropped, not delivered to the next;
each of the three kinds of answer the script cannot use counts as one miss for the runs it left out.
`tests/tools_check.py`, class `Interviewer`: tests on the brief as the script builds it, and tests for the
time between two sessions. `agents/mcp/play_tools.py`: the list of shown pictures is written once the reply
is given, or the players' guide says why it is written before. No opener and no topic changes: the eight
questions stay as the owner saw them.

### Accepted when
- A test with a made-up run whose session has ended and whose next has not begun: neither looks nor a fight
  is offered, and a question left waiting from the ended session is not delivered to the next one.
- A test fails on a copy of the script whose built brief lacks the sentence that forbids questions on
  animation and sound, and one fails on a copy whose facts gain a line on animation.
- Three tests: an answer that leaves a run out, one with an empty question and one without JSON each count
  as a miss.
- `git diff` shows `TOPICS` unchanged.
- `python3 tests/tools_check.py` and `uv run tests/play/check_play.py` pass.

## The team digest refuses a linked output file and reads a damaged game file as damaged
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: the reviewers of TLS-262 on Dec 31 (that ticket's Log, the orchestrator's line after the second look, and the look at the merged commit 8a2b1206); `agents/orchestrator/team_digest.py`, `MAPS_WORDS`, the screen row "the quest log (START, QUESTS)" with the pattern `quest`, and the lines that write `teams.json`
paths: agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py
tests: python3 -m unittest discover -s agents/orchestrator/tests -p "test_team_digest.py"

### What
Six small faults of the script that sorts a play round by team, none of them met in round 4's stored games.
With `--out FOLDER` the script refuses a folder among the stored results, but a `teams.json` in another
folder that is a hard link to a stored file is written through, so a stored result could change. A game's
`status.json` whose list of places is a single string is read letter by letter. The screen "the quest log"
is found by the letters `quest`, which also match "question". The script ends with an error when its output
is piped into a command that stops reading early. Two phrases of the maps' words ("way through", "ladder")
match reports that are not about a place. The test of the maps' words does not hold each phrase.

### Expected outcome
The script cannot write through a link into the stored results, says so when a game's file is not in the
form it reads, and counts neither "question" as the quest log nor an unrelated report as a place.

### Proposed change
`team_digest.py` refuses an output file that is a link (hard or symbolic) or has more than one name; treats
a `status.json` whose places are not a list as a file not read (counted under "lines and files not read");
matches the quest log by whole words; ends quietly when its reader stops; the two noisy phrases are taken
out or narrowed. One test for each in `test_team_digest.py`, and the test of the maps' words names every
phrase.

### Accepted when
- A test with a `teams.json` that is a hard link to a file in a made-up stored folder: the script refuses and
  the file is unchanged.
- A test with a `status.json` whose places are one string: the game is counted as not read, no place of one
  letter appears.
- A test: a report that says "question" is not counted for the quest log.
- The script piped into `head -1` ends without an error.
- On round 4 (`python3 agents/orchestrator/team_digest.py r4`) the first line still reads 126 games and
  "lines and files not read: 0"; the ticket's Log names every count that changed and why.

## The guide of a proposal round says what the orchestrator does when a step did not finish
team: docs
owner_team: documentation
priority: normal
size: small
seen: 1
needs_owner: no
evidence: `agents/orchestrator/workflows/README.md`, the list of what each step returns (`done`, `not_known`, `not_reached`, `could_not_read`), against `agents/teams/README.md`, "A proposal round": neither says what the orchestrator does with a step that returns `done: false` or names something under `not_reached`; found when TLS-258 was reviewed on Dec 31
paths: agents/orchestrator/workflows/README.md, agents/teams/README.md
tests: python3 tests/docs_check.py

### What
Each step of a proposal round reports whether it finished and what it did not reach. The guide lists those
fields and stops there. An orchestrator that starts its first round has no rule for a step that did not
finish: run it again, run only the part not reached, or go on and say so.

### Expected outcome
The guide says, for each of the three steps (audit, research, proposals), what the orchestrator does with
`done: false`, with a list under `not_reached` or `not_known`, and with a source under `could_not_read`,
and where it is recorded.

### Proposed change
One short table in `agents/orchestrator/workflows/README.md`, and one sentence in "A proposal round" of the
teams' guide that points to it. The rule follows what the repository already asks elsewhere: a part not
reached is named in the round's report and never counted as covered; a second run of a step is the
orchestrator's choice and its cost goes into the round's row.

### Accepted when
- The table names every field of the three steps that can say "not finished" (`grep -n "not_reached\|not_known\|could_not_read\|done" agents/orchestrator/workflows/proposal-round.js` lists them).
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## What becomes of a proposal that its review rejected or QA found not ready
team: docs
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: `agents/teams/README.md`, "A proposal round": proposals reach the owner reviewed and checked, and no sentence says what happens to one the reviewer rejected or QA found not ready (dropped, sent back to its lead, or shown to the owner with the reasons); `agents/orchestrator/workflows/README.md` is silent too; found when TLS-258 was reviewed on Dec 31
paths: agents/teams/README.md, agents/orchestrator/workflows/README.md, agents/orchestrator/workflows/proposal-round.js
tests: python3 tests/docs_check.py; python3 tests/tools_check.py

### What
In a proposal round a reviewer and QA read every proposal before the owner sees it. The guide does not say
what becomes of one they turn down. Without a rule the owner cannot know whether an idea they never saw was
weak or was only written badly. It is the owner's choice, because it decides which ideas reach them.

### Expected outcome
One rule, written in the teams' guide and followed by the round's script: what happens to a turned-down
proposal, and where the owner can see it.

### Proposed change
The owner picks one: (1) the usual practice: a turned-down proposal goes back to its lead once with the
reasons, and one turned down a second time is listed for the owner as "turned down, with the reasons" and
not filed; (2) the best fit here: no second try; it is listed for the owner in the round's report with the
reviewer's reasons and not filed, and the owner may ask for it; (3) it is dropped and only counted. The
guide and the round's script then say and do that.

### Accepted when
- The owner's answer is recorded on this ticket, dated.
- "A proposal round" in the teams' guide and the script's guide say the rule in one sentence each, and the
  script's result names each turned-down proposal with its reasons (or its count, under option 3).
- `python3 tests/docs_check.py` and `python3 tests/tools_check.py` pass.

## The commands document says that a yes for one job also serves once the standing yes is over
team: docs
owner_team: documentation
priority: low
size: small
seen: 1
needs_owner: no
evidence: `docs/WORKFLOWS.md`, "Balance": "a later job needs a new dated yes, which the owner gives by renewing the standing one"; the third reviewer of DOC-040 at 7804da21 on Dec 31: the sentence reads as the only way, and a yes for one job would serve as well
paths: docs/WORKFLOWS.md
tests: python3 tests/docs_check.py

### What
The paragraph on the standing yes for simulator jobs says how a job is approved after its last day, and
names only one of the two ways the owner has.

### Expected outcome
A reader knows that after the last day a job needs a new dated yes, which is either a renewed standing yes
or a yes for that one job.

### Proposed change
The sentence in "Balance" names both.

### Accepted when
- The sentence names both ways, and nothing else in the paragraph changes.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.
