---
id: TLS-141
team: tools
owner_team: engineering
title: A change to what approves a paid job needs a second party's word
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what the reviewer and QA of TLS-107 found, and the seat probe
evidence: agents/results/audit-dec30/risks.md, items 1, 3 and 5 (who may approve, and where the approval is read); agents/results/audit-dec30/audit/engineering.json, findings queue-1 and appr-2 (confirmed)
depends_on: TLS-120, TLS-140
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py
assignee: coder-65
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
The files that decide whether a job that costs money may start are files like any other to the push gate: the
script that reads the owner's dated yes (`agents/orchestrator/job_auth.py`), the queue and the job runner
(`scheduler.py`, `run_job.py`), the settings with the spending approval (`agents/config/resources.yaml`), the list
of authorized play jobs (`agents/orchestrator/authorized_jobs.json`), the line that lets a command run unasked
(`.claude/settings.json`) and the play line itself (`agents/players/fleet.sh`). A push that changes one of them
needs the usual checks and nobody's second look.

## Expected outcome
A push to `dev` or `master` that changes one of these files is refused until a second party's word for exactly
those files is recorded for the pushed commit, as for a check's own script.

## Proposed change
One more entry in `guards` of `agents/config/test-routing.yaml`, named `approvals`, with those seven paths and the
reason in one line. No script changes.

## Accepted when
- A test with the repository's own table: a change to each of the seven paths asks for the guard `approvals`, and
  a change to a file beside them does not.
- `pre_push.py --list` names the guard for a commit that changes `agents/config/resources.yaml`.
- Every test of `agents/orchestrator/tests` passes; `check_config.py` reports no fault.

