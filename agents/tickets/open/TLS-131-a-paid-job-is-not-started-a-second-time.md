---
id: TLS-131
team: tools
owner_team: engineering
title: A paid job is not started a second time by itself, and its yes has an end
status: review
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-30: Heavily recommended: all three. A yes names its end day and the exact job; a failed paid job waits for you; no players job on a cloud machine before one such run was measured. [The option the owner chose, as it was put to them on Dec 30; answered at 19:47 UTC.] With it the owner's answer of 19:31 UTC on a second try on a cloud machine: Best for us: checks keep it. The second try stays for the script-only checks your spending approval covers (a dropped machine should not stop a landing). None for the simulator's kind, whose every job needs your dated yes.
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe items 8 and 14 and finding queue-4 (all confirmed)
depends_on: -
paths: agents/orchestrator/scheduler.py, agents/orchestrator/job_auth.py, agents/config/resources.yaml, agents/orchestrator/tests/test_scheduler.py
assignee: coder-179
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
The owner's yes on a queued job has no end and is not tied to the job: a probe changed a job's command and
commit under a yes a year old and the queue did not hold it. The two kinds that start players have one retry,
so a paid job that failed or ran out of time goes back to waiting and is planned again under the same yes. And
the queue would plan a players job onto a pool machine once a yes and the approval are there, though none has
ever run that way and the kinds' minutes (120, 300) are placeholders.

## Expected outcome
A yes covers the job it was given for, until a day; a paid job that failed waits for the owner; a players job
goes to a pool machine only after one has been measured.

