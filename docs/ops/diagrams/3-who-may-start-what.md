# What may start, and what needs the owner's yes?

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 330}}}%%
flowchart TD
    OWN["owner: a dated yes<br/>(guide 14)"] --> ORC["orchestrator<br/>records it (writes)"]
    ORC --> SP["spending approval<br/>recorded: covers script-only<br/>kinds, 5 machines, until<br/>2026-12-31 19:00 UTC"]
    P141{{"PROPOSED TLS-141<br/>(approved, not built):<br/>a change needs a second<br/>party's word"}} -.->|"would add"| SP
    ORC --> LIST["authorized jobs file:<br/>EMPTY (Dec 30)"]
    ORC --> Q["the queue:<br/>no file yet<br/>(guide 07)"]

    SES["a session of<br/>the project"]
    SET["settings.json:<br/>allows no command (TLS-115)"]
    SES -->|"types"| PLAY["fleet.sh play<br/>JOB=ID"]
    SET -.-x|"no rule lets it run<br/>without a question"| PLAY
    PLAY --> AUTH{"job_auth.py:<br/>may this job<br/>start?"}
    LIST --> AUTH
    SP -->|"covers players? checked:<br/>kinds and until"| AUTH
    AUTH -->|"no: every call today"| NOP(["no players"])
    AUTH -->|"yes"| GO(["players start<br/>CLOSED today"])

    SES -->|"by hand"| HAND[/"batch.sh,<br/>playthrough.py:<br/>no job check"/]
    P132{{"PROPOSED TLS-132<br/>(proposed): one game has<br/>a bound; a second launcher<br/>does not pay again"}} -.->|"would add"| HAND
    HAND -->|"only the session's<br/>own mode [UNVERIFIED]"| GO

    SES -->|"asks or not: its own<br/>mode [UNVERIFIED]"| RJ["run_job.py ID<br/>the queue's command<br/>--slot N or --here"]
    RJ --> HELD{"queued, not<br/>held, this<br/>commit and<br/>ROM?"}
    Q --> HELD
    SP -->|"what it covers: the same"| HELD
    P131{{"PROPOSED TLS-131<br/>(proposed): a paid job is<br/>not started a second time;<br/>its yes has an end"}} -.->|"would add"| HELD
    P137{{"PROPOSED TLS-137<br/>(proposed): a job of a results<br/>kind runs only on a commit<br/>dev holds; a check<br/>may name any commit"}} -.->|"would add"| HELD
    HELD -->|"no"| NR(["does not run"])
    HELD -->|"yes"| CMD["the job's command<br/>under its locks"]
    CMD -->|"a players job"| PLAY
    P129{{"PROPOSED TLS-129<br/>(proposed): a players job<br/>that does not start is not<br/>recorded as done"}} -.->|"would add"| CMD
    P130{{"PROPOSED TLS-130<br/>(proposed): a players job runs<br/>no more emulators than its<br/>kind counts"}} -.->|"would add"| CMD

    ORC -->|"by rule, only it"| START["start a cloud<br/>session or<br/>a schedule"]
    PLAIN["plain session, or agent<br/>with no role file: has the tools"] -->|"offered the tools<br/>(the probe, Dec 30)"| START
    ROLE["agent from<br/>a role file"] -.-x|"not offered"| START

    classDef prop fill:#fff8e1,stroke-dasharray:6 4
    class P141,P137,P132,P131,P129,P130 prop
