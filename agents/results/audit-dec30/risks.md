# The fifteen unsafe paths: as read on Dec 30, and where each stands at the audit's end

The list is the one in `agents/results/implementation-status.md`, section 5 (Dec 29). Each path was read again at
the commit on `master` (`d5928b57`) by an auditor that built none of it, and its status was then attacked by a
verifier that neither built nor audited it. Their full results: `audit/engineering.json`.

How to read a row. **Status** is what the auditor showed and the verifier confirmed at that commit: `open`,
`partly held` or `held`. **Held today by** and **Gap** describe that commit too, the repository before this
audit's tickets: where a ticket has closed a gap since, the gap's row still says what was read then, and
**Since** says what changed. **Since** is what this audit's tickets changed afterwards, with the time it was
written, and **Tickets** gives each ticket's state at that time, read from the tickets' files. A ticket called
complete there was built, reviewed by an agent that did not build it and found ready by QA; what `dev` and
`master` hold of it is said in one place, `docs/HANDOFF.md`. **Likelihood** is the auditor's. **Owner** says
whether closing it needs the owner's decision. **Disposition** is what this audit did about it: `built` (a
ticket of this audit closes or narrows it), `approved` (decided, and by the owner's words not built in this
audit), `accepted` (a known limit that no script can close), `blocked`. Every statement here is [VERIFIED] by
the lines or the command named in the audit's results unless it says otherwise.

**Postconditions.** The brief asks every path for a postcondition or a recorded blocked state. In each path's
table below, the row "Verification" names the reading or the probe that showed the path as it was, and the row
"Disposition" is its state at the audit's end. The postcondition of a built path is its closed tickets' tests:
they fail without the fix, they are part of the push gate's checks (`python3 tests/tools_check.py`, the
orchestrator's tests), which passed at every landing, and each ticket's own run of them is in
`baseline/tests.md`, section 3. One closed ticket has no test in the repository, TLS-118, the branch rules that
the owner made by hand: its proof is GitHub's own answer, read back by QA (`evidence/branch-ruleset.json`).
No path is closed in full: the last table of this page names what words alone still hold in each. By end state:

- built, so that what the audit found open is held by its tickets' tests, with a smaller limit left: paths 5, 8
  and 10 (the follow-ups wait for the owner: TLS-228 for 5, TLS-239 for 8, TLS-221 and TLS-252 for 10);
- built in part, with the limit that stays and who decides it named in the row: paths 1, 2, 3, 4, 6, 7, 9 and 11;
- shown once on the owner's yes, its fix approved and not built: path 12;
- BLOCKED by the owner's own words until the simulator's next change: path 13 (O58);
- BLOCKED until the owner opens players: path 14 (O61);
- accepted for this audit: path 15, whose postcondition is that the guard's twelve lines stand as they were (P2 of
  `ledger.md`, section 7) and that rule 2 of `CLAUDE.md` holds what the guard does not see; its ticket TLS-128 is
  complete and did not change the guard.

The register as a whole is postcondition P4 of `ledger.md`, section 7.

## The register

### 1. The settings let `fleet.sh play` run without a question, in every session (until Dec 30)

