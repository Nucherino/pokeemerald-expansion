---
id: TLS-219
team: tools
owner_team: engineering
title: The old brief of the simulator's first cloud pass no longer asks a machine for a message
status: complete
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-30: Best practice: fix it now. The sentence is corrected with your yes for that one file, and the evidence check is told to allow it, as a reviewed change. [The option the owner chose, as it was put to them on Dec 30; answered at 20:00 UTC. The one file: agents/sim/calibration/MACHINE.md.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the owner's answers of 19:29 to 20:21 UTC and from one review
evidence: the ledger of the audit, section 4, rows O47 and O65 (the owner, Dec 30 19:35 to 20:00 UTC); `agents/sim/calibration/MACHINE.md`, step 4 ("Then send ONE message to session_id `@parent`") and its first line (the orchestrator starts 18 machines with this brief); each message a cloud machine sends to the orchestrator is held by the product for the owner's tap, one for each machine (on Dec 30 the owner approved the five machines' report messages one by one), so the two briefs in use, `agents/orchestrator/WORKER.md` and `agents/orchestrator/CHECKER.md`, tell a machine to send none since DOC-030 and DOC-033; `tests/evidence_check.py` holds every file of `agents/sim/calibration/` to its bytes, this brief with them
depends_on: -
paths: agents/sim/calibration/MACHINE.md, tests/evidence_check.py, tests/tools_check.py, tests/README.md
assignee: coder-213
reviewer: code-reviewer
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
The brief of the simulator's first pass on cloud machines (Dec 29) still tells each machine to send the
orchestrator a message when it is done. Whoever starts machines with it again makes the owner approve one
message for each. The brief also reads as the way to start such machines, which since the queue was built
is a job of the queue with the brief `agents/orchestrator/WORKER.md`. The file lies in the calibration
folder, which the evidence check holds to its bytes, so it cannot be corrected without the owner's yes and a
change of that check.

## Expected outcome
The brief tells a machine to send no message (its pushed branch is its report) and says in one line at its
head what it is: the record of the first pass, replaced by the queue's brief. No other file of the
calibration folder changes, and the evidence check still faults a change of any other file there.

## Proposed change
`agents/sim/calibration/MACHINE.md`: the sentence of step 4 that asks for the message says instead that no
message is sent and that the commit's message holds what the sentence asked for; one line at the head names
`agents/orchestrator/WORKER.md` and the queue. `tests/evidence_check.py`: this one file joins the list of
stored files that may change, with a comment that gives the owner's yes and its day; a test in
`tests/tools_check.py` holds the list.
It changes a file of the frozen calibration folder and a check script: the owner's yes, for that one file.

## Accepted when
- The evidence check gives 0 changed or missing on the repository with the corrected brief, and still names
  a change of another file of the calibration folder (a test in a made-up clone).
- The list of files that may change gains exactly this one; a test fails when a second is added.