```

## How to read it

Shapes and lines carry the difference. A solid box or diamond is what this checkout holds. A hexagon with a dashed
border is a proposal: each one names one ticket that is `proposed` or `approved` and not built (the board of
Dec 30, [`agents/tickets/BOARD.md`](../../../agents/tickets/BOARD.md)), and its id is in the label and in the table.
A slanted box is a way that no job check guards. A dotted line with a cross means the thing is not there. "CLOSED",
"EMPTY" and "no file yet" are states of Dec 30. The script names are in `agents/players/` and `agents/orchestrator/`.

**Asking is not running.** The settings allow no command: the two `fleet.sh play` rules are gone and none is added
(TLS-115). The play line still starts nothing without an authorized job, and its own check, `job_auth.py`, is the
gate. A session whose own mode does not ask can still run a command, the play line included.
[UNVERIFIED]: how the product applies the settings and a session's mode; the repository cannot show it.

**Today.** This checkout holds the approval and the settings as the picture draws them. The audit's branch had not
landed on `dev` on Dec 30: `dev` at `d5928b57` still held no spending approval, an empty list of authorized jobs and
the two play rules. The commands under "Look" read `origin/dev` as last fetched, so they show that state until the
branch lands. Here the approval covers script-only kinds of job, five machines at most, until Dec 31 19:00 UTC: no
players and no simulator. At `d5928b57`, `job_auth.py` and `scheduler.py` held no `covers` at all
(`git show d5928b57:agents/orchestrator/job_auth.py | grep -c covers` printed 0); the checks here read the kind and
the `until` date. In the scripts, a simulator job (not idle work) on the orchestrator's machine needs only its own
dated yes. The owner's list of what stays closed still names player and simulator jobs
([escalate owner-gated work](../how-to/14-escalate-owner-gated-work.md)). To see the queue without writing:
[run the queue's dry run](../how-to/07-run-the-queue-dry-run.md).

**Who writes.** A yes, a list entry and the approval are the orchestrator's, and only on the owner's word.
`run_job.py` runs a job and writes its record: a machine under its brief (`agents/orchestrator/WORKER.md`,
`agents/orchestrator/CHECKER.md`) or the orchestrator. Never type the play line to try it: an authorized job
starts paid players.

**The dashed boxes.** Each one is a proposal that waits: TLS-141 is `approved` and not built; TLS-129, TLS-130,
TLS-131, TLS-132 and TLS-137 are `proposed` (the board of Dec 30). Nothing else here is proposed.

**Starting sessions.** What a session is offered was measured, not promised. Every agent also has a shell, and a
shell can run the `claude` program and the launchers. There a rule holds, not a lock.

Look for yourself. All three read `origin/dev` as last fetched:

```sh
git show origin/dev:agents/config/resources.yaml | grep -E "^  approved:"
git show origin/dev:agents/orchestrator/authorized_jobs.json | grep '"jobs"'
git show origin/dev:.claude/settings.json | grep "fleet.sh play"
```

```text
  approved: false                 # no spending approval is recorded: no job that costs tokens may be planned ...
 "jobs": []
      "Bash(agents/players/fleet.sh play *)",
      "Bash(agents/players/fleet.sh play:*)"
