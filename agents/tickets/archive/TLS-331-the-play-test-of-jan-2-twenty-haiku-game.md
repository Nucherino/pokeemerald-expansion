---
id: TLS-331
team: tools
owner_team: engineering
title: The play test of Jan 2: twenty Haiku games to the 5th Badge, two a changed type (round play20)
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: To the 5th Badge (Norman) now; the late game is measured after part 1 is built / Two a type, twenty games / The rest is right [three answers of Jan 2, 2027, whole, to the questions in agents/work/ideas-1/ledger.md: how far, how many games, and the rest of the settings as listed there]
size: normal
seen: 1
found_by: orchestrator
evidence: agents/work/ideas-1/ledger.md, the entries of Jan 2, 2027 at about 07:15, 07:35 and 07:40 UTC
depends_on: -
paths: agents/config/resources.yaml, agents/orchestrator/authorized_jobs.json, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_sim_jobs.py, agents/orchestrator/tests/test_build_parts.py, tests/tools_check.py, docs/ops/reference/queue-and-locks.md
assignee: coder-68
reviewer: merge.reviewer-5
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py; python3 agents/orchestrator/job_auth.py list; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 tests/evidence_check.py
tokens: 0
---

## What
The owner decided the play test that follows the variety work: twenty games, two of each of Fighting, Poison, Bug, Steel, Fire, Electric, Ice, Dragon, Dark and Fairy; Haiku at high effort; first starter; to the 5th Badge; no interviewer; at most 3.5M tokens a game; three cloud machines, each with a Haiku caretaker; over within 24 hours of its start; no replacement machine without a new yes; the Dec 31 trial counts as the measured run of players on a cloud machine. It comes before the League and Gym simulations, which are then read at the levels these players reached. No job of players can start today: the list of authorized jobs is empty and the spending approval has no round of players.

## Expected outcome
The scripts accept six jobs of players for this play test and nothing else: two jobs a machine on three machines, each job one game a type of its machine (tags p20 and p20b, so a type's two games are set up alike: the average player who fights the trainers on the way, as round 5's players, so that the levels compare). Afterwards the list and the round's entry are taken out again.

## Proposed change
(1) agents/config/resources.yaml: one entry under spending.rounds: round play20, kinds targeted-play and fleet-share, machines 3, until the moment 24 hours after the jobs are authorized, approved_on 2027-01-02, owner_words the owner's words from the ledger. (2) The tests and checks that pin 'no round, no jobs' follow: agents/orchestrator/tests/test_locks.py, test_scheduler.py, test_sim_jobs.py (their fixtures drop or pin the real rounds, as commit e2d9a1eb did for an earlier round), tests/tools_check.py (the real rounds stripped where it plays made-up ones; the six jobs pinned by name and settings, not by commit or ROM), docs/ops/reference/queue-and-locks.md through reference.py. No check is loosened: what they refused for an unapproved job they still refuse. (3) Not by the builder: the orchestrator runs 'scheduler.py authorize' for the six jobs on the landing's candidate after the build (agents/orchestrator/authorized_jobs.json names that commit and ROM) with MODEL=haiku EFFORT=high LEVELS=average STARTERS=0 J=2 END_BADGE=5 GAME_KTOKENS=3500 TRAVEL=explorer INTERVIEW=0 HOLD_FIVE=0.85 HOLD_WEEK=1.0, TYPES 'FIGHTING POISON BUG', 'STEEL FIRE ELECTRIC' and 'ICE DRAGON DARK FAIRY', TAG p20 and p20b, branches claude/p20-m1 to m3. (4) After the play test: jobs, entry and pins are removed by a follow-up of this ticket, and the round's row goes into agents/results/rounds.md.

## Accepted when
With the entry in and the six jobs authorized in a worktree, the whole folder agents/orchestrator/tests passes, tests/tools_check.py passes, 'job_auth.py list' names the six jobs and no other, reference.py --check is clean, the docs check and the config check are clean, and the evidence check ends with '0 changed or missing'. A seventh job, a job with another model, starter, end Badge or bound, or one after the round's last moment is still refused (shown by a test or by trying it). Without the six jobs authorized, the state of the checks is said plainly.

