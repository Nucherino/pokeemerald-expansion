---
id: TLS-147
team: tools
owner_team: engineering
title: The gate does not write over a check's record that the branch already holds
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: the Log of TLS-125, the reviewer's first point (Dec 30); docs/WORKFLOWS.md, "Which checks for which change" (the run before master)
depends_on: TLS-125
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py
assignee: coder-31
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_pre_push.py; python3 agents/orchestrator/pre_push.py --list
tokens: 0
---

## What
A run of a check for a commit that already has that check's record writes the file again. Once `dev` holds the
record, the evidence check (since TLS-125) reports it as a stored result that changed, and the push is refused.
Two documented ways lead there: the run of every check before `master` (`--base origin/master`), and a real run
that follows a record of a skip.

## Expected outcome
A record that the branch's history holds is never written over, and both documented ways still work: a check that
already has a passing record is not run again unasked, and a real run after a skip is kept beside the skip.

## Proposed change
- Before a check runs, the gate looks for its record at the commit in the branch's history (not only in the
  folder). A passing record there: the check is not run, and one line says so with the record's time.
- A record of a skip or a failure there: the check runs, and the new record goes into a file of its own beside
  the old one; the gate reads the newest. The old file is not touched.
- The documents' sentence on the run before `master` says what is run and what is read.

## Accepted when
- New tests in a made-up repository: a second run at a commit whose passing record is committed changes no file;
  a real run after a committed skip leaves the skip's file byte for byte and the push counts the real record; a
  failed record followed by a passing run at the same commit counts as passed.
- Nothing the gate refuses today passes: the existing tests are unchanged and pass.
- `python3 tests/evidence_check.py` passes after each of the three cases in the made-up repository.

