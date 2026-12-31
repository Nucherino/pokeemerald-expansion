---
id: TLS-291
team: tools
owner_team: engineering
title: The interviewer asks a short game too
status: approved
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, 2026: what the trial of three real games showed, and the push gate's question on working papers
evidence: agents/results/trial-dec31/README.md (three games of 12 to 16 minutes, no question asked); agents/players/interview.py, main() (one look at the start, then one every EVERY minutes, 20 if not given); agents/players/fleet.sh (the play block takes EVERY out of the environment)
depends_on: -
paths: agents/players/interview.py, tests/tools_check.py, agents/players/README.md, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: python3 tests/tools_check.py
tokens: 0
---

## What
The interviewer looks at the games once when it starts, when nobody has anything to tell, and then every 20 minutes. A game to the
2nd Badge takes 12 to 16 minutes, so in the trial of Dec 31 no player was asked anything. The owner wants every aspect of the game
heard from players, and wants short tests between the full ones.

## Expected outcome
Every game that has something to tell gets its first question soon after, short games too. A long game is asked as often as before.

## Proposed change
`interview.py` looks every minute, which costs nothing (it reads files), and pays for a call only when a game is due: a game's first
question as soon as it has something to tell (a boss fight, a Badge, 40 minutes of play), each later one at the earliest EVERY minutes
after that game's last. No topic, opener or word of the brief changes.

## Accepted when
- A test with made-up games and a made-up clock: a game that wins its first Badge after 6 minutes is asked within the next look; the
  same game is not asked again before EVERY minutes have gone, whatever happens in it.
- With nothing to tell, any number of looks starts no call.
- `git diff` shows TOPICS and BRIEF unchanged; the players' guide says how often a game is asked.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-h.md.
- 2026-12-31, orchestrator: proposed to approved. a tool fix that changes no rule, no topic and no word of the interviewer; without it a small play test asks no player anything, so it stands in the way of the next one (the owner's O100)
- 2026-12-31, orchestrator: From QA of TLS-261 and TLS-158 (see TLS-269's Log) and the trial of Dec 31: the first look comes when nobody has anything to tell; keep every topic, opener and the brief as they are.
