---
id: TLS-263
team: tools
owner_team: player-experience
title: A Badge's review looks at the game through one team's eyes in turn, and a report can name its team
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: all three. Built today with exactly these words. The Story, Text and Maps teams then get reports of their own from every game. [The option the owner chose, as it was put to them on Dec 31, with these three sentences, one asked in turn: Story: "Tell the story so far in two sentences: what has happened, and why you are going where you are going." Words: "Quote the line of text that was hardest to understand, and say what you took it to mean. If every line was clear, say so." Place: "Name the one place you remember best or got lost in, and say why."; answered at 12:24 UTC.]
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: play tests that feed the Story and Art teams, after the owner's request of Dec 31 (what round 4's stored games hold, counted)
evidence: `agents/mcp/play/books.py`, the note after a Badge (a review and one screen; nothing on the story, the words or the places); `agents/mcp/play/notes.py`, `bug` (kinds bug, issue, idea, review, ui, interview; no team); round 4's stored games: 1,144 reviews, 3 ideas
depends_on: -
paths: agents/mcp/play/books.py, agents/mcp/play/notes.py, tests/play/check_play.py, agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py
assignee: coder
reviewer: code-reviewer
tests: uv run tests/play/check_play.py; cd agents/orchestrator/tests && python3 -m unittest test_team_digest
tokens: 0
---

## What
The reviews are the largest thing a round's players write (1,144 in round 4), and the note that asks for one
names what was fun, what dragged, what confused and whether the team felt powerful. As it names one screen in
turn for the UI team, it could name one more thing in turn: the story so far, a line that was unclear, a
place. And a report says its kind but not which team it is for, so a script sorts reports by their words.

## Expected outcome
The players' own reports cover the story, the words and the places as they cover the screens, and a report
that names its team is sorted without guessing.

## Proposed change
The Badge note gains one sentence that changes with the Badge and the run, as the screen does: the story so
far in two sentences, or one line of text that was unclear, or one place. The report tool takes an optional
word for the team; `team_digest.py` reads it before it reads words. What a round asks of its players is part
of the round: the owner sees the note's new sentences first.

## Accepted when
- The play tools' check shows the note's sentence for three Badges and a report with and without a team.
- The owner's yes for the note's sentences is recorded in the ticket.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bg.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "Best for us: yes, next session. Yes to both. Built first thing in the next session, before the first play test. You see the new sentences before they are used. The audit's end stays where it is. [The option the owner chose, as it was put to them on Dec 31 for this ticket and one other; answered at 04:18 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. The owner's yes of Dec 31. Not built in this audit, by the owner's own choice: first thing in the next session, before the first play test.
- 2026-12-31, orchestrator: For the builder, from QA of DOC-053 (Dec 31, at c2aebf37): the proposed change also lets agents/orchestrator/team_digest.py read the report's team word before it sorts by words, and paths does not name that file. Under a recorded yes the list of files may lose an entry but not gain one (TLS-180), so the digest's half is filed as a ticket of its own when this one is built, with its test in agents/orchestrator/tests/test_team_digest.py; it is part of what the owner's yes describes. This ticket is accepted without it.
- 2026-12-31, orchestrator: To the line above (the reviewer of DOC-053, Dec 31, at 5a12dded): the digest's ticket is put to the owner together with the note's new sentences, and it is built on that yes, not on this ticket's.
- 2026-12-31, orchestrator: For the builder, from TLS-259 (Dec 31): the comment in agents/mcp/play/books.py that says the credits end at the title, where the save reads 0, is not exact: they end in a reset, after which the save reads 0 until the game has loaded it. Put it right in passing.
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: Best for us: yes, next session. Yes to both. Built first thing in the next session, before the first play test. You see the new sentences before they are used. The audit's end stays where it is. [The option the owner chose, as it was put to them on Dec 31 for this ticket and one other; answered at 04:18 UTC.]". Reason: the owner answered again on Dec 31 at 12:24 UTC, this time to the exact sentences and for today; with that answer the ticket takes the files the change needs (the digest that reads the team's word, which the first list of files had left out; not the launcher, which needs no change)
- 2026-12-31, orchestrator: paths set to 'agents/mcp/play/books.py, agents/mcp/play/notes.py, tests/play/check_play.py, agents/orchestrator/team_digest.py, agents/orchestrator/tests/test_team_digest.py' (it was 'agents/mcp/play/books.py, agents/mcp/play/notes.py, agents/players/playthrough.py, tests/play/check_play.py').
- 2026-12-31, orchestrator: tests set to 'uv run tests/play/check_play.py; cd agents/orchestrator/tests && python3 -m unittest test_team_digest' (it was 'uv run tests/play/check_play.py').
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: all three. Built today with exactly these words. The Story, Text and Maps teams then get reports of their own from every game. [The option the owner chose, as it was put to them on Dec 31, with these three sentences, one asked in turn: Story: "Tell the story so far in two sentences: what has happened, and why you are going where you are going." Words: "Quote the line of text that was hardest to understand, and say what you took it to mean. If every line was clear, say so." Place: "Name the one place you remember best or got lost in, and say why."; answered at 12:24 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:24 UTC
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built today on the owner's yes, in a worktree of its own
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit dd56e06742e6e5f0e2a5b691496a369c74a439dc: The three questions are the owner's words, one asked per Badge in turn; reports with and without a team work; the digest honours the team. Own runs: digest tests and check_badge_note pass. At the merge: interview.py will read a team answer as the last review.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. The reviewer's two should-fixes lie outside the ticket's paths (agents/players/interview.py:176, the last review; agents/players/bosses.py:52, a score in a team's answer); they are built as a ticket of their own that lands together with this one. The words for five documents were put in by the orchestrator at the merge.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit dd56e06742e6e5f0e2a5b691496a369c74a439dc: QA at e34db986: the whole play check passed (35 ok), including the three Badge questions and reports with and without a team. That part fails with the old books.py and notes.py. The three sentences match the owner's words exactly. Stored round 4 reads as before.
- 2026-12-31, orchestrator: The line above: QA's own words. QA looked at e34db986. Of this ticket's files only tests/play/check_play.py differs there from the closing commit: TLS-245 added two parts to it, under its own review; QA says that this ticket's point still holds with them. Its three notes need nothing now: the UI screen and the question share one index, the reports' page lists a team's answer among the reviews with its tag, and QA ran the ticket tool's reading check once although its role file says not to.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
