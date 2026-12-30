# The audit of Dec 30: the plan of work and the decisions of design

What the orchestrator decided about how the work is built and in which order, with the reasons, so that a later
session can go on from here. The state itself is in `ledger.md`; the owner's decisions are there in section 4.

## 1. Waves of building (three coders at once at most, one ticket and one worktree each)

A ticket's paths decide what can be built side by side. Shared documents (`docs/WORKFLOWS.md`, `agents/README.md`,
`docs/ARCHITECTURE.md`) are in no coder's paths: a coder gives the text in its report and the orchestrator puts it
in with the ticket's merge commit, so two coders never edit one file.

| Wave | Tickets (seat) | Needs first |
|---|---|---|
| 1 | TLS-107 guards (coder), TLS-108 scoped spending (coder), TLS-109 the seats of D4 (coder) | |
| 2 | TLS-112 a check of parts (senior coder), TLS-113 kept sessions (coder), TLS-110 launcher and draw (coder) | wave 1 merged |
| 3 | TLS-114 check machines (senior coder), TLS-115 the unasked command (coder), TLS-111 simulator results (coder) | TLS-112, TLS-113, TLS-109 |
| 4 | TLS-119 the workflow on GitHub (coder), TLS-116 the hook (coder), TLS-117 the session's cost (coder) | TLS-112 |
| by the orchestrator | DOC-007 (four sentences of `CLAUDE.md`, the diff shown to the owner first), DOC-008 (this folder) | |

Every ticket: builder, then a `code-reviewer` that did not build it, one round of fixes by another coder, a second
look; then the orchestrator reads the diff and merges it into the session's branch as one commit with its
documents; `qa-release` checks each merged batch in a checkout of its own. The ticket's states are moved by the
orchestrator with `agents/tickets/ticket.py` as each step ends.

Worktrees: `/home/user/wt/TICKET` on branch `t/TICKET` (a plain `git worktree add`, since none of these tickets
needs a ROM). The auditors read `/home/user/wt/audit` (detached at `d5928b57`).

## 2. Landing

- `dev` takes a batch by fast-forward after review, QA and the gate's checks for the batch (the owner, O1).
- A push that changes the routing table needs all 19 checks. TLS-107 and TLS-112 change it, and the branch's own
  table judges a check that the push redefines: the first push that gives the story check `parts` needs the whole
  story check (about 100 minutes on one machine, no tokens). So everything that touches the table lands in one
  batch with one whole run.
- `master` takes `dev` once, at the end, with 19 real records for the final commit (O1). Documents and the handoff
  are finished before that run; after it only records are committed.

Changed on Dec 30 (said here; the lines above are the plan as first written). `dev` takes two landings, not one
batch. The first takes everything that is merged, reviewed and found ready by QA by about 08:35 UTC, the table's
changes of TLS-107, TLS-112 and TLS-120 among it, with one whole run of the 19 checks on this machine. The second
takes what is built after it; it changes the table again (TLS-140, TLS-141), so it asks for every check again,
and its story check runs in parts on the check machines (section 3). `master` still takes `dev` once, at the end
(O1); the gate lets a second party give a word for each list of guarded paths, so the push to `master` gets its
own word for the whole change. From 06:45 to 08:35 UTC the handoff said that `master` would be pushed at
each landing: that was the orchestrator's own plan, it went against O1, and a reviewer of these records found it
before anything was pushed.

## 3. The story check on several machines: the order of events

The queue is read by a machine from `dev` on GitHub, and a commit cannot be on `dev` before its checks have passed.
So the queue's commit and the checked commit meet in a merge:

1. The candidate commit C sits on the session's branch (reviewed, QA'd), with its ROM built here.
2. In a checkout of `dev`: `gate_parts.py plan` (N jobs that name C and its ROM), `scheduler.py add`, `scheduler.py
   plan`; that commit Q goes to `dev` with the five quick checks a queue change needs.
