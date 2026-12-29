---
id: TLS-078
team: tools
owner_team: engineering
title: The interviewer asks about fights the player never saw: a quarter of the answers are 'I cannot say'
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 121
found_by: tools-lead
evidence: r4 (126 games), see What and below
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 102000
---

## What
A run's sessions share only written notes. `interview.py` picks boss fights from the whole run, so it often asks a session about a fight an earlier session played. Of 909 answers (126 games, 2 to 10 each), 230 open by saying they cannot say, did not watch it or took the run over later; up to 333, in 121 games, say something like it. The rest of those answers is guesswork from notes, which can be read as an opinion. The interview otherwise works as built: every 20 minutes, no question left unanswered.

## Proposed change
Ask only about what the running session saw: take the fights since the session began (the newest `agents/runs/RUN.sessions/session-N.json`) and put that in the facts; with none, ask a general question (choice of Pokemon, pace). Ask soon after the fight.

## Log

- tools lead, round 4: filed. Evidence: `agents/players/interview.py` around line 84-100 (`since_fights`, `bosses(folder)`). Example: bug-average-0-r4e, `interview.md`, [6:14] and [8:00]: 'I did not watch the Archie fight myself: it was played automatically by an earlier session'. Count by pattern match over the 126 `interview.md` files.
- Dec 27, coder: `interview.py` tells of boss fights only since the running session began (the play time in the first
  reply of the newest session log: a log has no timestamp; all 3,672 round 4 logs have it), else asks for a general
  question; its brief says the same. To the minute, so a fight the session before played in that same minute counts.
  Check: `check_play.py`, check_interview. No player or model call was made: the questions themselves are not tried.