## Decided
2026-12-30: complete. built by a coder, accepted by a reviewer that did not build it, merged with its documents (their own review: accept), and found ready by QA in a checkout of its own at the merged commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-e.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the reviewer and QA of TLS-107, or the script for the probe the owner approved on Dec 30; no decision about the game
- 2026-12-30, orchestrator: From QA of TLS-140 (Dec 30, at `40f51b6a`), two points for this ticket, which changes the guards next: (1) `docs/learn/explanation/2-how-a-change-earns-trust.md`, lines 159 to 160, says "The files that decide whether a paid job may start are not guarded (ticket TLS-141...)". Since TLS-140 that is false in part: `agents/config/resources.yaml` holds the spending approval and the guard `gate-inputs` names it. Put the sentence right with this ticket's documents. (2) `gate-inputs` names `Makefile` and `app/Makefile` and not `GNUmakefile`, `makefile` or `app/GNUmakefile`, which GNU make reads before `Makefile` (its documented order; QA did not run make): a file of one of those names would change what the build does without a guard's word. Add them to the guard's paths, with a test.
- 2026-12-30, orchestrator: Made exact before the build. (1) The guard `approvals` names the seven paths of "What". One of them, `agents/config/resources.yaml`, is since TLS-140 also in the guard `gate-inputs`, for another reason (the gate reads the locks of each kind of job from it): it stays in both, and a push that changes it needs a word for each. (2) From QA of TLS-140: `gate-inputs` gains `GNUmakefile`, `makefile` and `app/GNUmakefile`, with a test that a change to each asks for that guard; none of the three exists today. (3) The ticket changes no script: if a test shows that the gate's script cannot hold a path in two guards, or a guard whose paths do not exist, the builder says so and stops; that would be a ticket of its own (TLS-177 is the next on that script). (4) The sentence of the student's lesson 2 that QA found false in part is put right by the writer at the merge, not by the builder.
- 2026-12-30, orchestrator: assignee set to 'coder-65' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-65: TLS-141 built (c8f0b1eb): guard `approvals` over the seven files, `gate-inputs` gains the three other makefile names, three tests in test_routing.py (11 failures against the old table, pass now); the folder's tests: 3 known failures (TLS-127) and test_reference until push-gate-checks.md is regenerated; batch.sh, playthrough.py and interview.py stay unguarded.
- 2026-12-30, code-reviewer: Review of c8f0b1eb: guards behave as asked (both words needed for resources.yaml; a moved or deleted file and a removed guard are still asked for); fix before landing: regenerate docs/ops/reference/push-gate-checks.md; lesson 2's sentence is for the writer at the merge.
- 2026-12-30, orchestrator: The line above is the reviewer's own (at `c8f0b1eb`). Its one point to fix is the generated page `docs/ops/reference/push-gate-checks.md`, which is not the builder's to write: `reference.py` writes it at the merge, in the same commit, as for every ticket. The wave's script started a fix round on that verdict all the same; what that round does is read when it reports. The reviewer's notes: a new file beside `job_auth.py` (one named like a module of the standard library above all) and the scripts the play line goes on to start are outside the guard's seven paths; they are a follow-up ticket's.
- 2026-12-30, coder-66: TLS-141, fix round: both review findings confirmed, neither changed by the coder (documents outside its paths); the merge must regenerate push-gate-checks.md (reference.py, 0 differ in a scratch clone) and put lesson 2's sentence right. test_routing + test_pre_push OK (73), check_config 0 faults, docs_check and tools_check pass; orchestrator folder 474 tests, 4 not passing: the stale page and the three known TLS-127 ones.
- 2026-12-30, orchestrator: The line above is the fix round's coder's own (coder-66). It changed nothing, and rightly: the reviewer's one must-fix is a page that `reference.py` writes, which is the orchestrator's step at the merge, and the should-fix is a sentence for the writer of the documents. The round should not have been started: the orchestrator's workflow starts one by itself on a verdict 'fix', and the notes given to the reviewer did not say that a stale generated page is expected at this point. The branch stays at `c8f0b1eb`.
- 2026-12-30, code-reviewer: TLS-141 re-review at c8f0b1eb: the guard `approvals` and the three new `gate-inputs` names hold; no fix commit; before landing, regenerate push-gate-checks.md (test_reference fails) and have the writer correct lesson 2 and diagram 3.
- 2026-12-30, orchestrator: The line above is the second reviewer's own (at `c8f0b1eb`, verdict fix). Both reviewers find the guard and its tests right and name nothing to change inside the ticket's paths: the must-fix is the page `push-gate-checks.md`, which `reference.py` writes at the merge (the orchestrator's step), and the should-fix points are sentences for the writer of the documents (lesson 2, the learn diagram 3, the ops diagram `3-who-may-start-what.md`). The orchestrator puts the code on an integration branch, writes the page there and gives the documents to a writer; a reviewer then reads code, page and documents together, and that verdict is the one the merge rests on.
- 2026-12-30, orchestrator: Found at the integration (the orchestrator, Dec 30, about 11:45 UTC): with this ticket's table and the page `push-gate-checks.md` written anew by `reference.py`, `python3 tests/docs_check.py` ends with 1: the page names `app/GNUmakefile`, one of the three new names of the guard `gate-inputs`, in a code span, and no such file exists (which is the point of guarding the name). Neither reviewer could see it: the page was not written in the builder's worktree. The table is right as built; the script that writes the page has to mark a guarded name that is not there. That is TLS-189, and this ticket lands after it. Its code is taken off the integration branch of its batch until then.
- 2026-12-30, orchestrator: Correction of the time in the line above: the integration commit was made at 11:41:42 UTC and the documents check was run right after it, so 'about 11:42 UTC', not 'about 11:45' (the orchestrator wrote the time without looking at the clock).
- 2026-12-30, code-reviewer: verdict fix for commit e8a10ce9198dc1bb400a045b6c34c385a39aae56: Review of the documents of TLS-141 at e8a10ce9198dc1bb400a045b6c34c385a39aae56: fix; lesson 2 (lines 137-138) still defines a guarded file as only what a check or the gate runs from.
- 2026-12-30, code-reviewer: verdict accept for commit 8601cd6a05fdc5f62b8edf8beace657d83719de5: Second look at the documents of TLS-141 at 8601cd6a: accept; the definition of a guarded file now covers guard approvals; the three checks passed.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own: 'fix' for one sentence of lesson 2 that still defined a guarded file as only what a check or the gate runs from, then 'accept' after doc-keeper-52 put it right (`01b5c6ef`). The code is as built at `c8f0b1eb`; its two reviewers found the guard and the three names right and asked only for the generated page and the documents, which this merge brings: the page of the gate's checks written again by reference.py (0 pages differ), and docs/WORKFLOWS.md, lesson 2, the learners' third diagram and fourth tutorial, the engineers' third diagram and how-to 16 (doc-keeper-51, `e8a10ce9`). All of it is one commit on the audit's branch, `16933118`, whose tree equals the reviewed one at `8601cd6a` outside the records. Three notes are not closed by this merge and go on: (1) `app/makefile`, which GNU make would read before `app/Makefile`, is in no guard, and pre_push.py's opening text still says 'the two Makefiles': a ticket of its own, since the three names this ticket added were the orchestrator's list and it was one short; (2) lesson 2's limit names batch.sh and playthrough.py only as run by hand, though the play line of fleet.sh runs batch.sh too; (3) lesson 2 and the learners' third diagram still say the guards are not on `dev`, which the first landing made untrue. (2) and (3) are written into DOC-018, the documents' last pass. test-routing.yaml is a guarded file (`gate`): a second party's sentence for it is asked of QA. QA is next.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 16933118cfcef31337f4cd1afcf56c667521bba6: QA of TLS-141 at 16933118: ready; each of the 7 files asks approvals; no tracked file lost a guard or a check against the old table; resources.yaml needs both words; 3 of 3 new tests fail on the old table. Note: pre_push.py's opening text omits the guard approvals.
- 2026-12-30, orchestrator: The line above is QA's own (qa-release, a checkout of its own at 8f013533). Its one should-fix, which can follow the batch: pre_push.py's opening text lists the guards without 'approvals' and says 'the two Makefiles'. Both halves go to TLS-191 (approved; its paths hold pre_push.py for that text). Its other notes: app/makefile is TLS-191 (filed after QA's checkout was made); the three scripts that start players are TLS-185 (proposed, the owner's); .claude/settings.local.json is TLS-175 (built, in review next); lesson 2 and the learners' third diagram are with DOC-018. Closing on the reviewer's accept, the documents' reviewer's accept and this ready.
- 2026-12-30, orchestrator: review to complete. built by a coder, accepted by a reviewer that did not build it, merged with its documents (their own review: accept), and found ready by QA in a checkout of its own at the merged commit
