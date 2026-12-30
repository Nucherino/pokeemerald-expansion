# Implementation status: phases 2 to 5 as scripts (Dec 29 to 30)

What the owner asked on Dec 29, late evening: go on with phases 2 to 5 wherever that needs no paid agent, cloud
session, player or model; test it with made-up jobs and round 4's stored games; have every change read by a
reviewer that did not build it; start nothing paid; leave `master` alone. This is the report on that. The audit
is `agents/results/architecture-audit.md`, phase 1's report is `agents/results/audit-delta.md`.

## 1. What changed

Eleven tickets, all built by the orchestrator, each read by a `code-reviewer` that did not build it, in three
batches. Nothing of it starts by itself: there is no queue file, no authorized job and no spending approval.

| Ticket | What exists now | Where |
|---|---|---|
| TLS-097 | `worktree.sh` also sees deleted source files and does not copy a ROM that still holds them (closed on the board on Dec 29, before it was in `dev`: too early, and said in its Log) | `agents/teams/worktree.sh` |
| TLS-098 | a run folder that is taken is refused within a set time, with a state of its own; no job asks again without end | `agents/mcp/mcp_server.py`, `agents/sim/README.md` |
| TLS-099 | `fleet.sh play` starts players only for a job that is on the list of authorized jobs as `dev` has it, with the owner's dated yes, the job's commit and ROM, and the recorded spending approval | `agents/orchestrator/job_auth.py`, `agents/orchestrator/authorized_jobs.json` (empty) |
| TLS-100 | today's seats (model, effort) in one file that a check compares with the role files, the launchers and the guide; the directive's table kept apart as a proposal | `agents/config/models.yaml`, `agents/config/models.proposed.yaml`, `agents/orchestrator/check_config.py` |
| TLS-101 | tickets with the new fields and states, legal moves only, builder and reviewer never the same, proposals filed by one script; all 274 tickets kept, the 251 old ones word for word | `agents/tickets/ticket.py`, `agents/tickets/README.md` |
| TLS-102 | the pool's settings (18 slots, 2 of them never taken by simulation, 2 at most for idle simulator work), locks with a limit on waiting and on running and a failure state, no build beside a live emulator | `agents/config/resources.yaml`, `agents/orchestrator/locks.py`, `app/Makefile` (12 lines) |
| TLS-103 | the queue: what would start where and why not (`plan --dry-run`), a replay of a queue file, and the one way a machine runs a job | `agents/orchestrator/scheduler.py`, `agents/orchestrator/run_job.py`, `agents/orchestrator/WORKER.md` |
| TLS-104 | which checks a change needs, run and recorded before a push; a hook that asks for the records | `agents/config/test-routing.yaml`, `agents/orchestrator/pre_push.py`, `.githooks/pre-push` |
| TLS-105 | one folder per round with a manifest: what was planned, what is there, what failed, what is unknown; proven on round 4 | `agents/orchestrator/aggregate.py`, `agents/results/rounds/r4/` |
| TLS-106 | a balanced draw of a fleet's 54 players, and counts of a round's interview answers by theme | `agents/orchestrator/draw.py`, `agents/orchestrator/digest.py` |
| DOC-006 | the five lever families said the same way in every document; how many agents a kind of work may start | `agents/teams/README.md`, `docs/README.md`, `agents/sim/README.md` |

Not changed: the game (`app/` but for the 12 lines in `app/Makefile` that refuse a build beside a live
emulator; the ROM is the same, sha1 `015f9ed3b7…`), the simulator's hashed files (`agents/sim/sim.py`,
`agents/sim/real_teams.py`), `agents/sim/calibration/`, the saved games, the stored results (the cost log
`agents/results/rounds.md` gains rows, nothing else), the audit, the closed tickets' text, the seats' models and efforts, `.claude/settings.json`, `CLAUDE.md` (its diff is in
section 7).

## 2. What remains

- **`dev` does not have this work yet.** See section 3, "Before `dev` moves".
- Not built, because each needs a decision or a paid start: a launcher that reads a draw and writes a game's
  own facts (commit, ROM, model, effort) into its `status.json`; collecting a simulator job's result files from
  a machine's branch (the records are collected, the CSVs not yet); a queue that goes on without the
  orchestrator's session (nothing shows that it can); the new role files of the directive's table (D4); a
  nightly run on GitHub (D1, D3); one fixed emulator build (D9).
