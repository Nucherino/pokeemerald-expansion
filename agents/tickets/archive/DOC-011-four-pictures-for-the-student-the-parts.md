---
id: DOC-011
team: docs
owner_team: documentation
title: Four pictures for the student: the parts, a change's way, the layers of safety, locks and what fails
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: two sets of documents for two readers
evidence: agents/results/audit-dec30/plan.md, section 7; docs/team-setup.png shows round 4's fleet, not the parts and their rules
depends_on: -
paths: docs/learn/diagrams/
assignee: doc-keeper-3
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The one picture in the documents (`docs/team-setup.png`) shows the fleet of round 4. Nothing shows how the
repository, its two branches, the game, the simulator, the evidence, the tickets, the queue and the push gate
hang together, which steps a change takes, where the safety is thin, or what a lock does when a job hangs.

## Expected outcome
Four diagrams a student can read on a phone, each true line by line.

## Proposed change
Four new pages, each with one Mermaid diagram (GitHub draws it), a paragraph on how to read it, and a table
"where each line comes from" that gives, for every arrow, the file and place that shows the relation:
1. `docs/learn/diagrams/1-the-parts.md`: the repository, `dev`, `master`, the game and its ROM, the simulator,
   the store of a round's evidence, the ticket tool, the queue, the push gate. Only relations the repository
   shows.
2. `docs/learn/diagrams/2-a-changes-way.md`: ticket, builder, independent reviewer, QA, push gate, `dev`: the
   ticket tool's real states and allowed moves, and the ways back (a review finds a fault, a check fails, a ticket
   is blocked, deferred or rejected).
3. `docs/learn/diagrams/3-layers-of-safety.md`: the hook on the pushing machine, GitHub's own checks, the
   branches' protection, and the places where one failure is enough. What is built, what is switched off and what
   waits for the owner are told apart by shape and words, not by colour alone.
4. `docs/learn/diagrams/4-locks-and-failures.md`: a live emulator, the build that asks `locks.py busy`, waiting,
   running, the time limits, the failure states, and `agents/teams/worktree.sh` noticing a source file that a
   later commit took away. With one comparison from everyday life, tied to the real states by their names.

## Accepted when
- Each diagram is drawn without an error by mermaid-cli, and the builder and the reviewer each looked at the
  picture.
