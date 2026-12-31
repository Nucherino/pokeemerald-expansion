---
id: TLS-282
team: tools
owner_team: player-experience
title: The interviewer and the boss table do not take a team's answer for a player's review
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: what the review of TLS-263 found beside it
evidence: the review of TLS-263 (Dec 31), with made-up lines: `agents/players/interview.py` takes the last `(review)` line of `bugs.md` for "the player's last review", and since TLS-263 the last one after a Badge is the answer to a team's question; `agents/players/bosses.py`, `scores()`, counts a score that such an answer happens to hold as a second score for that Badge
depends_on: -
paths: agents/players/interview.py, agents/players/bosses.py, agents/orchestrator/tests/test_bug_lines.py
assignee: coder
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests -p test_bug_lines.py
tokens: 0
---

## What
Since TLS-263 a player answers one question more at each Badge, for the Story, Text or Maps team, and files the
answer as a review that names its team: `(review) [story] ...`. Two scripts read every `(review)` line as the
player's opinion with a score. The interviewer is then told the team's answer in place of the player's last review,
and the boss table counts a score written inside such an answer.

## Expected outcome
Both read only the reviews that name no team, as before TLS-263.

## Proposed change
Each of the two leaves out a `(review)` line whose text begins with a team's word in square brackets. No other line
is read differently.

## Accepted when
- A test with made-up lines for each script, failing without its change: a scored review followed by a team's answer
  gives the scored review to the interviewer; a team's answer that begins with 9/10 is not counted by the boss table;
  a plain review is read as before by both.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-b.md.
- 2026-12-31, orchestrator: proposed to approved. a fault that TLS-263 brings into two readers; it changes no rule and no check: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); it lands together with TLS-263
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. a coder starts in a worktree of its own
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 9be4b7dd2fbbf1f25481e85a25db67a7d9bf2295: interview.py no longer loads bosses.py; the two copies agree with each other and with notes.py's words, stored games read as before, and the new tests fail without the change. One comment claims slightly too much.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. The first look (13:09 UTC) asked for two copies in place of an import, because interview.py is guarded and bosses.py is not. The comment has the reviewer's own words since the merge. It lands together with TLS-263.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 9be4b7dd2fbbf1f25481e85a25db67a7d9bf2295: QA at e34db986: interviewer and boss table both leave out a team's answer; each script's test fails without its own change. On the 126 stored games the boss scores and the interviewer's text are the same as with the parent commit's scripts. All checks run passed.
- 2026-12-31, orchestrator: The line above: QA's own words. QA looked at e34db986, where this ticket's files are as at the closing commit (`git diff` between the two: empty).
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
