# Where each fact is

Find the subject, open the one place that holds it, run the command with the same number for its state today.
Every command on this page only reads. Run it at the repository's root. Procedures are in the how-to guides,
`docs/ops/how-to/`.

## The place

"Script" means that `agents/orchestrator/reference.py` writes the page: do not edit it by hand
([`WORKFLOWS.md`](../../WORKFLOWS.md), "Reference pages").

| No. | Subject | The one place that holds it | Script |
|---|---|---|---|
| 1 | The fifteen unsafe paths and their status | [The unsafe paths](unsafe-paths.md) | yes |
| 2 | Ticket states and legal moves | [A ticket's states and fields](ticket-states.md) | yes |
| 3 | What the ticket tool does | [`agents/tickets/README.md`](../../../agents/tickets/README.md) | no |
| 4 | Seats and models | [Seats and models](seats-and-models.md) | yes |
| 5 | The model table in force and the proposed one | [`models.yaml`](../../../agents/config/models.yaml) | no |
| 6 | Frozen files and their fingerprints | [Frozen surfaces](frozen-surfaces.md) | no |
| 7 | The scripts' command lines | [The scripts' commands](commands.md), the block under each script | yes |
| 8 | The scripts and their options | [The scripts' commands](commands.md), "Options:" under each script | yes |
| 9 | The push gate's checks | [The push gate's checks](push-gate-checks.md) | yes |
| 10 | Who approves what | [Who must say yes](approvals.md) | no |
| 11 | How the queue behaves | [`WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks" | no |
| 12 | Lock states | [Lock and job states](lock-states.md) | no |
| 13 | What a round's evidence manifest holds | [A round's evidence manifest](evidence-manifest.md) | no |
| 14 | The teams | [`agents/teams/README.md`](../../../agents/teams/README.md); in short: [Teams](teams.md) | no |
| 15 | What each team depends on | [The audit's registry](../../../agents/results/audit-dec30/registry.md), sections 2 to 4; in short: [Teams](teams.md) | no |

The numbers behind subject 11 (priorities, time limits, retries, slots) are in
[The queue and the locks](queue-and-locks.md), which the script writes too.

**Subject 5.** The table in force is `agents/config/models.yaml`. Ticket TLS-109 (the owner's decision of
Dec 30) put the table proposed on Dec 29 there, and no proposal is open.
`python3 agents/orchestrator/check_config.py` checks the role files against it. To see which table `dev` holds, as
last fetched:

```
git show origin/dev:agents/config/models.yaml | grep -e "^in_force:" -e "^as_of:"
```

```
in_force: true
as_of: "2026-12-29"
```

That is what it printed on Dec 30, before TLS-109 reached `dev`. `as_of: "2026-12-29"` is the older table.
`as_of: "2026-12-30"` is the table of TLS-109.

## Today's state

| No. | Command | What it printed on Dec 30 (the line to read) |
|---|---|---|
| 1 | `grep -c "^. [0-9]" docs/ops/reference/unsafe-paths.md` | `15` (the rows of the table) |
| 2 | `python3 agents/tickets/ticket.py check` | `357 tickets, 0 faults` |
| 3 | `python3 agents/tickets/ticket.py --help` | `usage: ticket.py [-h]` `{new,propose,set,yes,unyes,move,log,section,check,board} ...` |
| 4 | `python3 agents/orchestrator/check_config.py` | `checked the settings files and ... agents/teams/README.md: 0 faults` |
| 5 | `grep -e "^in_force:" -e "^as_of:" agents/config/models.yaml` | `in_force: true`, `as_of: "2026-12-30"` |
| 6 | `python3 tests/evidence_check.py` | `...: 0 changed or missing` |
| 7 | `python3 agents/orchestrator/reference.py --check` | `6 reference pages checked, 0 differ` |
| 8 | `python3 agents/orchestrator/scheduler.py --help` | `usage: scheduler.py [-h] [--queue QUEUE]` |
| 9 | `python3 agents/orchestrator/pre_push.py --list` | `19 of 19 checks for the change from origin/dev to HEAD. ...` |
| 10 | `grep -e "^  approved:" -e "^  approved_on:" agents/config/resources.yaml` | `approved: true`, `approved_on: "2026-12-30"` |
| 11 | `python3 agents/orchestrator/scheduler.py status` | `0 jobs: 0 waiting, 0 assigned, 0 running, 0 done, 0 stopped` |
| 12 | `python3 agents/orchestrator/locks.py status` | `0 jobs hold locks; 0 of 4 emulators in use; ...` |
| 13 | `python3 agents/orchestrator/aggregate.py r4 --check` | `GAP: not shown comparable: ...` (exit code 1 is right) |
| 14 | `ls agents/teams` | `README.md` ... `worktree.sh` |
| 15 | `grep -w L-TXT agents/results/audit-dec30/registry.md` | the text team's two rows, as the audit recorded them |

- Long lines are cut at `...`. Counts, ticket states and the check list differ with your checkout and the day.
- Row 1 counts the rows of the fifteen-path table. The state of each path is in
  [The unsafe paths](unsafe-paths.md): its Status and Disposition columns are what the audit recorded on Dec 30,
  not today's, and its Since column holds the register's line on what changed afterwards, as of the time it names.
- Row 3 shows the usage, which takes two lines, and row 8 the first line of the help. Row 8 asks one script; put
  another script's name in its place.
- Row 12 can make the locks' folder and its guard file, outside the checkout; it takes no lock.
- Row 15: no script prints a team's dependencies.