```

(The comment is cut at `...`.) On Dec 30 the third command printed the two play rules. Once the branch is on `dev`,
the third prints nothing and the first prints `approved: true`.

## Where each line comes from

`fleet.sh` is `agents/players/fleet.sh`. `job_auth.py`, `run_job.py` and `scheduler.py` are in
`agents/orchestrator/`. "The teams' guide" is `agents/teams/README.md`.

| From | To | The arrow means | Shown by |
|---|---|---|---|
| owner | orchestrator records it | only the owner's word is a yes | `CLAUDE.md`, "Who decides" |
| orchestrator records it | spending approval | writes `spending` | `agents/config/resources.yaml`, `spending`; the ledger, section 4, O2 and O16 |
| PROPOSED TLS-141 | spending approval | would add: a change to the approval needs a second party's word (approved, not built) | `agents/tickets/open/TLS-141-a-change-to-what-approves-a-paid-job-nee.md` |
| orchestrator records it | authorized jobs | writes a play job | `scheduler.py`, `authorize`; `job_auth.py`, first lines |
| orchestrator records it | the queue | adds jobs | `scheduler.py`, first lines (`add`) |
| settings.json | fleet.sh play | no arrow to run: a dotted cross, the file allows no command | `.claude/settings.json`, `permissions.allow` (empty); `agents/orchestrator/check_config.py`, rule `unasked` |
| a session | fleet.sh play | types the line | the teams' guide, "What an agent can really do" |
| fleet.sh play | job_auth.py | asks before it starts anything | `fleet.sh`, the `play` branch |
| authorized jobs | job_auth.py | read from `dev`, fetched each time | `job_auth.py`, `BRANCH = "dev"` (line 55), `jobs_on_dev` |
| spending approval | job_auth.py | checks what it covers (kinds, `until`) and the job's own dated yes and its expiry | `job_auth.py`, `spending_fault`, `play_fault`, `settings_of` (the expiry), `authorized` |
| job_auth.py | no players | exit code 3 with the reason | `job_auth.py`, `authorized`; `fleet.sh` |
| job_auth.py | players start | the job's settings, then `batch.sh` | `fleet.sh`, the `play` case |
| a session | batch.sh, playthrough.py | runs a launcher directly | `job_auth.py`, first lines |
| PROPOSED TLS-132 | batch.sh, playthrough.py | would add: a bound for a game and no second payment (proposed) | `agents/tickets/open/TLS-132-one-game-has-a-bound-and-a-second-launch.md`; `agents/results/audit-dec30/risks.md`, path 2 |
| batch.sh, playthrough.py | players start | no job is checked; only the session's own mode can hold it [UNVERIFIED] | `agents/results/audit-dec30/risks.md`, path 2; `job_auth.py`, first lines |
| a session | run_job.py | runs the queue's command; whether it asks is the mode's [UNVERIFIED] | `run_job.py`, first lines |
| run_job.py | queued, not held | checks the job first | `run_job.py`, `checked`; `job_auth.py`, `this_checkout` |
| the queue | queued, not held | `--slot` reads the queue from `dev`; `--here` this checkout's | `run_job.py`, `on_dev`, `main`; `job_auth.py`, `BRANCH = "dev"` |
| spending approval | queued, not held | a paid job with no approval, or one the approval does not cover or that is past `until`, is held | `scheduler.py`, `held` (`spending_ok`) |
| PROPOSED TLS-131 | queued, not held | would add: a paid job starts once, and its yes has an end (proposed) | `agents/tickets/open/TLS-131-a-paid-job-is-not-started-a-second-time.md`; `agents/results/audit-dec30/risks.md`, path 8 |
| PROPOSED TLS-137 | queued, not held | would add: a job of a results kind runs only on a commit `dev` holds; a check may name any commit (proposed) | `agents/tickets/open/TLS-137-a-job-for-players-or-the-simulator-names.md`; `run_job.py`, `checked` (`--slot`) |
| queued, not held | does not run | exit code 3 with one line | `run_job.py`, `REFUSED` |
| queued, not held | the job's command | runs through the locks | `run_job.py`, `run` |
| the job's command | fleet.sh play | a players job's command is the play line | `agents/config/resources.yaml`, `job_kinds`, `targeted-play`, `fleet-share` |
| PROPOSED TLS-129 | the job's command | would add: a players job that does not start is not recorded as done (proposed) | `agents/tickets/open/TLS-129-a-players-job-that-does-not-start-is-not.md` |
| PROPOSED TLS-130 | the job's command | would add: a players job runs no more emulators than its kind counts (proposed) | `agents/tickets/open/TLS-130-a-players-job-runs-no-more-emulators-tha.md` |
| orchestrator records it | start a session or schedule | the orchestrator alone starts them | the teams' guide, "Rules that keep the cost down" |
| plain session | start a session or schedule | offered the tools | the teams' guide, "What an agent can really do"; `agents/results/audit-dec30/probe/driver.md` |
| agent from a role file | start a session or schedule | not offered the tools | `agents/results/audit-dec30/probe/README.md`, `seats.json` (`withheld`); the teams' guide |

In `agents/results/audit-dec30/ledger.md`, section 4 holds the owner's choices and what stays closed.
