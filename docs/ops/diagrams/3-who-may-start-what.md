# What may start, and what needs the owner's yes?

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 330}}}%%
flowchart TD
    OWN["owner: a dated yes<br/>(guide 14)"] --> ORC["orchestrator<br/>records it (writes)"]
    ORC --> SP["spending approval<br/>recorded: covers script-only<br/>kinds and sim-share,<br/>5 machines, until<br/>2026-12-31 19:00 UTC"]
    G141["guard approvals (TLS-141):<br/>a push that changes it needs<br/>a second party's word"] -->|"guards"| SP
    ORC --> LIST["authorized jobs file:<br/>EMPTY (Dec 30)"]
    ORC --> Q["the queue:<br/>queue.json<br/>(guide 07)"]

    SES["a session of<br/>the project"]
    SET["settings.json:<br/>allows no command (TLS-115)"]
    SES -->|"types"| PLAY["fleet.sh play<br/>JOB=ID"]
    SET -.-x|"no rule lets it run<br/>without a question"| PLAY
    PLAY --> AUTH{"job_auth.py:<br/>may this job<br/>start?"}
    LIST --> AUTH
    SP -->|"covers players? checked:<br/>kinds and until"| AUTH
    AUTH -->|"no: every call today"| NOP(["no players"])
    AUTH -->|"yes"| GO(["players start<br/>CLOSED today"])

    SES -->|"by hand"| HAND[/"batch.sh,<br/>playthrough.py: no job check;<br/>a model and starters named"/]
    HAND -->|"only the session's<br/>own mode [UNVERIFIED]"| GO
    GO --> ONE["each game: one launcher,<br/>one player session, no new one<br/>past a named bound (TLS-132)"]

    SES -->|"asks or not: its own<br/>mode [UNVERIFIED]"| RJ["run_job.py ID<br/>the queue's command<br/>--slot N or --here"]
    RJ --> HELD{"queued, not<br/>held, this<br/>commit and<br/>ROM? A slot:<br/>on dev, or<br/>commit: any?"}
    Q --> HELD
    SP -->|"what it covers: the same"| HELD
    P131{{"PROPOSED TLS-131<br/>(proposed): a paid job is<br/>not started a second time;<br/>its yes has an end"}} -.->|"would add"| HELD
    HELD -->|"no"| NR(["does not run"])
    HELD -->|"yes"| CMD["the job's command<br/>under its locks"]
    CMD -->|"a players job"| PLAY
    P130{{"PROPOSED TLS-130<br/>(proposed): a players job runs<br/>no more emulators than its<br/>kind counts"}} -.->|"would add"| CMD

    ORC -->|"by rule, only it"| START["start a cloud<br/>session or<br/>a schedule"]
    PLAIN["plain session, or agent<br/>with no role file: has the tools"] -->|"offered the tools<br/>(the probe, Dec 30)"| START
    ROLE["agent from<br/>a role file"] -.-x|"not offered"| START

    classDef prop fill:#fff8e1,stroke-dasharray:6 4
    class P131,P130 prop
```

## How to read it

Shapes and lines carry the difference. A solid box or diamond is what this checkout holds. A hexagon with a dashed
border is a proposal: each one names one ticket that is not built in this checkout (the board of
Dec 30, [`agents/tickets/BOARD.md`](../../../agents/tickets/BOARD.md)), and its id is in the label and in the table.
A slanted box is a way that no job check guards. A dotted line with a cross means the thing is not there. "CLOSED"
and "EMPTY" are states of Dec 30. The script names are in `agents/players/` and `agents/orchestrator/`.

**Asking is not running.** The settings allow no command: the two `fleet.sh play` rules are gone and none is added
(TLS-115). The play line still starts nothing without an authorized job, and its own check, `job_auth.py`, is the
gate. A session whose own mode does not ask can still run a command, the play line included.
[UNVERIFIED]: how the product applies the settings and a session's mode; the repository cannot show it.

**Today.** This checkout holds the approval and the settings as the picture draws them. The approval covers
script-only kinds of job and the simulator job kind `sim-share`, five machines at most, until Dec 31 19:00 UTC: no
players and no idle simulator work. The commands under "Look" read `origin/dev` as last fetched. On Dec 30, before
the audit's branch landed, `dev` at `d5928b57` held the two play rules and no spending approval, and `job_auth.py`
and `scheduler.py` held no `covers` at all (`git show d5928b57:agents/orchestrator/job_auth.py | grep -c covers`
printed 0); the checks here read the kind and the `until` date. In the scripts, a simulator job (not idle work) on
the orchestrator's machine needs only its own dated yes. The owner's list of what stays closed still names player
and simulator jobs ([escalate owner-gated work](../how-to/14-escalate-owner-gated-work.md)). To see the queue
without writing: [run the queue's dry run](../how-to/07-run-the-queue-dry-run.md).

**Who writes.** A yes, a list entry and the approval are the orchestrator's, and only on the owner's word.
`run_job.py` runs a job and writes its record: a machine under its brief (`agents/orchestrator/WORKER.md`,
`agents/orchestrator/CHECKER.md`) or the orchestrator. Never type the play line to try it: an authorized job
starts paid players.

**The dashed boxes.** Each one waits, and neither is built in this checkout: TLS-130 and TLS-131. There is no
other dashed box.

**Starting sessions.** What a session is offered was measured, not promised. Every agent also has a shell, and a
shell can run the `claude` program and the launchers. There a rule holds, not a lock.

Look for yourself. All three read `origin/dev` as last fetched:

```sh
git show origin/dev:agents/config/resources.yaml | grep -E "^  approved:"
git show origin/dev:agents/orchestrator/authorized_jobs.json | grep '"jobs"'
git show origin/dev:.claude/settings.json | grep "fleet.sh play"
```

```text
  approved: true
 "jobs": []
