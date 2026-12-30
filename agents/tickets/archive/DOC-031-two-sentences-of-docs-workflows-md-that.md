---
id: DOC-031
team: docs
owner_team: engineering
title: Two sentences of `docs/WORKFLOWS.md` that QA found inexact
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: found by QA of nine merged tool fixes and by the reviewers of TLS-154 and TLS-129
evidence: QA of TLS-178 and TLS-138, Dec 30, at `0f5d5bf5`: `docs/WORKFLOWS.md` line 785 ("The seat probe") says a stranger's object inside a larger one is not seen, but `gives_the_object` returns True for a larger object with one field (`{"result": obj}`) and a made-up stranger answering so gave `answers_naming_no_seat=1`, while a larger object of two or more fields is not seen; line 287 says any other file in `agents/tickets/` also asks for the settings check and the orchestrator's tests, but a `.md` file directly in `agents/tickets/open/` or the archive that is not a ticket asks for the always-run checks only (`ticket.py check` faults such a file, so no push passes with it)
depends_on: -
paths: docs/WORKFLOWS.md, agents/README.md, agents/orchestrator/README.md
assignee: doc-keeper-82
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
QA of the merged batch tried the documents' new sentences against the scripts and found two in
`docs/WORKFLOWS.md` that say a little more or less than the code does. Neither hides a way past a check: the
seat probe errs towards a fault, and the ticket check still faults a file in the tickets' folders that is not
a ticket.

## Expected outcome
Both sentences say what the scripts do.

## Proposed change
- "The seat probe": a stranger's object inside a larger object of two or more fields is not seen; inside a
  larger object of one field it is.
- "Which checks for which change": the row for the tickets' files says which files of `agents/tickets/` ask
  for the always-run checks only (every `.md` directly in the open folder and the archive, the board and the
  closed list) and that the ticket check faults one that is not a ticket.
- The writer reads the rule in `agents/config/test-routing.yaml` and `gives_the_object` in
  `agents/orchestrator/seat_probe.py` and tries each sentence before writing it.

