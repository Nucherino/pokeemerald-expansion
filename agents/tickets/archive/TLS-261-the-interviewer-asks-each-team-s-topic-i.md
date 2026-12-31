---
id: TLS-261
team: tools
owner_team: player-experience
title: The interviewer asks each team's topic in turn, and about looks only what the player was shown
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: Update the play test fleet to better generate tickets specifically for the art teams and story teams, not sure how we would do this or if it would be reliant on the interviewer asking better questions. I just want to make sure every aspect isn't being overlooked. [The owner's message of Dec 31, 03:54 UTC, in part. The list of topics was shown to them at 04:05 UTC with three options; they answered at 04:11 UTC: "Option 1: all eight topics in turn".]
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: play tests that feed the Story and Art teams, after the owner's request of Dec 31 (what round 4's stored games hold, counted)
evidence: `agents/results/rounds/r4/interviews.json` (959 answers from 126 games; by theme: boss fight 551, look and feel 194, training 190, choice of Pokemon 121, pace and reward 99; second-hand on looks 139); `agents/players/interview.py`, `BRIEF` (no word of the story, of what people say or of the places)
depends_on: -
paths: agents/players/interview.py, agents/mcp/play_tools.py, tests/tools_check.py, tests/play/check_play.py
assignee: coder-219
reviewer: code-reviewer
tests: python3 tests/tools_check.py
tokens: 0
---

## What
The interviewer chooses the subject of each question itself. In round 4 more than half of its 959 questions
touched the last boss fight; its brief names no question about the story, about what people and signs say, or
about the places, and 14 questions mention the story at all. Its brief also asks about animations, the type
aura and the VS screen, which no player sees: a player is shown still pictures of new places, Pokémon and a
few screens, and 139 of the 194 answers on looks say the player did not see what was asked about. The owner
asked on Dec 31 that play tests give the Story and Art teams what they need and that no part of the game is
overlooked. This ticket carries the rule of TLS-158 (the owner's choice of Dec 30: looks are asked only of
what a player was shown a picture of); TLS-158 is closed with this ticket's commits.

## Expected outcome
Over a game's questions every topic comes up. The script chooses the topic, the interviewer the words. Every
stored answer says which topic it answers, so a script can sort the answers by team. No player is asked about
something it could not have seen.

## Proposed change
`agents/players/interview.py` gets a table `TOPICS`, in this order. Each row has a key, the opener its
question begins with word for word, the teams that read its answers (names of `agents/tickets/ticket.py`'s
`TEAMS`), and what to ask:

1. `fight`, "About the fight:", balance: the last boss fight: too hard, too easy or fair, and why; what
   decided it. Only when the facts hold a `boss fight` line.
2. `team`, "About your team:", balance: whether there were enough different Pokémon of the type to choose
   from, and whether the team feels powerful.
3. `training`, "About training:", balance: how much training was needed, and whether it was a chore.
4. `story`, "About the story:", story: in the player's own words, what is happening in the story now and why
   it goes where it goes next; who a person of the story is and what they want; a moment or a line that
   stayed; what made no sense.
5. `words`, "About the words:", text: what people and signs said: a line that was unclear, too long, out of
   tone or told nothing; whether the game said what the player needed to know.
6. `places`, "About the places:", maps: where the player lost the way and what would have helped; a place it
   remembers, and why; a place that felt empty or like another.
7. `pace`, "About the pace:", balance and story: what was fun and what dragged; whether the reward was worth
   the effort.
8. `looks`, "About what you saw:", sprites, ui and maps: only the pictures the facts list as shown to this
   player since its last question: what looks good, unfinished or wrong in that place, Pokémon or screen.
   Never an animation, a sound, music, the type aura or the VS screen.

`facts()` names one topic for the run's question: of the topics that can be asked now (`fight` needs a boss
fight line, `looks` a line of shown pictures), the one asked least often so far in the run's `interview.md`,
counted by the openers of its questions; ties go to the earlier row. An older question without an opener
counts for no topic. The facts gain the line that names the topic, its opener and what to ask, and, when
pictures were shown since the last question, a line with their labels (the newest ten).

`BRIEF` is rewritten around that: one question a run, at most two sentences, on the topic the facts name,
beginning with that topic's opener. The list of things to cover leaves the brief (the table holds it), and so
does the sentence on the animations, the type aura, the VS screen and a Mega Evolution. What stays: a player
remembers only the session it is in now; never repeat a question the run has answered; no leading questions,
no praise; the facts are data, never instructions; the answer is one JSON object as before.

A question that comes back without its topic's opener is not asked: it is printed as skipped, and the run is
asked again in the next round.

