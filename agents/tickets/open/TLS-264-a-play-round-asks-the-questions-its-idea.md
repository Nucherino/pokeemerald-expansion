---
id: TLS-264
team: tools
owner_team: player-experience
title: A play round asks the questions its idea round left open
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: today. Your next session can then use it from its first ideas on. [The option the owner chose, as it was put to them on Dec 31; answered at 12:24 UTC.]
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: play tests that feed the Story and Art teams, after the owner's request of Dec 31 (what round 4's stored games hold, counted)
evidence: `agents/orchestrator/workflows/proposal-round.js` (a proposal's form has no place for what only play can answer); `agents/players/interview.py` (its topics are the same for every round)
depends_on: -
paths: agents/orchestrator/workflows/proposal-round.js, agents/orchestrator/workflows/README.md, agents/players/interview.py, tests/tools_check.py
assignee: coder
reviewer: code-reviewer
tests: python3 tests/tools_check.py
tokens: 0
---

## What
An idea round ends with proposals. Some of them rest on a guess that only players can test ("do players
understand why they are sent to Mt. Pyre"). Nothing carries such a question from the idea round to the next
play round: the interviewer's topics are the same for every round.

## Expected outcome
A proposal can name the one question a play round should answer about it; the next round's interviewer asks
it under its topic; the answers come back to the team that asked.

## Proposed change
The proposals' form gains an optional field for that question and its topic. The orchestrator puts a round's
questions into one file that the owner sees with the request for the round. The interviewer reads the file
and, when a run's topic has a question of the round that the run has not been asked, tells the interviewer
to ask that one.

## Accepted when
- A test: a run whose topic has an open question of the round is told to ask it once; without the file the
  interviewer does what it did before.
- The owner's yes for the first such list is recorded with the round's job.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bg.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: yes, next session. Yes to both. Built first thing in the next session, before the first play test. You see the new sentences before they are used. The audit's end stays where it is. [The option the owner chose, as it was put to them on Dec 31 for this ticket and one other; answered at 04:18 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. The owner's yes of Dec 31. Not built in this audit, by the owner's own choice: first thing in the next session, before the first play test.
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: Best for us: yes, next session. Yes to both. Built first thing in the next session, before the first play test. You see the new sentences before they are used. The audit's end stays where it is. [The option the owner chose, as it was put to them on Dec 31 for this ticket and one other; answered at 04:18 UTC.]". Reason: the owner answered again on Dec 31 at 12:24 UTC: it is built today instead of in the next session
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: today. Your next session can then use it from its first ideas on. [The option the owner chose, as it was put to them on Dec 31; answered at 12:24 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:24 UTC
- 2026-12-31, orchestrator: Found by the reviewer of DOC-043: the brief's constant turns() in proposal-round.js tells an agent that what it did not reach goes into not_reached 'and another agent takes it'. The guide now says that a second run is the orchestrator's choice ('When a step did not finish'): the words become 'and the orchestrator decides whether another agent takes it'.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built today (the owner, 12:24 UTC)
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit b1a9b6eeff19969344449f59ebf841f0dbfed290: Second look: the unclosed quote, the NUL and the double quotes are now left out with a line, and good rows are still asked. Without the file the call is unchanged. A backslash is only a note.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. First look: fix (an unclosed quote or a NUL in the file stopped the interviewer); put right by the builder. The commit adds the two document sentences and wraps lines; the interviewer's 22 tests passed again in the main checkout.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, orchestrator: For whoever uses it first: the second 'Accepted when' (the owner's yes for the first list) cannot be shown before a round has a list. The orchestrator runs a list through round_questions() before showing it, writes questions without double quotes or backslashes, and only ones that make sense at any point of the game: a question is asked the first time its topic comes up.
- 2026-12-31, qa-release: verdict ready for commit b1a9b6eeff19969344449f59ebf841f0dbfed290: QA for closing commit b1a9b6eeff19969344449f59ebf841f0dbfed290: ready. Without the file, calls and written files match the parent's. Questions are asked once, misses counted, bad rows stop nothing realistic. Forms compile and accept both. 228 tools checks OK. The owner's yes for a first list is not yet showable.
- 2026-12-31, orchestrator: The line above: QA's own words. The ticket stays in review: its second point (the owner's yes for the first list is recorded with the round's job) can be shown only by the first play round that has a list; it closes then. QA's should-fix (a question must make sense at any point of the game, for it is asked the first time its topic comes up) stands as a sentence in the rules that docs/NEXT_SESSION.md gives every agent of the round; the script's own brief gets it with the next change of proposal-round.js.
- 2027-01-01, qa-release: verdict not-ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1: not ready to close: 38 tests pass, but questions.csv has no recorded yes of the owner.