```

(Dec 30 at 19:01 UTC, `dev` at `27f8bf6a`.) The third command prints nothing: `dev` holds the settings without the
two `fleet.sh play` rules. At `d5928b57` the first printed `approved: false` and the third printed both rules.

## Where each line comes from

`fleet.sh` is `agents/players/fleet.sh`. `job_auth.py`, `run_job.py` and `scheduler.py` are in
`agents/orchestrator/`. "The teams' guide" is `agents/teams/README.md`.

| From | To | The arrow means | Shown by |
|---|---|---|---|
| owner | orchestrator records it | only the owner's word is a yes | `CLAUDE.md`, "Who decides" |
| orchestrator records it | spending approval | writes `spending` | `agents/config/resources.yaml`, `spending`; the ledger, section 4, O2 and O16 |
| guard `approvals` | spending approval | a push that changes it needs a second party's word | `agents/config/test-routing.yaml`, `guards`; `pre_push.py`, `unapproved` |
| orchestrator records it | authorized jobs | writes a play job | `scheduler.py`, `authorize`; `job_auth.py`, first lines |
| orchestrator records it | the queue | adds jobs | `scheduler.py`, first lines (`add`) |
| settings.json | fleet.sh play | no arrow to run: a dotted cross, the file allows no command | `.claude/settings.json`, `permissions.allow` (empty); `agents/orchestrator/check_config.py`, rule `unasked` |
| a session | fleet.sh play | types the line | the teams' guide, "What an agent can really do" |
| fleet.sh play | job_auth.py | asks before it starts anything | `fleet.sh`, the `play` branch |
| authorized jobs | job_auth.py | read from `dev`, fetched each time | `job_auth.py`, `BRANCH = "dev"` (line 57), `jobs_on_dev` |
| spending approval | job_auth.py | checks what it covers (kinds, `until`) and the job's own dated yes and its expiry | `job_auth.py`, `spending_fault`, `play_fault`, `settings_of` (the expiry), `authorized` |
| job_auth.py | no players | exit code 3 with the reason | `job_auth.py`, `authorized`; `fleet.sh` |
| job_auth.py | players start | the job's settings, then `batch.sh` | `fleet.sh`, the `play` case |
| a session | batch.sh, playthrough.py | runs a launcher directly, with a model and starters named | `job_auth.py`, first lines; `batch.sh`; `playthrough.py`, `main` |
| batch.sh, playthrough.py | players start | no job is checked; only the session's own mode can hold it [UNVERIFIED] | `agents/results/audit-dec30/risks.md`, path 2; `job_auth.py`, first lines |
| players start | each game | the launcher holds it: one launcher and one living player session in a checkout, and no further session once a named bound is used (a job must name one) | `playthrough.py`, `play`, `player_lives`, `play_on`; `job_auth.py`, `REQUIRED` |
| a session | run_job.py | runs the queue's command; whether it asks is the mode's [UNVERIFIED] | `run_job.py`, first lines |
| run_job.py | queued, not held | checks the job first; with `--slot`, a job whose kind does not say `commit: any` runs only on a commit `dev` holds | `run_job.py`, `checked`, `on_reviewed_commit`; `job_auth.py`, `this_checkout` |
| the queue | queued, not held | `--slot` reads the queue from `dev`; `--here` this checkout's | `run_job.py`, `on_dev`, `main`; `job_auth.py`, `BRANCH = "dev"` |
| spending approval | queued, not held | a paid job with no approval, or one the approval does not cover or that is past `until`, is held | `scheduler.py`, `held` (`spending_ok`) |
| PROPOSED TLS-131 | queued, not held | would add: a paid job starts once, and its yes has an end (proposed) | `agents/tickets/open/TLS-131-a-paid-job-is-not-started-a-second-time.md`; `agents/results/audit-dec30/risks.md`, path 8 |
| queued, not held | does not run | exit code 3 with one line | `run_job.py`, `REFUSED` |
| queued, not held | the job's command | runs through the locks | `run_job.py`, `run` |
| the job's command | fleet.sh play | a players job's command is the play line | `agents/config/resources.yaml`, `job_kinds`, `targeted-play`, `fleet-share` |
| PROPOSED TLS-130 | the job's command | would add: a players job runs no more emulators than its kind counts (proposed) | `agents/tickets/open/TLS-130-a-players-job-runs-no-more-emulators-tha.md` |
| orchestrator records it | start a session or schedule | the orchestrator alone starts them | the teams' guide, "Rules that keep the cost down" |
| plain session | start a session or schedule | offered the tools | the teams' guide, "What an agent can really do"; `agents/results/audit-dec30/probe/driver.md` |
| agent from a role file | start a session or schedule | not offered the tools | `agents/results/audit-dec30/probe/README.md`, `seats.json` (`withheld`); the teams' guide |

In `agents/results/audit-dec30/ledger.md`, section 4 holds the owner's choices and what stays closed.