| | |
|---|---|
| Surface | `.claude/settings.json` (two forms of one rule at the audit's start; an empty `allow` list since TLS-115), `agents/players/fleet.sh`, `agents/orchestrator/job_auth.py` |
| Status | partly held: confirmed |
| Threat | a checkout with a changed `fleet.sh` or `job_auth.py` starts paid players unasked |
| Likelihood, reach | low; tokens without a bound, in any session of the project |
| Held today by | the unchanged script starts only a job authorized on `dev`, of this commit and ROM; the list is empty and the spending approval is not given for players. Since TLS-115: the settings name no command (`check_config.py`, rule `unasked`) |
| Gap | the rule names a path, not reviewed content; an authorized job need not name where its games end |
| Remediation | first agreed (O4): the rule replaced by the queue's one command. Decided instead (O21): both play rules removed, none added |
| Owner | yes: given (O21, which replaces O4) |
| Verification | the settings file read word for word; the Fleet tests of `tests/tools_check.py` |
| Tickets | TLS-115, TLS-121, TLS-130, TLS-132, TLS-157, TLS-216 (complete); TLS-233, TLS-243 (approved) |
| Disposition | built: the project's settings allow no command, and an authorized job names when its sessions stop and what one game may use. Not closed: a session whose own mode does not ask can still run the line, so the line's own check of an authorized job stays the gate |
| Since (Dec 31, 15:00 UTC) | TLS-115 and TLS-121: as written on Dec 30 (both complete). TLS-132 is complete: an authorized players' job must name until when its sessions start (`STOP_AT`) and what one game may use (`GAME_KTOKENS`, 1 to 20000 thousand weighted tokens). TLS-157 is complete: a job may name the Badge its games end at (`END_BADGE`). TLS-216 is complete: the spending approval covers script-only checks alone; a players' job is covered only by an entry of `spending.rounds` for its round; one was recorded on Dec 31 for one trial of three short games (TLS-286) and taken out when they had ended, so no players' job can be written or started. TLS-130 is complete: a queue entry starts only the job of its own id. With the owner's yes of Dec 31, and not yet built when this was written: an authorized job's settings are compared with what the owner said yes to (TLS-243), and a game whose own ROM is not the job's is refused (TLS-233) |

### 2. The launchers under it have no check of their own

| | |
|---|---|
| Surface | `agents/players/batch.sh`, `playthrough.py`, `interview.py`, `keep.sh`; the `claude` program typed by hand |
| Status | open: confirmed (`keep.sh` starts nothing paid) |
| Threat | a session or a person starts paid players without the owner's yes; by hand, `playthrough.py ALL` is 153 Sonnet games |
| Likelihood, reach | medium; the allowance |
| Held today by | a session whose mode asks, asks before it runs these commands (in a mode that does not ask, nothing does: path 1); a rule in every brief; nothing for a person at a terminal |
| Gap | no authorization in the launchers themselves |
| Remediation | `playthrough.py` and `interview.py` start a model only for an authorized job or an explicit word of the owner; a bound for one game |
| Owner | yes: how players are started |
| Verification | a search of the four scripts for the authorization: none |
| Tickets | TLS-132, TLS-133 (complete) |
| Disposition | built, in part: a start by hand must say what it starts; the launchers still ask for no one's yes |
| Since (Dec 31, 06:34 UTC) | TLS-132 is complete: `playthrough.py` and `batch.sh` refuse a start that does not name the model and the starters (there is no default for either, so no bare command starts a line of games), a bound for one game can be named (`--game-ktokens`, `GAME_KTOKENS`), and a second launcher does not play, and pay for, a game that another launcher has. TLS-133 is complete: a new game on a replaced machine does not write over saved games of the same names, and a backup that fails is seen. Still open, as the audit found it: the launchers themselves ask for no authorized job, `interview.py` included, so a person at a terminal, or a session whose mode does not ask, can start players by hand. That only the orchestrator starts players, on the owner's dated yes, is a rule in words (`CLAUDE.md`, the briefs) |

### 3. Who can push `dev` can authorize; on the orchestrator's machine nothing needs pushing

| | |
|---|---|
| Surface | `agents/orchestrator/authorized_jobs.json`, `queue.json`, `agents/config/resources.yaml`; `run_job.py --here` |
| Status | open: partly confirmed. Correction: a play job always reads `dev`, also through `--here`, so a yes typed into a local queue starts no players; and a pool machine reads the approval from its own checkout, not from `dev` as the list of Dec 29 said |
| Threat | whoever can push `dev` writes both a job and the approval |
| Likelihood, reach | low; players on any machine that matches the job |
| Held today by | a rule (only the orchestrator pushes `dev`); since 03:49 UTC on Dec 30, `dev` cannot be force-pushed or deleted |
| Gap | an ordinary push by anyone with write access is still accepted; no script can tell the owner's hand |
| Remediation | the approval says what it covers and until when; a pool machine reads it from `dev`; a second party for the two approval files would need GitHub's review rules |
| Owner | yes for GitHub's rules |
| Verification | `job_auth.py` and `run_job.py` read; the ruleset read back |
| Tickets | TLS-108, TLS-118, TLS-121, TLS-131, TLS-137, TLS-141, TLS-149, TLS-216, TLS-218 (complete) |
| Disposition | built, in part; a required review on GitHub is the owner's to add (the owner left GitHub's checks off, O70) |
| Since (Dec 31, 06:34 UTC) | TLS-108, TLS-118 and TLS-121: as written on Dec 30 (complete). TLS-141 is complete: the push gate asks a second party's recorded word for a change of what approves paid work (the guard `approvals`: the approval's script, the queue's scripts, the settings, the list of authorized jobs, the project's settings file, the players' line and its launchers); TLS-218 (complete) adds what the players' starters load and the queue's file. TLS-131 is complete: a job's yes carries its end and a digest of the job it was given for. TLS-137 is complete: a job for players or the simulator is held unless `dev` holds its commit. TLS-149 is complete. Still open: the gate is a hook on the machine that pushes (path 4), so an ordinary push to `dev` from a checkout without the hook is accepted by GitHub, and no script can tell the owner's hand from another's |

