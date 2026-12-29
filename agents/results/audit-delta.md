# What changed since the audit of Dec 29

Written Dec 29, in the evening (UTC), for the owner's directive of that day ("audit-driven implementation"). The
audit is [`architecture-audit.md`](architecture-audit.md): a record of the repository at commit `68370714`, kept as
it was written (`tests/evidence_check.py` fails when it changes). This report does not repeat it. It says what is
different now, which of its findings are put right, what the directive changes in its plan, and what can be built
without a decision. Like the audit it is a dated record: what happens after it is in
[`../../docs/HANDOFF.md`](../../docs/HANDOFF.md).

## 1. The result on one screen

- **The game is unchanged.** No file under `app/` changed since the audit; the ROM built here is the same, byte for
  byte (sha1 `015f9ed3b7…`). The simulator's two hashed scripts, the calibration method, the saved games, the stored
  results and the 251 closed tickets are unchanged, and a check now fails when one of them changes.
- **Nobody else changed the repository.** Every commit on `dev` after `68370714` is this session's. `master` is still
  at `68370714`.
- **Of the audit's 24 conflicts** (K1 to K24): 19 are put right in the code and the guides (for three of them, K1,
  K8 and K13, `CLAUDE.md` still holds the old sentence: it is the owner's file and was not changed), 1 is settled by
  the directive but not yet written into every document (K12), 3 wait (K5 for the models, K6 for the machines'
  brief, K9 for a new measurement), and 1 is left on purpose (K24, a comment inside a hashed file).
- **Of its 22 traps** (T1 to T22): 3 are put right (T1, T9, T11), T22 has its setting and its check but is not yet
  proven in a session with the real tools, and the rest are the work of phases 3 to 5 or are facts to be respected.
- **All ten immediate fixes of the directive are done** (section 4). Twelve tickets, each built by one agent and
  faulted by another that did not build it. Two more agents, which had built and reviewed nothing, then checked
  merged work: one checked four of the tickets, the other this report, the handoff and the last edits. Both found
  faults (section 7), and four of the twelve tickets are what they and a reader found. The other tickets had their
  builder and their reviewer, and no third check.
- **Three things in my earlier reports were wrong** and are corrected in section 7: the token counts (the real,
  weighted numbers are about 2.8 times what I gave), "16 of 16" for a check that failed on `dev` after the last
  merge, and how much of the week's allowance is used (what this machine is told does not agree with the handoff).
- **Nothing of phases 2 to 8 is built.** Section 6 lists what needs no decision; section 8 the decisions.

## 2. The state, as verified

| What | Found |
|---|---|
| Commit when the directive arrived | `3d659794` on `dev` and on the session's branch; `master` at `68370714` |
| Working tree, other worktrees, emulators | clean; none; none |
| Other branches on GitHub | one old machine branch (`claude/r5e-fighting`, Dec 28), as at the audit |
| The audit's place | `agents/results/architecture-audit.md`; named in `docs/README.md` and at the top of `docs/HANDOFF.md` |
| GitHub's checks | 79 runs; none since Dec 25, 23:22 UTC; the last two failed at the documents check. The settings page cannot be read from here |
| Protection of `master` and `dev` | none: GitHub answers "not protected" for both |
| Local hook | none installed (`core.hooksPath` is not set); no `.githooks/` yet |
| The week's allowance | a session started on this machine was told, at 18:07 and 18:15 UTC: 4% of the week used (7% for a second scope), new week Dec 31, 19:00 UTC. The handoff's block of 15:15 UTC says the week is nearly used up. Section 7 |

Of the files the audit lists "to create" (its section 11), none existed when the directive arrived. Two exist now:
`agents/orchestrator/check_config.py` (its first rule) and `agents/orchestrator/tests/`. Five more are new and were
not on its list: `agents/orchestrator/agent_cost.py`, `tests/evidence_check.py`, `tests/tools_check.py`,
`agents/sim/owner_yes.py` and `agents/sim/tests/test_tuning_guard.py`.

The tickets of the day, all closed: TLS-088, TLS-089, DOC-003 (the first batch); TLS-090 to TLS-093 and DOC-004 (the
rest of the immediate fixes); TLS-094, DOC-005, TLS-095 and TLS-096 (what the checkers of the merged result found).
None is on `master`.

## 3. The audit's findings, one by one

### Conflicts inside the repository (its section 8.1)