## Proposed change
`owner_yes` carries an end day and a digest of the job's kind, command, commit and ROM, both checked by `held()`; the players kinds get no retry (they have none since TLS-198), and the simulator's kind `sim-share` gets none either (the owner, Dec 30: no second try for the simulator's kind, whose every job needs a dated yes; the script-only checks keep theirs); `held()` refuses a players kind on a pool slot while the settings say that no such run has been measured. Each is a rule about paid work: the owner decided them on Dec 30.

## Accepted when
- A test for each rule; the probe of the audit is one of them.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: section 'Proposed change' written.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Heavily recommended: all three. A yes names its end day and the exact job; a failed paid job waits for you; no players job on a cloud machine before one such run was measured. [The option the owner chose, as it was put to them on Dec 30; answered at 19:47 UTC.] With it the owner's answer of 19:31 UTC on a second try on a cloud machine: Best for us: checks keep it. The second try stays for the script-only checks your spending approval covers (a dropped machine should not stop a landing). None for the simulator's kind, whose every job needs your dated yes."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-179' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. built by coder-179 in a worktree of its own, read by a reviewer that did not build it; a fixer (coder-180) only if the review asks
- 2026-12-30, coder-179: TLS-131 built (558a5d99): yes carries a job digest and an end day, sim-share has no retry, pool players jobs held until measured; test_scheduler 94 OK; folder run 759 with 6 failures that need sim_jobs.py, test_sim_jobs.py and the regenerated queue-and-locks.md; lost-slot.json also needs `until`; landing: dev's old `retries: 1` is refused by the new script on pool machines.
- 2026-12-30, code-reviewer: verdict accept for commit 558a5d99231ddb8b19795b3d560a308e0e6bb59d: Review of TLS-131 at 558a5d99: accept inside its four paths; before the merge, sim_jobs.py needs --yes-until, the reference page and lost-slot.json need updating, and dev needs sim-share retries 0 first (or that landing's checks run here).
- 2026-12-30, orchestrator: The two lines above are the agents' own (builder and reviewer; branch t/TLS-131, base 56ca01e6). The builder changed older expectations of test_scheduler.py where the owner's rule changes the outcome (a failed players' or simulator job is now stopped and a ticket is asked for; the helpers give a yes its last day), and the reviewer compared old against new over made-up cases: none that was held or refused before is open now. Decisions (orchestrator): (1) it is NOT merged alone: the planner's script and the stored replay follow in a ticket of their own, TLS-234 (filed and approved now; it changes no rule), built on top of this ticket's reviewed commit, and the two reach the audit branch one after the other with their documents; the generated page queue-and-locks.md is written by its script at the merge. (2) THE LANDING: a check machine's job runner reads the kinds' settings from dev, and the new script refuses dev's present `sim-share retries: 1`; so at the next landing the push that puts the landing's jobs into dev's queue also carries the settings' lines of this ticket (the old script accepts them), with the second party's word for that file, before any check machine starts. (3) The reviewer's three notes inside the paths (a simulator kind named in an unusual way is not recognised by needs_own_yes; `build` and `fleet-check` count as script-only checks; a local name used twice in Queue.held) go to TLS-216, which holds these files next.
- 2026-12-30, doc-keeper-150: TLS-131 documents are committed as 45cc6c85. Nothing for TLS-234 was written. Changed: WORKFLOWS "Jobs and locks" (own-yes kinds, digest, last day, no retry, no players' pool slot; the `--slot` refusal and landing order, confirmed in code); how-to 14 (path 8 bullet); diagram 3 (proposed TLS-131 box and row removed); learn explanation 1 ("only proposed"). Left and stale: the generated unsafe-paths.md (paths 8 and 14) comes from audit risks.md, a stored record. HANDOFF lines 39 and 240 are the orchestrator's. Commit message: the subject is as given, but I kept the Co-Authored-By and session lines the harness requires. Amend if the one line must stand alone, or if CLAUDE.md rule 9 rules them out. Slip: two short edit scripts went into the scratchpad root, not my own subfolder. Both are removed. Not checked: no real pool run, and the diagram was not rendered.
- 2026-12-30, code-reviewer: verdict fix for commit b7bdfeb922a7e5a43ae0bd82075c00028f385455: Review of the documents of TLS-131 at b7bdfeb922a7e5a43ae0bd82075c00028f385455: fix. One must-fix: docs/WORKFLOWS.md:755 says a failed paid job waits for the owner, but a paid script-only check is retried. Should-fix: diagram 3 line 40 still names P131; learn explanation 1 overstates which changes are held. The other tried sentences held; generated pages, document and ticket checks and 788 orchestrator tests pass.
- 2026-12-30, doc-keeper-152: All three findings are fixed in one commit, TLS-131. There was no TLS-234 finding. 1. Fixed. docs/WORKFLOWS.md now says "such a failed job waits for the owner. A script-only check keeps the retries its kind has, on a pool slot too". Checked against `held` and `event` in scheduler.py, not replayed. 2. Fixed. The diagram source now says `class P130 prop`. 3. Fixed. The learn page now says the queue holds a job "whose command or version of the game was changed afterwards, or whose yes is past its last day". Left as script text: scheduler.py's opening text and settings error, and the job_kinds comment in agents/config/resources.yaml, still say "a failed paid job waits for the owner", which is just as broad. The new commit has no co-author or session lines, as asked. The two earlier document commits, 45cc6c85 and b7bdfeb9, carry both. I did not rewrite them; decide before any push. Nothing was pushed. No scratch files were created.
- 2026-12-30, code-reviewer: verdict accept for commit 63da7115f6813e477e930bc3abff410c96e05308: Second look at the documents of TLS-131 at 63da7115: accept; the three review findings are fixed and true of the code, no code or generated page is touched by the fix, and docs_check, reference --check and ticket.py check pass.
- 2026-12-30, orchestrator: The four lines above are the agents' own (the documents' writer, their reviewer, the second writer that put the three findings right, and the reviewer's second look; integration branch t/docs-j16, where this ticket's code stands as reviewed at 558a5d99: the four files are the same blobs). Decided on the notes: (1) the scripts' own texts still say 'a failed paid job waits for the owner' (scheduler.py's opening text and its settings error, the comment in resources.yaml), as broad as the sentence the writer narrowed: a script-only check on a pool slot is retried as its kind says; no behaviour is wrong; the words go to TLS-216, which changes these files next (logged there), and QA is told. (2) The generated page of the unsafe paths still shows path 8 as open: its source is the audit's risk register, which the orchestrator brings up to date at the end (DOC-008). (3) docs/HANDOFF.md is the orchestrator's and is corrected right after the merge. (4) The writers' commits carry the harness's own trailer lines and are pushed nowhere: the merge is one new commit with the orchestrator's message. (5) The first writer's slip (two edit scripts in the scratch folder's root, removed by it) is listed in the audit's ledger.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged on the audit's branch as bd39248d (one commit: the code as reviewed at 558a5d99, the regenerated page of the queue and the locks, and its documents as accepted at 63da7115 of the integration branch); TLS-234, which it needs beside it, is the next commit (47e1458f); the whole orchestrator test folder runs on that merged state now
- 2026-12-30, orchestrator: Tests on the merged state (the orchestrator, in a checkout of its own at 47e1458f, which holds this ticket as bd39248d and TLS-234 right after it): `python3 -m unittest discover -s agents/orchestrator/tests`: Ran 788 tests in 503.463s, OK (Dec 30, 23:43:33 to 23:51:57 UTC, beside another agent's emulators: none at the start, four at 23:44:00, one at the end). The merged files are the same blobs as the reviewed ones (558a5d99 for the four code files; the integration tip 63da7115 for the documents and the generated page). `reference.py --check` 0 differ; docs, settings, ticket and evidence checks clean; the stored queue reads as before (12 jobs: 11 done, 1 stopped; the dry run has nothing to do). With bd39248d alone the folder is not clean (six tests outside the paths, as the builder said): not run again at that commit.
- 2026-12-30, orchestrator: testing to review.