## Accepted when
- A reviewer that did not write them tries both sentences against the scripts in made-up folders.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-30: complete. QA: ready at ec07588b, no must-fix; the merge reviewer accepted at the same commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ab.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up of the kind the owner's answer O27 names (a tool fix or a document that needs no yes), found by QA of the merged batch on Dec 30 with runs in made-up folders; approved under CLAUDE.md (tool fixes and documents are built without asking) and reported to the owner in the questions page, point 26; its paths name no frozen surface of the audit; built under the three-party rule
- 2026-12-30, orchestrator: Three more sentences for this ticket, from the documents' review of TLS-190 and TLS-186 (Dec 30, at `7ac0fdc5`), all in docs/WORKFLOWS.md 'Jobs and locks': (1) 'a run_job.py from before this rule' means from before TLS-137, which added the machine's check, not from before TLS-190: name the rule. (2) Among what a `reads: everything` comparison does not see, an edit marked skip-worktree passes too and is not named. (3) 'which the job's commit lacks' undersells the refusal: a result table the commit has and the branch changed is refused too.
- 2026-12-30, orchestrator: From QA of TLS-186 (Dec 30): three more things the whole-checkout comparison of a `script-check` job does not see, for the list in docs/WORKFLOWS.md ('Jobs and locks'): a new file hidden by the account's own excludes file (core.excludesFile), a mode change in a checkout that ignores modes (core.fileMode false), and a new empty folder. Each was tried in a made-up checkout: exit 0, 'done'.
- 2026-12-30, orchestrator: From the documents review of TLS-166 (Dec 30, at `ace6bd58`): the file table of agents/orchestrator/README.md has no row for `reference.py`. This ticket's paths hold docs/WORKFLOWS.md only: the writer says in the report whether a row belongs there (the orchestrator then widens the paths), and writes nothing outside the paths before that.
- 2026-12-30, orchestrator: paths set to 'docs/WORKFLOWS.md, agents/README.md, agents/orchestrator/README.md' (it was 'docs/WORKFLOWS.md').
- 2026-12-30, orchestrator: From QA of TLS-166 (Dec 30, at `fd73b723`), two more sentences, and the paths are widened for them and for the row named above: (1) docs/WORKFLOWS.md, 'Reference pages': 'A change of a source without its page is found by the push gate' is true of the sources the pages name; the page of the gate's checks also changes when a file appears or goes whose name the table holds (22 such names today, app/makefile among them), and for those the gate does not ask the orchestrator's tests: say so, and that the script is run after such a change. (2) agents/README.md, the row of `reference.py`: 'a source it cannot read as it expects ends it with one line and no page' is too wide: a script whose text cannot be read is listed as such on the page of commands and the pages are written (the script's opening text says so). (3) agents/orchestrator/README.md: the file table gains a row for `reference.py` if the writer finds that the table lists the folder's scripts.
- 2026-12-30, orchestrator: One more sentence for this ticket, from the documents of TLS-174: the `.claude/` row of docs/WORKFLOWS.md, 'Which checks for which change', says 'nor a tracked script outside the three launchers', which is wider than what the settings check reads (it skips scripts in tests/, in the orchestrator's tests and in app/ outside app/dev_scripts/; TLS-174's own row says it exactly).
- 2026-12-30, orchestrator: Two more made-up cases for the sentence on a draw in docs/WORKFLOWS.md, 'Who plays what in a fleet' ('a file that is ... no draw is one line that names the file'), from QA of TLS-146: a draw nested very deep ends in a traceback and exit 1, and a number of more than 4300 digits ends in one line without the file's name. Nothing starts in either case; say what is true in as few words as the page allows.
- 2026-12-30, orchestrator: Three more sentences for this ticket, from reviews of Dec 30 after it was filed (each is in the writer's notes as a numbered point): (11) docs/WORKFLOWS.md, 'The run's last line counts the checks that passed, names those that failed and counts those that were not run' (written by TLS-177) does not hold for a run with --without: the check left out is not in that count, and the count line is not the last line there. (12) docs/WORKFLOWS.md, 'Jobs and locks', the builds_on bullet: '`sim.py` does not fight what it finds in the `--out`' is a little wide: sim.py skips only rows whose outcome counts and whose key matches, so a row that ended in a timeout is fought again. (13) The same bullet does not say that a row which two named files both hold is written twice and that the readers count such a fight once (run_job.py's opening text says it).
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-82' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, orchestrator: Two writers were started for this ticket (17:09 and 17:13 UTC, both under the name doc-keeper-82) and both ended without a report and without a change, after 62 and 61 tool calls (170,398 and 154,168 tokens): the seat's role file ends a doc-keeper at 60 turns, and trying thirteen sentences against their scripts takes more. The orchestrator's mistake: it gave one writer of that seat a task of that size (the other document tickets of this audit were smaller, or were split). Nothing was lost but the tokens: the worktree was clean both times. Now written in three parts by three writers, one after another on the same branch, each told of the limit and committing after each sentence: part 1 (doc-keeper-82): sentences 1, 2, 3, 7, 8, 9; part 2 (doc-keeper-83): 4, 5, 6; part 3 (doc-keeper-108): 10 to 13; a fix round, if one is needed, by doc-keeper-109. The writers run with the seat documentation-architectural's model and effort (agents/config/models.yaml), as the role file says for documents of the architecture; the two that ended ran with the role file's own.
- 2026-12-30, doc-keeper-82: doc-keeper-82, part 1 of 3: sentences 1, 2, 3, 7, 8, 9 written on t/DOC-031, each tried in a made-up folder; docs_check 0/0, check_config 0 faults, reference 0 differ. Two more rows (the two READMEs, check_config) still say 'no other tracked script'.
- 2026-12-30, doc-keeper-83: doc-keeper-83, part 2 of 3: sentences 4, 5, 6 written on t/DOC-031, each tried in made-up repositories; skip-worktree edits are now refused; docs_check 0/0, check_config 0 faults, reference 0 differ.
- 2026-12-30, doc-keeper-108: Part 3 of 3: sentences 10-13 written on t/DOC-031, each tried in made-up folders; docs_check 0/0, check_config 0 faults, reference 0 differ. run_job.py's 'readers count such a fight once' holds for the calibration scripts only.
- 2026-12-30, code-reviewer: verdict fix for commit 120d402eef76170e2ba8ccedf51fa202e3c0ca8e: Review of DOC-031 at 120d402e: fix. 12 of 13 sentences hold in made-up folders. Sentence 13: bands, fit, floor, gym_level and rival_shift count both rows only for played fights; they read no controlled row. Small: 'those tests' in 'Reference pages' has no antecedent.
- 2026-12-30, doc-keeper-109: Fix pass of DOC-031: sentence 13 now says bands, fit, floor, gym_level and rival_shift count both rows of a played fight they take and no controlled row (be04662f); tried on made-up CSVs; docs, config and reference checks 0 faults.
- 2026-12-30, code-reviewer: verdict accept for commit be04662f45860bea58c83eeaad1b9248baf23890: Second look at DOC-031 at be04662f: accept. The finding is put right: in a made-up folder the five readers in agents/sim/ counted both copies of each played row they take and no controlled row. Only that sentence changed; the notes' checks pass.
- 2026-12-30, orchestrator: The six lines above are the agents' own: three writers, one after another on one branch (the seat ends a writer at 60 turns: two earlier writers of the whole ticket were ended without a report), a reviewer that wrote none of it, a fourth writer for its one finding, and the reviewer's second look (6 agents, 650,715 tokens; 17 commits, 7108d002..be04662f; three files, all under the ticket's paths). Each of the thirteen sentences was tried against its script in a made-up folder by its writer and again by the reviewer; twelve held, the thirteenth was corrected and holds on the second look. The orchestrator's decisions on what the writers and the reviewer found beside the ticket: 'those tests' without its antecedent in 'Reference pages', and the two READMEs' rows that still say 'no other tracked script sets a model or an effort', go to the one writer of this batch's documents (TLS-184's documents change the same two rows); the gate's table does not ask for the orchestrator's tests for an added app/makefile or app/GNUmakefile or a removed root Makefile or .gitattributes, so the generated page of the gate's checks can go out of date unseen: a note in TLS-199's Log for its builder (the make files' ticket, same table); run_job.py's opening text says of a doubled row that 'its readers count such a fight once', which holds for the calibration scripts only, and its text on `reads: everything` does not name the three things the comparison does not see: notes in TLS-206's and TLS-143's Logs; playthrough.py's reading of a draw file ends in a traceback for a file nested very deep and gives a line without the file's name for a number of more than 4300 digits (both start nothing): filed as a ticket of its own, low. Merged onto the audit's branch as one commit; QA reads it with the batch.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, code-reviewer: verdict accept for commit ec07588b2312fe181e1c6c413d3648307c3638d1: Merge review of DOC-031 at ec07588b: accept. All 13 sentences stand: 1-5, 8, 10-13 unchanged; 6, 7, 9 reworded or extended around by TLS-184 and TLS-204, still true. Tried 1, 2, 6, 9, 10, 13 in made-up folders; docs, reference and config checks clean.
- 2026-12-30, orchestrator: The line above is a reviewer's own (the code-reviewer seat; an agent that built and wrote none of this batch; 106,060 tokens for both tickets): the merge review at the batch's tip, asked for because merges of later tickets changed files under this ticket's paths after its own reviewer's verdict. It read every changed line of those files between the reviewed commit and the tip and ran the ticket's own claims again there. QA reads the same commit.
- 2026-12-30, qa-release: verdict ready for commit ec07588b2312fe181e1c6c413d3648307c3638d1: QA of DOC-031 at 5e9743f4: ready; 13 of 13 sentences hold at ec07588b (12 by made-up folders or runs, 12th by reading sim.py); documents only; docs, reference, config and evidence checks clean.
- 2026-12-30, orchestrator: The line above is QA's own (the QA seat; an agent that wrote and reviewed none of this batch, in a checkout of its own at `ec07588b`): ready; it tried twelve of the thirteen sentences in made-up folders and read the thirteenth against the simulator's code. The reviewer's word for this commit is the merge review above. Closed on these.
- 2026-12-30, the orchestrator: review to complete. QA: ready at ec07588b, no must-fix; the merge reviewer accepted at the same commit