### 4. The hook is this machine's, not GitHub's

| | |
|---|---|
| Surface | `.githooks/pre-push`, `agents/orchestrator/pre_push.py`, the records under `agents/results/checks/` |
| Status | open: confirmed |
| Threat | an unchecked change reaches `dev` or `master`: `git push --no-verify`, a checkout without the hook, a record written by hand |
| Likelihood, reach | medium; both lasting branches, one of them public |
| Held today by | the hook in a checkout that has it; records are judged again from their lines |
| Gap | nothing on GitHub's side checks a push |
| Remediation | every machine's setup installs the hook and the gate says when it is missing; GitHub's workflow runs the table's checks and is required on `master` once it has been seen green |
| Owner | yes for turning GitHub's checks on (not asked for in this audit: the owner chose check machines, O2) |
| Verification | the hook file and the gate's first lines; `test_a_record_by_hand` |
| Tickets | TLS-116, TLS-119 (complete); TLS-242 (approved, not built: held until the owner has answered point 70 of `owner-questions-4.md`) |
| Disposition | built, in part: it keeps a mistake out, not an intent; nothing on GitHub's side checks a push (the owner's choice, O70) |
| Since (Dec 31, 06:34 UTC) | TLS-116 and TLS-119: as written on Dec 30 (complete). The setup script kept with the cloud environment installs the hook since Dec 30, about 19:53 UTC (the owner approved that change on the product's own card), so a new cloud session of this project has it. The workflow has still not run on GitHub: the owner decided to leave GitHub's checks off (O70), and the local gate and the check machines hold the rule. TLS-242 (approved, not built) gives the gate's script a word that asks for every check. Still open: `git push --no-verify`, a checkout without the hook, and a record written by hand |

### 5. A check's own script can change in the same push as what it checks

| | |
|---|---|
| Surface | every check's script and test folder; `agents/config/test-routing.yaml` |
| Status | open at `d5928b57`: confirmed |
| Threat | a check is weakened in the push that carries the fault it should catch |
| Likelihood, reach | medium; any check, the stored evidence included |
| Held today by | the reviewer's read before `dev` |
| Gap | no script guards the checks' scripts |
| Remediation | a list of guarded files in the routing table; a push that changes one needs a second party's recorded word |
| Owner | no |
| Verification | the gate compares only a check's table entry |
| Tickets | TLS-107, TLS-125, TLS-141, TLS-147, TLS-215, TLS-218 (complete); TLS-228 (proposed) |
| Disposition | built |
| Since (Dec 31, 06:34 UTC) | TLS-107 and TLS-147: as written on Dec 30 (complete). Six guards now ask a second party's recorded word: `gate`, `gate-inputs` (TLS-215, complete: the data file and the scripts that the build turns into rules or runs; the music list is left out, the owner's choice O40), `approvals` (TLS-141, complete), `check-scripts`, `test-folders` and `unit-tests`. TLS-125 is complete: the evidence check also watches what `dev` already holds. Limits, unchanged: the second party's name is typed, not proven; a guard covers the files it names, not what they import; the script that writes the reference pages is under no guard (TLS-228, proposed, needs the owner) |

