# The fifteen unsafe paths: where each stands on Dec 30

The list is the one in `agents/results/implementation-status.md`, section 5 (Dec 29). Each path was read again at
the commit on `master` (`d5928b57`) by an auditor that built none of it, and its status was then attacked by a
verifier that neither built nor audited it. Their full results: `audit/engineering.json`.

How to read a row. **Status** is what the auditor showed and the verifier confirmed at that commit: `open`,
`partly held` or `held`. **Held today by** and **Gap** describe that commit too, the repository before this
audit's tickets: where a ticket has closed a gap since, the gap's row still says what was read then, and
**Since** says what changed. **Since** is what this audit's tickets changed afterwards, on the audit's branch,
with the time it was written. Since the first landing (Dec 30, 11:29 UTC) `dev` holds what was merged up to
`1d7ffb0a`, so every ticket a **Since** row written before 09:00 UTC calls complete is on `dev`; what closed
later comes with the next landings, and none of it is on `master` yet. A ticket called complete there was built,
reviewed by an agent that did not build it and found ready by QA. **Tickets** gives each ticket's state when
**Since** was last written. **Likelihood** is the auditor's. **Owner** says whether closing it needs the owner's decision.
**Disposition** is what this audit does about it: `built` (a ticket of this audit closes or narrows it),
`proposed` (a ticket is filed and waits), `accepted` (a known limit that no script can close), `blocked`.
Every statement here is [VERIFIED] by the lines or the command named in the audit's results unless it says
otherwise.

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
| Tickets | TLS-115 (the rule), TLS-121 (the approval from `dev`), TLS-132 (a bound for a game: proposed) |
| Disposition | built: the project's settings allow no command. Not closed: a session whose own mode does not ask can still run the line, so the line's own check of an authorized job stays the gate |
| Since (Dec 30, 08:40 UTC) | the owner decided at 07:22 UTC (the ledger, O21): both `fleet.sh play` rules go and none is added. TLS-115 is complete (built, accepted by its reviewer, found ready by QA at 08:05 UTC): the settings file holds an empty `allow` list (sha1 `b5cd898327a430f1eee888e0da1654409b0027de`), and the settings check fails for anything else in it. TLS-121 is complete: the queue's command with `--slot` reads the approval, the pool, the kinds and the retired profiles from `dev`. TLS-132 waits for the owner |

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
| Tickets | TLS-132 (proposed, needs the owner) |
| Disposition | proposed |
| Since (Dec 30, 07:35 UTC) | unchanged: TLS-132 is proposed and needs the owner |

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
| Tickets | TLS-108, TLS-121 (built); TLS-118 (the ruleset: complete) |
| Disposition | built, in part; a required review on GitHub is the owner's to add |
| Since (Dec 30, 07:35 UTC) | TLS-108, TLS-118 and TLS-121 are complete: the approval names its kinds, its machines and its end, and the scripts hold to it; a pool machine reads it from `dev` (which corrects the Status line above); `dev` and `master` refuse a force-push and a deletion. Still open: an ordinary push to `dev` by anyone with write access, a caretaker machine included, which only its brief's words stop (the caretakers' audit, G-CARE-1; TLS-141, approved, asks for a second party's word in the gate, which holds on a machine with the hook), and tampering inside a machine's own clone (TLS-149, approved) |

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
| Tickets | TLS-116, TLS-119 (built; the workflow is not run) |
| Disposition | built, in part: it keeps a mistake out, not an intent, until GitHub requires a check |
| Since (Dec 30, 08:40 UTC) | TLS-119 is complete: the workflow holds every check of the table, and its test fails for a plain edit of the workflow. The workflow has not run on GitHub. TLS-116 is complete (QA found it ready at 08:05 UTC): `agents/mcp/cloud_setup.sh` switches the hook on before the build, and a run of the checks in a checkout without the hook says so in its last line. The setup script kept with the cloud environment does not have the line yet: that change needs the owner's approval there |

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
| Tickets | TLS-107 |
| Disposition | built |
| Since (Dec 30, 08:40 UTC) | TLS-107 is complete: four guards (`gate`, `check-scripts`, `test-folders`, `unit-tests`) ask for a second party's word before a push that changes a guarded file. TLS-147 is complete: a record the branch holds is never written over, and a word for a second pushed branch can be given (QA found its code ready, and after seven sentences of its documents were corrected, the whole at 07:53 UTC). Limits: the second party's name is typed, not proven; a record is a file anyone with the checkout can write, and the evidence check reports a changed or missing one, not one that is only added (TLS-125) |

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
| Tickets | TLS-118 (complete), TLS-119 |
| Disposition | built, in part; turning the checks on is the owner's |
| Since (Dec 30, 07:35 UTC) | TLS-118 is complete (the ruleset as read back is stored in `evidence/branch-ruleset.json`). The workflow: as in path 4. GitHub's checks stay off: turning them on is the owner's |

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
| Tickets | TLS-137 (proposed), TLS-121 (built) |
| Disposition | proposed |
| Since (Dec 30, 07:35 UTC) | unchanged: TLS-137 is proposed |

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
| Tickets | TLS-108 (built); TLS-131 (proposed, needs the owner) |
| Disposition | built, in part; proposed |
| Since (Dec 30, 07:35 UTC) | TLS-108 is complete: the spending approval has an end and names what it covers. A job's own yes still has no end: TLS-131 is proposed and needs the owner |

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
| Tickets | TLS-127, TLS-113 (built); TLS-128 (proposed) |
| Disposition | built, in part; a tool started by hand is accepted as a limit |
| Since (Dec 30, 07:35 UTC) | TLS-113 is complete (a pool job's own record frees its slot). TLS-127 (hard) and TLS-173 are approved, not built; TLS-128 is proposed |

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
| Tickets | TLS-109 (the seats, built); TLS-135 (proposed) |
| Disposition | proposed |
| Since (Dec 30, 07:35 UTC) | TLS-109 is complete (the seats of Dec 29 are in force and checked). TLS-135 is proposed |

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
| Tickets | TLS-124 (built) |
| Disposition | built, in part; two clones numbering at once is accepted as a limit of files in git |
| Since (Dec 30, 08:40 UTC) | TLS-124 is complete (the tool's check finds what its moves refuse; it refuses to write in a linked worktree). Still open: a reviewer's or QA's verdict is a line the orchestrator types under a free name, and it names no commit (the audits, G-ORC-1 and G-QA-2): TLS-145 is being built (its builder's commit is accepted by its reviewer; not merged), TLS-171 and TLS-172 are proposed |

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
| Tickets | phase 7, step 1 |
| Disposition | approved to run once TLS-109 is on the session's branch |
| Since (Dec 30, 07:35 UTC) | the probe ran once, at 06:42 UTC, in a cloud session of its own (O18): each of the 25 seats was served the family and the effort of `agents/config/models.yaml`, each listed the six session tools as withheld, and none could load one (`probe/README.md`). The session that ran it has no role file and was offered the tools that start sessions and schedules: a plain cloud session, such as a check machine, is held by its brief alone (O24: after machine 1's one part everything it did is read, and the other four start only if it started nothing else). TLS-170 (the probe refuses four made-up answers) is proposed |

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
| Tickets | TLS-136 (proposed, needs the owner) |
| Disposition | proposed; frozen in this audit |
| Since (Dec 30, 07:35 UTC) | unchanged: frozen in this audit; TLS-136 is proposed and needs the owner |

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
| Tickets | TLS-129, TLS-130, TLS-131 (proposed) |
| Disposition | blocked until the owner opens players (O12: after the probe, a pool machine and a simulator job) |
| Since (Dec 30, 14:05 UTC) | TLS-129 is built and merged on the audit's branch (on `dev` with the third landing): `fleet.sh play` ends with the batch's failure when the batch refuses, and with 4 when the launcher is not running after the wait, so a job whose batch refused, or whose launcher is gone after the wait, is recorded as failed, where it was recorded as done (the line knows no more than that: a launcher that stays alive and starts no session still ends with success). Since TLS-198 (the owner's choice of Dec 30: no automatic second try; built on the audit's branch, on `dev` with the fourth landing) both kinds say `retries: 0`: the queue stops a failed players job and asks for a ticket. Open: four games against three counted emulators (TLS-130) and a yes without an end (TLS-131), both proposed. Players stay closed. The probe adds: a plain cloud session is offered the tools that start sessions and schedules (path 12) |

### 15. A build beside a live emulator

| | |
|---|---|
| Surface | `app/Makefile` (the twelve lines of the guard), `locks.py busy` |
| Status | partly held: confirmed; nothing material changed since Dec 29 |
| Threat | a rebuild changes the ROM under a running game |
| Likelihood, reach | low; results filed under the wrong ROM |
| Held today by | the guard sees run folders, emulators with this checkout's ROM and jobs that hold emulators |
| Gap | the guard is skipped when `locks.py` cannot run, and for the goals `check` and `generated` alone; it looks once, and a build by hand takes no lock, so a job can start during a build |
| Remediation | a running build is counted by the locks (TLS-128). The guard's lines are frozen: no change to `app/Makefile` in this audit |
| Owner | yes for any further line of `app/Makefile` |
| Verification | the lines read |
| Tickets | TLS-128 (proposed) |
| Disposition | accepted for this audit; rule 2 of `CLAUDE.md` holds it |
| Since (Dec 30, 07:35 UTC) | unchanged: TLS-128 is proposed |

## What the audit found beside the fifteen

Forty-six findings, each with a place and a proof, and nine more from the verifiers. One was refuted (a wait loop
in the fleet machine's brief does end). The ones that matter most:

| Finding | Where | Ticket |
|---|---|---|
| A change to the emulator tools or to the story check's own script asks for neither the story check nor the checks that import it | the routing table | TLS-120 |
| A pool machine reads the spending approval from its own checkout | `run_job.py` | TLS-121 |
| A stranger's program can be stopped as a job's after a restart | `locks.py` | TLS-127 |
| The evidence check watches only what existed on Dec 28 | `tests/evidence_check.py` | TLS-125 |
| A players job that started nothing is recorded as done | `fleet.sh` | TLS-129 |
| A new game on a replaced machine writes over the saved games of the same names | `playthrough.py`, `backup.py` | TLS-133 |
| The board is 55 thousand bytes of closed tickets that every session reads | `ticket.py` | TLS-123 |
| The cost table adds the tokens of all models as equal | `agent_cost.py` | TLS-126 |

## Summary

| Status | Paths |
|---|---|
| Held | none in full |
| Partly held | 1, 13, 15 |
| Open | 2, 3, 4, 5, 6 (the checks), 7, 8, 9, 10, 11, 12, 14 |

| Disposition in this audit | Paths |
|---|---|
| Built (closed or narrowed by a reviewed ticket) | 1, 3, 4, 5, 6, 8, 9, 11 |
| Run once on the owner's yes (O18) | 12 |
| Proposed, waiting | 2, 7, 10, 13 |
| Blocked until players are opened | 14 |
| Accepted as a limit for now | 15 |

"Built" is true when the ticket named is `complete` on the board; until then it reads "being built".
