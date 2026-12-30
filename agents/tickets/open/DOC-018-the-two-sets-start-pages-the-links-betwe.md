---
id: DOC-018
team: docs
owner_team: documentation
title: The two sets' start pages, the links between the pages of one set, and their rows in the index of documents
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: the two sets of documents are joined up last
evidence: agents/results/audit-dec30/plan.md, section 7; tests/docs_check.py fails a link to a page that is not in the checkout, so a page written in one worktree cannot link to a page written in another
depends_on: DOC-009, DOC-010, DOC-011, DOC-012, DOC-013, DOC-014, DOC-015, DOC-016, DOC-017, TLS-144
paths: docs/learn/, docs/ops/README.md, docs/ops/how-to/, docs/ops/diagrams/, docs/ops/reference/README.md, docs/README.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The pages of the two sets are written side by side, each ticket in a checkout of its own. A page cannot link to a
page that another ticket writes, because the documents' check fails a link whose target is not there. So the sets
have no start page yet, a guide names its neighbour in plain words instead of linking to it, and the index of
documents (`docs/README.md`) does not know the sets.

## Expected outcome
A reader of either set starts on one page, finds every page of that set from it, and never lands in the other
reader's set. The index of documents names both sets and who each is for.

## Proposed change
After every page of both sets is merged:
- `docs/learn/README.md`: who the set is for, what is needed (a clone, Python; no build, no emulator), the order
  of reading, and a link to every lesson, explanation and diagram of the set.
- `docs/ops/README.md`: who the set is for; first of all, what is never run without the owner's dated yes; then
  the sixteen guides by number, the reference pages and the four diagrams, each with a link.
- In the pages of each set: a neighbour named in plain words becomes a link, where the writers' reports listed
  one. Nothing else in those pages changes, unless a later merge made a sentence untrue: then that sentence is
  corrected and the report names it.
- `docs/README.md`: one row for each set in the index of documents, saying who it is for and that the two are
  kept apart.

## Accepted when
- Every page under `docs/learn/` can be reached from `docs/learn/README.md`, and every page under `docs/ops/`
  from `docs/ops/README.md`: a short script in the report lists the pages and shows none is left out.
- No page of `docs/learn/` links to `docs/ops/`, and none of `docs/ops/` to `docs/learn/`: the report shows the
  search that finds none.
- No page that a script writes (`docs/ops/reference/`, the pages `agents/orchestrator/reference.py` writes) was
  edited by hand: `python3 agents/orchestrator/reference.py --check` passes.
