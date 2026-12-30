---
id: DOC-009
team: docs
owner_team: documentation
title: A student's four lessons: a ticket's life, the queue's dry run, a round's evidence, a check's record
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. written, reviewed by an agent that wrote none of it, fixed after QA's first look, and found ready by QA on the merged state (ead676b1)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, the orchestrator: paths set to 'docs/learn/tutorials/' (it was 'docs/learn/README.md, docs/learn/tutorials/').
- 2026-12-30, orchestrator: Decision: the set's start page is written by DOC-018, after every page of the set is merged, because a link to a page that another ticket writes cannot be checked in this ticket's checkout. This ticket writes the four lessons only (its paths say so now). A page of another ticket is named in plain words, without a link or a code span, and listed in the builder's report.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-1' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: doc-keeper-1 (ded99259): four lessons in docs/learn/tutorials/; every step run again, tree clean. doc-keeper-7 (3ecb77a3): the reviewer's five findings put right.
- 2026-12-30, code-reviewer: Review: FIX asked at ded99259 (1 must-fix: a sentence said nobody can change a ticket's goal afterwards, which the tool does not enforce; 4 should-fix), then ACCEPT at 3ecb77a3: 34 commands run again with no difference, 70 statements read against their source, the 35 lines of the replay match; three notes (smoke called 'a quick test' beside the tier of that name; 'authorize' named without what must be true first; 'build' not explained in lessons 2 and 4).
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as ac594dd1; in the main checkout the documents' check reads 52 documents with 0 missing paths and 0 stale commands. Not yet done, and DOC-018's: the reviewer's notes, and every shown output run again on the merged state (scripts changed after these pages' base: TLS-113, TLS-121, TLS-125).
- 2026-12-30, qa-release: QA of the merged commit ac594dd1, read at 8f6f667d in a checkout of its own: NOT READY. Every command of the four lessons runs (36 command lines), prints what the page shows or a difference the page covers, and writes nothing tracked; no step builds, plays, starts an agent or reaches the network; names, options, paths, tests and states exist as written; all links resolve. Must-fix: lesson 2 says in three places (lines 174, 232-233, 251) that a done or failed pool job gives its slot back only when its session has been ended: false since TLS-113 (the job's own record frees it too). Five should-fix (what the named test shows; what must be true before authorize; the shell tools and Git among the prerequisites; the warning about leaving out --list comes too late; passed takes at least three things), four notes, and words used without an explanation in each lesson.
- 2026-12-30, orchestrator: review to implementing. QA's findings on the merged pages go to another writer for one fix round, then to the reviewer and back to QA
- 2026-12-30, orchestrator: doc-keeper-15 (30f1c454): QA's must-fix (a job's own record frees its slot too: three places of lesson 2), five should-fix points and the unexplained words put right in the four lessons; every step run again, the replay 35 of 35 lines, docs check 0 and 0, tree clean.
- 2026-12-30, code-reviewer: review of 30f1c454: ACCEPT. The must-fix and the should-fix points are fixed and read against scheduler.py; the lessons' commands print what the pages show (the count of tickets differs, as the page says); the diff touches only the four lessons. Three notes: the cores sentence, the script's older refusal text (a tool's wording, not the lesson's), two conditions on part records left out at this reader's level.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as f334e39d. At the merge the orchestrator applied the reviewer's first note with the reviewer's words (cores: no script holds a job to it). The second note is a tool's message (TLS-148); the third stays as it is. QA reads the merged pages again.
- 2026-12-30, qa-release: QA of the merged lessons, read at ead676b1 in a checkout of its own (second look): READY. All 36 command lines of the four lessons run and match (the count of tickets and the branch name differ as the pages allow), tree clean; the slot statement is true of scheduler.py in all places and all five should-fix points are fixed and true to the code; docs check 0 and 0. Two optional wording notes go to DOC-018. Not checked: which session's name session_title holds (nothing in the repository sets it), a fresh clone.
- 2026-12-30, orchestrator: review to complete. written, reviewed by an agent that wrote none of it, fixed after QA's first look, and found ready by QA on the merged state (ead676b1)
