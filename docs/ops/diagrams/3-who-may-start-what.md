# What may start, and what needs the owner's yes?

```mermaid
%%{init: {"flowchart": {"wrappingWidth": 330}}}%%
flowchart TD
    OWN["owner: a dated yes<br/>(guide 14)"] --> ORC["orchestrator<br/>records it (writes)"]
    ORC --> SP["spending approval:<br/>covers script-only checks,<br/>5 pool slots, no end day.<br/>Paid rounds: none"]
    G141["guard approvals (TLS-141):<br/>a push that changes one of<br/>its files needs a second<br/>party's word"] -->|"guards"| SP
    ORC --> LIST["authorized jobs file:<br/>EMPTY (Dec 30)"]
    ORC --> Q["the queue:<br/>queue.json<br/>(guide 07)"]

    SES["a session of<br/>the project"]
    SET["settings.json:<br/>allows no command (TLS-115)"]
    SES -->|"types"| PLAY["fleet.sh play<br/>JOB=ID"]
    SET -.-x|"no rule lets it run<br/>without a question"| PLAY
    PLAY --> AUTH{"job_auth.py:<br/>may this job<br/>start?"}
    LIST --> AUTH
    SP -->|"covers players?<br/>read from dev: no"| AUTH
    AUTH -->|"no: every call today"| NOP(["no players"])
    AUTH -->|"yes"| GO(["players start<br/>CLOSED today"])

    SES -->|"by hand"| HAND[/"batch.sh,<br/>playthrough.py: no job check;<br/>a model and starters named"/]
    HAND -->|"only the session's<br/>own mode [UNVERIFIED]"| GO
    G141 -->|"guards the<br/>launchers"| HAND
    G141 -->|"guards"| Q
    GO --> ONE["each game: one launcher,<br/>one player session, no new one<br/>past a named bound (TLS-132)"]

    SES -->|"asks or not: its own<br/>mode [UNVERIFIED]"| RJ["run_job.py ID<br/>the queue's command<br/>--slot N or --here"]
    RJ --> HELD{"queued, not<br/>held, this<br/>commit and<br/>ROM? A slot:<br/>on dev, or<br/>commit: any?"}
    Q --> HELD
    SP -->|"covers it? --slot<br/>reads dev's"| HELD
    HELD -->|"no"| NR(["does not run"])
    HELD -->|"yes"| CMD["the job's command<br/>under its locks"]
    CMD -->|"a players job"| PLAY
    P130{{"APPROVED, NOT BUILT: TLS-130<br/>players' kinds count four<br/>emulators; a queue entry<br/>starts only its own job"}} -.->|"would add"| CMD

    ORC -->|"by rule, only it"| START["start a cloud<br/>session or<br/>a schedule"]
    PLAIN["plain session, or agent<br/>with no role file: has the tools"] -->|"offered the tools<br/>(the probe, Dec 30)"| START
    ROLE["agent from<br/>a role file"] -.-x|"not offered"| START

    classDef prop fill:#fff8e1,stroke-dasharray:6 4
    class P130 prop
```

## How to read it

Shapes and lines carry the difference. A solid box or diamond is what this checkout holds. A hexagon with a dashed
border is not built: it names one ticket ([the board](../../../agents/tickets/BOARD.md)), and its id is in the label
and in the table. A slanted box is a way that no job check guards. Execution begins at two boxes, "players start"
and "the job's command under its locks" (the checks of the push gate are in [picture 1](1-push-gate.md)). The queue
starts nothing itself: for a pool job `scheduler.py plan` prints a START order, and the orchestrator carries it out
by starting a session. A session or a schedule can also be started with no queue job, and the box at the bottom
draws that as a start of its own. All that is drawn without a dashed border is built. A dotted line with a cross
means the thing is not there. "CLOSED" and "EMPTY" are states of Dec 30. The script names are in `agents/players/`
and `agents/orchestrator/`.

**Asking is not running.** The settings allow no command: the two `fleet.sh play` rules are gone and none is added
(TLS-115). The play line still starts nothing without an authorized job, and its own check, `job_auth.py`, is the
gate. A session whose own mode does not ask can still run a command, the play line included. The risk of
`.claude/settings.json` is that a single rule added to it would let a command run without a question:
`check_config.py` (rule `unasked`) faults one, and changing the file needs the owner's yes. [UNVERIFIED]: how the
product applies the settings and a session's mode; the repository cannot show it.

