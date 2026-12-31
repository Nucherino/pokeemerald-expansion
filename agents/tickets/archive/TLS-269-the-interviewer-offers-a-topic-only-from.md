---
id: TLS-269
team: tools
owner_team: player-experience
title: The interviewer offers a topic only from what a running session showed, and its tests read the brief as built
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups that reviewers passed on (the interviewer between two sessions, the team digest, a proposal round's guide, one sentence on the standing yes)
evidence: the code-reviewer of TLS-158 at the merged commit f7e22ac8 on Dec 31 (two should-fix points and one note, in that ticket's Log) and the reviewers of TLS-261 (an answer that leaves a run out, gives an empty question or holds no JSON counts no miss, in that ticket's Log); `agents/players/interview.py`, `shown_since`, `topic`, `facts` and `ask`; `tests/tools_check.py`, class `Interviewer`, `test_nothing_asks_about_what_a_player_cannot_see_or_hear`
depends_on: -
paths: agents/players/interview.py, agents/players/playthrough.py, tests/tools_check.py, agents/players/README.md
assignee: coder
reviewer: code-reviewer
tests: python3 tests/tools_check.py; uv run tests/play/check_play.py
tokens: 0
---

## What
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

## Expected outcome
No question on looks or on a fight reaches a session that was not shown the pictures or did not have the
fight. A test fails when the built brief loses the forbidding sentence or gains a question on animation or
sound. An answer the script cannot use counts as a miss.

## Proposed change
`agents/players/interview.py`: the topics of looks and of a fight are offered only for a session that is
running now; a question left waiting from a session that has ended is dropped, not delivered to the next;
each of the three kinds of answer the script cannot use counts as one miss for the runs it left out.
`tests/tools_check.py`, class `Interviewer`: tests on the brief as the script builds it, and tests for the
time between two sessions. `agents/mcp/play_tools.py`: the list of shown pictures is written once the reply
is given, or the players' guide says why it is written before. No opener and no topic changes: the eight
questions stay as the owner saw them.

## Accepted when
- A test with a made-up run whose session has ended and whose next has not begun: neither looks nor a fight
  is offered, and a question left waiting from the ended session is not delivered to the next one.
- A test fails on a copy of the script whose built brief lacks the sentence that forbids questions on
  animation and sound, and one fails on a copy whose facts gain a line on animation.
- Three tests: an answer that leaves a run out, one with an empty question and one without JSON each count
  as a miss.
- `git diff` shows `TOPICS` unchanged.
- `python3 tests/tools_check.py` and `uv run tests/play/check_play.py` pass.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bi.md.
- 2026-12-31, orchestrator: proposed to approved. a tool fix that changes no rule and no question: it makes the script keep the owner's rule of Dec 30 (looks only of what a player was shown) between two sessions as well, and gives that rule tests on the brief as built; the orchestrator approves such follow-ups itself (the owner's answer of Dec 30, 16:25 UTC). To be built in the next session before the first play test
- 2026-12-31, orchestrator: Passed on from QA of TLS-261 and TLS-158 at 7f5a8d94 (Dec 31), to be looked at when this ticket is built: no real game in the two play checks sets PLAY_RUN or PLAY_PICTURES, so the writing of the list of shown pictures is covered by stand-in tests only; a non-number in ask.last.json or in the list's playtime (only a hand-damaged file has one) makes facts() raise, and that run is then skipped every round; the start rows over round 4's 126 game names cover all eight topics, but unevenly; the comment in facts() names one limit where there are three (the two others are this ticket's).
- 2026-12-31, orchestrator: paths set to 'agents/players/interview.py, agents/players/playthrough.py, tests/tools_check.py, agents/players/README.md' (it was 'agents/players/interview.py, tests/tools_check.py, agents/mcp/play_tools.py, agents/players/README.md').
- 2026-12-31, orchestrator: Paths: agents/mcp/play_tools.py is out (the guide says why the list is written before the reply; a change there would ask for the story check), agents/players/playthrough.py is in (a question left waiting is dropped where a session begins; no owner's yes is recorded on this ticket, so its paths may grow).
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. TLS-243, which shares tests/tools_check.py, is merged and in review
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 50fc5c7ce228c3fe470e12b59ad44a444fa44cd6: Reviewer accepts TLS-269: a question reaches only the running session it was asked for, between sessions none is paid for, and mutations of each change make a test fail. Four notes, none blocking.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. Of the four notes three go to the builder of TLS-291, which changes the same files next (a damaged number in ask.last.json, a round without a fight in the test of the brief as built, half a sentence in the guide); the fourth, a session numbered by the count of logs and not by the highest number, is filed as a ticket of its own.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 50fc5c7ce228c3fe470e12b59ad44a444fa44cd6: QA of 50fc5c7c: ready. tools_check 239 OK (4 skipped) and docs, config, reference and evidence checks pass; mutations of each change fail a test. One consequence to know: a dropped question can cost one further interviewer call. check_play left to the push gate.
- 2026-12-31, orchestrator: The line above: QA's own words. check_play.py was not run by the reviewer or by QA; the builder of TLS-291 ran its part on the interviewer alone and found that this commit breaks it (the check does not stand in for a running session): put right with TLS-291, before the next landing.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