| # | Now | By | What is left |
|---|---|---|---|
| K1 | put right in `docs/ARCHITECTURE.md` and the teams' guide | DOC-004 | `CLAUDE.md` rule 1 still says a push to `master` runs every check on GitHub. That file follows the owner's word on GitHub (D3) |
| K2 | put right | TLS-088 | |
| K3 | put right: `balance.md`'s tools are the calibration method | DOC-004 | the brief's rewrite for the four teams (step 2.3) |
| K4 | put right: only the orchestrator writes tickets | TLS-092, DOC-004 | |
| K5 | open | | three launchers, three defaults: follows the models (D4) |
| K6 | open | | `keep.sh`'s fixed link: with the machines' brief (step 3.5) |
| K7 | put right: the orchestrator starts every inspector | TLS-092, DOC-004 | |
| K8 | put right in words: every game starts at the beginning | DOC-004 | `CLAUDE.md` still says "players start from saved games"; starting from a save is step 4.3 |
| K9 | open | | needs the matchup classes measured again first (T14): simulator time, the owner's word |
| K10, K11 | put right | DOC-003, TLS-089 | |
| K12 | settled by the directive: the five lever families of Dec 29, levels a dimension of every measurement | | not yet written into the documents; the calibration folder's own texts ("Lever 4", "lever 5") keep the numbers of Dec 28 and are not edited |
| K13 | put right in words | DOC-004 | `CLAUDE.md` lacks the condition (paths that do not overlap) |
| K14 | put right, and now counted by a script | DOC-003, TLS-093 | |
| K15 to K17 | put right | DOC-003 | |
| K18 | put right with the audit | | |
| K19 to K22 | put right | DOC-003 | |
| K23 | put right | TLS-089 | |
| K24 | left on purpose | | the comment is in `sim.py`, whose bytes are part of every result's hash |

### Traps (its section 9)

| # | Now | What is left |
|---|---|---|
| T1 | closed within one checkout: the job with an emulator on a run folder holds a lock beside it, from before the folder is touched until the emulator is closed, and a second start is refused and changes nothing (TLS-090). A job that closes its emulator and starts it again gives the folder up in between | a second simulator job in the same checkout now waits and asks again without end, where before it emptied the folder: one group of jobs at a time, and a clear stop, is the locks' work (step 3.2) |
| T2 | open | the guard in `app/Makefile` (step 3.2) |
| T3 | open; now watched | a change to `sim.py`, `real_teams.py`, the save or the harness fails `tests/evidence_check.py`, on disk or committed (TLS-091, TLS-094). The emulator build itself waits for D9 |
| T4, T13, T19 | facts | reports and manifests respect them |
| T5 to T7 | open | steps 5.1, 5.2, 3.6 |
| T8 | open | step 3.1. Until then only the orchestrator, in one checkout, files tickets (now also the rule in the lead's and the coders' role files; the inspector's and the doc-keeper's do not speak of tickets) |
| T9 | put right (TLS-089) | |
| T10 | open | check records, step 4.1 |
| T11 | put right for a changed or new file (TLS-089) | a commit that only deletes a source under `app/` leaves no newer file, so `worktree.sh` would still copy the old ROM (read in the script by the last checker, not tried) |
| T12 | open | step 3.5 |
| T14 | open | a new measurement of the classes: the owner's word |
| T15 | open | D8 |
| T16 to T18 | open | `resources.yaml`, locks and the scheduler (steps 3.2, 3.3) |
| T20 | not verified | |
| T21 | open | `aggregate.py` and the round folders |
| T22 | every role file withholds the tools; a check fails when one does not (TLS-092). Measured on a scratch project: in a session that starts with such a file, the agent is offered neither the withheld server's tools nor the scheduling tools, not on its list of tools to load later and not through a search | this session read the role files before the change, so its agents still had the tools (measured too). The first act of the next session is one probe with the real tools. Two holes stay: an agent started without a role file is offered everything, and an agent with a shell can start the command-line program or the players' launcher. The one command the project's settings allow without a question, `fleet.sh play`, no longer takes `PATH` and the like (TLS-095), but still starts paid players. The line is a setting and a rule, not a lock |

## 4. The directive's ten immediate fixes