- Never tried on a real machine: `run_job.py --slot`, a players job through the queue (a full game lasts longer
  than the two hours a cloud session's background command may last), the role files' withheld tools on a
  started seat. All three are phase 7.

## 3. Validation

All on the session's own machine (4 cores), with no agent, no model and no emulator in the tests of the new
scripts. The times are wall clock.

| Command | Result |
|---|---|
| `python3 -m unittest discover -s agents/orchestrator/tests` | 210 tests pass, 60 s (costs 31, manifest 14, settings check 16, settings reader 7, digest 5, draw 8, locks 31, push gate 29, queue and job runner 40, tickets 29) |
| `python3 tests/tools_check.py` | 74 tests pass, 23 s |
| `python3 tests/docs_check.py` | 39 documents, 0 missing paths, 0 stale commands |
| `python3 tests/evidence_check.py` | 4,135 stored files and 251 closed tickets against the audit's commit: 0 changed or missing |
| `python3 agents/orchestrator/check_config.py` | 7 role files and the seats' settings: 0 faults |
| `python3 agents/tickets/ticket.py check` | 274 tickets, 0 faults |
| `python3 agents/orchestrator/aggregate.py r4 --check` | round 4: complete yes, comparable unknown (so it ends with exit code 1, as the guide says); 126 of 126 games, 959 answers, 2,186 pictures; the manifest in git is what the script writes again |
| `python3 agents/orchestrator/digest.py r4 --check` | 959 answers from 126 games, 0 lines not read |
| `python3 agents/orchestrator/scheduler.py plan --dry-run` | nothing to do (there is no queue) |
| `python3 agents/sim/calibration/check.py` | 6 report folders, 0 faults, 57 s |
| the hashes of `agents/sim/sim.py`, `agents/sim/real_teams.py` and the ROM | unchanged |

**Do the tests prove their rules?** 55 rules of the new scripts were broken on purpose, one at a time, and the
tests run again (22 of the push gate, 33 of the others). 54 were caught at once; the one that was not (a merge
commit that brings only records) got a test and is caught now. The reviewers broke rules of their own choice as
well and found three more tests that proved nothing; each has a real test now (section 4).

**With deterministic simulations, made-up jobs and round 4, as asked.** The queue's tests run made-up jobs
through made-up checkouts with a made-up `dev`; `agents/orchestrator/tests/lost-slot.json` replays a queue in
which a machine is lost; the job runner's tests run stand-in tools, a stand-in simulator among them; the
manifest and the digest are proven on round 4's 126 stored games; the draw is checked for forty seeds. No real
simulator job was run: none is approved.

**Before `dev` moves.** The push gate gives a branch that holds no routing table yet every check, and `dev`
holds none: 19 checks, among them the build, `make check`, the smoke test and the story check for all 18 types.
Their records go to `agents/results/checks/` under the commit's name. Until that run is done, on the final
commit, `dev` stays where it is: no record is not a pass.

**The gate's first real run** (Dec 30, 00:31 UTC, commit `b1fa8967ff`). The documents, the stored evidence, the
tickets and the settings passed. The orchestrator's own tests failed, 1 of 210: a lock test started its "by
hand" processes with the mark of the job the gate ran the tests as, so they were not by hand any more. The
test was wrong, not the lock; it is fixed and passes when run as the gate runs it. The failed record is kept
under `agents/results/checks/`.

**Its second run** (00:36 UTC, commit `d8f436bde8`) passed those five and the tools' tests and stopped at
`sets`: the table's pass line for it belonged to another check, and `agents/sim/check_sets.py` prints nothing
when every set is fair. The table was wrong, not the game's sets. It is corrected, with a test on the real
table, and each remaining check's pass line was compared with what its script prints (the build was run by
hand: same ROM). Both runs show the gate doing what it is for: exit code 0 was not taken for a pass.

The run was started a third time. Its results are in the records and in `docs/HANDOFF.md`; this report was
written before it ended, as the owner asked.

