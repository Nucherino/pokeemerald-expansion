# The request for a play test (prepared at the audit's end, Dec 31; nothing is started by it)

The owner ruled on Dec 30 that no player runs in the audit and that its final report holds the exact request for
a round: the model, where the games end, the token bound and the cost (the ledger, O61). On Dec 31 the owner set
the sizes: a small play test of 18 games, one a type, after each batch of changes, and the full 126 games only
before a release; each play test starts on the owner's own yes, and its size can change each time (O93).

This page is that request, for the first small play test of the cycle (`agents/teams/README.md`, "The cycle",
step 5). **It asks for nothing now.** The next session brings it to the owner when a batch of changes is built
and checked. A line marked [V] was read from a stored file or printed by a command that only reads; [E] is an
estimate that was not executed; [U] is not known.

## 1. What would run

| | The small play test | For comparison: the full round, as round 4 was |
|---|---|---|
| Games | 18: each of the 18 types once, to the 8th Badge | 126: seven a type |
| Machines | 6 cloud sessions, three types each (`J=3`), each on a branch of its own | 18, one a type |
| Who plays | one model for all 18 games. The seat `player-experience.player` is Haiku at high effort (`agents/config/models.yaml`); another model only if the owner's yes names it (section 2) | 108 games by Haiku at high effort, 18 by Sonnet at low |
| Interviewer | one a machine (`INTERVIEW=1`), eight topics in turn; its seat is Haiku at medium effort | one a machine, Sonnet then |
| Caretaker | one cloud session a machine, the seat `caretaker` (Haiku, medium) | the same |
| Where the games end | `END_BADGE=8` | all games reached 8 Badges [V] |
| The bound for one game | `GAME_KTOKENS`, section 2 | none: the bound did not exist |
| The week's holds | `HOLD_FIVE=0.85 HOLD_WEEK=0.80`, as in round 4 | the same |

The settings a players' job must name are held by `agents/orchestrator/job_auth.py` (`REQUIRED`): `TYPES`, `TAG`,
`MODEL`, `EFFORT`, `LEVELS`, `STARTERS`, `J`, `STOP_AT`, `GAME_KTOKENS`, `HOLD_FIVE`, `HOLD_WEEK`, `TRAVEL` and
`INTERVIEW`; `END_BADGE` may be named beside them [V]. How a job is authorized and how a machine starts it is
in `docs/WORKFLOWS.md`, "Players", and `agents/players/fleet_machine.md`.

## 2. The model, the bound and the cost

From round 4's stored table (`agents/results/playthrough_runs.csv`, tags `r4s`, `r4e`, `r4f`) and its row in
`agents/results/rounds.md`. Tokens are thousands of weighted tokens as the launcher's report counts them
(`ktokens`); dollars are the client's own figure, not a bill.

