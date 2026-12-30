---
id: DOC-009
team: docs
owner_team: documentation
title: A student's four lessons: a ticket's life, the queue's dry run, a round's evidence, a check's record
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: two sets of documents for two readers
evidence: agents/results/audit-dec30/plan.md, section 7; docs/README.md lists no document that teaches by doing
depends_on: -
paths: docs/learn/tutorials/
assignee: doc-keeper-1
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
`docs/WORKFLOWS.md` says what every command is and `docs/ARCHITECTURE.md` how the parts fit. No document takes a
reader who has never met a ticket tool, a job queue or a push gate through them step by step. The owner asked for a
set of documents for a computer science student in the first years: basic programming and data structures; little
or nothing of distributed systems, continuous integration, Git hooks, locks or agents.

## Expected outcome
A student with a fresh clone and Python follows four lessons from the first line to the last, sees on the screen
what the lesson shows, and can say afterwards what happened and why. No lesson changes anything in the repository
or starts anything that costs tokens.

## Proposed change
New files, written for this reader only:
- `docs/learn/README.md`: who the set is for, what is needed (a clone, Python; no build, no emulator), the order
  of reading, and where the explanations and the pictures of the same set are.
- `docs/learn/tutorials/1-follow-a-ticket.md`: one closed ticket read from its file and its Log; the states, the
  moves the tool allows and what each needs; `ticket.py check`.
- `docs/learn/tutorials/2-read-the-queue-dry-run.md`: `scheduler.py status`, `scheduler.py plan --dry-run` and
  the made-up day `scheduler.py replay agents/orchestrator/tests/lost-slot.json`: what a job, a slot, a lock and
  a held job are, line by line of the real output.
- `docs/learn/tutorials/3-inspect-round-4-evidence.md`: `agents/results/rounds/r4/round.json` and
  `manifest.json`, and `aggregate.py r4 --check`: what was planned, what is recorded, what is missing, and why the
  manifest says so instead of hiding it.
- `docs/learn/tutorials/4-read-a-push-gate-record.md`: `pre_push.py --list` and one stored record under
  `agents/results/checks/`: which checks a change asks for, what `passed` and `skipped` mean, what the gate would
  refuse.

Each lesson has: what you need before you start; each step with its exact command, the output it prints here
(copied from a run, shortened only where marked) and one or two sentences on what the step showed; what success
looks like; what failure looks like and what to do then; how to look at the result without changing it. A word of
the trade (lock, hook, queue, manifest, dry run, state machine, fast-forward) is explained where it first appears.
Only commands that read are steps. Not used as a step: any command that writes a ticket, the board, a record,
the queue or a result; any that builds, plays the ROM or starts a player, a simulator or a session
(`ticket.py board` writes; `pre_push.py` without `--list` runs checks).

## Accepted when
- The builder ran every command of the lessons in the worktree, and each shown output is what it printed; the
  reviewer runs each again.
- `git status --short` is empty after all commands of the four lessons were run in order.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.
- No step writes, builds, plays or starts an agent.
- Each word of the trade is explained at first use; nothing assumes knowledge the reader is said not to have.
- A fact another document holds is pointed to, not told again at length (`docs/README.md`: a fact lives in one
  document).

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, the orchestrator: paths set to 'docs/learn/tutorials/' (it was 'docs/learn/README.md, docs/learn/tutorials/').
- 2026-12-30, orchestrator: Decision: the set's start page is written by DOC-018, after every page of the set is merged, because a link to a page that another ticket writes cannot be checked in this ticket's checkout. This ticket writes the four lessons only (its paths say so now). A page of another ticket is named in plain words, without a link or a code span, and listed in the builder's report.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-1' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