| # | The directive | Done by | Proof |
|---|---|---|---|
| 1 | guard the old tuning scripts | TLS-088 | 4 tests in `agents/sim/tests/` |
| 2 | no run folder deleted while in use | TLS-090, TLS-096 | three cases in `tests/play/check_server.py` with two server processes; a failed start with a stand-in emulator in `tests/tools_check.py` |
| 3 | false-success exit codes | TLS-089 | `tests/tools_check.py` |
| 4 | the stale `worktree.sh` | TLS-089 | `tests/tools_check.py` |
| 5 | documentation contradictions | DOC-003, DOC-004 | `tests/docs_check.py`; section 3 |
| 6 | who owns a ticket's state and the board | TLS-092, DOC-004, DOC-005 | the lead's and the coders' role files and both guides say the same |
| 7 | player saves, memory writes, real tool permissions | DOC-003, DOC-004 ("What an agent can really do" in the teams' guide), TLS-092 | the measurement in T22 |
| 8 | missing or outdated test commands | TLS-091 | `tests/docs_check.py` now reads commands: every option written after a script, every `make` target |
| 9 | preserve historical evidence | TLS-091, TLS-094 | `tests/evidence_check.py`: the working tree and the last commit, links, line endings, modes |
| 10 | a regression test for each fix | each ticket that changes code; the three document tickets have the documents check only | `tests/tools_check.py` (49 tests), `agents/orchestrator/tests/` (39), `agents/sim/tests/` (4), the cases in `tests/play/check_server.py`. DOC-003 changed four scripts without a test; those tests came with TLS-096 |

## 5. Where the directive changes the audit's plan

The audit recommended; the directive decides. Where they differ, the directive holds.

| Subject | The audit | The directive |
|---|---|---|
| The audit's recommendations for D1 to D9 | "recommended" | not approvals: each is asked again (section 8) |
| The five levers (D7) | asked | settled: availability, mentor guidance, move and TM progression, boss construction and progression, boss AI strategy; levels are a dimension of measurement, not a sixth lever |
| Who approves art and balance (D2) | asked | the standing rule stays until the owner changes it: teams recommend and validate, the owner authorizes |
| The run folder deleted in use (T1) | with the locks, step 3.2 | an immediate fix: done |
| Sessions and scheduled tasks | "a line in every role file" | a rule: only the orchestrator starts them; checks for it; no claim that a prompt line is a lock; the real tools to be validated. Done as far as this session could (T22 above): the probe with the real tools is the next session's first act |
| Team leads | cannot start members | the same, as the way of working: the orchestrator starts every member, hands findings to the lead, receives its recommendation |
| QA | a reviewer and QA check every change | QA works in a separate checkout and never commits to the implementation branch; builder, reviewer and QA are three different identities, also for the orchestrator's own code |
| Tickets | fields and states of its section 10 | more fields (authorized paths, reviewer, tests required, dated owner approval, final disposition) and the states discovered, analyzed, proposed, approved, implementing, testing, review, complete, rejected, blocked, deferred; proposals come as a file that a central script files |
| Old tuning scripts | guarded | guarded, and never revived as normal tools; `combined_1` and `combined_2` never run on the present game |
| The machines' caretaker | Haiku at medium, recommended | Haiku 5.5 at medium, pending the owner's decision on the models |
| Waking the orchestrator | "try in phase 7" | only after the runtime's support and its cost are verified, each waking measured |
| Novice and expert players | a later question | not started before cost and design are discussed |
| Round 5 | D8 | never shown as recoverable; the first fully recorded round under the new way becomes the baseline |
| The emulator build | step 3.4 | not rebuilt until its version is fixed and its effect on the hashes is understood |

## 6. What needs no decision, and what waits

**Needs no decision, no machine and no player** (scripts with tests, proven on stored data):

| Step | What | Note |
|---|---|---|
| 2.1 (part) | `agents/config/models.yaml` holding **today's** seats as they are, and the check that role files, launchers and documents agree with it | the owner's table goes in beside it, marked "proposed", and replaces today's only after D4 |
| 3.1 | tickets: the new fields and states, the order of states, `open/`, the proposals file, the migration of all files by script | the closed tickets' text is watched by `tests/evidence_check.py` |
| 3.2 | `resources.yaml` (the structure; approved simulator profiles and spending marks stay empty until D1), `locks.py`, the guard in `app/Makefile` | |
| 3.3 | `scheduler.py`, dry runs and failure simulations with a made-up clock | starts nothing in the cloud |
| 3.6, 5.4 | `aggregate.py` and the round folder, proven on round 4 with every gap named as a gap | |
| 4.1 | `test-routing.yaml`, `pre_push.py`, check records, `.githooks/pre-push` | a local hook is not protection on GitHub |
| 5.1, 5.2 | each game's facts; the balanced draw of players | proven with a stub game and with the draw's tests |
| 5.3 (part) | the digest of interview answers, proven on round 4's stored answers | the interviewer's model is D4 |

**Waits:**

| Waits for | What |
|---|---|
| D1 | the operating rules for rounds; any simulator time on idle machines and its limit; a nightly run |
| D2 | nothing to build: the standing rule is kept |
| D3 | `ci.yml` brought up to date, the nightly run, `CLAUDE.md` rule 1 (K1) |
| D4 | the seats' models and efforts, the new role files' model lines, the interviewer's model, K5 |
| D5 | starting every seat once, one real machine, the four teams' paid round, players |
| D6 | `.claude/settings.json` and the worker's one command |
| D8 | what the documents say of round 5's games |
| D9 | one fixed emulator build (step 3.4), and with it `run_job.py`'s check of a machine's build |
| a new measurement (T14) | K9: `compare.py` and `real_levels.py` on the measured classes |

## 7. Corrections to what I reported before

1. **Token counts.** I gave the audit as 5.8 million tokens and the first fixes as 1.04 million. Those were the
   workflow tool's own totals, which are not what the allowance counts. Counted from the agents' own records, as
   `agents/players/playthrough.py` weights a game (input 1, cache write 1.25, cache read 0.1, output 5): the audit's
   agents 11.45 million, its review 4.60 million, the first fixes 2.91 million. `agents/results/rounds.md` has the
   corrected row, and `agents/orchestrator/agent_cost.py` (TLS-093) now does the counting. The second batch's
   agents: 11.21 million, of which the two independent checkers 2.07. The orchestrator's own turns are in none of
   these numbers: about 12.5 million for the day (the session's totals at 20:28 UTC give 42.8 million in all). The three tickets of the
   first batch had a third of the wrong total each; they now hold their own numbers.
2. **A check that was red on `dev`.** I reported `tests/tools_check.py` as 16 of 16 on the merged first fixes. That
   was true before the last of the three merges. After it, one test failed (the stand-in for `screens.py` had no
   saved game, and DOC-003 had made `screens.py` stop without one). Two coders and a reviewer found it today. It is
   put right in TLS-091. The checks are now run again on the final tree, after the last merge, and recorded with it.
3. **The allowance.** The handoff says the week is nearly used up. A session started on this machine today was
   told 4% of the week is used. Both cannot describe the same thing; the plan's own usage page, which only the owner
   can open, decides. Until then nothing is started on the strength of the lower number.
4. **In the audit itself.** DOC-004's coder was asked to check K1, K3, K4, K7, K8 and K13 against the code first
   and to say where the audit is wrong; it reported no such place. The audit's list of files to create lacks the
   five named in section 2.
5. **What the check of the merged result found.** An agent that had built and reviewed none of it went through
   four of the second batch's five tickets (TLS-091, TLS-092, TLS-093, DOC-004; TLS-090 was still being built) with
   my own edits on top. Three passed. TLS-092 failed one of its own lines: the
   teams' guide still said in one place that a lead files tickets. It also found: the evidence check let a link in
   place of a file, changed line endings, a changed mode and a committed change pass (now TLS-094); the guide said
   an agent "cannot start another agent" without saying that its shell can (DOC-005); log lines in three tickets
   were cut short and named folders of this machine (rewritten); tickets were marked done though `done` meant "on
   `master`" (the tickets' guide now says: merged into `dev`). A reader of DOC-005 then found that the one command
   the project runs without a question took any setting, `PATH` included (TLS-095).
6. **What the check of this report found.** A second agent that had built and reviewed nothing read this report, the
   handoff and the last edits against the code. Seven statements were false or too wide and are corrected above:
   that every ticket had a third check (four had); that every fix has a test (the document tickets have none, and
   DOC-003's script changes had none until TLS-096); that the rule on tickets is in every role file (it is in
   three of five); the number of coders and probes and 0.1 million tokens counted to the wrong batch; that the
   evidence check watches all of `app/` (it watches the simulator's two files there); the times of the last checks;
   which agents ran on the session's own model. In the code it found one fault: a start that fails once mGBA is up
   left that mGBA running, which could keep a run's name refused (TLS-096).
7. **Left open by these checks, on purpose.** The picture `docs/team-setup.html` still shows leads filing tickets
   (it is dated as round 4 ran). The evidence check does not see a change that is only staged, nor a mode change of
   the audit itself. The fleet's line still passes a setting's value on unchecked, so a value can add an option to
   the players' launcher. Nothing runs the new checks by itself: that is the gate of step 4.1, and GitHub's (D3).

## 8. For the owner

| # | Where it stands |
|---|---|
| D1 | open. Wanted: yes or no to (a) four teams side by side in a round, (b) players only on your word, (c) simulator time on idle machines from a list you approve, and **the limit**, (d) a nightly run on GitHub without players |
| D2 | closed for now by the directive: the standing rule stays |
| D3 | open. GitHub's checks have not run since Dec 25 and neither branch is protected. Wanted from the settings page: under Settings, Actions, General, "Allow all actions" (or what it shows instead); under Settings, Branches (or Rules), a rule for `master` and `dev` that blocks forced pushes and deletion. Nothing here can see or change either |
| D4 | open. The table of the directive, with the senior coder (Opus, medium) and the caretaker (Haiku, medium). Today's real settings differ and stay until the yes |
| D5 | the directive's answer: scripts and fixes go on; not without a yes: starting every seat once, a real machine, the four teams' paid round, players |
| D6 | open: may a pool machine run one more command unasked, `run_job.py` with the name of a job in the queue. With it: today's unasked command, `fleet.sh play`, is allowed in every session of the project, not only on the fleet's machines, and still passes values on unchecked |
| D7 | closed by the directive |
| D8 | open: is there a copy of round 5's games on the owner's PC? |
| D9 | open: where a fixed copy of the emulator may be kept, after its licence is checked |