**Today.** This checkout holds the approval and the settings as the picture draws them. The approval has two parts.
`spending.covers` names seven script-only kinds of job (`script-check`, `build`, `unit-tests`, `smoke`,
`play-checks`, `story-check`, `gate-part`), five pool slots at once and `no end day`. `spending.rounds` holds the
paid rounds, each with its own kinds, machines and last moment, and none is recorded. So no players are covered, and
`sim-share`, the simulator's job kind, is not covered either. Every simulator job and every players' job also needs
a dated yes of its own: a simulator job's in its queue entry; a players' job's in the authorized jobs file
(`agents/orchestrator/authorized_jobs.json`), which the play line reads, and, when the job goes through the queue,
in its queue entry as well (the queue holds it without one). `job_auth.py` (`spending_on_dev`) and
`run_job.py --slot` (`on_dev`) read the
approval from `dev`, as fetched just before, not from the checkout; `run_job.py --here` reads this checkout's. The
commands under "Look" read `origin/dev` as last fetched. On Dec 30, before the audit's branch landed, `dev` at
`d5928b57` held the two play rules and no spending approval, and `job_auth.py` and `scheduler.py` held no `covers`
at all (`git show d5928b57:agents/orchestrator/job_auth.py | grep -c covers` printed 0). In the scripts, a simulator
job (not idle work) on the orchestrator's machine needs only the dated yes in its own entry. The owner's list of
what stays closed ([`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks") still names player and simulator
jobs ([escalate owner-gated work](../how-to/14-escalate-owner-gated-work.md)). To see the queue without writing:
[run the queue's dry run](../how-to/07-run-the-queue-dry-run.md).

**Who writes.** A yes, a list entry and the approval are the orchestrator's, and only on the owner's word.
`run_job.py` runs a job and writes its record: a machine under its brief (`agents/orchestrator/WORKER.md`,
`agents/orchestrator/CHECKER.md`) or the orchestrator. Never type the play line to try it: an authorized job starts
paid players. The whole list of who must say yes to what is in [who must say yes](../reference/approvals.md).

**What the scripts hold, and what only a rule holds.** A job of a kind that needs the owner's own yes (players, a
simulator that runs emulators, model sessions: `job_auth.py`, `needs_own_yes`) is held without a dated yes in its
queue entry. `add` writes into that yes a digest of the job (kind, place, command, commit, ROM, round, the files it
builds on, last day), so an entry in which one of these was changed afterwards is held (`scheduler.py`,
`yes_fault`), and so is a yes past its last day. Such a kind has `retries: 0`: a failed job is not tried again by
itself. For such a kind `add` refuses a yes with no last day, one with a last day more than 7 days after its date,
and one that carries another job's digest (`add`, `refusal`; `job_auth.py`, `until_fault`). No script knows that
the owner said the words, or for which job: one plan's yes is written into each of its entries (`sim_jobs.py`), and
the digest does not hold the job's id. That nobody adds a new entry with an old yes is a rule, with one exception:
a standing yes, within what it covers. The owner gave one on Dec 31, 2026 for simulator jobs on the orchestrator's
own machine, good until Jan 7, 2027 (`docs/WORKFLOWS.md`, "Balance"); that it goes into no other job is a rule too.
The guard `approvals` names the queue's file too: a push to `dev` or `master` that changes it needs a second
party's word. That word is asked at the push: it holds no run, and it does not check that the owner said a yes.

**The dashed box.** TLS-130 has the owner's yes and is not built: it waits for the owner's decision on its list of
files (the last line of the ticket's Log). There is no other dashed box.

**What the guard names.** Fourteen files: `agents/config/resources.yaml`, which holds the approval; `job_auth.py`,
`scheduler.py`, `run_job.py`; the authorized jobs file; the queue's file, `agents/orchestrator/queue.json`;
`.claude/settings.json`; `fleet.sh`; what starts a paid session (`batch.sh`, `playthrough.py`, `interview.py`); and
some of what these and `fleet.sh` load or start (`agents/players/backup.py`, `agents/players/keep.sh`,
`agents/mcp/mcp_server.py`). Not named are, for one, `agents/mcp/play/common.py`, which `interview.py` loads, and
what the tool server itself imports or starts: the guard covers the files it names, not what they load or run. A
push to `dev` or `master` that changes the queue's file asks for the word also when it only records that jobs ran.

**Starting sessions.** What a session is offered was measured, not promised. Every agent but a player and an
interviewer also has a shell (`playthrough.py` and `interview.py` start those with `--tools ""`: a player gets the
game's tools, an interviewer none), and a shell can run the `claude` program and the launchers. There a rule holds,
not a lock.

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
| orchestrator records it | spending approval | writes `spending` | `agents/config/resources.yaml`, `spending`; the ledger, section 4, O2, O16 and O83 |
| guard `approvals` | spending approval, the queue, the launchers and some of what they load or start | a push that changes one of its files needs a second party's word | `agents/config/test-routing.yaml`, `guards`; `pre_push.py`, `unapproved` |
| orchestrator records it | authorized jobs | writes a play job | `scheduler.py`, `authorize`; `job_auth.py`, first lines |
| orchestrator records it | the queue | adds jobs | `scheduler.py`, first lines (`add`) |
| settings.json | fleet.sh play | no arrow to run: a dotted cross, the file allows no command | `.claude/settings.json`, `permissions.allow` (empty); `agents/orchestrator/check_config.py`, rule `unasked` |
| a session | fleet.sh play | types the line | the teams' guide, "What an agent can really do" |
| fleet.sh play | job_auth.py | asks before it starts anything | `fleet.sh`, the `play` branch |
| authorized jobs | job_auth.py | read from `dev`, fetched each time | `job_auth.py`, `BRANCH = "dev"`, `jobs_on_dev` |
| spending approval | job_auth.py | reads `dev`'s copy, not the checkout's: checks that the approval is whole and covers both players' kinds now (`covers`, or for a job that names a round that round's entry of `rounds`), and the job's own dated yes and its expiry | `job_auth.py`, `spending_fault`, `covers_fault`, `rounds_fault`, `play_fault`, `settings_of` (the expiry), `spending_on_dev`, `authorized` |
| job_auth.py | no players | exit code 3 with the reason | `job_auth.py`, `authorized`; `fleet.sh` |
| job_auth.py | players start | the job's settings, then `batch.sh` | `fleet.sh`, the `play` case |
| a session | batch.sh, playthrough.py | runs a launcher directly, with a model and starters named | `job_auth.py`, first lines; `batch.sh`; `playthrough.py`, `main` |
| batch.sh, playthrough.py | players start | no job is checked; only the session's own mode can hold it [UNVERIFIED] | `agents/results/audit-dec30/risks.md`, path 2; `job_auth.py`, first lines |
| players start | each game | the launcher holds it: one launcher and one living player session in a checkout, and no further session once a named bound is used (a job must name one) | `playthrough.py`, `play`, `player_lives`, `play_on`; `job_auth.py`, `REQUIRED` |
| a session | run_job.py | runs the queue's command; whether it asks is the mode's [UNVERIFIED] | `run_job.py`, first lines |
| run_job.py | queued, not held | checks the job first: it waits here, or is assigned to that slot; this commit and ROM; with `--slot`, the kind's limits are `dev`'s, and a job whose kind does not say `commit: any` runs only on a commit `dev` holds | `run_job.py`, `checked`, `this_checkout`, `same_limits`, `on_reviewed_commit` |
| the queue | queued, not held | `--slot` reads the queue from `dev`, `--here` this checkout's; a yes for another job than the entry, or one that has ended, holds it | `run_job.py`, `on_dev`, `main`; `job_auth.py`, `BRANCH = "dev"`; `scheduler.py`, `held` (`yes_fault`) |
| spending approval | queued, not held | a paid job is held with no approval, or with none that covers it (`covers` for the kinds it names, else its round's entry) before that part's last moment (`no end day` has none); with `--slot` the approval is `dev`'s; a players job gets no pool slot while `pool.players_run_measured` is not true | `scheduler.py`, `held` (`spending_ok`); `job_auth.py`, `part_of`, `endless`; `run_job.py`, `on_dev` |
| queued, not held | does not run | exit code 3 with one line | `run_job.py`, `REFUSED` |
| queued, not held | the job's command | runs through the locks | `run_job.py`, `run` |
| the job's command | fleet.sh play | a players job's command is the play line | `agents/config/resources.yaml`, `job_kinds`, `targeted-play`, `fleet-share` |
| TLS-130 (not built) | the job's command | would add: the two players' kinds count four emulators (today three), as many as a job may ask games at once, and a queue entry starts only the job of its own name | `agents/tickets/archive/TLS-130-a-players-job-runs-no-more-emulators-tha.md` |
| orchestrator records it | start a session or schedule | the orchestrator alone starts them | the teams' guide, "Rules that keep the cost down" |
| plain session | start a session or schedule | offered the tools | the teams' guide, "What an agent can really do"; `agents/results/audit-dec30/probe/driver.md` |
| agent from a role file | start a session or schedule | not offered the tools | `agents/results/audit-dec30/probe/README.md`, `seats.json` (`withheld`); the teams' guide |

The standing list of what stays closed without the owner's yes is in [`docs/WORKFLOWS.md`](../../WORKFLOWS.md),
"Jobs and locks"; the owner's choices are in `agents/results/audit-dec30/ledger.md`, section 4.
