# The request for a play test (prepared at the audit's end, Dec 31; nothing is started by it)

The owner ruled on Dec 30 that no player runs in the audit and that its final report holds the exact request for
a round: the model, where the games end, the token bound and the cost (the ledger, O61). On Dec 31 the owner set
the sizes: a small play test of 18 games, one a type, after each batch of changes, and the full 126 games only
before a release; each play test starts on the owner's own yes, and its size can change each time (O93).

This page is that request, for the first small play test of the cycle (`agents/teams/README.md`, "The cycle",
step 5). **It asks for nothing now.** The next session brings it to the owner when a batch of changes is built
and checked.

**In short.** 18 games, Sonnet at low effort, about 42 million weighted tokens and about $61 for the players. One
machine plays 3 games first (about 7 million, about $10) and is measured; the other five wait for a second yes.
The wall-clock time is not known.

A line marked [V] was read from a stored file or printed by a command that only reads; [E] is an estimate that
was not executed; [U] is not known.

## 1. What would run

| | The small play test | For comparison: the full round, as round 4 was |
|---|---|---|
| Games | 18: each of the 18 types once, to the 8th Badge | 126: seven a type |
| Machines | 6 cloud sessions, three types each (`J=3`), each on a branch of its own | 18, one a type |
| Who plays | one model for all 18 games, named by the owner's yes (`MODEL`, `EFFORT`). The request proposes Sonnet at low effort (option B of point 10, section 2). The seat `player-experience.player` is Haiku at high effort (`agents/config/models.yaml`) | 108 games by Haiku at high effort, 18 by Sonnet at low |
| Interviewer | one a machine (`INTERVIEW=1`), eight topics in turn; its seat is Haiku at medium effort | one a machine, Sonnet then (18 in all, rounds.md) |
| Caretaker | the machine's own cloud session, the seat `caretaker` (Haiku at medium effort) | the same arrangement; its model in round 4 is not recorded [U] |
| Where the games end | `END_BADGE=8`: before the League, so no Elite Four or Champion is played and the test shows nothing about them. With no `END_BADGE` a game plays to the Hall of Fame (`docs/WORKFLOWS.md`, "Players") | at the Hall of Fame: every game played the League after its 8th Badge [V] |
| The bound for one game | `GAME_KTOKENS`, section 2 | none: the bound did not exist |
| The week's holds | `HOLD_FIVE=0.85 HOLD_WEEK=0.80`, as in round 4 | the same |

## 2. The model, the bound and the cost

From round 4's stored table (`agents/results/playthrough_runs.csv`, tags `r4s`, `r4e`, `r4f`) and its row in
`agents/results/rounds.md`. Tokens are weighted tokens as the launcher's report counts them (`ktokens`); dollars
are the client's own figure, not a bill.

| | Sonnet at low effort | Haiku at high effort |
|---|---|---|
| Games measured in round 4 | 18 [V] | 108 [V] |
| One game, thousand tokens: median (lowest to highest) | 2,355 (1,957 to 2,777) [V] | 5,052 (2,921 to 9,442) [V] |
| One game in dollars, mean | about $3.40 [V: $61.11 for 18] | about $0.52 [V: $56.14 for 108] |
| Sessions a game, median | 14 [V] | 32 [V] |
| Proposed bound for one game (`GAME_KTOKENS`) | 3,500 [E: a quarter above the highest game seen] | 11,000 [E: a sixth above the highest game seen] |

