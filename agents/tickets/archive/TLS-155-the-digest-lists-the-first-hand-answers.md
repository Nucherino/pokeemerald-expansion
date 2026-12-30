---
id: TLS-155
team: tools
owner_team: player-experience
title: The digest lists the first-hand answers
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F4 (confirmed), PLA-O1 (partly) and the verifier's missed point on TLS-078
depends_on: TLS-134
paths: agents/orchestrator/digest.py, agents/orchestrator/tests/test_digest.py
assignee: coder-75
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_digest.py; python3 agents/orchestrator/digest.py r4 --check
tokens: 0
---

## What
At least 276 of round 4's 959 interview answers are second-hand (139 of 194 on how a fight looked). The digest
counts answers by theme and does not tell the lead which are first-hand. The fix to the questions (TLS-078) was
built after round 4 and has never been tried with a model.

## Expected outcome
For a new round the lead reads the first-hand answers of a theme, and the share of second-hand answers is a number
of the round.

## Proposed change
For each theme the digest lists the answers its phrases do not mark as second-hand (run and line) and their
count, in a new file for new rounds; round 4's stored files are not changed.

## Accepted when
- A test on round 4's answers: 276 are marked, and the stored `interviews.json` is byte for byte as before.
- The ticket's Log names the first interviewed round as the place where TLS-078's fix is measured.

## Decided
2026-12-30: complete. built by a coder, accepted by a reviewer that did not build it, merged with its documents (their own review: accept), and found ready by QA in a checkout of its own at the merged commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-134' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: For the second line of 'Accepted when', which is the orchestrator's to write: the place where TLS-078's fix (the interviewer no longer asks what a player cannot have seen) is measured is the first round that is interviewed after it, by the share of second-hand answers this ticket's new file gives for that round, against round 4's stored answers (the audit's finding PLA-F4 in `agents/results/audit-dec30/audit/leads.json`). No such round has been run; a round starts only on the owner's word.
- 2026-12-30, orchestrator: assignee set to 'coder-75' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-75: coder-75: digest.py writes first_hand.json for a new round (first-hand answers by theme as run and line, with counts, and the second-hand share); r4 gets none; round 4 gives 276 of 959 second-hand. Digest tests 9 OK, r4 --check 0, reference and docs checks OK; orchestrator tests 1 known failure of 500; evidence check 22 missing only because origin/dev moved during the job (0 against 1d7ffb0a). Commit 9a73e44a.
- 2026-12-30, code-reviewer: verdict accept for commit 9a73e44a052219603da3379c25b4d531d048cac8: reviewer: accept 9a73e44a. 276 of 959 confirmed by an independent count; the new tests fail when the change is broken; r4 --check is unchanged; 500 orchestrator tests pass. At the merge: WORKFLOWS.md "The interview answers" must name first_hand.json, and evidence_check is to be rerun (this branch lacks newer check records from origin/dev).
- 2026-12-30, orchestrator: The two lines above are the builder's and its reviewer's own (accept at `9a73e44a`; the reviewer counted round 4's answers with a script of its own: 959 answers, 276 marked, as the audit's finding says). Nothing inside the ticket's paths is asked again. For the documents at the merge: docs/WORKFLOWS.md, 'The interview answers', and the leads' briefs name the new file. Notes kept for a follow-up: the printed digest names neither the file nor the share; the marking is a floor (a wider pattern of the reviewer's matched 42 more of round 4's answers; a curly apostrophe is not matched); older code of the same script ends in a traceback on a manifest whose `counts` is null and counts a game twice that the manifest lists twice. Both evidence-check runs in the worktree ended with 1 only because `dev` gained check records after the branch was cut; the check is run again on the merged state.
- 2026-12-30, code-reviewer: verdict accept for commit e8a10ce9198dc1bb400a045b6c34c385a39aae56: Review of the documents of TLS-155 at e8a10ce9198dc1bb400a045b6c34c385a39aae56: accept; first_hand.json is described as digest.py writes it; no lead's brief names it (note).
- 2026-12-30, code-reviewer: verdict accept for commit 8601cd6a05fdc5f62b8edf8beace657d83719de5: Second look at the documents of TLS-155 at 8601cd6a: accept; the diff was reread, docs_check, reference --check and ticket check passed.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own (it deleted the new file in a made-up round and `--check` ended with 1). The code (`9a73e44a`, accepted by its reviewer) and its documents (doc-keeper-51, `58b23fb8`: docs/WORKFLOWS.md, 'The interview answers', and the row of digest.py in agents/orchestrator/README.md) are merged onto the audit's branch as one commit, `9f8253b3`. The whole batch's tree at `16933118` equals the reviewed one at `8601cd6a` outside the records. The reviewer's note is decided here: the orchestrator's earlier line asked that the leads' briefs name the new file, and that request is dropped. No brief and no step of a round names a digest's file at all (the teams' guide says a lead reads tables and collected reports); the two documents above are where the files are named, and the orchestrator's brief for the first interviewed round names `first_hand.json`, the place where TLS-078's fix is measured. QA is next.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 9f8253b3c266d3c880c4737ceed08c37c716bdfb: QA of TLS-155 at 9f8253b3: ready; r4 recounted 959/276; interviews.json same bytes old and new, r4 gets no new file; first-hand + marked = all per theme; --check ends 1 on a missing or stale first_hand.json; 2 of 3 new tests fail on the old script (the third holds r4).
- 2026-12-30, orchestrator: The line above is QA's own (qa-release, a checkout of its own at 8f013533). Not checked by anyone: the measurement on a first interviewed round, which cannot exist yet. Closing on the reviewer's accept, the documents' reviewer's accept and this ready.
- 2026-12-30, orchestrator: review to complete. built by a coder, accepted by a reviewer that did not build it, merged with its documents (their own review: accept), and found ready by QA in a checkout of its own at the merged commit
