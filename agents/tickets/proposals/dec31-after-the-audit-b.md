# The orchestrator, Dec 31, after the audit's end: what the review of TLS-263 found beside it

## The interviewer and the boss table do not take a team's answer for a player's review
team: tools
owner_team: player-experience
priority: high
size: small
seen: 1
needs_owner: no
evidence: the review of TLS-263 (Dec 31), with made-up lines: `agents/players/interview.py` takes the last `(review)` line of `bugs.md` for "the player's last review", and since TLS-263 the last one after a Badge is the answer to a team's question; `agents/players/bosses.py`, `scores()`, counts a score that such an answer happens to hold as a second score for that Badge
paths: agents/players/interview.py, agents/players/bosses.py, agents/orchestrator/tests/test_bug_lines.py
tests: python3 -m unittest discover -s agents/orchestrator/tests -p test_bug_lines.py

### What
Since TLS-263 a player answers one question more at each Badge, for the Story, Text or Maps team, and files the
answer as a review that names its team: `(review) [story] ...`. Two scripts read every `(review)` line as the
player's opinion with a score. The interviewer is then told the team's answer in place of the player's last review,
and the boss table counts a score written inside such an answer.

### Expected outcome
Both read only the reviews that name no team, as before TLS-263.

### Proposed change
Each of the two leaves out a `(review)` line whose text begins with a team's word in square brackets. No other line
is read differently.

### Accepted when
- A test with made-up lines for each script, failing without its change: a scored review followed by a team's answer
  gives the scored review to the interviewer; a team's answer that begins with 9/10 is not counted by the boss table;
  a plain review is read as before by both.