- Every arrow has a row in its table, and the reviewer read the place each row names.
- The names of states are those of `agents/tickets/ticket.py` and `agents/orchestrator/locks.py`.
- A diagram has at most about 25 boxes, so that it can be read on a phone.
- Nothing is drawn as built that is switched off, missing or waiting for the owner.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-30: complete. QA's third look found the merged pictures ready, with no must-fix; the remaining wording points are in DOC-018's Log


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, orchestrator: Decision: a page that another ticket writes is named in plain words, without a link or a code span (the documents' check fails a link whose target is not in this checkout), and listed in the builder's report; DOC-018 turns those into links.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-3' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: doc-keeper-3 (7742d4d7): four pages with one picture each in docs/learn/diagrams/. doc-keeper-9 (47645ea3): the reviewer's eight findings fixed.
- 2026-12-30, code-reviewer: Review: FIX asked at 7742d4d7 (3 must-fix, 5 should-fix: a second party's leave-out was missing from the safety picture, QA was drawn as the tool does not have it, loose emulators, exit code 76), then ACCEPT at 47645ea3: 4 pictures drawn and looked at, 65 arrows checked against their rows; two notes (one sentence on what 'locks.py run' prints is too wide: 'in the ordinary case'; labels are small on a phone).
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as ac594dd1; in the main checkout the documents' check reads 52 documents with 0 missing paths and 0 stale commands. Not yet done, and DOC-018's: the reviewer's notes, and every shown output run again on the merged state (scripts changed after these pages' base: TLS-113, TLS-121, TLS-125).
- 2026-12-30, qa-release: QA of the merged commit ac594dd1, read at 8f6f667d in a checkout of its own: NOT READY. Must-fix: page 1, 'visitors see a state that has been through every step' is false on record: the gate lets a second party leave checks out, and the commit on master has 10 checks passed and 9 left out. The four pictures draw and every label is readable; 64 arrows all have a row, and every row read is true (one lacks the players' exception). Ten should-fix: QA's place and the missing first step (a ticket is filed) in picture B; the guard's word in picture C; 'each clone' not 'each checkout'; 'the only automatic layer'; the players' exception where locks are freed; a build does not wait for a loose emulator but make may still refuse; 'nothing acts on it until the next job asks'; 'in the ordinary case'; nothing says what fails together (job, checkout, machine); words without an explanation.
- 2026-12-30, orchestrator: review to implementing. QA's findings on the merged pages go to another writer for one fix round, then to the reviewer and back to QA
- 2026-12-30, orchestrator: doc-keeper-17 (7515dae2): QA's must-fix (what visitors get is what the push gate let through, a check left out with a reason included) and the should-fix points put right on the four pages: a box 'a ticket is filed' with the two filing words, QA before dev as practice, the guard's word in the labels and rows, each clone, the players' exception for freed locks, make may still refuse, what fails together (a job, a checkout, a machine, a lost cloud machine); all four drawn and looked at.
- 2026-12-30, code-reviewer: review of 7515dae2: ACCEPT. Counted for the commit on master: 10 records passed, 9 left out; the new arrows go to the states the two filing words create; the fault domains name states of locks.py and scheduler.py; four pictures drawn and looked at, every arrow has a row; four notes (the hook's limit on page 1, the guards drawn in a built layer while the text gives the date, 'lead' unexplained, the writing form of plan named).
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as f334e39d. At the merge the orchestrator applied three notes with the reviewer's words (page 1: it holds only for a push from a clone where the gate's hook is installed; page 2: a team has one agent that leads it; page 4: plan --dry-run, which only reads) and drew all four again (each OK). The second note stays: the text under the picture gives the date. For the commands document: 'the push hook, once per checkout' should read once per clone (its worktrees share the setting).
- 2026-12-30, qa-release: QA of the merged pictures, read at ead676b1 in a checkout of its own (second look): NOT READY. The earlier must-fix and all ten should-fix points are fixed and true (10 records passed and 9 left out by the owner for the commit on master; the two filing words; the guard's word; what fails together); four pictures draw, arrows and rows match (18, 20, 11, 17). New must-fix: page 3 still says GitHub's workflow holds fewer checks than the gate's table (false since TLS-119 merged: it runs all 19 and the release build, judged by exit code only) and shows line 10 where the command now prints line 13. Four wording should-fix points (page 3 'stops a check's own script from changing unseen'; page 1 --no-verify; page 2 'which is not yet dev'; page 4 slot-lost needs the session ended).
- 2026-12-30, orchestrator: review to implementing. QA's second look: two statements of page 3 went stale when the workflow ticket merged; one fix round
- 2026-12-30, orchestrator: doc-keeper-17 (656edf49): QA's seven points of the second look put right on the four pictures: page 3 says the workflow runs every check of the gate's table and the release build, judged by exit code only, and has never run in this form; the shown line is 13; a second party's name is asked for before a check's own script can change; page 1 names --no-verify; page 2 says what QA read in the audit of Dec 30; page 4: the session is ended before slot-lost is recorded; all four drawn and looked at, no arrow relabelled.
- 2026-12-30, code-reviewer: review of 656edf49: FIX, one sentence; QA's seven points are fixed and true (the workflow holds all 19 checks of the table and the release build; line 13; the hook's first lines; the event refuses slot-lost without the ended session; both ways a job without locks ends). To fix: page 3 points to the register's rows 4 to 6, which describe master as read on Dec 30, so rows 5 and 6 still call the workflow and the guards missing or partial. Two notes: 'It runs' reads as running, and the sets check is judged by printing nothing as well; an unknown kind also ends without locks.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as f32e4a8e. At the merge the orchestrator applied the reviewer's sentence on the register with the reviewer's words and its first note (the workflow 'is written to run' every check and to judge each by its exit code, the sets check also by printing nothing; the same clause in the commands document), and drew all four again (each OK). QA reads the merged pictures a third time.
- 2026-12-30, qa-release: third look at 5aa2d2a6: DOC-011 ready; no must-fix, one small should-fix (page 3, "exit code" explained late), three notes; four pictures drawn and read; `ticket.py check` not run.
- 2026-12-30, orchestrator: The line above is QA's own, from its report on the merged pictures read in a checkout of its own. Its report also says: 21 links, 0 bad, none into the engineer's set; twelve read-only commands run and as the pages show; not checked: GitHub's state today and GitHub's own drawing of the pictures. The should-fix and the three notes are in DOC-018's Log.
- 2026-12-30, orchestrator: review to complete. QA's third look found the merged pictures ready, with no must-fix; the remaining wording points are in DOC-018's Log