## Decided
2026-12-31: complete. QA ready at f59783a3 (QA N, Dec 31); closed on QA's word on the audit's branch (O71), not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aq.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best practice: fix it now. The sentence is corrected with your yes for that one file, and the evidence check is told to allow it, as a reviewed change. [The option the owner chose, as it was put to them on Dec 30; answered at 20:00 UTC. The one file: agents/sim/calibration/MACHINE.md.]"
- 2026-12-30, orchestrator: proposed to approved. the owner's words of Dec 30 are recorded on it
- 2026-12-31, orchestrator: assignee set to 'coder-213' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. one builder (coder-213) in a worktree of its own; no ticket that is being built shares a path with it
- 2026-12-31, coder-213: the first pass's brief now tells a machine to send no message (its pushed branch and commit message are the report) and says at its head that the queue's brief replaced it; evidence check allows that one file, two tests hold it (both fail on the old script); tools_check 186 OK (4 skipped), evidence 0 changed or missing, docs, config and ticket checks 0 faults; a deleted brief would not be flagged; commit 83276463.
- 2026-12-31, code-reviewer: verdict accept for commit 832764636aab332046c8f656df515af7151755e1: Review of TLS-219 at 83276463: accept. Both acceptance tests fail on BASE's script and on the list, kind and folder mutations; tools_check ran 186 tests OK (4 skipped); evidence check 0 changed or missing; four files in scope, one of them in calibration. Notes only: "differs" also lets the brief be deleted or linked; step 4 asks the message for its own commit; the old first paragraph and step 1 wording remain.
- 2026-12-31, orchestrator: The two lines above are the agents' own (two agents, 184,084 tokens by the workflow's own count; no fix round). ONE file of the frozen calibration folder changes, the brief, in the two places the ticket names, on the owner's yes of Dec 30 for that one file (O65); the evidence check gains one entry for it and nothing else, and two tests hold the list and show that every other file of the folder is still held. What I do with the reviewer's notes: (1) the kind `differs` also lets the brief be deleted, replaced by a link or given another mode: the script's older logic, not changed here; a proposed follow-up ticket; (2) step 4 asks the commit's message for the branch's last commit, which is that commit itself: the brief is a record that nobody starts machines with, so it stays; (3) the first paragraph and step 1 keep their old wording under the new head line: outside the two places the owner's yes names, so they stay; (4) a wholly new file in the calibration folder is not named by the check: the script's documented older behaviour. The builder's one sentence for the commands document (the row of the evidence check in 'Which checks for which change' names what may differ) cannot join this commit: this ticket is under a recorded yes, so its paths may not gain a file; it is passed to DOC-037, which holds that document and is written next, and lands with this change. Merged as one commit.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. merged as one commit 97f9043d (the four files are the blobs accepted at 83276463); its tests run on the merged state
- 2026-12-31, orchestrator: Merged as ONE commit 97f9043d6009decf104ee8fe8092f992217b8cfb (Dec 31, 02:23 UTC): the four files are the blobs the reviewer accepted at 83276463; under agents/sim, app, agents/saved_runs, agents/mcp, agents/results and .claude the commit changes ONE file, the brief. Tests on the merged state, run by the orchestrator in the main checkout, which holds a build (02:23:51 to 02:25:05 UTC): `python3 tests/tools_check.py Evidence`: Ran 51 tests, OK (skipped=3); `python3 tests/tools_check.py`: Ran 186 tests in 61.871s, OK (skipped=3), exit 0; `python3 tests/evidence_check.py`: "4135 stored files and 251 closed tickets against 68370714b7, 4388 stored files and 377 closed tickets against origin/dev 531e592971, 1 later records: 0 changed or missing"; `python3 tests/docs_check.py`: 83 documents checked, 0 missing paths, 0 stale commands; settings five lines 0 faults; reference pages 0 differ.
- 2026-12-31, orchestrator: testing to review. its tests passed on the merged state; the files are the blobs accepted at 83276463; QA follows in the next batch
- 2026-12-31, qa-release: verdict ready for commit f59783a36cb4391777c0878019cecd6c127fae93: QA of TLS-219 at 97f9043d: ready; only MACHINE.md differs among frozen files, in two places; the new script differs from the old only for that brief (content, gone, link, mode all pass); other calibration files still held; both tests fail on the old script; 0 changed or missing.
- 2026-12-31, orchestrator: The line above is QA's own. QA N ran at f59783a3 in checkouts of its own: five QA agents for fourteen tickets and two reviewers' looks at nine of them, 1,435,122 tokens by the workflow's own count. QA's two notes: (1) the corrected brief is now not held at all: any later edit passes, not only the cases the Log names; an entry that pins its bytes would hold it: passed on to TLS-250, which changes that list; (2) a file newly added to the calibration folder is named by neither the old nor the new script: older behaviour, recorded in this Log as decided. The guard sentence for `check-scripts` names the loosening (one more file may differ in any way, on the owner's yes): stored for the landing.
- 2026-12-31, orchestrator: review to complete. QA ready at f59783a3 (QA N, Dec 31); closed on QA's word on the audit's branch (O71), not yet on dev