## Decided
2026-12-30: complete. Builder (coder-31, a fix by coder-32), reviewer (accept at f84fe974; the corrected documents at 7bcb8b9d) and QA (ready at d518b2c2 for the code, at 7bcb8b9d for the documents) agree on the last state; the gate's tests, the pinned functions and the document checks pass on the merged state


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-125' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: From QA of TLS-125 (Dec 30), tried in a made-up repository with the real gate, hook and evidence check: (1) this ticket's What says 'and the push is refused': that holds only when the evidence check runs between the write and the push (a run of every check: refused); after a second --only docs, --only evidence or --only tickets the push went through, and after a fetch the evidence check reported nothing: a stored record was replaced and nothing says so. The fix must therefore be in the gate itself (it refuses to write over a record the branch's history holds), not in the evidence check finding it afterwards. (2) A second party's word is one file a commit (guard-NAME.json) and must name exactly the paths the push changes (unapproved() compares for equality): for master the list is everything since master, for the last push to dev only that push's files, so after several pushes to dev the word for master must replace the word dev holds for the same commit. The builder gives the word for another pushed branch a file of its own, or another way that keeps 'exactly these paths' and writes over nothing. (3) A play check needs the ROM the stored build.json names; on a machine whose build of that commit differs, build.json would be written again: the builder says what the gate does there (refuse, with the two hashes) and tests it. Accepted-when gains a test for each.
- 2026-12-30, the orchestrator: assignee set to 'coder-31' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-31: pre_push.py no longer writes over a committed record (NAME.run-N.json beside it, gate reads the newest); committed passes are not rerun; a ROM-only rebuild writes nothing and another ROM is refused; guard words for other paths get their own file; one old test now reads play.run-2; test_pre_push 51 OK, gate_parts 10 OK, reference 24 OK, evidence and docs checks OK; open: gate_parts.py still reads only build.json.
- 2026-12-30, code-reviewer: Review of TLS-147 (5ac14980): fix. The ticket's cases and checks hold, but a stale higher-numbered uncommitted record outranks a real failed run and the push passes; fix the numbering in write_record with a test, land the document text, and file a follow-up for gate_parts.
- 2026-12-30, coder-32: TLS-147 review fix (f84fe974): a new record is numbered from HEAD's and the folder's files, so a left higher file is written over (new test); test_pre_push 52 OK, test_gate_parts 10 OK, test_reference 24 OK, evidence, reference and docs checks clean; document text and a gate_parts.py follow-up are with the orchestrator.
- 2026-12-30, code-reviewer: Review of TLS-147 at f84fe974: accept. The must-fix is fixed and tested. Gate refusals of a missing, failed, other-commit or unreadable record and of a guard without a matching word still hold. No tried run wrote over a record HEAD holds. Still to do at landing: the document text (also check how-to 12 and 16) and a follow-up ticket for gate_parts.py and .run-N records. Not run: the whole orchestrator test folder, make, any emulator, a real gate run.
- 2026-12-30, orchestrator: The four lines above are the builders' and the reviewer's own (the reviewer's last line is cut where its report was cut: after 'a real gate run.' it said the worktree was left clean). Merged as d518b2c2 with the builders' document text applied by the orchestrator to docs/WORKFLOWS.md (the gate's bullets, with one bullet of the orchestrator's on what this does not hold: a well-formed file written by hand beside a committed record is read as the newest, the reviewer's note), docs/HANDOFF.md and the guides 01, 10, 12 and 16. On the merged state: test_pre_push 52 OK, test_gate_parts and test_reference 34 OK, reference.py --check 0 differ, check_config 0 faults, docs_check 73 documents 0 missing paths 0 stale commands, pre_push.py --list 19 of 19, evidence check 0 changed or missing. For a follow-up ticket (the reviewer's should-fix, outside this ticket's paths): gate_parts.py reads only the base names, so a .run-N part record is neither published nor collected, and plan and cannot_count read only build.json (it fails on the safe side). Not covered by a test: that a committed pass of a ROM check counts only with the ROM of the newest build record (the reviewer's note).
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of d518b2c2: READY; claims 1-8 and 10 hold (52, 24 and 10 OK; refusals compared with the old script); should-fix: false or stale lines in WORKFLOWS, guides 10 and 16 and HANDOFF; follow-ups for a failed rebuild's lost reason and gate_parts' build.json dead end; no must-fix.
- 2026-12-30, orchestrator: The line above is QA's own (a fresh QA agent in a checkout of its own at bcaa526f, the merge d518b2c2; every try of the gate in made-up repositories). Its report: the code does what is claimed (a committed record is never written over by a full run, --only, --skip, --approve or a part run twice; the gate reads the highest number and a left higher file does not outrank a real later run; a committed pass is not run again; a committed passing build is rerun only for the ROM and another ROM is refused; guard words for other paths go beside the first; nothing the old gate refused passes now, the six cases compared with the old script; five deliberate breaks of the new code each fail a test). The document text the orchestrator applied at the merge does NOT all hold. To correct before this ticket closes: (1) guide 10, 'If it fails': the second ROM message is also printed for a stale ROM of another commit, where --only build and then the check pass: 'report it' is wrong there; (2) guide 10 step 3: a rerun of the build writes no record only over a committed PASSING build; over a committed failed one it writes build.run-2.json; (3) guide 10 step 5 still points to a condition of step 3 that is gone, and its Rollback says a later run writes beside, though a committed pass is not run at all; (4) docs/WORKFLOWS.md, the first stored-records bullet: for a second party's words the gate does not read the highest number, any word that names exactly the pushed paths counts; (5) guide 16 before step 5 still says not to run --approve for a word dev holds, against the paragraph after it, and its ls-tree shows file names, not a word's paths; (6) docs/WORKFLOWS.md, the parts bullet: 'or take its files out' is wrong for a file dev holds (the evidence check then reports it missing; guide 12 says never to); (7) docs/HANDOFF.md still says coders build this ticket. Also from QA, for follow-up tickets: a failed rebuild keeps no record and prints only its exit code; gate_parts.py plan reads only build.json, so a committed failed build with a passing run-2 is a dead end there (recorded in TLS-169); two breaks survive the tests (records sorted by name, so run-10 before run-9; passed_before without its ROM comparison); the summary says 'N of N checks passed, commit them' when nothing ran; one old test was changed, so 'existing tests are unchanged' is not literally met (the reviewer judged the change justified and stricter). The text fix waits until the tickets now being built on pre_push.py and docs/WORKFLOWS.md (TLS-116, TLS-115) have left the builders: the tool allows one ticket at a time on a path. The ticket stays in review and is not closed on this verdict.
- 2026-12-30, code-reviewer: Review of f7bc3e17, the documents (TLS-147): FIX; five of six points fixed; must-fix: the WORKFLOWS parts bullet says a set can count after the whole check is run again, and `gate` never reads parts beside a whole record; docs_check 0 missing, 0 stale.
- 2026-12-30, code-reviewer: Review of 7bcb8b9d, the documents (TLS-147): ACCEPT; the must-fix and both notes are answered; one note (guide 16 names run-2 where the next number is written); docs_check 0 missing, 0 stale.
- 2026-12-30, orchestrator: The two lines above are the reviewer's own (a reviewer that wrote none of it; two looks). What it read: the orchestrator's corrections of the six sentences QA had found wrong in docs/WORKFLOWS.md and guides 10 and 16 (f7bc3e17), and of the one sentence the reviewer then found still false with its two notes (7bcb8b9d). The code is as QA found it ready at d518b2c2: neither commit touches it. QA's seventh point, the handoff's stale line, is rewritten with the handoff before the first landing. The reviewer's last note (guide 16: the word is written to the next number, which is run-3 when run-2 is committed) goes to DOC-018. QA's look at the corrected text is to come; the ticket is not closed before it.
- 2026-12-30, qa-release: QA of 7bcb8b9d, the documents: READY; findings 1-6 corrected and true against pre_push.py, docs_check 0 missing and 0 stale; one nit in guide 16 ("run-2" is the next number); the handoff line waits for the rewrite.
- 2026-12-30, orchestrator: The line above is QA's own (the same QA agent that found the code ready at d518b2c2, in its own checkout at c138c026). The handoff's stale line (QA's finding 7) is gone with the handoff's rewrite (76cf41bb). Builder: coder-31, with one fix by coder-32 (the ticket's Log); reviewer: accept at f84fe974 for the code, and accept at 7bcb8b9d for the corrected documents; QA: ready for the code at d518b2c2 and for the documents at 7bcb8b9d; neither later commit touches the gate's code except TLS-116's last line of a run, which has its own review. Open after this ticket, each in a ticket: a failed rebuild keeps no record and prints only its exit code; gate_parts.py reads only build.json (TLS-169); records sorted by number above 9 and passed_before's ROM comparison have no test; the nit in guide 16 (DOC-018).
- 2026-12-30, orchestrator: review to complete. Builder (coder-31, a fix by coder-32), reviewer (accept at f84fe974; the corrected documents at 7bcb8b9d) and QA (ready at d518b2c2 for the code, at 7bcb8b9d for the documents) agree on the last state; the gate's tests, the pinned functions and the document checks pass on the merged state
