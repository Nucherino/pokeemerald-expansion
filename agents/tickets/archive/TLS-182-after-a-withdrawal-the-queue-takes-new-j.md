---
id: TLS-182
team: tools
owner_team: engineering
title: After a withdrawal the queue takes new jobs again, and a withdrawal it cannot do refuses in one line
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: a follow-up from the review of TLS-122 (the queue can withdraw a job)
evidence: the review of TLS-122 (its Log, Dec 30, commit 9be46eec): one point to fix and three notes on agents/orchestrator/scheduler.py, each tried by the reviewer in a made-up queue; none is a fault of TLS-122's own acceptance lines
depends_on: TLS-122
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py
assignee: coder-69
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
tokens: 0
---

## What
`event withdrawn` is the way out for an entry of the queue that is not whole. The reviewer of TLS-122 found four
places where that way out is not finished:
- An entry whose `command` is not a list (the number 5, say) can be withdrawn, and the plan works again. Every
  later `add` still fails, in the check for the same work, and the entry now stays in the file for good. The
  fault was there before TLS-122; the withdrawal is what the documents now give as the way out.
- An entry whose `history` is not a list ends the command in a traceback, not in a line that starts `refused:`.
  Nothing is written.
- A reason with a line break is stored and printed by `status` as it is given. `--slot` given with `withdrawn`
  is ignored without a word.
- A job of this machine that was running and whose state was then damaged (written `Running`, say) is withdrawn
  without anybody saying that it no longer runs, and the next job for this machine is offered at once. The
  machine's locks still count its programs.

## Expected outcome
After any withdrawal the command takes, `add` judges new jobs again. A withdrawal the script cannot do ends with
one line that starts `refused:`. A stored reason is one line. An entry that may still run is withdrawn only when
the caller says that it does not.

## Proposed change
- The check for the same work reads a command that is not a list as no command: it is the same work as nothing.
- `withdrawn` refuses in one line an entry whose history cannot be read, a reason that holds a line break, and
  `--slot`.
- An entry that is not whole and that may be a running job of this machine needs the same word a pool entry
  needs today (`--session-ended`: the caller has seen that it no longer runs). The script's opening text and the
  refusal say what the word means there.
- No change to what the queue starts or holds: it still starts nothing, and a simulator job still needs the
  owner's dated yes.

## Accepted when
- A test for each of the four, failing without the change; the existing tests pass unchanged.
- `python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json` prints what it
  prints today.
- The documents that describe a withdrawal (`docs/WORKFLOWS.md`, "Jobs and locks";
  `docs/ops/reference/lock-states.md`) say the same as the script.

## Decided
2026-12-30: complete. the reviewer accepted the code at 7e884712 and the documents at 94d37a2b, the merged tree equals the reviewed one, and QA found it ready at the merged commit in a checkout of its own


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-s.md.
- 2026-12-30, orchestrator: proposed to approved. a fix of the queue's script that the review of TLS-122 asks for; no decision about the game, the story or paid work; filed after the owner's answer O27 and approved under CLAUDE.md (bug fixes and tool fixes are built without asking); its paths name no frozen surface; it waits for TLS-122 and for the other tickets of the queue's script, one after another
- 2026-12-30, orchestrator: From QA of TLS-122 (Dec 30, at `6438eb65`): QA found two of this ticket's points on its own, by runs in made-up queues: a `history` damaged by hand (a string or null) gives an AttributeError traceback from `withdraw` and nothing is written; a line break in `--reason` adds a line to `status` that reads like one of the tool's.
- 2026-12-30, orchestrator: assignee set to 'coder-69' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-69: TLS-182 (1a3bf628): a non-list command is the same work as nothing; `withdrawn` refuses a non-list history, a reason with a line break and --slot in one line; a not-whole entry that may run here needs --session-ended. 4 new tests fail on dd9f31dc and pass now; replay and status unchanged; check_config, reference --check, docs_check pass; orchestrator tests 475 with only the 3 known load failures; docs text for WORKFLOWS.md and lock-states.md is for a doc-keeper.
- 2026-12-30, code-reviewer: Review of TLS-182 at 1a3bf628: fix. The code and its tests hold (old against new: nothing newly accepted but `add` beside a non-list command; replay and status identical); docs/WORKFLOWS.md and docs/ops/reference/lock-states.md still need the new refusals before dev. Only the three known load failures.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-69, `1a3bf628`) and its reviewer's own (verdict fix). The reviewer finds the code and its tests right (old against new on made-up queues: nothing newly accepted but `add` beside a command that is not a list) and names one thing to fix, outside the ticket's paths: the two documents on withdrawal, which a writer writes at the merge. The orchestrator's workflow started a coder (coder-70) on that verdict by itself; the orchestrator stopped that run at about 11:24 UTC, before it changed anything (the worktree is clean at `1a3bf628`), and changed the workflow's script: a review now marks each finding as inside or outside the ticket's paths, and only a finding inside them starts a coder. Four notes of the review are follow-ups for the queue's next tickets (TLS-148, TLS-149).
- 2026-12-30, code-reviewer: verdict accept for commit a08ca6d212841c65915d84aafd8e5707a73a4595: Review of the documents of TLS-182 at a08ca6d212841c65915d84aafd8e5707a73a4595: accept. The refusals and the --session-ended rule match scheduler.py, tried on made-up queues.
- 2026-12-30, code-reviewer: verdict accept for commit 94d37a2b8b2fc2f323e17227496a2b34c7e0d581: Second look at the documents of TLS-182 at 94d37a2b: accept; the withdrawal refusals and the --session-ended rule match scheduler.py.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own. The code (`1a3bf628`; its reviewer found code and tests right and asked for the documents) and its documents (doc-keeper-49, `86795e0d`: docs/WORKFLOWS.md, the lock states' page and lesson 2) are merged onto the audit's branch as one commit, `07ff329a`; every file as reviewed. With the documents accepted, nothing of the first review's verdict stays open: its only must-fix points were the two documents.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 07ff329a5dd98285532364069137f8c192346903: QA of TLS-182 at 07ff329a: ready; on made-up queues nothing the old script refused in `event` is accepted now, `add` works after every withdrawal tried, the four new tests fail on the old script, and the 68 scheduler tests pass.
- 2026-12-30, orchestrator: The line above is QA's own; its checkout was at 5398c3e1, it used made-up queues only and did not touch the real queue.json. Its two notes are behaviour from before this change and are passed to TLS-149: a `failed` reason with a line break is stored and printed over two lines, and a history that is not a list ends `event started`, `done` and `failed` in a traceback (nothing is written).
- 2026-12-30, orchestrator: review to complete. the reviewer accepted the code at 7e884712 and the documents at 94d37a2b, the merged tree equals the reviewed one, and QA found it ready at the merged commit in a checkout of its own