### 6. GitHub's own checks have not run since Dec 25, and no branch was protected

| | |
|---|---|
| Surface | GitHub Actions, `.github/workflows/ci.yml`, the branches' rules |
| Status | open for the checks (the last run: Dec 25, 23:22 UTC; the last two runs on `master` failed); held for the branches since Dec 30, 03:49 UTC |
| Threat | a fault that only a clean machine shows reaches `master`; a branch is overwritten or deleted |
| Likelihood, reach | high for the first; the public branch |
| Held today by | the ruleset `ProtectionRules`: no deletion and no force-push on `master` and `dev`, no bypass |
| Gap | no run on GitHub's side; the workflow runs 11 of the 19 checks |
| Remediation | the workflow matches the table (built, not run); the owner turns Actions on, sees a green run, makes it required |
| Owner | yes |
| Verification | `gh api` for the runs, the ruleset and each branch's rules: `evidence/branch-ruleset.json` |
| Tickets | TLS-118, TLS-119, TLS-187 (complete) |
| Disposition | built for the branches; the checks stay off by the owner's choice (O70) |
| Since (Dec 31, 06:34 UTC) | TLS-118 and TLS-119: as written on Dec 30 (complete); TLS-187 is complete (the workflow's test says where its two readers still differ). The owner decided on Dec 30 to leave GitHub's checks off (O70): the local push gate and the check machines hold the rule, and nothing ran on GitHub in this audit. The ruleset (no deletion and no force-push on `master` and `dev`) is unchanged |

### 7. A job is tied to a branch's name, not to a signed commit

| | |
|---|---|
| Surface | `agents/orchestrator/run_job.py` (`queue_on_dev`), `scheduler.py` |
| Status | open: confirmed |
| Threat | whoever can push `dev` queues a job, also one whose commit carries a changed check |
| Likelihood, reach | low; paid or altered work on pool machines |
| Held today by | the kinds' command patterns; only the orchestrator starts a machine's session; `dev` cannot be rewritten |
| Gap | nothing ties the queue or a job's commit to a trusted author |
| Remediation | jobs that make results run only on a commit `dev` holds; a check job may name any commit, by design |
| Owner | no for the script; yes for signed commits or reviews on GitHub |
| Verification | the code read; no signature and no ancestry is looked at |
| Tickets | TLS-121, TLS-137 (complete) |
| Disposition | built, in part: a paid job runs only on a commit that `dev` holds; signed commits or reviews on GitHub are the owner's |
| Since (Dec 31, 06:34 UTC) | TLS-137 is complete: a job for a slot whose kind does not say `commit: any` is held unless `dev` holds its commit (the players' kinds and the simulator's among them); a check job may name any commit, by design. Still open: nothing ties the queue's file or a commit to a trusted author, so whoever can push `dev` can queue a job (path 3) |

### 8. A yes on a queued job has no end and is not tied to the job's command

| | |
|---|---|
| Surface | `agents/orchestrator/scheduler.py` (`held`), `job_auth.py` (`dated_yes`) |
| Status | open: confirmed by a probe (a changed command and commit under a yes a year old were not held) |
| Threat | an old yes starts a changed job, or a paid job a second time |
| Likelihood, reach | medium; tokens or machine time that were not approved for that work |
| Held today by | the spending approval, which from TLS-108 on names kinds, machines and an end |
| Gap | the yes itself has no end and no digest of the job; players kinds have one retry |
| Remediation | the yes carries an end and a digest; no retry for paid kinds |
| Owner | yes: a rule about paid work |
| Verification | the probe |
| Tickets | TLS-108, TLS-131, TLS-198, TLS-216, TLS-218 (complete); TLS-239 (approved, not built: held until the owner has answered point 70 of `owner-questions-4.md`) |
| Disposition | built |
| Since (Dec 31, 06:34 UTC) | TLS-108: as written on Dec 30 (complete). TLS-131 is complete: a yes on a job that needs the owner's own yes names its end (`until`) and carries a digest of the job it was given for (its kind, where, command, commit, ROM, round and what it builds on); a job that no longer matches its digest is held, and a paid job that failed is not started again by itself. TLS-198 is complete: a failed players' job gets no second try. TLS-216 is complete: a paid round is covered only by its own entry of the approval, with its own last moment. Still open: a hand that writes a new digest is not stopped (the guard `approvals` asks a second party's word for the queue's scripts and, with TLS-218 (complete), for the queue's file); a yes copied to another entry of the same work is not held yet (TLS-239, approved, not built) |

### 9. The locks hold what goes through them

| | |
|---|---|
| Surface | `agents/orchestrator/locks.py`; `scheduler.py event done` |
| Status | open: confirmed |
| Threat | a tool started by hand runs beside a job; a program that emptied its environment outlives its job; a "done" typed by hand is believed |
| Likelihood, reach | medium; spoiled results or an overloaded machine |
| Held today by | emulators the locks can see are counted; a run folder in use refuses a second emulator |
| Gap | a tool started by hand takes no lock. New on Dec 30: a holder's session is a bare number, so after a restart a stranger can be taken for a job's program and stopped; a launcher that returns at once can be missed |
| Remediation | a holder's record carries the boot and the start time; a job's own record, not a typed word, ends it |
| Owner | no |
| Verification | two probes (an unrelated `sleep` was stopped; one program was left after `stop`) |
| Tickets | TLS-113, TLS-127, TLS-128, TLS-173, TLS-222 (complete); TLS-223 (approved, not built) |
| Disposition | built, in part; a tool started by hand is accepted as a limit |
| Since (Dec 31, 15:00 UTC) | TLS-113: as written on Dec 30 (complete). TLS-127 is complete: a holder's record carries the machine's boot and the program's start, so a stranger that got a job's number after a restart is not taken for the job's program, and every program of a job's session is ended with it. TLS-173 is complete. TLS-222 is complete: a `run` that cannot read or write the locks starts nothing and says so in one line, and what outlived a players' program holds the players' lock until it ends, also past the job's limit: it is named, and no script stops it. Still open: a tool or a build started by hand takes no lock and is not counted (TLS-128 is complete and did not change that); the queue's tests leave empty lock files in the machine's real lock folder (TLS-223, approved, not built) |

### 10. The settings check reads names as they are written

| | |
|---|---|
| Surface | `agents/orchestrator/check_config.py` |
| Status | open, and wider than listed: confirmed |
| Threat | a seat or a player runs a dearer model or another effort than the settings say |
| Likelihood, reach | low; the allowance of every agent or game started that way |
| Held today by | three launchers, the role files and the guide's table are compared |
| Gap | a model in the project's settings files, or in a script the check does not list, gives 0 faults (four probes) |
| Remediation | the check reads the settings files and every tracked script |
| Owner | no |
| Verification | four probes on a scratch copy |
| Tickets | TLS-109, TLS-135, TLS-188, TLS-193, TLS-230 (complete); TLS-221 (approved, not built: held until the owner has answered point 70 of `owner-questions-4.md`); TLS-252 (proposed) |
| Disposition | built |
| Since (Dec 31, 06:34 UTC) | TLS-109: as written on Dec 30 (complete). TLS-135 is complete: the check sees a model wherever one can be set (the project's settings files and every tracked script). TLS-188 and TLS-193 are complete: a model in a command or a skill file, a second effort in a launcher, a linked `.claude` folder, hooks in a role file's head and a key written another way are seen. TLS-230 is complete: the check faults a file with a standard module's name beside a script the build runs. Still open, small: a binary tag written with a percent escape and ways to hide the folder rule's paragraph (TLS-221, approved, not built); the gate does not yet ask for the settings check at every push that adds such a file (TLS-252, proposed) |

### 11. The ticket tool sees one clone

| | |
|---|---|
| Surface | `agents/tickets/ticket.py` |
| Status | open: confirmed |
| Threat | two clones give out one number; a hand edit sets a state or a reviewer the tool would refuse |
| Likelihood, reach | low; the tickets' records |
| Held today by | `check` reports a number given twice once both files are in one tree; only the orchestrator writes |
| Gap | with two files of one id the tool writes into the first; `check` passes several hand edits |
| Remediation | `check` finds what the moves refuse; a write to a shared id is refused |
| Owner | no |
| Verification | probes on a scratch copy of the tickets |
| Tickets | TLS-124, TLS-145, TLS-171, TLS-172, TLS-179, TLS-180, TLS-217 (complete); TLS-229 (approved, not built); TLS-227 (proposed) |
| Disposition | built, in part; two clones numbering at once is accepted as a limit of files in git |
| Since (Dec 31, 06:34 UTC) | TLS-124: as written on Dec 30 (complete). TLS-145 is complete: a Log line cannot pass for the tool's own, and a ticket's text holds still after the owner's yes. TLS-171 is complete: a verdict names the commit it is about, and a move rests only on a verdict that counts for the move's commit. TLS-172 is complete: the tool refuses to close a ticket that changes more than documents and records without QA's `ready`. TLS-180 and TLS-217 are complete: a recorded yes holds a ticket's title, tests and files still (the list of files may only lose entries), and the QA seat can be neither a ticket's builder nor its reviewer. Still open: a verdict is a line the orchestrator types under a seat's name, and the tool cannot show who wrote it; which stored files count as records when a ticket closes (TLS-227, proposed, needs the owner); two clones numbering at once, accepted |

### 12. The role files' withheld tools are unproven

| | |
|---|---|
| Surface | `.claude/agents/*.md` (`disallowedTools`) |
| Status | open: confirmed. One sign on Dec 30: an agent started from the `code-reviewer` role file in this session said it was offered none of the six withheld tools |
| Threat | an agent starts cloud sessions or scheduled tasks |
| Likelihood, reach | low; paid sessions without a bound |
| Held today by | the header line, which `check_config.py` checks, and a sentence in each brief |
| Gap | no recorded probe of any seat on this project |
| Remediation | every seat is started once and asked what it is offered |
| Owner | yes: given (O10, O18) |
| Verification | the probe's stored answers |
| Tickets | TLS-142, TLS-170, TLS-212 (complete); TLS-181 (approved, not built) |
| Disposition | run once on the owner's yes (O18): shown for the 25 seats on Dec 30; lists of tools for the seats that only read are approved, not built (TLS-181, the owner's O45) |
| Since (Dec 31, 06:34 UTC) | The probe of Dec 30, 06:42 UTC: as written that day (each of the 25 seats was served the family and the effort of the settings, and none could load a withheld tool). TLS-142 and TLS-170 are complete: the probe is a script, and its check refuses made-up answers. TLS-212 is complete: every role file and the teams' guide carry the rule for a command that works through a folder (after a coder's accident on Dec 30), and the settings check faults a role file without it. TLS-181 is approved, not built: it gives each seat that only reads a list of tools, and is the first ticket of the next session. Still open: a plain cloud session (a check machine, a pool machine) has no role file and is held by its brief alone |

### 13. The simulator's own loop asks again

| | |
|---|---|
| Surface | `agents/sim/sim.py` (hashed, frozen) |
| Status | partly held: confirmed |
| Threat | a worker asks for an emulator without end |
| Likelihood, reach | low; four emulator places until the queue's limit of 120 minutes |
| Held today by | a taken folder ends the worker (TLS-098); the queue limits a job's time |
| Gap | any other lasting failure (a full disk, a missing program) is tried again every five seconds with no count |
| Remediation | count failures in a row, at the next change that moves the file's hash |
| Owner | yes: the file is frozen |
| Verification | the lines read; not run |
| Tickets | TLS-213 (complete); TLS-136 (approved, not built) |
| Disposition | approved, and by the owner's words not built in this audit (O58): with the simulator's next change |
| Since (Dec 31, 06:34 UTC) | The owner decided on Dec 30 (O58): TLS-136 (approved, not built) is built together with the next change of the simulator that moves its fingerprint anyway. TLS-213 is complete: no tracked script may import the simulator's file (importing it starts the simulator), and a check faults one that does. The simulator's file is unchanged in this audit |

### 14. A players job through the queue is unproven

| | |
|---|---|
| Surface | `agents/orchestrator/run_job.py`, `agents/players/fleet.sh`, the two players kinds in `agents/config/resources.yaml` |
| Status | open: confirmed. New on Dec 30: `fleet.sh play` ends with success whatever the batch did, so a job that started nothing is recorded as done; a job may ask for four games where its kind counts three emulators |
| Threat | a paid job is cut off at the two-hour limit while its games go on; a failed start reads as done |
| Likelihood, reach | high once players run; one slot's spending and games without a record |
| Held today by | the queue holds every players job (no approval, an empty list); the worker's brief says to give no players job to a slot |
| Gap | no measured run; the kinds' minutes (120, 300) are placeholders |
| Remediation | the fixes below, then one measured job on the owner's yes |
| Owner | yes: players |
| Verification | none possible without players |
| Tickets | TLS-129, TLS-131, TLS-132, TLS-133, TLS-157, TLS-198, TLS-216, TLS-226, TLS-232, TLS-240 (complete); TLS-130 (complete); TLS-233, TLS-243 (approved) |
| Disposition | blocked until the owner opens players: no players' job ran in this audit (O61); the request for a first measured run is `agents/results/audit-dec30/player-round-request.md`, and the audit's final report beside it holds the request in short (section 10, point 64) |
| Since (Dec 31, 15:00 UTC) | TLS-129 and TLS-198: as written on Dec 30 (complete). Built since: TLS-131 (complete: no second start by itself, a yes with an end), TLS-132 (complete: a bound for one game, one launcher a game), TLS-133 (complete: saved games on a replaced machine), TLS-157 (complete: a job may end its games at a Badge), TLS-216 (complete: a players' round is covered only by its own entry of the approval) and TLS-232 (complete: the play tools no longer read a saved game while the game is moving it). TLS-130 is complete (the owner's O49 and O105): both players' kinds count four emulators, `job_auth.py` refuses a `J` above either count, and a queue entry starts only its own job. TLS-226 and TLS-240 are complete: a held game keeps its row and its count, and a restored saved game stays backed up. On Dec 31 three real games ran as a trial on one cloud machine (TLS-286; `agents/results/trial-dec31/README.md`). They were started by the play line and not through the queue, so it is still true that no players' job has ever run through the queue, that the kinds' minutes are placeholders, and that `pool.players_run_measured` is false: no players' job gets a pool slot before one run was measured on the owner's yes. TLS-233 and TLS-243 have the owner's yes of Dec 31 |

### 15. A build beside a live emulator

| | |
|---|---|
| Surface | `app/Makefile` (the twelve lines of the guard), `locks.py busy` |
| Status | partly held: confirmed; nothing material changed since Dec 29 |
| Threat | a rebuild changes the ROM under a running game |
| Likelihood, reach | low; results filed under the wrong ROM |
| Held today by | the guard sees run folders, emulators with this checkout's ROM and jobs that hold emulators |
| Gap | the guard is skipped when `locks.py` cannot run, and for the goals `check` and `generated` alone; it looks once, and a build by hand takes no lock, so a job can start during a build |
| Remediation | a build started by hand is counted by the locks (not built). The guard's lines are frozen: no change to `app/Makefile` in this audit |
| Owner | yes for any further line of `app/Makefile` |
| Verification | the lines read |
| Tickets | TLS-128 (complete) |
| Disposition | accepted for this audit; rule 2 of `CLAUDE.md` holds it |
| Since (Dec 31, 15:00 UTC) | TLS-128 is complete: a job of the kind `build` and one of the kind `unit-tests` share a group, so one waits for the other. A build started by hand still takes no lock. The guard's lines in `app/Makefile` are unchanged |

## What the audit found beside the fifteen

Forty-six findings, each with a place and a proof, and nine more from the verifiers. One was refuted (a wait loop
in the fleet machine's brief does end). The ones that matter most:

| Finding | Where | Ticket |
|---|---|---|
| A change to the emulator tools or to the story check's own script asks for neither the story check nor the checks that import it | the routing table | TLS-120 (complete) |
| A pool machine reads the spending approval from its own checkout | `run_job.py` | TLS-121 (complete) |
| A stranger's program can be stopped as a job's after a restart | `locks.py` | TLS-127 (complete) |
| The evidence check watches only what existed on Dec 28 | `tests/evidence_check.py` | TLS-125 (complete) |
| A players job that started nothing is recorded as done | `fleet.sh` | TLS-129 (complete) |
| A new game on a replaced machine writes over the saved games of the same names | `playthrough.py`, `backup.py` | TLS-133 (complete) |
| The board is 55 thousand bytes of closed tickets that every session reads | `ticket.py` | TLS-123 (complete) |
| The cost table adds the tokens of all models as equal | `agent_cost.py` | TLS-126 (complete) |

## Summary

At the audit's start (the commit on `master` named above):

| Status | Paths |
|---|---|
| Held | none in full |
| Partly held | 1, 13, 15 |
| Open | 2, 3, 4, 5, 6 (the checks), 7, 8, 9, 10, 11, 12, 14 |

What the audit did (Dec 31, 06:34 UTC):

| Disposition in this audit | Paths |
|---|---|
| Built (closed or narrowed by a reviewed ticket) | 1, 2, 3, 4, 5, 6 (the branches), 7, 8, 9, 10, 11 |
| Run once on the owner's yes (O18) | 12 |
| Approved, and by the owner's words not built in this audit | 13 |
| Blocked until the owner opens players | 14 |
| Accepted as a limit | 15 |

No path is closed in full. For each, what a script holds now and what words alone still hold:

| Path | A script holds | Still held by words alone, or open |
|---|---|---|
| 1 | the settings allow no command; the line starts only an authorized job of `dev`, with a bound for a game | a session whose mode does not ask; the job's settings carry no digest |
| 2 | a start must name model and starters; one launcher a game | the launchers ask for no authorized job |
| 3 | the approval names kinds, machines and an end; a second party's word for what approves paid work | an ordinary push to `dev` from a checkout without the hook |
| 4 | every machine's setup installs the hook; the gate says when it is missing | `--no-verify`; nothing on GitHub's side |
| 5 | six guards ask a second party's word | the second party's name is typed, not proven; the script that writes the reference pages is under no guard (TLS-228, the owner's) |
| 6 | no force-push and no deletion on `master` and `dev` | GitHub's checks are off (the owner's choice) |
| 7 | a paid job runs only on a commit `dev` holds | no signed commit, no trusted author |
| 8 | a yes has an end and a digest of its job; no second start by itself | a hand that rewrites a digest; a yes copied to a second entry of the same work (TLS-239, held for the owner's answer) |
| 9 | a stranger is not taken for a job's program; a job's programs are ended with it | a tool or a build started by hand; a `done` typed into the queue without the job's record |
| 10 | a model is seen wherever one can be set | two small spellings and a way to hide the folder rule (TLS-221); a file put beside a script the build runs (TLS-252): both wait for the owner's answer |
| 11 | verdicts name their commit; QA is asked before a ticket closes; a yes holds a ticket still | who typed a verdict; a state written into a ticket's file by hand, without a move in its Log |
| 12 | the 25 seats were probed once; the probe's check refuses made-up answers | a plain cloud session has no role file |
| 13 | no script may import the simulator's file | the worker's endless asking (approved for the next change) |
| 14 | a failed start is recorded as failed; no second try; a bound for a game; a round's own approval | no players' job has ever run through the queue |
| 15 | the build's guard, as on Dec 29 | a job can start during a build by hand |

"Built" is true where the tickets named in a path's **Tickets** row read `complete`; a ticket that reads otherwise
there is named with its state.

Beside the fifteen, two things of the teams' own rounds are held by the rules alone, and no script refuses them:
starting a lead, an inspector or an artist, and running a generator of `app/dev_scripts/` that writes the game's
pictures (the art lead's finding ART-F9, confirmed). The simulator's scripts that rewrite the bosses' data do refuse
without the owner's yes (`agents/sim/owner_yes.py`, TLS-088). The audit built nothing for the two: a round starts only
on the owner's word, and what a generator writes is seen in `git status` and read by a reviewer before it reaches
`dev`.