What the two lines found, measured without a player from round 4's stored reports, is in `player-models.md`
beside this page. A single report is about as good from either line [E: an estimate from the rated sample]. A Sonnet game found more for each game (12
of the round's 24 listed tickets from its 18 games, 13 from the 108 Haiku games). The measure cannot say that the
model alone made the difference. Which model plays is the owner's (`owner-questions-4.md`, point 10).

**The three options of point 10, for the first 18 games.** Every figure in the table is an estimate from round
4's stored figures per game [ESTIMATED — NOT EXECUTED].

- A (usual practice): one default. A fleet plays with Haiku at high effort unless the owner's yes for the round
  names another model and why.
- B (best fit, proposed here): no default. Every yes for a play test names its model and the request recommends
  one each time; for this one, Sonnet at low effort.
- C: a controlled comparison. Nine types, each played once by each of the two models with the same starter,
  effort and way of play, so that the model is the only difference; the default is decided from its result. It
  covers nine types, not one game a type as O93 says.

| For the 18 games | A | B | C |
|---|---|---|---|
| Players, weighted tokens | about 94 million (18 × 5,206 thousand) | about 42 million (round 4's 42,329 thousand) | about 68 million (9 × 2,352 + 9 × 5,206 thousand) |
| Players, dollars | about $9 | about $61 | about $35 |
| The bound × the games | 198 million | 63 million | 130.5 million |
| Dollars with interviewers and caretakers | about $19 | about $71 | about $45 |

The $10 for interviewers and caretakers is a third of round 4's $6 and $23 (6 machines, not 18), when the
interviewers were Sonnet. C's figures take each model at its round 4 effort: one effort for both was never run,
so they and its two bounds are the weakest.

**How much of the week's allowance a play test takes is not known [U].** A session cannot read the plan's own
count, and the client's weighted tokens are not that count. The first machine gives the first real number: the
owner's `/usage` reading before it starts and after its three games end.

## 3. What must be true first

1. The audit's last landing is on `dev`: a machine reads the authorized list and the spending approval from
   `dev` on GitHub, never from its own checkout [V].
2. The game the players test is built from `dev` with the batch of changes in it, and all checks the change
   needs have passed. Nobody rebuilds while a player runs.
3. The three tickets the owner held for after the audit are built (TLS-156, the saving only; TLS-163; TLS-136 with
   the simulator's next change; ledger O84), and TLS-263 and TLS-264 (ledger O94). If no change of the simulator
   comes before the play test, TLS-136 is not built, and the next session asks the owner whether the test starts
   without it. `docs/NEXT_SESSION.md` has
   TLS-269 built with TLS-263 and TLS-264; the orchestrator approved it. Before either is used, the owner sees the new sentences
   of the Badge note (TLS-263) and, with this request, the first list of this round's questions (TLS-264; ledger
   O94). No such list exists yet. The yes for the sentences is recorded in TLS-263, the yes for the list with the
   round's job (section 6).
4. Before this request can be approved, the owner has answered points 50, 53, 54 and 55 of `owner-questions-4.md`:
   50 (three rare cases in the carried token total) and 55 (a fingerprint of a job's settings) bear on the bound
   and the yes; 53 (a game on another ROM) and 54 (the backup after a mistaken fresh start) on a machine that is
   replaced or restored, which a failure can call for (only on a new yes, section 4). The model is left to point
   10 (section 2), answered too. Where the answer to 50 or 55 is A, it is built before the first paid game.
5. The spending approval on `dev` covers the round. Once the audit's last landing is on `dev` its standing part
   covers script-only checks only, and `python3 agents/orchestrator/job_auth.py list` says that no players' job
   could start [V, Dec 31]. A change of `agents/orchestrator/authorized_jobs.json` or of `job_auth.py` needs a
   second party's word at the push for guard `approvals`. A change of `agents/config/resources.yaml` needs both
   words, for `approvals` and for `gate-inputs`, because both guards name it (`agents/config/test-routing.yaml`;
   `docs/WORKFLOWS.md`, "Which checks for which change").
6. Each job that may start is in `agents/orchestrator/authorized_jobs.json` on `dev`, with the owner's dated yes,
   its words and its last day. The list is empty today [V].
7. `pool.players_run_measured` stays `false` until the owner's dated decision in section 4, step 2 [V].
8. A commit that writes an approval follows the rules below.

### Commits that write an approval

An approval is never written alone, because tests hold its state (`test_scheduler.py`, class `AsRecorded`: "A new
approval changes these"). An approval here is the round's entry in `agents/config/resources.yaml`, a job in
`agents/orchestrator/authorized_jobs.json`, or the flag `players_run_measured`. Each commit that writes one also:

- changes, in the same commit, the tests that pin that value (first table);
- writes the reference page again, in the same commit: `python3 agents/orchestrator/reference.py`, then the same
  with `--check`. `docs/ops/reference/queue-and-locks.md` shows the settings; a job alone leaves it as it is;
- is under a ticket of the round with `needs_owner: yes`, filed when the yes is given, with the owner's words
  recorded by `python3 agents/tickets/ticket.py yes ID DAY "WORDS"`. Changing a test is changing a check.

The pins, as found by reading [V]. The test folders were not run: a further test that the gate finds is changed
in the same commit, under the same ticket.

| What is written | File and test | What it asserts today, or why it breaks |
|---|---|---|
| a job | `tests/tools_check.py`, `test_the_real_list_authorizes_nothing_yet` | the real job list is `[]` |
| the round's entry | `agents/orchestrator/tests/test_scheduler.py`, `test_a_check_is_planned_and_started_after_the_old_end_day` | the real `covers` is the script-only kinds on 5 machines with no end day; there is no `spending.rounds` |
| the round's entry | `agents/orchestrator/tests/test_locks.py`, `test_what_the_owner_set_and_what_must_agree` | the marks are 150, 300 and 450 million; `covers` is 5 machines with no end day; there is no `rounds` |
| the round's entry | `tests/tools_check.py`, `test_play_of_a_paid_round` | it puts a `rounds:` of its own into the real settings; beside another one they are refused: "the key 'rounds' twice" [V: tried in memory] |
| the round's entry | `test_scheduler.py`, class `AsRecorded`: `test_a_covered_kind_runs_on_a_pool_slot_until_the_last_moment`, `test_a_sixth_machine`, `test_a_kind_it_does_not_name`; `agents/orchestrator/tests/test_sim_jobs.py`, `test_the_yes_is_the_callers_and_is_written_as_given` | they plan with the real settings on a made-up clock of Dec 30. An entry with a later yes holds every job that costs tokens on that clock [V: the settings' check tried in memory] |
| the round's entry, only if the yes is dated after Jan 5, 2027 | `test_scheduler.py`, `test_a_replay_with_an_approval_of_its_own_takes_no_real_round`, `test_a_lost_slot_a_long_run_and_the_second_failure`, `test_not_without_the_spending_approval` | the same, on made-up clocks of Jan 5 and 6, 2027 |
| the flag | `test_scheduler.py`, `test_no_players_job_on_a_pool_machine_before_one_was_measured` | the real `players_run_measured` is `False` |
| the entry, the flag or new marks | `agents/orchestrator/tests/test_reference.py`, `test_the_repository` | `reference.py --check` finds no page that differs |
| new marks, if a yes names them | `test_locks.py`, the test above | the marks |

Such a commit changes files of more than one guard (`agents/config/test-routing.yaml`). The push needs a word for
each guard from a second party (the owner, `code-reviewer` or `qa-release`), never from who built the change:
`python3 agents/orchestrator/pre_push.py --approve NAME --by WHO --why "..."`. The word is for one commit.

| The commit writes | Guards | Checks the gate asks for |
|---|---|---|
| the round's entry | `approvals`, `gate-inputs` (the settings), `test-folders` (the orchestrator's tests), `check-scripts` (`tools_check.py`) | `docs`, `evidence`, `tickets`, `config`, `orchestrator-tests`, `tools` |
| a job | `approvals` (the job list), `check-scripts` | the same six |
| the flag | `approvals`, `gate-inputs`, `test-folders` | the same six |

**When the round is over**, by success or by rollback, the job leaves the list, and the job's pin goes back in the
same commit. About the round's entry: `job_auth.py` lets no job start under an entry after its `until`. Whether
the entry is then removed is not defined in the repository. While it stays, its pins stay as changed. A rollback
removes it (section 7).

## 4. The order of events, once the owner has said yes

No player has run under a token bound or with `END_BADGE`: both were tried with stand-in files only
(`docs/WORKFLOWS.md`, "Players"). The play line has taken a job since Dec 29, and `agents/results/rounds.md`
records no players' round after that.

**A job that fails, or a machine that is lost, waits for a new dated yes of the owner (O34, O50).** Until then
the job is not typed again and no replacement machine is started. So:

1. ONE job on ONE machine: `play18-m1` (section 5), its three games played to their end, then measured.
   `play18-m1` is itself the one measured run on a cloud machine that O50 asks for: that is this request's reading
   of O50 and of the comment in `agents/config/resources.yaml`, and the words of the first yes say it (section 6),
   so the owner confirms it. Only this job is written into the list (with its pins, section 3), so no other
   machine has a job it could start. The line `agents/players/fleet.sh play JOB=play18-m1` reads the job from
   `dev`, not the queue, so the queue's hold on `pool.players_run_measured` does not reach it: the hold is this
   order and the owner's yes. Under B: about 7 million weighted tokens and $10 for its players, 10.5 million by
   the bound [E].
   - Before the start, the owner reads `/usage`.
   - After the launcher has ended, the orchestrator reads on the branch each game's `status.json` (its state;
     `started` and, once a game has ended, `ended`, which give the first wall-clock figure; `used_tokens`, in single tokens, against the
     bound), `interview.md` and session logs
     (`agents/saved_runs/NAME/`; from the logs the players' non-cached tokens: input, cache writes and output), and
     `playthrough_runs.csv` and `interview_cost.csv` (`agents/results/`). It reads the machine session's usage (the
     caretaker's tokens). Git carries neither `interview.log` nor `backup-failed.log`, and nothing sends them back
     by itself: what the orchestrator gives the machine with its start line must ask for them in a committed file
     (section 5, step 5). A game can still be `playing` then: `STOP_AT` has passed, or two sessions in a row
     added no play time (`playthrough.py`, `play_on`). It is measured and reported too.
   - The owner reads `/usage` again. The orchestrator reports both readings and the figures.
2. The owner's dated decision on `pool.players_run_measured`, after that report: a reviewed change of
   `agents/config/resources.yaml` on `dev`, with its pin, the reference page and the words of section 3. Until
   then no other machine starts. If the owner does not set it, the fault becomes a ticket.
3. Only then, on a yes of its own, jobs `play18-m2` to `play18-m6` are written (with their pins, section 3) and
   started as machine 1's was.
4. While games run: reading and research only. Nothing is built and nothing is merged into the game, and
   proposals wait until each team has read its part of the play test (O92).
5. The round is collected from the branches (`docs/WORKFLOWS.md`, "A round's evidence") and the owner gets the
   round's row for `agents/results/rounds.md` with what it cost. The jobs leave the list, with their pin
   (section 3, "When the round is over").

## 5. The operations, the machines and the jobs

Names are proposals; none is in the repository yet. A job's branch must be the name of the cloud session's branch,
and the machine checks it (`job_auth.py`).

| Machine | Job | Types (the three games it plays) | Branch |
|---|---|---|---|
| 1 (first, alone) | `play18-m1` | NORMAL, FIGHTING, FLYING | `claude/p18-m1` |
| 2 | `play18-m2` | POISON, GROUND, ROCK | `claude/p18-m2` |
| 3 | `play18-m3` | BUG, GHOST, STEEL | `claude/p18-m3` |
| 4 | `play18-m4` | FIRE, WATER, GRASS | `claude/p18-m4` |
| 5 | `play18-m5` | ELECTRIC, PSYCHIC, ICE | `claude/p18-m5` |
| 6 | `play18-m6` | DRAGON, DARK, FAIRY | `claude/p18-m6` |

The settings of every job, under B. `job_auth.py` asks for all of them but `END_BADGE` (`REQUIRED`):

| Setting | Value (B) | What it is (where it is read) |
|---|---|---|
| `TYPES` | the table above | the machine's types |
| `TAG` | `p18` | the runs' names (`TYPE-average-STARTER-p18`) |
| `MODEL` | `sonnet` | the players' model; no default (`batch.sh`) |
| `EFFORT` | `low` | the thinking of a turn |
| `LEVELS` | `average` | one kind of player, as in round 4 |
| `STARTERS` | `0` | one starter for every type. Round 4's Sonnet line chose a starter per type; one job names one list for all its types |
| `J` | `3` | three games at once |
| `TRAVEL` | `mixed` | half the games explorers, half flyers (`playthrough.py`, `travel()`) |
| `INTERVIEW` | `1` | one interviewer a machine |
| `GAME_KTOKENS` | `3500` | no further session once a game has used this many thousand weighted tokens |
| `END_BADGE` | `8` | the games end at the 8th Badge (O54) |
| `STOP_AT` | a moment in seconds since 1970, named by the owner's yes | no session starts after it; `0` would let the games run to their end |
| `HOLD_FIVE`, `HOLD_WEEK` | `0.85`, `0.80` | the two holds, as in round 4 |

**Under A:** `MODEL=haiku`, `EFFORT=high`, `GAME_KTOKENS=11000`; the rest is the same.

**Under C:** nine types (proposed: those of machines 1 to 3), twice: jobs `play18-s1` to `s3` with `MODEL=sonnet`,
`TAG=p18s` and `GAME_KTOKENS=3500`, and `play18-h1` to `h3` with `MODEL=haiku`, `TAG=p18h` and
`GAME_KTOKENS=11000`, on branches of their own. All six name one `EFFORT`, which the yes names. Temper and travel
go by type and starter (`playthrough.py`), so each pair plays the same way. The first machine then measures one
of the two models only. This is a sketch: option C is not written out. On an answer "10 C" this request is written
anew for it (job names, types, branch names, the words of a yes) before anything starts.

The commands, in order, after the owner's yes (`[...]` is filled from the yes; the orchestrator runs them). First
it files the ticket of section 3 and records the yes in it.

1. The round's entry under `spending:` in `agents/config/resources.yaml` (a reviewed change, which goes to `dev`
   in step 4):
   ```
   rounds:
     - round: play18
       kinds: [targeted-play, fleet-share]
       machines: 6
       until: "[the last moment, like 2027-01-02T19:00:00Z]"
       approved_on: "[the yes's day]"
       owner_words: "[the owner's words, as said]"
   ```
   Both kinds are named: the play line needs both (`job_auth.py`, `play_fault`). With it go its pins and the
   reference page (section 3).
2. In the orchestrator's checkout, the ROM of the commit the job will name: `make -j4`. The first list of this
   round's questions (TLS-264) must be in that commit: where its file lives is defined when TLS-264 is built [U].
   Without the file the interviewer asks as before (TLS-264 says so), and the ticket names nothing that would report
   that the approved list was not used [U], so the orchestrator checks that the file is there before step 3.
3. For machine 1 only:
   `python3 agents/orchestrator/scheduler.py authorize play18-m1 --branch claude/p18-m1 --date [the yes's day] --words "[the words of the yes]" --expires [its last day] --round play18 TYPES="NORMAL FIGHTING FLYING" TAG=p18 MODEL=sonnet EFFORT=low LEVELS=average STARTERS=0 J=3 TRAVEL=mixed INTERVIEW=1 GAME_KTOKENS=3500 HOLD_FIVE=0.85 HOLD_WEEK=0.80 STOP_AT=[the moment] END_BADGE=8`
   It writes the job, with the checkout's commit and ROM, into `agents/orchestrator/authorized_jobs.json`. With it
   goes its pin (section 3).
4. The settings, the job list, the pins and the reference page are committed and pushed to `dev`. As one commit it
   writes the entry and a job, so it needs the words for `approvals`, `gate-inputs`, `test-folders` and
   `check-scripts` (section 3).
5. The orchestrator starts one cloud session for machine 1: its branch is `claude/p18-m1`, its seat `caretaker`,
   Haiku at medium effort (`agents/config/models.yaml`). It gives it the brief `agents/players/fleet_machine.md`
   with `TYPES="NORMAL FIGHTING FLYING"`, the line `agents/players/fleet.sh play JOB=play18-m1` and the commit
   (the brief's step 1). With them it asks one more thing, which the brief does not: write the `skipped` lines of
   `interview.log` and any `backup-failed.log` into a file under `agents/results/` (not ending in `.log`, which
   git ignores there) and commit it, also when the launcher is gone. **Not defined in the repository:** how the
   session is started with that branch name, model and effort.
6. On the machine (the brief): `make -j4`; `bash agents/mcp/setup.sh` if `agents/mcp/mgba/` is missing;
   `uv run tests/play/smoke.py NORMAL FIGHTING FLYING`.
   `python3 agents/orchestrator/job_auth.py play play18-m1` prints the job's settings, or why it may not start
   (exit 3), and starts nothing. Then `agents/players/fleet.sh play JOB=play18-m1`, and nothing else on that line.
7. When every game has ended (`done`, `stuck`, `spent` or `parked`), the machine runs the brief's step 4
   (`playthrough.py --report`, `backup.py save`, `album.py`, commit, push). Where the launcher is gone and a game
   is unfinished, step 4 does not start: the brief has the machine report it in its own session and wait. The
   keeper still commits and pushes saved games and reports once more, within 15 minutes (`keep.sh`). Then the
   reading of section 4, step 1.
8. Machines 2 to 6, on their own yes, after section 4, step 2. First step 1 again, on the same entry (a round
   has only one): its `until` becomes the second yes's moment, with that yes's day and words. Then steps 2 to 7
   with their own names, types and branches, each commit with its pins, the reference page and its words
   (section 3).

## 6. The words of the yes

The scripts check that a job has a dated yes with some words and whole settings; they do not read what the words
say. So the yes names the job, its last day, where its games end, the token bound of one game and the model (O50,
O51, O54), and the orchestrator copies it as said. The first yes, under B:

> Yes to the first small play test, round play18: 18 games, one a type, starter 0, average players, travel mixed.
> The players are Sonnet at low effort. Each game ends at the 8th Badge, and gets no further session once it has
> used 3,500 thousand weighted tokens. The interviewers are Haiku at medium effort, and each machine's own
> session, Haiku at medium, looks after it. Only machine 1 starts now: job play18-m1, the types NORMAL, FIGHTING
> and FLYING, on branch claude/p18-m1. It is also the one players' run on a cloud machine that is to be measured:
> it starts while pool.players_run_measured is false. I have seen the new sentences of the Badge note (TLS-263),
> and they may be used. I have read the first list of this round's questions, shown with the request, and it may
> be used. A job that fails, or a machine that is lost, waits for a new dated yes of mine; nothing is started
> again before it. No session starts after [the moment]. This yes is good until [the day], at most seven days from
> today. The round covers up to six machines until [the moment], of the two kinds that start players. Machines 2
> to 6 start only on a second yes of mine, after I have read machine 1's run and decided
> pool.players_run_measured. This yes covers no simulation, no fleet check and no other round. A ticket records
> this yes, and the tests that hold the approval's state are changed to this state in the same commits, and back
> when the round is over.

The second, after machine 1:

> I have read machine 1's run. Set pool.players_run_measured to true. Yes to jobs play18-m2, play18-m3, play18-m4,
> play18-m5 and play18-m6 of round play18: 15 games, with the types and branches of the request's table and
> machine 1's settings: Sonnet at low effort, each game to the 8th Badge, no further session once a game has used
> 3,500 thousand weighted tokens. A job that fails, or a machine that is lost, waits for a new dated yes of mine;
> nothing is started again before it. No session starts after [the moment]; the round runs until then. This yes is
> good until [the day]. A ticket records this yes, and the tests that hold the approval's state are changed to
> this state in the same commits, and back when the round is over.

Under A each yes says "Haiku at high effort" and "11,000 thousand" instead. Under C no words are written here
(section 5).

## 7. The rest of what a request for paid work holds

| | |
|---|---|
| Exact operations | section 5 |
| Teams and seats | `player-experience.player` (18 games), `player-experience.interviewer` (6), `caretaker` (6: the machines' own sessions), all in `agents/config/models.yaml`; the orchestrator starts the machines and reads them. No team lead runs under this yes: the teams' reading (`agents/teams/README.md`, "The cycle", step 6) is asked for on its own, with its seats and tokens |
| Model and effort, proposed | players: Sonnet at low (section 2). Interviewers and caretakers: Haiku at medium, their seats |
| Tokens, weighted | players: about 42 million under B, 94 under A, 68 under C [E]. Interviewers and caretakers: not known [U]; the first machine measures both (`interview_cost.csv`; its session's usage). So the total is not known: at least the players' figure |
| Tokens, the maximum | players: 63 million under B (18 × 3,500 thousand), 198 under A, 130.5 under C, and each game's last session on top (about 0.17 million for a typical session of round 4, not a largest one [E: median tokens over median sessions]). A replaced machine can begin a game's count again. Nothing bounds the interviewers' or caretakers' tokens [U] |
| Tokens, not weighted | not known [U]: the report keeps weighted tokens only |
| Tokens, non-cached | not known [U]; machine 1 measures it from its games' session logs (section 4, step 1) and the caretaker's from its session's usage. `interview_cost.csv` keeps the interviewers' tokens weighted only, so theirs stays not known |
| Dollars | players: about $61 under B, $9 under A; with interviewers and caretakers about $71 and $19 [E, section 2]. The players' figures are a floor: sessions that the launcher stopped add no dollars (`playthrough.py`, `cost()`). No bill was read [U] |
| Marks | `spending.marks` holds 150, 300 and 450 million weighted tokens today, where the orchestrator stops and asks; they are the audit's (`docs/NEXT_SESSION.md`). A yes may name marks for the round. Under A the total of the bounds, 198 million, passes the first. New marks have pins of their own (section 3) |
| Cloud resources | 6 cloud sessions, each on 4 cores with three games at once, on branches `claude/p18-m1` to `claude/p18-m6`, and the orchestrator's session [E: as proposed]. About 19 sessions ran at once in round 4 before a start was refused [V, `docs/HANDOFF.md`]. The play line takes no slot of the queue (`pool.slots`, 18; O85) |
| Wall-clock time | not known [U]. No stored record of round 4 holds a start or end time. Its `play_hours` (median 10.1 under Sonnet, 11.6 under Haiku [V]) are the game's own clock, which stands still while a player thinks, and say nothing about the time on a clock. `docs/HANDOFF.md` says "about three hours" for a machine's three games, with no record behind it [U]. The holds make games wait, so it can be much longer |
| Safety checks | The play line starts nothing unless `dev` holds the job with the owner's dated yes, its last day, branch, commit, ROM and every required setting, and a spending approval that covers both player kinds for its round; the checkout's sources and ROM must be the job's [V, `job_auth.py`]. A change of the list needs a second party's word at the push, and one of the approval both words (section 3, item 5). The bound stops further sessions of one game. The two holds. `keep.sh`, started by the line, pushes saved games every 15 minutes [V]. **Not in force for a start by hand:** `pool.players_run_measured`, the queue's time limits, its slot count and its rule of no second try; typed again, the line can start the job again [V, `docs/WORKFLOWS.md`, "Players"]. No script holds the owner's rule that a failed job waits (section 4) |
| Stopping and cleanup | The orchestrator ends a machine's cloud session with the session tool; what was pushed stays on its branch. On a machine, `batch.sh`'s header says that `kill -- -PID` with the id in `agents/results/batch-p18.pid` stops the launcher and its games (not tried). Taking the job off the list on `dev` keeps it from starting again; it stops no session that runs. **Not defined in the repository:** a command that stops the players a dead launcher left running. Tokens spent cannot be taken back |
| Rollback | remove the job from `authorized_jobs.json` and the entry `play18` from `spending.rounds` on `dev`, put their pins back and write the reference page again, in the same commit and with its words (section 3), and end the session. The saves and reports stay on the branch. A play test changes no ROM and no game file |
| It succeeded when | machine 1: its three games ended `done` (8th Badge) or `spent` (the bound), with their reports and interview answers, and the owner decided `pool.players_run_measured`. The round: all 18 ended so, the collection's manifest names no fault and the cost is in the round's row |
| It failed when | a machine's games do not start, or start twice; a game ends `stuck`, is still `playing` when its launcher has ended, or runs past its bound by more than one session; a saved game is lost; a machine's games end with no interview answer at all; `backup-failed.log` is still there after a later push. Then no further machine starts, the job is not typed again and no replacement machine is started without a new dated yes (section 4), the job leaves the list on `dev` (section 3), the fault becomes a ticket, and the owner is told what was spent |

## 8. What this page does not ask for

A full round of 126 games; a simulator job on a cloud machine; any change of the game. Each keeps its own yes.