3. `dev` is merged into the candidate: M (C plus the queue's file). The session's branch is pushed. A job names C;
   `run_job.py` accepts a checkout whose sources are C's, which M's are.
4. Each check machine checks out M, finishes the build, and runs `python3 agents/orchestrator/run_job.py ID --slot N`:
   the job's command is `pre_push.py --only story --part K/N`, which writes a part record for M. This machine runs
   every other check on M at the same time (`pre_push.py --without story`).
5. Each machine publishes its records on its own branch (`gate_parts.py publish`); here `gate_parts.py collect`
   brings them in. One commit of records on M; the gate is asked; `dev` is pushed, then (at the end) `master`.
6. The queue's events (started, done) are recorded after the push, in the commit that queues the next run or in a
   last commit of their own: any commit after M that is not records would make M's records count for nothing.

Not built, and proposed for later: the gate counting a record for a later commit when no path routed to that check
has changed since (records by content). It would remove step 6's limit and save repeated runs; it changes how the
gate judges, so it is a decision for the owner with a ticket of its own.

A check machine is a cloud session with the caretaker's seat (Haiku, medium effort), its own branch
`claude/check-slot-N`, the brief `agents/orchestrator/CHECKER.md`, kept for the audit (O15). The first one is the
"one real pool machine with a test job" of O12. The owner gave its yes on Dec 30 (O19, and O24 after the seat
probe): it may start when the split story check is built, reviewed, QA'd and on `dev`; it runs one part as the
test; the other four follow only if its record passed on the same ROM and everything it did was read and it had
started nothing else. Until then every gate run is done on this machine.

## 4. The audit of teams and tooling (O7)

- Eight narrow auditors on the `code-reviewer` seat read the tooling at `d5928b57` (gate, locks, queue, job
  approval, launchers, tickets, evidence, cost and seats); four verifiers on the `qa-release` seat try to refute
  them. Reading only while the baseline's story check runs.
- Three leads (balance, player experience, art) follow when TLS-109 has put the seats in force (Fable, high
  effort), each fed summaries made by scripts.
- Their results become `risks.md` (the 15 unsafe paths), `registry.md` (teams, seats, subsystems) and proposed
  tickets.

## 5. Things to do that are easy to forget

- The baseline's records (nine checks at `d5928b57`) are written in `/home/user/wt/baseline` and are committed from
  there as one commit of records, then that worktree is removed.
- After TLS-116 is merged: propose the same line for the stored cloud environment (the owner approves in a prompt).
- After TLS-109 is merged: `docs/HANDOFF.md` and other live documents that still name the proposed table.
- The seat probe (O10) needs a fresh session that has read the new role files: after TLS-109 is on the session's
  branch.
- At 150M, 300M and 450M weighted tokens: post the count, start no new agent or machine until the owner's reading
  (O9). Count: the orchestrator's transcript plus `agents/orchestrator/agent_cost.py` over the agents' folder.
- `agents/results/rounds.md` gets this audit's row at the end; `docs/HANDOFF.md` is kept current with each batch.

## 6. What the product's documentation says about the unasked command (for TLS-115)

Looked up on Dec 30 in the permissions and settings pages of Claude Code's documentation, by a helper agent (its
quotes are extractions, to be read again on the page before they are relied on):

- A `*` in a `Bash(...)` rule may stand anywhere and matches any text, spaces included; `Bash(cmd:*)` is the same
  as `Bash(cmd *)`. So a rule cannot hold an argument to one word or one number.
- Shell operators are understood: with `&&`, `||`, `;`, `|`, `&` or a new line, every part must be allowed.
- A cloud session with one repository reads that repository's `.claude/settings.json`.
- Not documented: whether a command an allow rule matches skips the classifier in auto mode, and whether agents
  started inside a session take the project's allow rules. Both are to be tried, not assumed.

So the rule for `run_job.py` is the `--slot` form, with a deny rule for any line that names `--here`; the script
itself refuses the two together.

Superseded on Dec 30, 07:22 UTC: the owner chose that both `fleet.sh play` rules go and none is added (O21). The
settings allow no command since TLS-115, and the rule of this section was never written.

## 7. The two sets of documents (phase 8 of the owner's brief)

Two sets, kept apart, each in a folder of its own, each for one reader:

- `docs/learn/`, for a computer science student in the first years: lessons done step by step with commands that
  only read (a ticket's life, the queue's dry run, round 4's evidence, a push-gate record), three pages that give
  the reason for ten rules, and four diagrams (the parts, a change's way, the layers of safety, locks and what
  fails).
- `docs/ops/`, for an engineer in the first two years: sixteen guides for the day's tasks, each with the same
  eight headings (preconditions, command or action, expected result, evidence, failure, blast radius, rollback,
  escalation), a reference, and four diagrams (the push gate, locks in time, who may start what, what to do when
  something fails).

How they stay true, given that a fact lives in one document (`docs/README.md`):

- A lesson or a guide shows the one command its step uses and points to the document that holds the fact.
- The reference tables whose facts have a machine-readable home (ticket states, seats and models, the gate's
  checks, the queue's kinds and locks, the scripts' options, the fifteen unsafe paths with their tickets' states)
  are written by a script from those files, and a test fails when a page is not what the script writes.
- `tests/docs_check.py` already reads every document outside the stored results: the new pages' paths, links,
  options and `make` targets are checked on every push.
- Every diagram is drawn with mermaid-cli before it is accepted; each has a table that gives the file behind every
  arrow, and an inspector looks at the eight pictures.

Who does what: one `doc-keeper` a ticket, started with the model and effort of the seat
`documentation-architectural`, in a worktree of its own, three at once at most; the generator is a coder's ticket;
a `code-reviewer` that wrote none of it runs every command and reads the place behind every arrow; one fix by
another writer; `qa-release` checks the merged sets against the ten gates of the brief (every command, option,
path, state move and arrow exists; every diagram is drawn; every link holds; the two readers stay apart; nothing
unsafe is a routine step; what the repository cannot show is marked `[UNVERIFIED]`).

Order: the pages about things that no open ticket still changes first (tickets, the push gate, evidence,
approvals, the explanations, the student's set); the guides about the queue and the engineer's diagrams after the
queue's tickets (TLS-113, TLS-121, TLS-115) are merged; one last pass of a `doc-keeper` over both sets after the
last merge.