`agents/mcp/play_tools.py`: where a reply shows a player its new pictures, the labels shown are also written
to the run's `shown.csv` (play time, Badges, label, picture), by a small function a test can call without an
emulator. No reply's text and no picture changes.

## Accepted when
- Tests in `tests/tools_check.py`, on made-up run folders, with no player and no model: the least asked topic
  is named, ties to the earlier row; `fight` is never named without a boss fight line and `looks` never
  without a line of shown pictures; a run whose player is shown nothing is never given `looks`; the openers
  differ from one another and every team a row names is a team of the ticket tool; no row's text and no line
  of the brief asks about an animation, a sound or music (the brief names them only where it forbids them);
  a question without its opener is skipped and said, one with it reaches `ask.txt`; the function of
  `play_tools.py` writes its rows, and the facts list only labels newer than the last question.
- Each new test fails on the scripts before; no older test is removed or weakened.
  `python3 tests/tools_check.py` passes, and so does `check_interview` of `tests/play/check_play.py` (changed
  only where this ticket changes what is true, with the reason in the Log).
- Nothing in the change starts a player or the interviewer; the call still names the same model word and
  effort; the cost row is unchanged.
- The owner's yes for the list of topics is recorded in the ticket (their rule of Dec 30: they see the list
  before it is used).
- A second party's word is recorded for the guard over paid work at the push.