| | Sonnet at low effort | Haiku at high effort |
|---|---|---|
| Games measured in round 4 | 18 [V] | 108 [V] |
| One game: median, and the lowest to the highest | 2,355; 1,957 to 2,777 [V] | 5,052; 2,921 to 9,442 [V] |
| One game in dollars | about $3.40 [V: $61.11 for 18] | about $0.52 [V: $56.14 for 108] |
| Sessions a game, median | 14 [V] | 32 [V] |
| 18 games: tokens | about 42 million [E from round 4's sum, 42,329 thousand] | about 94 million [E: 18 times the mean of 5,206 thousand] |
| 18 games: dollars | about $61 [E] | about $9 [E] |
| Proposed bound for one game (`GAME_KTOKENS`) | 3,500 [E: a quarter above the highest game seen] | 11,000 [E: a sixth above the highest game seen] |

What the two lines found, measured without a player from round 4's stored reports, is in `player-models.md`
beside this page: a single report is about as good from either line; a Sonnet game found more for each game (12
of the round's 24 tickets from its 18 games, 13 from the 108 Haiku games); the measure cannot say that the model
alone made the difference. Which model plays is the owner's (`owner-questions-4.md`, point 10).

Beside the players [E, from round 4's row: 18 machines, 126 games]: the interviewers cost about $6 and the
machines' caretakers about $23 there; with 6 machines, about a third of each, and less for the interviewers,
whose seat is a smaller model now. The reading afterwards (each team
reads its part with `agents/orchestrator/team_digest.py`, the leads propose tickets) is a round of the teams and
is asked for with it.

**How much of the week's allowance a play test takes is not known [U].** A session cannot read the plan's own
count, and the client's weighted tokens are not that count. The first machine gives the first real number: the
owner's `/usage` reading before it starts and after its three games end.

## 3. What must be true first

1. The audit's last landing is on `dev`: a machine reads the authorized list and the spending approval from
   `dev` on GitHub, never from its own checkout [V].
2. The game the players test is built from `dev` with the batch of changes in it, and all checks the change
   needs have passed. Nobody rebuilds while a player runs.
3. The three tickets the owner held for after the audit are built (TLS-156, the saving only; TLS-163; TLS-136
   with the simulator's next change), and TLS-263, TLS-264 and TLS-269 (the ledger, O84 and O94).
4. The owner has answered points 50, 53, 54 and 55 of `owner-questions-4.md` (the token total's three rare
   cases, a game on another ROM, the backup after a mistaken fresh start, the fingerprint of a job's settings).
   The orchestrator recommends building what the owner approves of them before the first paid game.
5. The spending approval on `dev` covers the round: once the audit's last landing is on `dev` it covers script-only
   checks only (TLS-216 took the simulator's kind out of it: a simulator job rests on its own dated yes), and
   `python3 agents/orchestrator/job_auth.py list` says that no players' job could start [V, Dec 31]. A
   change of that file needs a second party's word at the push.
6. Each machine's job is in `agents/orchestrator/authorized_jobs.json` on `dev`, with the owner's dated yes, its
   words and its last day (a week after the yes at most). The list is empty today [V].

## 4. The order of events, once the owner has said yes

No player has yet run under a token bound, with `END_BADGE`, with the interviewer's eight topics or through the
authorized list: all four were tried with stand-in files only (`docs/WORKFLOWS.md`, "Players"). So:

1. ONE machine first, with three games. After its first hour the orchestrator reads its branch: the games'
   state, the tokens used against the bound, the interviewer's answers and its `skipped` lines, the backup.
2. Only if that reads well, the other five machines.
3. While they play: reading and research only. Nothing is built and nothing is merged into the game (O92).
4. The round is collected from the branches (`docs/WORKFLOWS.md`, "A round's evidence"), each team reads its
   part, and the owner gets the round's row for `agents/results/rounds.md` with what it cost.

## 5. The rest of what the owner's brief asks of a request for paid work

| | |
|---|---|
| Teams and seats | player experience: `player-experience.player` (18 games), `player-experience.interviewer` (6), `caretaker` (6); the orchestrator starts the machines and reads them |
| Tokens not served from the cache | not known for players [U]: the launcher's report counts weighted tokens only |
| Cloud resources | 6 cloud sessions of the environment the check machines use, 6 branches `claude/TAG-...`; about 19 sessions ran at once in round 4 before a start was refused [V, `docs/HANDOFF.md`] |
| Time | a game of round 4 took 10 to 12 hours of play at the median [V, the table's `play_hours`]; three games run at once on a machine, so about half a day after the staged start [E] |
| Safety checks | the play line starts nothing unless `dev` holds the job with the owner's dated yes, its last day, branch, commit, ROM and every required setting, and a spending approval that covers it [V]; the bound for one game; the week's two holds; a failed players' job gets no second try from the queue [V]; saved games are pushed every 15 minutes and not written over by a replaced machine [V, tried with stand-ins] |
| Stopping and cleanup | the orchestrator ends a machine's cloud session with the session tool; its saved games and reports are on its branch up to the last push. Taking the job off the list on `dev` keeps a machine from starting it again. **Not defined in the repository:** a command that stops the player sessions a dead launcher left running (`docs/WORKFLOWS.md`, "Players", says so). Tokens spent cannot be taken back; the game itself is not changed by a play test |
| It succeeded when | 18 games ended at the 8th Badge or at their bound, each with its reports; the manifest of the round's collection names no fault; every team's part of the digest was read; the cost is in the round's row |
| It failed when | the first machine's games do not start or start twice; a game runs past its bound by more than one session; a saved game is lost; the interviewer answers for a game that is not running. Then no further machine starts, the fault becomes a ticket, and the owner is told what was spent |

## 6. What this page does not ask for

A full round of 126 games; a simulator job on a cloud machine; any change of the game. Each keeps its own yes.
