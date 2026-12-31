# The operations set

For an engineer who knows Git and a shell and is new to this repository: how to do the work here, where each fact
is, and four pictures of how the parts fit. A second set, the learning set, is for a first-year student; the two
are kept apart.

## First: never without the owner's dated yes

The owner is the person who decides for this project. Do none of these without the owner's explicit, dated yes:
running `agents/players/fleet.sh play`; starting a cloud job, a player job or a simulator job, a paid trial run
included; changing `.claude/settings.json`; changing what decides which jobs `fleet.sh play` may start players for;
changing the game, the ROM, the simulator's hashed files, the calibration data, saved games or stored results,
which the audit of Dec 30 to 31 froze (that freeze was the audit's; the list says what holds at all times); turning
GitHub's checks on or changing the branch protection; authorizing a new round of players; deciding a point of the
game's design that is the owner's.

The list itself, and what is never read as a yes, is in [`docs/WORKFLOWS.md`](../WORKFLOWS.md), "Jobs and locks",
under "What stays closed without the owner's yes". Where the two differ, that list holds. Other actions that need a
yes are in [who must say yes](reference/approvals.md).

## A first look (reads only)

At the repository's root:

```sh
python3 agents/tickets/ticket.py check          # every ticket; the last line counts tickets and faults
python3 agents/orchestrator/scheduler.py status # the stored queue: a line for each job, then the counts
python3 agents/orchestrator/pre_push.py --list  # what a push would be asked, from origin/dev as last fetched
```

To change the game, start at [`app/README.md`](../../app/README.md#changing-the-game-where-each-thing-is): where
each thing is, what limits it and whether the owner says yes first. The scripts that draw and check maps, work out
the level a party reaches and check a proposal round's sources are described in
[`docs/WORKFLOWS.md`](../WORKFLOWS.md), "A round's evidence".

## How-to guides

Each has the same eight parts: preconditions, the command or action, the expected result, the evidence to inspect,
what to do if it fails, the blast radius, the rollback and the escalation. A guide may show a command that writes
or costs: read its preconditions first.

| No. | Guide | What it is for |
|---|---|---|
| 01 | [Check a branch's status and its records](how-to/01-check-branch-and-gate-status.md) | what a push of your commit would be asked, what is recorded, whether the hook is on |
| 02 | [Create a ticket](how-to/02-create-a-ticket.md) | file a finding as a ticket |
| 03 | [Move a ticket](how-to/03-move-a-ticket.md) | change a ticket's state, and what each state needs |
| 04 | [Assign a builder](how-to/04-assign-a-builder.md) | set the ticket's fields, make the worktree, start the builder |
| 05 | [Assign a reviewer](how-to/05-assign-a-reviewer.md) | have a change read by one who did not build it, and record the report |
| 06 | [Assign QA and close a ticket](how-to/06-assign-qa.md) | record QA's verdict and close the ticket |
| 07 | [Run the queue's dry run](how-to/07-run-the-queue-dry-run.md) | what the queue holds and what it would order now, starting nothing |
| 08 | [Stage a change that costs nothing](how-to/08-stage-a-zero-cost-change.md) | ticket, short branch, commits and checks for a change that needs no decision |
| 09 | [Pass review and QA](how-to/09-pass-review-and-qa.md) | what a script holds about review and QA, and what only a rule holds |
| 10 | [Run the push gate](how-to/10-run-the-push-gate.md) | run the checks a change needs and keep a record of each |
| 11 | [Triage a failed lock](how-to/11-triage-a-failed-lock.md) | a job got no locks, ran past its limit, or a build was refused |
| 12 | [Find out why the gate refused a push](how-to/12-triage-a-failed-push-gate.md) | read each `no push to` line and find the way up |
| 13 | [Verify a round's evidence](how-to/13-verify-a-rounds-evidence.md) | check that a round's stored evidence is whole |
| 14 | [Escalate owner-gated work](how-to/14-escalate-owner-gated-work.md) | bring the owner a decision, and record the answer |
| 15 | [Verify a frozen surface](how-to/15-verify-a-frozen-surface.md) | show that what the evidence check holds was not changed, and compare the files the audit froze with its fingerprints |
| 16 | [Look into a change to a check's own script](how-to/16-investigate-a-check-script-change.md) | a guarded file changed: who must give the word, and for what |

## Reference pages

Start at [where each fact is](reference/README.md): it lists the subjects and says which pages a script writes.

- [Who must say yes](reference/approvals.md)
- [The scripts' commands](reference/commands.md)
- [A round's evidence manifest](reference/evidence-manifest.md)
- [Frozen surfaces](reference/frozen-surfaces.md)
- [Lock and job states](reference/lock-states.md)
- [The push gate's checks](reference/push-gate-checks.md)
- [The queue and the locks](reference/queue-and-locks.md)
- [Seats and models](reference/seats-and-models.md)
- [Teams, seats and what each depends on](reference/teams.md)
- [A ticket's states and fields](reference/ticket-states.md)
- [The unsafe paths](reference/unsafe-paths.md)

## Pictures

| Picture | The question it answers |
|---|---|
| [The push gate](diagrams/1-push-gate.md) | which checks does a push need, and what stops it? |
| [Locks in time](diagrams/2-locks-in-time.md) | who waits for whom, and what happens when a job runs too long or dies? |
| [Who may start what](diagrams/3-who-may-start-what.md) | what may start, and what needs the owner's yes? |
| [When something fails](diagrams/4-when-something-fails.md) | what do I look at, and who takes it? |