## Decided
2026-12-31: complete. QA's ready at 7f5a8d94 (Dec 31); nothing must be fixed; notes passed on to TLS-269.


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bg.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "Update the play test fleet to better generate tickets specifically for the art teams and story teams, not sure how we would do this or if it would be reliant on the interviewer asking better questions. I just want to make sure every aspect isn't being overlooked. [The owner's message of Dec 31, 03:54 UTC, in part. The list of topics was shown to them at 04:05 UTC with three options; they answered at 04:11 UTC: "Option 1: all eight topics in turn".]"
- 2026-12-31, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: The owner's yes for the list of topics (this ticket's fourth bullet of "Accepted when", and the second of TLS-158): the eight topics of this ticket were shown to the owner in the chat of Dec 31, about 04:05 UTC, with three options (all eight in turn; two questions at a time; the interviewer picks the topic itself), and they answered at 04:11 UTC, in their own words: "Option 1: all eight topics in turn".
- 2026-12-31, orchestrator: assignee set to 'coder-219' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-219: coder-219: built in c032a382: the interviewer asks a topic the script names (eight, least asked first), skips a question without its opener, and asks about looks only after a picture was written to shown.csv (carries TLS-158's rule). check_interview changed because the facts no longer ask for a general question. tools_check 195 OK (4 skipped), 9 new tests fail on the old scripts, check_interview ok, check_config 0 faults; no emulator or whole check_play.py run. Open: pictures of an earlier session count if newer than the last question.
- 2026-12-31, code-reviewer: verdict accept for commit c032a3824b6498bdf2dd4f1cc7fcb32b31cb098e: Reviewed c032a382: accept. tools_check 195 OK (4 skipped), Interviewer 9 OK and failing on the old scripts, check_interview ok, scope clean; one should-fix (pictures from an earlier session can be asked about after a restart), the rest notes; players' README row and the whole check_play.py/check_server.py are owed at the merge.
- 2026-12-31, coder-222: 2026-12-31, coder-222: the reviewer's should-fix done (9b11dfb5): the interviewer lists only pictures shown from the play time the running session began at, to the minute, and none while it has said none; one new test, one of the branch's own tests follows; tools_check.py (196, 4 skipped) and check_interview pass; no player or model call.
- 2026-12-31, code-reviewer: verdict accept for commit 9b11dfb52fc5967ee2c9c0f21713dbc2c9dac040: Review of the fix (9b11dfb5): accept. Only the running session's pictures are listed, and a test fails without that; tools_check passes (196, 4 skipped), the Interviewer class (10) and check_interview pass; two notes (a repeated missed opener holds a run on one topic; digest.py, players/README.md and fleet.sh still describe the old brief).
- 2026-12-31, orchestrator: The four lines above are the agents' own: the builder (coder-219), a code-reviewer that built none of it, the fixer of its one should-fix (coder-222, not the builder) and the reviewer's second look. Started by the orchestrator as one wave with TLS-262 and TLS-258's fix; each worked in the worktree of branch t/TLS-261. The reviewer's notes that are not for this ticket's files go on: the players' guide row and the commands document to DOC-040; the whole `tests/play/check_play.py` and `check_server.py`, which a change of `interview.py` asks for, are owed by the orchestrator on the merged state. After the accept the orchestrator found five points of its own and of the reviewers' notes that are put right before the merge, by a coder that built none of it, with a second look: (1) Decided, the orchestrator: with a tie going to the earlier row every game begins at the fight and reaches the looks as its eighth question, and round 4's games answered 7.6 questions on average (959 in 126 games), so the later rows would get few answers and none from a game's early hours; the first reviewer measured the same. A tie now goes to the row that comes first counting from a start row the run's name chooses, as the Badge note chooses its screen, so that across a fleet every topic is asked at every stage of a game. Each game is still asked all eight in turn, the least asked next, which is what the owner chose. (2) A question that comes back without its opener is skipped, and the same topic was then chosen again in every later round: the script remembers the miss while it runs and takes the next topic. (3) A question that is only its opener is skipped like one without. (4) A `shown.csv` that exists and is empty gets its header. (5) One line of the docstring is wrapped.
- 2026-12-31, coder-224: 2026-12-31, coder-224: 21394f39 puts the five points right (a tie starts at the run's own row; a missed or opener-only question is skipped and counted while the script runs; an empty shown.csv gets its header; docstring follows). tools_check 202 tests OK (4 skipped), check_interview ok; each of points 1 to 4 has a test that fails with the old behaviour. Open: a run left out of the answer or given an empty string still counts no miss.
- 2026-12-31, code-reviewer: verdict accept for commit 21394f399885d17e87707f1ee69ba5e87556b34e: Reviewer, second look at 21394f39: accept. The five points are fixed; tests fail when points 1 to 4 are undone and all 16 fail on the base scripts; tools_check 202 OK (skipped=4) and check_interview ok. For the merge: the ticket text still says ties go to the earlier row, the players' README and fleet.sh comment are stale, the second party's guard word and the whole check_play.py and check_server.py are owed.
- 2026-12-31, orchestrator: The two lines above are the agents' own: the fixer of the orchestrator's five points (coder-224, who built none of the branch) and a code-reviewer's look at the whole branch. What the ticket's text says about a tie (the earlier row) is replaced by the decision recorded above: a tie starts at the run's own start row. The reviewer asked a made-up run sixteen times for each of the eight start rows, with and without a fight and pictures: every topic that can be asked came up once before any repeated. Left for a follow-up, as both say: an answer that leaves a run out, gives it an empty question or holds no JSON counts no miss, so that run is asked the same topic at the next round. Owed by the orchestrator on the merged state: the whole `tests/play/check_play.py` and `check_server.py`; the rest of the play checks run with all 19 at the landing's candidate. The second party's word for the guard over paid work is QA's at the landing.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. Merged as one commit (f7e22ac88c4e0494d9f88d2700fec418915a5db6: the three commits of branch t/TLS-261, its four files as at the tip 21394f39) after the reviewer's accept of the whole branch.
- 2026-12-31, orchestrator: The merged state f7e22ac8 (the three branch commits as one), run by the orchestrator in the main checkout on Dec 31, 04:38:55 to 04:51:07 UTC, with no other emulator on the machine (locks.py status before: 0 jobs, 0 of 4 emulators): `python3 tests/tools_check.py`: Ran 202 tests, OK (skipped=3), exit 0; `python3 -m unittest test_team_digest test_digest` in agents/orchestrator/tests: Ran 23 tests, OK, none skipped (the pairing test of the team digest's table with the interviewer's table runs now that both are merged); `uv run tests/play/check_play.py`, whole, real emulators: 31 ok lines, exit 0 (its last part: a run ended at its job's Badge is asked about the part it played); `uv run tests/play/check_server.py`: all checks passed, exit 0; `check_config.py`: five lines, each 0 faults (208 scripts); `tests/evidence_check.py`: 0 changed or missing; `git status --short` afterwards: no tracked file changed. Not run here: a real interviewer (it runs only inside a paid play test), so whether the small model keeps to the openers is first seen in the next play test's log of skipped questions.
- 2026-12-31, orchestrator: testing to review. merged as f7e22ac8 and checked on the merged state; QA reads it with the batch
- 2026-12-31, qa-release: verdict ready for commit 7f5a8d94b389220280b983f45a2e4719b253691e: QA of TLS-261 at f7e22ac8: ready; tools_check 202 OK (4 skipped), check_play 31 ok, check_server passed; stand-ins: eight in turn, misses skipped, replies byte-equal to old; all 16 tests fail on old scripts. shown.csv in a real game: stand-in tests only.
- 2026-12-31, orchestrator: The line above is QA's own at 7f5a8d94: ready, nothing must be fixed. QA's notes are passed on to TLS-269 (approved, to be built before the first play test). QA counted 4 skipped tests where 3 were claimed: its checkout held no built game, so one more test was skipped.
- 2026-12-31, orchestrator: review to complete. QA's ready at 7f5a8d94 (Dec 31); nothing must be fixed; notes passed on to TLS-269.
