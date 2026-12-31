---
id: TLS-291
team: tools
owner_team: engineering
title: The interviewer asks a short game too
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, 2026: what the trial of three real games showed, and the push gate's question on working papers
evidence: agents/results/trial-dec31/README.md (three games of 12 to 16 minutes, no question asked); agents/players/interview.py, main() (one look at the start, then one every EVERY minutes, 20 if not given); agents/players/fleet.sh (the play block takes EVERY out of the environment)
depends_on: -
paths: agents/players/interview.py, tests/tools_check.py, tests/play/check_play.py, agents/players/README.md, docs/WORKFLOWS.md
assignee: coder
reviewer: code-reviewer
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
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-h.md.
- 2026-12-31, orchestrator: proposed to approved. a tool fix that changes no rule, no topic and no word of the interviewer; without it a small play test asks no player anything, so it stands in the way of the next one (the owner's O100)
- 2026-12-31, orchestrator: From QA of TLS-261 and TLS-158 (see TLS-269's Log) and the trial of Dec 31: the first look comes when nobody has anything to tell; keep every topic, opener and the brief as they are.
- 2026-12-31, orchestrator: Three notes of TLS-269's reviewer, for this ticket's builder, because it changes the same files next: (1) in agents/players/interview.py a value like 1e999 or Infinity in ask.last.json (a file damaged by hand) still makes facts() raise OverflowError, so that run is skipped every round: the except clause gets it too, with a test; (2) in tests/tools_check.py the test of the brief as built has a boss fight of the running session in every run, so the line that no boss fight is there to ask about is never read by it: add a round without a fight; (3) agents/players/README.md: say in half a sentence that between two sessions a run is not asked at all.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. TLS-269, which shares three of its files, is merged and in review
- 2026-12-31, orchestrator: paths set to 'agents/players/interview.py, tests/tools_check.py, tests/play/check_play.py, agents/players/README.md, docs/WORKFLOWS.md' (it was 'agents/players/interview.py, tests/tools_check.py, agents/players/README.md, docs/WORKFLOWS.md').
- 2026-12-31, orchestrator: Paths: tests/play/check_play.py is in (no owner's yes is recorded on this ticket, so its paths may grow). Its part check_interview() makes up a run without a running session; since TLS-269 (50fc5c7c) no fight is told of such a run, so the part fails with 'no boss fight to ask about'. The check gets a stand-in for the running session, keeps every assertion, and gains the new rule itself: with the session ended no fight is told.
- 2026-12-31, orchestrator: Calls, counted by the builder and the reviewer: at most three an hour for each game, as before for each game, but no longer bundled for a machine: with four games at once up to 12 calls an hour there instead of 3 (for 54 games on M machines at most min(162, 60 x M) an hour, before 3 x M). Each call carries its own brief, so a round with the interviewer costs more than before; the figure belongs into the request for the next round. The reviewer found that --once now honours the pause too: kept, and said in the script's head and in the guide.
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 262395a283c9e85503f3e4d3a7917cc35fef0072: First look: pause holds after failed, empty, skipped and dropped calls in one script run; TOPICS, BRIEF, OWN and the call unchanged; new tests fail without their part. Second look: The follow-up is sound: the README now states the restart and --once pauses as the code behaves, a future-dated time no longer stalls a run, and each of the three new test additions fails without its part.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. merged as 262395a283c9e85503f3e4d3a7917cc35fef0072; one line of the script's head was wrapped after the second look, nothing else
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 262395a283c9e85503f3e4d3a7917cc35fef0072: QA at 262395a2: the six claims hold on made-up runs with a stand-in for the call, and the 247 tool tests pass (4 skipped). Eleven of my 13 mutations failed a test; no test holds that --once keeps the pause, which I checked by hand.
- 2026-12-31, orchestrator: The line above: QA's own words. Its notes that stay: no test holds that --once keeps the pause (it does), nor that a changed fault of the same run is said again; after a restart the pause goes by the last question written, so a run whose later call wrote nothing can be asked once more; a machine whose games end and are followed by new ones within the hour can exceed twelve calls, one a minute at the very most. The whole of tests/play/check_play.py was not run by QA (the emulators were in use); the landing's own check runs it.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
