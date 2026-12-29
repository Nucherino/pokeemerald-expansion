---
id: TLS-074
team: tools
owner_team: engineering
title: Interviewers: a third party asks the running players about bosses, party and fun
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: owner
evidence: none
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 162520
---

## What

The owner (Dec 27, while round 4 runs): a third party with little context should ask the running players, now and then,
what they think of the boss fights (how hard, the animations, the wow), the choice of Pokémon of their type, and the
fun, so that there is more to weigh tickets by than the review a Badge asks for. The players' sessions take no
question today: the only channel is the NOTE a tool reply carries.

## Proposed change

Two small parts, tools only (no change to the game, no ROM rebuild on a machine whose games run).

1. **The player's side** (`agents/mcp/play`). A run's folder may hold `ask.txt` (one question, plain text). When it
   is there, the run is `playing` and no other NOTE is due, the next tool reply carries it once, in `books.py` where
   `self.warning` is returned: "NOTE: someone who has not seen your game asks: QUESTION Answer now with
   bug(kind=\"interview\"), up to six sentences, honest and specific, then play on." The file is then renamed
   `ask.asked.txt` (so it is asked once). `bug` takes the new kind `interview`: no score rule, no snapshot, no
   "already reported twice" limit, and it is written to `interview.md` in the run's folder as one line
   `- [clock, N badges] Q: question | A: answer` (the question read from `ask.asked.txt`, which is then removed), not
   to `bugs.md`. `backup.py` keeps `interview.md` (its `FILES`). The tool's docstring names the kind in one phrase.
2. **The interviewer** (`agents/players/interview.py`, a uv script like its neighbours). On a fleet machine it loops
   every `EVERY` minutes (default 20) while a launcher runs (`pgrep -f "playthrough.py .*[-]-tag"`), and ends with
   them. Each round, for every run in `agents/runs` whose `status.json` says `playing`, whose `ask.txt` and
   `ask.asked.txt` are both absent and that has something new since its last question (a boss fight in
   `battles.csv`, a Badge, or 40 minutes of play): it collects a few plain facts (type, starter, travel, Badges,
   play time, the party in brief, the boss fights since the last question with result and levels, the last review
   from `bugs.md`, the earlier questions and answers from `interview.md`). ONE headless call for all the machine's
   runs together (`claude -p`, model `sonnet`, effort `low`, no tools, started the way `playthrough.py` starts a
   session: same HOME and `CLIENT_ENV`, without the MCP config) gets those facts and the brief below, and answers
   with one JSON object `{run name: question}`; each question goes to that run's `ask.txt`. A call that fails or
   answers no JSON is logged and the round skipped. Every call's cost is added to `agents/results/interview_cost.csv`
   (time, runs asked, tokens, dollars), and `--once` does one round and prints the questions (for the check).
   The brief (write it in the script, in plain words): you have not seen the game; you interview players of a
   monotype ROM hack of Pokémon Emerald for its makers; ask ONE question a run, at most two sentences, about what
   just happened to that player; over a run's questions cover: the last boss fight (too hard, too easy, fair, why),
   whether the battle looked and felt exciting (the animations, the type aura, the VS screen, the boss's lines, a
   Mega Evolution), whether there were enough different Pokémon of the type to choose from and whether the team
   feels powerful, how much training was needed and whether it was a chore, what was fun and what dragged; ask about
   the complaints players of Pokémon games and ROM hacks often make (grinding, level spikes, bosses that feel
   unfair, the same wild Pokémon on every route, slow or dull stretches, too little reward) to see whether this game
   earns them; never repeat a question a run has answered; no leading questions, no praise.
3. `fleet.sh play` starts one interviewer beside the keeper when `INTERVIEW=1` (and none runs), log in
   `agents/results/interview.log`; `keep.sh` adds `agents/results/interview_cost.csv` to what it commits.
   `fleet_machine.md` and `agents/players/README.md` say so in two lines each.

Checks: `uv run tests/play/check_play.py` and `check_server.py` pass; a step in one of them (or a small new check)
puts an `ask.txt` into a test run, sees the NOTE in a tool reply, files the answer and finds the line in
`interview.md`, and fails without the change; `interview.py --once` is run once against a test run with a real
call and its questions shown in the report; `python3 tests/docs_check.py`.

## Log

Built. `ask.txt` is added to the reply by `play_tools` (the tools' outer wrapper) through `KeepsBooks.interview` in
`books.py`, not inside `poll`: a tool that calls another, and `bug`, `hint` and `note`, throw a `poll` reply away, and
the question would be lost with it. Two additions to the ticket: an unanswered `ask.asked.txt` older than an hour
stops holding up the next question (its session may have ended), and the interviewer copies `interview.md` into
`saved_runs/` each round (a launcher already running has the old `backup.FILES` loaded).

On a machine whose games run: take `agents/mcp/play_tools.py`, `agents/mcp/play/books.py`,
`agents/mcp/play/notes.py`, `agents/players/interview.py`, `backup.py` and `keep.sh`, then start the interviewer by
hand (`setsid nohup uv run agents/players/interview.py > agents/results/interview.log 2>&1 < /dev/null &`). A keeper
already running does not commit `interview_cost.csv`; the machine's last commit of `agents/results` does.

Checks: `check_play.py` passed, with the new step (before the last one-line guard in `play_tools.py`);
`check_server.py` and `docs_check.py` passed after it. A player-style session (`PLAY_RUN`) got the NOTE once and filed
the answer; the same script on the tools as they were gave no NOTE and refused the kind. `interview.py --once`: one
real call, two made-up runs, 3,083 weighted tokens, $0.0062. Loop: ends with no launcher, and with a stand-in one.
Not run: `fleet.sh play` with `INTERVIEW=1`, and no real player has answered yet.
- Dec 27, review: the question is added to a reply inside a guard, so a fault in it never costs a tool its reply; `check_play.py` (21 ok, with the interview step) and `check_server.py` passed on the final change. Not checked before it went out: a real player answering on a fleet machine.