## Decided
2027-01-02: complete. Landed on dev with the seventeenth landing; QA's ready and the merge reviewer's accept at the landed commit are on the ticket. The round's removal afterwards is TLS-332.


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/config/resources.yaml, agents/orchestrator/authorized_jobs.json, agents/orchestrator/tests/test_locks.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_sim_jobs.py, agents/orchestrator/tests/test_build_parts.py, tests/tools_check.py, docs/ops/reference/queue-and-locks.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py; python3 agents/orchestrator/job_auth.py list; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 tests/evidence_check.py' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "To the 5th Badge (Norman) now; the late game is measured after part 1 is built / Two a type, twenty games / The rest is right [three answers of Jan 2, 2027, whole, to the questions in agents/work/ideas-1/ledger.md: how far, how many games, and the rest of the settings as listed there]"
- 2027-01-02, orchestrator: proposed to approved. The owner's three answers of Jan 2, 2027 (ledger), which name every setting of the play test.
- 2027-01-02, the orchestrator: assignee set to 'coder-68' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, coder-68: Built in a worktree of its own (79cff2a3, cherry-picked as 2180a8e7): the round play20 under spending.rounds (kinds targeted-play and fleet-share, machines 3, until 2027-01-03T12:00:00Z, the owner's words); test_locks pins the entry; test_scheduler pins the round, its clocks moved to Jan 2 and a new refusal test; test_sim_jobs and test_build_parts keep their old clocks valid; tools_check pins six jobs by name and settings and refuses a seventh, another model, starter, end Badge or bound, and a late STOP_AT; the reference page made again. With the six jobs authorized in the worktree: 1119 orchestrator tests pass, tools_check 275, reference, docs and config clean, evidence 0 changed. At the commit itself, without the jobs, tools_check fails in one test (it asks for the six jobs): the orchestrator authorizes on the candidate. The six authorize lines that worked are in the builder's reply, STOP_AT 2027-01-03T07:00Z. The orchestrator added 142232137bbd7d58cbcb6b3d7b7f0691d4d6a891: three sentences in resources.yaml's comment, docs/WORKFLOWS.md and agents/teams/README.md that said the list is empty today.
- 2027-01-02, orchestrator: For the start, so that a new session has it. The six authorize lines, run on the landing's candidate after its build with nothing else running: W = the owner's three answers as in the entry's owner_words; S = the start + 24 hours in seconds, before the entry's until; R = 'MODEL=haiku EFFORT=high LEVELS=average STARTERS=0 J=2 STOP_AT=S END_BADGE=5 GAME_KTOKENS=3500 HOLD_FIVE=0.85 HOLD_WEEK=1.0 TRAVEL=explorer INTERVIEW=0'; for each job: scheduler.py authorize NAME --branch claude/p20-mN --date 2027-01-02 --words W --expires 2027-01-03 --round play20 TYPES=... TAG=... R, with play20-m1a and play20-m1b (TYPES 'FIGHTING POISON BUG', TAG p20 and p20b) on m1, play20-m2a and -m2b ('STEEL FIRE ELECTRIC') on m2, play20-m3a and -m3b ('ICE DRAGON DARK FAIRY') on m3. A caretaker's first message: 'You look after one play machine. Follow agents/players/fleet_machine.md. TYPES="FIGHTING POISON BUG". Commit: the landed commit. Your branch: claude/p20-m1. Two start lines, one after the other, each alone: agents/players/fleet.sh play JOB=play20-m1a, then agents/players/fleet.sh play JOB=play20-m1b. No interviewer. No replacement or second try.' Sessions start from dev, the caretaker seat of agents/config/models.yaml.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-35' (it was '-').
- 2027-01-02, tools.reviewer-35: verdict accept for commit 142232137bbd7d58cbcb6b3d7b7f0691d4d6a891: Accept at 14223213, no must-fix. Held: the pin compares settings, types, tags, branches, words and expiry exactly, so twenty games cannot be exceeded inside it; the moved clocks weaken no assertion; test_locks 70, test_scheduler 124, test_sim_jobs 21, test_build_parts 16 pass; tools_check fails in the one test that asks for the six jobs; reference, config, docs clean; evidence 0 changed. For the orchestrator: STOP_AT is the only 24-hour stop (set it to the smaller of start + 24 hours and just before the entry's until; a running session still finishes after it); the entry alone would let any authorized job of play20 start until its until, and a seventh job or other settings are refused only by tools_check, so nothing but the six is authorized; no script enforces 'no replacement machine'; pool.players_run_measured stays false and the direct play lines do not read it; the entry, the jobs, the pins and the new test_scheduler test come out after the round (a follow-up to file); two sentences in docs/learn/explanation/1-who-may-start-and-decide.md were stale (the orchestrator changed them after this read). The gate will want a second party's word for approvals, gate-inputs, check-scripts and test-folders.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit df8628db233ee151e486784d74ff1dea2384edbe: Ready. Only the expected tools_check failure (the list holds no job yet); test_locks, test_scheduler, test_sim_jobs, test_build_parts pass. Not checked: the run with the six jobs authorized.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-5' (it was 'tools.reviewer-35').
- 2027-01-02, merge.reviewer-5: verdict accept for commit 2ed8622f8ee8bbf47f9b97088d08abad917fd507: Accept at the landed commit: only authorized_jobs.json differs from 14223213: six jobs, twenty games, settings as pinned; STOP_AT Jan 3 09:49:08 UTC in all six, before the entry's until; resources.yaml, the tests and the reference page unchanged; the pinned test passes on a copy of the landed commit; the jobs' commit has the same app/ as the landed one and their ROM's hash matches.
- 2027-01-02, qa-release: verdict ready for commit 2ed8622f8ee8bbf47f9b97088d08abad917fd507: Ready at the landed commit. The pin on the six jobs passes (1 of 1); six jobs, 20 games; STOP_AT Jan 3, 09:49:08 UTC in all, 22 h 09 min after the start at 11:40 and before the entry's end at 12:00 (it stops new sessions only); digests fit; the ROM's sha1 matches the build record; the jobs' commit has dev's game and player sources; the gate's tool check passed with 275 tests; only check records differ since 2198e32d. test_locks 69 of 70 in a bare copy (its BuildGuard case failed there, cause not established; the gate's record has the whole folder passing, 1119). Not checked: job_auth.py list, a ROM rebuild, the play machines.
- 2027-01-02, orchestrator: review to complete. Landed on dev with the seventeenth landing; QA's ready and the merge reviewer's accept at the landed commit are on the ticket. The round's removal afterwards is TLS-332.
