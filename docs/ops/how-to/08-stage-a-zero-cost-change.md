# Stage a change that costs nothing

Prepare a change that needs no tokens beyond the session and no decision of the owner: its ticket, a short
branch, commits inside the ticket's paths, and the checks it needs. The next step is
[review and QA](09-pass-review-and-qa.md).

**Who does it:** an engineer on their own machine, on a short branch; or a coder that the orchestrator has given
a ticket and a worktree. Only the orchestrator starts agents, and no agent starts another.

## Preconditions

- The change is one that is built without asking: a bug fix, a visual or text fault, a tool fix or a document
  ([`CLAUDE.md`](../../../CLAUDE.md), "Who decides").
- It is none of the owner's: balance, story, wild lists, new maps, new art, a redesigned screen, anything public,
  anything that costs tokens beyond the session. For these, and for the stricter list of what stays closed, stop
  and follow [escalate owner-gated work](14-escalate-owner-gated-work.md).
- It touches no frozen surface ([verify a frozen surface](15-verify-a-frozen-surface.md)).
- It has a ticket that names your paths. Only the orchestrator writes tickets
  ([how to create a ticket](02-create-a-ticket.md)).
- The push hook is set in your clone:

```sh
git config --get core.hooksPath
```

```text
.githooks
```

Another spelling of this checkout's own `.githooks` folder counts too
([check branch and gate status](01-check-branch-and-gate-status.md), step 7). Anything else, or nothing:
[`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Set up a machine".

## Command or action

Outputs are from Dec 30. `...` marks what was cut. Your ids, paths and counts differ.

### 1. Read the ticket

```sh
grep -E '^(status|needs_owner|assignee|paths|tests):' agents/tickets/archive/TLS-107-*.md
```

```text
status: complete
needs_owner: no
paths: agents/config/test-routing.yaml, agents/orchestrator/pre_push.py, ...
assignee: coder-1
tests: python3 -m unittest discover -s agents/orchestrator/tests; ...
```

For yours, look in `agents/tickets/open/`. With `needs_owner: yes`, stop: that is not this guide.

### 2. Work on a short branch

Start a short branch from a current `origin/dev`. Change only what `paths` names. Before you edit, read
[`CLAUDE.md`](../../../CLAUDE.md), "Rules for changes": it says what a change brings with it (a test, a picture,
its documents), which files are made by a script, and what never goes into the public repository.

A coder gets a cloud machine of its own or a worktree instead, from the orchestrator
([assign a builder](04-assign-a-builder.md)). At most five coders work at once on machines of their own, three on one
machine, and only on paths that do not overlap ([the teams guide](../../../agents/teams/README.md), "A round").

**Never rebuild the ROM while a simulation, a story check or a player runs.** Before any `make`:

```sh
python3 agents/orchestrator/locks.py busy
```

It prints nothing when nothing plays this checkout's ROM. For any other answer,
[triage a failed lock](11-triage-a-failed-lock.md), step 3.

### 3. Commit, then compare with the ticket's paths

```sh
git status --short
git diff --name-only origin/dev...HEAD
```

The first prints nothing on a clean tree. Every file the second names is inside the ticket's `paths`.

### 4. Ask which checks the change needs

```sh
python3 agents/orchestrator/pre_push.py --list
```

It compares commits, so commit first. From a commit that changes only `docs/STORY.md` (here with `--base HEAD~1`):

```text
docs (quick): python3 tests/docs_check.py
    run for every change
    the table the branch holds now asks for it (run for every change)
...
config (quick): python3 agents/orchestrator/check_config.py
    the settings check reads them: docs/STORY.md
    the table the branch holds now asks for it (the settings check reads them: docs/STORY.md)
4 of 20 checks for the change from HEAD~1 to HEAD. The hook is installed in this checkout (...).
```

This list is the gate's answer; make no list of your own for it. What a builder also runs by hand is in step 5. A
`guard` line asks for a second party's word, which the builder never gives
([a changed check script](16-investigate-a-check-script-change.md)).

### 5. Build, and run the ticket's own checks

Before it reports, the builder runs what follows from its own checkout. Look at the lock of step 2 first.

- `make -j4`. A coder's role file asks for it with every ticket
  ([the builder's role](../../../.claude/agents/coder.md), step 3), also where `--list` (step 4) names no `build`.

```sh
make -j4
```

- The command in the ticket's `tests:` line, and the checks that [WORKFLOWS](../../WORKFLOWS.md), "Which checks
  for which change", names for what the change touched. The three of step 6 come from the routing file's
  `always` list (`agents/config/test-routing.yaml`), so `--list` names them for every change.
- The story check, when WORKFLOWS or the ticket's `tests:` line names it for what the change touched (a change
  to dialogue, scenes or map scripts): `uv run tests/play/story_check.py -j 4`. It starts emulators and took 93
  minutes on four cores at the baseline of Dec 30
  ([the baseline's tests](../../../agents/results/audit-dec30/baseline/tests.md)). Look at the lock of step 2
  first, and start no build while it runs.

What stays with the orchestrator: the gate's whole run and its records
([run the push gate](10-run-the-push-gate.md)). A player and a paid job are never a builder's to start: they cost
tokens beyond the session, so the owner says yes first ([`CLAUDE.md`](../../../CLAUDE.md), "Who decides"). The
story check is in the bullets above, and runs only when a source names it. A check or a `tests:` line that the
builder cannot run is reported as not run.

### 6. Run the three checks that every change gets

They only read:

```sh
python3 tests/docs_check.py
python3 tests/evidence_check.py
python3 agents/tickets/ticket.py check
```

```text
... documents checked, 0 missing paths, 0 stale commands
...
... 0 changed or missing
...
... tickets, 0 faults
```

The other checks that `--list` names, and the records of all of them, are a run of the gate:
[run the push gate](10-run-the-push-gate.md). It writes, and whoever brings the change to `dev` runs it: the
orchestrator.

### 7. Hand over

Push your branch, so that it is not lost ([`CLAUDE.md`](../../../CLAUDE.md), "Rules for changes"). What you push
is public. Give the orchestrator:

- the ticket's id and your last commit's id;
- one line for the ticket's Log: what you built, which checks ran and how each ended;
- what you could not check.

## Expected result

A clean tree on your branch, every changed file inside the ticket's `paths`, and each check you ran passed. A
check you did not run is named as not run. `dev` has not changed.

## Evidence to inspect

- `git log --oneline origin/dev..HEAD`: your commits, and no other.
- The last line of each check you ran.
- [`test_pre_push.py`](../../../agents/orchestrator/tests/test_pre_push.py):
  `test_a_checked_change_goes_to_dev_and_an_unchecked_one_does_not`.

## If it fails

| What you find | Next |
|---|---|
| `--list` says `no rule knows <path>: every check` | every check is needed; do not edit the table to shrink the list |
| `refused: ...` from `pre_push.py` | report the line; [status](01-check-branch-and-gate-status.md), "If it fails" |
| a file outside `paths` | take it out, or ask the orchestrator for the path |
| a check fails | fix the change, not the check; [a changed check script](16-investigate-a-check-script-change.md) if you think the check is wrong |
| `evidence_check.py` exits 3 (not run) | it is not a pass; report it |
| the change turns out to be the owner's to decide | stop; [escalate](14-escalate-owner-gated-work.md) |

## Blast radius

Your checkout and your branch. A pushed branch is visible to everyone. Nothing reaches `dev` or `master`.

## Rollback

The repository defines no rollback for this. A branch that is not merged changes nothing on `dev` or `master`.
To take back what you pushed, stop and ask the orchestrator.

## Escalation

- The orchestrator: a missing ticket, paths that are too narrow, a check that cannot run on your machine.
- The owner, through the orchestrator: whatever [guide 14](14-escalate-owner-gated-work.md) names.