- Every command the two start pages show only reads, and was run.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-h.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking; no decision about the game or about paid work
- 2026-12-30, the orchestrator: depends_on set to 'DOC-009, DOC-010, DOC-011, DOC-012, DOC-013, DOC-014, DOC-015, DOC-016, DOC-017, TLS-144' (it was '-').
- 2026-12-30, orchestrator: For this ticket's writer, from the reviews and QA of the pages already merged (Dec 30). Lessons (DOC-009): lesson 4 calls the smoke check 'a quick test' beside the tier named quick; lesson 2 names 'authorize' as a word that writes without what must be true first; 'build' is not explained at first use in lessons 2 and 4. Explanation (DOC-010): 'job' is not explained on page 1, 'team' not on page 2. Pictures (DOC-011): page 4, 'When the locks are free, run prints nothing of its own' is too wide ('in the ordinary case'); labels are small at a phone's width. Guides (DOC-013): guide 16, step 3 shows the evidence check's line as it was before TLS-125 (run it again and copy what it prints); guide 10 does not say what to do when dev holds build.json for a commit, a ROM check is missing and this machine has no matching ROM (TLS-147: say that no way is defined yet). And agents/tickets/README.md, States, row 'review' says a ticket there 'waits for the reviewer and the orchestrator', while the review is done before the move to review (testing -> review needs the reviewer's name): say what the tool does. Every shown output of every page is run once more on the merged state, since scripts changed after the pages' base (TLS-113, TLS-121, TLS-125, TLS-142).
- 2026-12-30, orchestrator: For this ticket's writer, from QA of Dec 30 (06:20 to 06:35). The ticket guides (DOC-012), six should-fix: (1) guides 05 line 42, 06 line 72 and 03 'Back': a move from review to implementing is refused while another ticket being built shares a path: say so with the pointer to guide 03; (2) guide 04: the tool does not refuse one name on two tickets being built, and only the orchestrator starts agents, which for an agent's shell is a rule, not a lock; (3) guide 05: the tool knows only names given by set assignee; a fixer that only a Log line names is accepted as reviewer: read those lines too; (4) guide 03, Rollback: none is defined for a recorded yes (a second yes writes over the first) or for text that section replaced: say so; (5) guide 03 'If it fails': the line 'are both being built and share a path' for a held ticket's return to testing; (6) guide 02: 'Every change is linked to a ticket. No tool checks this.', with its source: agents/results/audit-dec30/ledger.md, section 4, 'The brief's rules for a change' (added Dec 30). Notes: guide 05 records the review while the ticket is in testing (the tool allows it; the tickets README defines review as 'waits for the reviewer'); worktree.sh does not check that the id is a ticket being built, and no rollback is defined for a worktree and branch made by a typo; the paths refusal has a second ending ', and it names none'. The lessons (DOC-009), two notes: lesson 2 line 181, the cut end of the refusal names only the first way; lesson 1 line 81, 'the owner, a reviewer or QA, never the one who made the change'.
- 2026-12-30, orchestrator: For this ticket's writer, from QA's second look at the gate and evidence guides (Dec 30, 06:50). Guide 10: (1) lines 113-115 are too strict: a check that needs the ROM runs with --only where a passing build.json for the commit names the ROM that is here; if dev does not hold build.json, run --only build first; if it does, do not build over it, and when the ROM here is another, report it; (2) lines 125-126: 'If origin/dev holds a changed file, do not commit it: report it. A record that has not reached dev may be committed again.' (the commands document has the same short wording: change both together); (3) line 196: 'Do not run it again when dev holds the record.'; (4) line 133: 'Starting a cloud machine for a part needs the owner's dated approval (guide 14).' Guide 13: (5) line 103: 'In the places it watches (the script's first lines), it compares with what...'; (6) guides 13 line 180 and 15 line 171: 'the fetch, the merge and deleting the ref'. (7) Only guides 13 to 15 carry numbers in their titles: make the sixteen alike. The pictures (DOC-011), from the reviewer: page 4, an unknown kind also ends without locks, with exit code 2 and its own line.
- 2026-12-30, orchestrator: From QA's third look at the pictures (DOC-011): page 3, line 76: 'exit code' is used before it is explained at line 137 (add: the number a program leaves when it ends) and 'sets' is not explained (the check of the enemy teams' moves); page 3, lines 102-103: say that the Status and Gap lines of rows 5 and 6 still call them missing or partial, and that the register's Since lines say what the audit built; page 4, lines 90-91: a job without locks can also end on an unknown kind (exit 2) or be stopped while waiting: 'it usually ends as'.
- 2026-12-30, orchestrator: For this ticket's pass, from reviews of Dec 30 (07:45 to 08:00 UTC): guide 16, after the git show command: --approve writes the next number, not always run-2. Guide 08, step 5: 'The three of step 6 are among them' overstates (the table of docs/WORKFLOWS.md names no ticket.py check), and 'when --list names build' is narrower than .claude/agents/coder.md, step 3. Guide 14, 'Expected result', step 3: the kinds line lacks gate-part and the grep no longer prints machines: and until: (DOC-016's and DOC-017's writers). Rows for docs/README.md: ops/reference/ and ops/diagrams/ (the writers' suggested rows are in their reports). Optional pointers from guides 10 or 12, 11 and 14 to the diagrams.
- 2026-12-30, orchestrator: More for this ticket's pass (QA of DOC-014, third look, 07:57 UTC): guide 08, step 5 opens with 'two things' above three bullets; guide 11 writes NAME.part-K-of-N.run-N.json with N for two numbers. The earlier line's '07:45 to 08:00 UTC' should read 07:43 to 07:49 UTC.
- 2026-12-30, orchestrator: Collected for this ticket from the reviews and QA of DOC-016 and DOC-017 (Dec 30): (1) docs/ops/reference/teams.md lines 26-27: the block of check_config.py's output lacks its third line (the settings file); (2) docs/ops/reference/frozen-surfaces.md lines 100-102 and its 'Before a change': the settings rule compares the parsed JSON, so 'fails for any other content' is too strong (another layout passes and only the fingerprint changes); two blank lines before '## The surfaces'; the ledger's section 3 has the same wording; (3) docs/ops/diagrams/3-who-may-start-what.md lines 7, 18, 115, 124: say that job_auth.py (`spending_on_dev`) and run_job.py --slot (`on_dev`) read `dev`'s approval, not the checkout's; line 78 'Every agent also has a shell' is not true of players and the interviewer; (4) docs/ops/diagrams/2-locks-in-time.md: case 4 leaves out the line `living` writes to failures.jsonl; `status` and `busy` can create the locks folder; (5) pictures 2 to 4 need zoom on a phone; (6) from TLS-115's QA: docs/WORKFLOWS.md, agents/teams/README.md and agents/players/fleet_machine.md name only a session's mode as the settings rule's limit (TLS-175 holds the fix of the rule and its documents).
- 2026-12-30, orchestrator: From QA of TLS-120 (08:22 UTC, Dec 30), two notes for this pass: (1) since TLS-120 a new `.md` file under `app/data`, `app/src/monotype` or `app/dev_scripts` asks for no story check (the rule leaves out `app/**/*.md`); no tracked file is affected, and the commands document should say that the exception is for documents. (2) The cell for `check_play.py` and `check_server.py` in `tests/README.md`, which TLS-120 did not change, names fewer paths than the table of checks asks them for.
- 2026-12-30, orchestrator: For the last pass: in `docs/WORKFLOWS.md`, "Balance", the bullet on `sim_jobs.py` (written with TLS-150) has one line of prose longer than 115 characters; the documents' check does not count lines.
- 2026-12-30, orchestrator: From the second look at DOC-021 (Dec 30, at `0fe6ca40`), two notes on `tests/docs_check.py --since`: a unique file name without a dot (the reviewer tried `pre-push`) is not taken, although the script's text says 'a file name that only one file has'; a code word with a path part longer than 255 characters ends the option with a traceback (OSError, file name too long). Neither is met by a document today. This ticket's paths do not hold the script: say so in the last pass's report, or file a ticket of its own.
- 2026-12-30, orchestrator: From the review of the documents of TLS-134 (Dec 30, at `d3d94019`): `docs/ops/how-to/13`, 'If it fails', names the MISSING and FAILED lines of a round's check and not the FAULT lines; older than TLS-134, which adds three kinds of fault. For the last pass.
- 2026-12-30, orchestrator: From QA of DOC-021 (Dec 30, at `bf392aae`): `tests/docs_check.py --since BASE` does not list a page that names a file by its path inside `app/` (`docs/DESIGN.md`, lines 324 and 330, name `src/monotype/party_grid.c` and `field_moves.c`), and `agents/teams/docs.md`, step 4, does not warn of it. The script's fix is a proposed ticket of its own (audit-dec30-t.md). If that ticket is not built before this pass, add one sentence to the docs team's brief, step 4, that says what the list misses.
- 2026-12-30, orchestrator: For the last pass, from the documents' reviewer of batch C (Dec 30, at `8601cd6a`), two sentences outside that batch's tickets: (1) docs/learn/explanation/2-how-a-change-earns-trust.md, the limit after the guard `approvals`: it names batch.sh and playthrough.py only as run by hand, though the play line of agents/players/fleet.sh runs batch.sh too, and batch.sh is outside the guard; one clause says so. (2) The same page (about lines 147 to 150) and docs/learn/diagrams/3-layers-of-safety.md say, dated Dec 30, that the guards are not yet on `dev`; since the first landing `dev` holds a guard list. Write what `dev` holds on the day of the pass (`git show origin/dev:agents/config/test-routing.yaml`).
- 2026-12-30, orchestrator: For the last pass, kept from the review of TLS-135's documents (Dec 30, about 11:10 UTC) so that it is not lost: the settings check (`python3 agents/orchestrator/check_config.py`) prints THREE lines, each ending '0 faults' (the role files and the session tools; a model or an effort set elsewhere; a permission mode, a second settings file and the project's settings), and at least two pages of the two sets show its output with two lines. The pass runs every shown output again, this one among them, and since TLS-188 the second line counts more files than the pages show.
- 2026-12-30, orchestrator: For the last pass, from the documents of TLS-174 (wrong before that ticket): `docs/learn/tutorials/4-read-a-push-gate-record.md`, step 2, quotes a rule as `checks: [unit-tests, smoke]`; `agents/config/test-routing.yaml` has `checks: [unit-tests, smoke, story]` for it (since TLS-120).
- 2026-12-30, orchestrator: For the last pass, from QA of batch G (Dec 30): (1) `docs/ops/how-to/09-pass-review-and-qa.md`, lines 86 to 93, quotes `grep -n -A5 'if state in ("review", "complete"):' agents/tickets/ticket.py` with the line numbers 652 to 657; the command prints 660 to 665 since TLS-179's fix round. Quote it so that a later change of the tool does not make the page untrue again (the text without the numbers, or 'your numbers differ'). (2) If TLS-193 is not built by then: the teams guide's list of what the settings check does not see (`agents/teams/README.md`) lacks two ways of writing a flag in a Python launcher (`-m opus` without quotes inside a command's text; a flag written as two joined strings).
- 2026-12-30, orchestrator: From DOC-032 (Dec 30, the reviewer's notes at 05ca7ad2): docs/ops/how-to/04-assign-a-builder.md says 'At most three builders at once, side by side only when their paths do not overlap', which can be read to count a writer of documents; the owner decided on Dec 30 that writers work beside the three coders while their files do not overlap (agents/teams/README.md, 'A round', step 5). The reviewer's sentence: 'At most three coders at once; writers of documents work beside them while no files overlap.' For this ticket's last pass.