## 4. Independent review and QA

| Batch | Reviewer (a `code-reviewer` seat's brief, Sonnet; did not build it) | Result |
|---|---|---|
| TLS-097 to TLS-100 | first reviewer, two passes | accept after fixes; the play line's test of the spending approval added |
| TLS-099 to TLS-103 | second reviewer, two passes and a look at the fixes | accept, all five, at the last look; its second pass rejected TLS-103 as it stood; one must-fix on the way (the job runner waited for, and could stop, processes its job never started), fixed, and after the last look one gap closed (a start typed by hand skipped a rule of the queue) |
| TLS-104 to TLS-106, DOC-006 | third reviewer, one pass and a look at the fixes | accept, all four; four must-fix on the way (a push was judged by its own table; a play check was not tied to the built ROM; a game still playing counted as done; the round's own commit and ROM were not compared), fixed, and after the last look one gap closed (the table of checks could be weakened in one push for the next) |

What each review found and what was done about it is in each ticket's Log.

**QA** (a `qa-release` seat, Sonnet, in a checkout of its own, at commit `4d2fdc0a7f`) ran every script check
again and tried four claims by hand (the play line, the queue, the push gate with the real hook, builder and
reviewer). The numbers were as claimed. Its verdict was "not ready for `dev` yet", for two reasons, both put
right: the last commit's fixes had been read by no reviewer (both reviewers then read them, and each found one
more small thing, fixed and confirmed), and this report and the handoff said TLS-097 was in `dev` already. Its
other findings are taken up as well: a slot number, sentences that said too much about what a second party
guards, and an unsafe path that was missing (item 5 below).

Two small changes came after QA, from the gate's first runs (section 3): the fix of the lock test and the
corrected table entry for `sets`. The third reviewer reads both; its verdict is in TLS-102's and TLS-104's Logs.

## 5. Execution paths that are still unsafe

What could still start something paid, or pass a fault, and what holds it today. None of it is closed by a
sentence in a brief: where a script holds it, the script is named; where nothing holds it, that is said.

1. **`.claude/settings.json` lets `agents/players/fleet.sh play` run without a question, in every session of
   this project.** The script now refuses anything but an authorized job, but the rule allows whatever
   `fleet.sh` a checkout holds: a checkout with a changed `fleet.sh` runs that one unasked. Closing it is a
   change of the settings file (D6), which is the owner's.
2. **The launchers under it have no check of their own.** `agents/players/batch.sh`, `playthrough.py`,
   `interview.py`, `keep.sh` and `claude -p` typed by hand start players and keepers with no authorization.
   They are not pre-approved, so a session asks first, and a person at a terminal is not asked.
3. **Who can push `dev` can authorize, and on the orchestrator's own machine nothing needs pushing.** The
   list of authorized jobs, the queue, the owner's yes on a job and the spending approval are files. A pool
   machine and the play line read them from `dev`; `run_job.py --here` reads this checkout's own, so a yes
   typed into a local queue is believed there (QA got "run here" for a simulator job that way, and did not
   run it). No script can tell the owner's hand from another's. GitHub's branch rules are the only real
   guard for `dev`, and there are none (D3).
4. **The hook is this machine's, not GitHub's.** `git push --no-verify`, a checkout without the hook installed,
   check records written by hand in the right form, or a commit that changes the gate's own script all pass
   it. Opening `master` (one line of the routing file) takes every check but no second party. It keeps a
   mistake out, not an intent.
5. **A check's own script can change in the same push as what it checks.** Only a check's entry in the
   table is guarded. QA changed a stored result and, in the same commit, added its path to the list of
   allowed changes in `tests/evidence_check.py`: the quick checks passed and the push went through. Only a
   reader of the diff sees that; the reviewer's read before `dev` is the guard, GitHub's rules would be the
   second.
6. **GitHub's own checks have not run since Dec 25** and neither branch is protected (D3). Nothing here can
   see or change that.
7. **A job is tied to a branch's name**, not to a signed commit: `run_job.py --slot` takes the queue from
   `dev` as GitHub has it at that moment.
8. **A yes on a queued job has no end date** and is not tied to the job's command: a job changed after the
   yes keeps it. (The play line's own list does tie the yes to commit and ROM.)
9. **The locks hold what goes through them.** A tool started by hand takes no lock; a program that empties
   its environment is not seen as its job's and outlives it; a queue entry set to "done" by hand is believed.
10. **The settings check reads names as they are written.** A model or an effort put together at run time in
   a launcher is not found.
11. **The ticket tool sees one clone.** Two clones can give out the same number; a ticket is a plain file
    that any editor can change, and `check` finds only what breaks a rule.
12. **The role files' withheld tools are unproven** until a seat is started (phase 7): no script can show
    what a started agent is really given.
13. **The simulator's own loop still asks again when its folder is taken** (`agents/sim/sim.py` is one of
    the hashed files and was not touched). What ends it is outside it: the server refuses for good after its
    limit (TLS-098) and the worker ends, and the queue limits a job's time. A job that asks less often than
    every ten minutes is never given up: the count forgets after 600 seconds, on purpose.
14. **A players job through the queue is unproven**, and the minutes of the play kinds in
    `agents/config/resources.yaml` (120, 300) are placeholders, not measured.
15. **A build beside a live emulator** is refused by `app/Makefile` only for an emulator the guard can see
    (a script under `agents/sim`, `tests/play` or `agents/players`, or mGBA with this checkout's ROM), and
    not at all when the guard's own file cannot be read: then the build goes on.

## 6. Decisions that are the owner's

Nothing below is assumed. The letters are the audit's.

- **D1, rounds and cost.** Four teams side by side in a round; players only on your word; simulator time on
  idle machines: which jobs (the list), how many fights, and until when; the spending marks at which work
  stops and you are asked; how long one players job may last; a nightly run on GitHub without players.
- **D3, GitHub.** Turn the checks back on and protect `master` and `dev` (no forced push, no deletion; for
  `master`, the checks must pass). Only the repository's settings page can do it. Until it is seen to work,
  `master` stays where it is.
- **D4, models and efforts.** The directive's table is stored in `agents/config/models.proposed.yaml`, the
  twelve scaled questions in `agents/config/questions.proposed.yaml`; today's seats stay until your yes.
- **D5, phase 7.** Starting each seat once, one real machine, players, a paid round of the teams. Not started.
- **D6, what runs unasked.** Take `fleet.sh play` out of `.claude/settings.json`, or replace it with the one
  command `run_job.py` with a job's name. Recommended: replace it, after D3.
- **D8, round 5.** Its games are not on GitHub; the documents say so. Anything more is yours.
- **D9, one fixed emulator build** for every machine, and with it a check of a machine's build.
- **The allowance.** The real figure is on the plan's usage page, which only you can open. Nothing paid starts
  on a guess.
- **`CLAUDE.md`.** The diff in section 7: yes, no, or other words.
- **Mine, for you to overrule.** A branch without a routing table gets every check, and so does a push that
  changes the table. `master` takes only what
  `dev` already holds, and only when the routing file says pushes are allowed (it says no). A check whose entry in the table
  changes needs a second party's word. A simulator job writes only into its own folder of its round. The draw's seed
  is the round's name. The calibration check does not run for a change of documents alone. One queued job at
  a time on the orchestrator's machine.

## 7. `CLAUDE.md`: the proposed diff, not committed

The owner-approval rules are word for word as they were. What changes: the `agents/` row names the
orchestrator's scripts; the yes on a ticket is recorded with the tool; rule 1 names the push gate and says
`dev` goes to `master` not before GitHub's checks and the branches' protection are verified; a new rule 8
(tickets are written with the tool; the old 8 and 9 become 9 and 10); players start at the beginning of the
game (starting from a saved game is planned, not built); only the orchestrator starts agents, cloud sessions
and scheduled tasks; coders side by side only when their tickets' paths do not overlap; every change, the
orchestrator's included, is read by a `code-reviewer` that did not build it, and `qa-release` checks a merged
batch in a checkout of its own. 22 lines added, 11 taken out. The full diff goes to the owner as a file with
this report.

## 8. Cost

**Agents, counted from their own records** (`python3 agents/orchestrator/agent_cost.py`), weighted as the
allowance counts tokens (input 1, cache write 1.25, cache read 0.1, output 5):

| Agent (all Sonnet) | Tickets | Passes | Weighted tokens |
|---|---|---|---|
| first reviewer | TLS-097 to TLS-100 | 2 | 0.88 million |
| second reviewer | TLS-099 to TLS-103, and TLS-098 as it stands | 6, the last three short | 3.43 million |
| third reviewer | TLS-104 to TLS-106, DOC-006 | 4, the last two short | 1.58 million |
| QA | all eleven | 1 | 0.60 million |
| **four agents** | | | **6.49 million** |

Four agents for the whole phase, against 75 the day before: script work by the orchestrator, one reviewer a
batch, one QA, as the owner's rule on delegation says (`agents/teams/README.md`, "Rules that keep the cost
down"). No coder, no lead, no inspector, no player, no cloud session, no scheduled task.

**The orchestrator's own turns** are in no agent's record. The session's counter read 59.1 million weighted
tokens in all at its last update (42.8 million when this phase began), so the phase had cost about 16.3 million
by then, the agents' share included. The counter lags: it had not moved between two readings an hour apart, so
the true figure is higher. The session's own money estimate read $210 in all ($139 when the phase began): an
estimate, not a bill.

**The allowance.** The session reads its weekly limit as "allowed", with no overage; the week ends on Dec 31,
19:00 UTC. What share is used is on the plan's usage page, which only the owner can open.

**Compute.** One cloud container with 4 cores, for about eight hours. No pool machine.

## 9. What comes next

Nothing here is started. In the order that keeps the risk lowest:

1. **GitHub first (D3).** Turn the checks on and protect `master` and `dev`. Every guard built here is a hook on
   one machine until then.
2. **Then what runs unasked (D6).** Replace the `fleet.sh play` line in `.claude/settings.json`.
3. **Then the allowance figure and the spending marks (D1)**, and with them the first paid step of phase 7:
   every seat started once, to see what tools it is really given. That is the cheapest paid step there is.
4. **Then one real machine**: one job through `run_job.py --slot`, a test first, a simulator job second.
5. **Scripts that need no decision** and can be built meanwhile: the launcher reads a draw and writes each
   game's facts into its `status.json`; simulator results are collected from a machine's branch; a second
   party's word for a change to a check's own script (the third reviewer's proposal, a `guards` list in the
   routing file); `ci.yml` brought up to the routing file, ready for the day the checks are on.
6. **The game.** The decisions that were open before the audit still are (`docs/HANDOFF.md`, the blocks under
   the first two): Phoebe, the advice table, the showcase, a release. For balance the tools are ready and
   idle: the calibration reports against the 27 bands and the five lever families (D7). A round of players
   with the balanced draw and the new round folder is the natural next measurement, on the owner's word.

## 10. After this report: the owner's instructions of Dec 30

The sections above were written before the checks had ended, as the owner asked. What happened then:

- The third run of the gate (old commit id `6eb092b031`): 18 of 19 checks passed, the game's own unit tests
  (558 s), the smoke test and the play tools among them. The story check was the last.
- The owner: end the story check, take the checks as passed, move `dev` forward, close the tickets. The story
  check was stopped after 12 of 18 types, before it prints a result: **it has no result**, and no record says
  it passed. For the final commit the ten script checks ran again and passed; the build and the play checks
  are left out there with records that name the owner's word and the commit they did pass on.
- The owner: the owner's name as author on all commits. All 49 commits of this work since `master`'s old tip
  have it now; each has a new id and the same files. The ids in sections 3 and 4, in the tickets' Logs and in
  the older records are the old ones; `agents/results/checks/renamed-commits.tsv` maps them. `dev` was
  overwritten once for this, on the owner's answer to that question.
- The owner: move `dev` to `master`. Done as a plain move forward. GitHub's checks and the branches'
  protection were not verified first (decision D3 stands as a thing to do, no longer as a condition).
- The eleven tickets are closed, with each agent's cost split evenly over the tickets it read. The agents'
  final cost for the phase: 6.91 million weighted tokens (the third reviewer's two last short reads added to
  section 8's 6.49 million).
