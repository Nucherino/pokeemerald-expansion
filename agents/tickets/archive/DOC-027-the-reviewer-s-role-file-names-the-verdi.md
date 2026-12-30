---
id: DOC-027
team: docs
owner_team: documentation
title: The reviewer's role file names the verdicts the ticket tool takes
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from QA of DOC-022 and from the documents' pass of TLS-171
evidence: the documents' pass of TLS-171 (its Log, Dec 30: the writer's note and the reviewer's note): `.claude/agents/code-reviewer.md` line 18 says "a verdict (accept, accept with fixes, reject)"; `python3 agents/tickets/ticket.py log --help` takes `--verdict` accept, fix, reject, ready or not-ready
depends_on: -
paths: .claude/agents/code-reviewer.md, .claude/agents/qa-release.md
assignee: doc-keeper-49
reviewer: code-reviewer
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
Since TLS-171 the ticket tool writes a reviewer's verdict in a fixed form with one of three words: `accept`,
`fix`, `reject`; QA's are `ready` and `not-ready`. The reviewer's role file still asks for "accept, accept with
fixes, reject". A reviewer that answers "accept with fixes" gives a verdict the tool has no word for, and the
orchestrator has to decide which of the two it meant.

## Expected outcome
A reviewer and QA answer in the tool's words, and a finding outside the ticket's paths (a document, a page that
a script writes) is named without making the verdict `fix`.

## Proposed change
- `.claude/agents/code-reviewer.md`: the verdict is `accept`, `fix` or `reject`, as the ticket tool names them;
  `fix` is for something inside the ticket's paths, and what lies outside them is named as a note for the merge.
- `.claude/agents/qa-release.md`: the verdict is `ready` or `not-ready`, if the file names other words today.
- Only sentences of the files' text change: no line of their heads (name, tools, model, effort).

## Accepted when
- Both files name the tool's words, and `python3 agents/tickets/ticket.py log --help` shows the same words.
- `python3 agents/orchestrator/check_config.py` prints three lines that end `0 faults`.

## Decided
2026-12-30: complete. the reviewer accepted the text at 94d37a2b after one fix round, the merged tree equals the reviewed one, and QA found it ready at the merged commit in a checkout of its own


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-v.md.
- 2026-12-30, orchestrator: proposed to approved. A document fix: two role files name the verdict words the ticket tool takes since TLS-171. No line of a role file's head changes (name, tools, model, effort). O27.
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-49' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: verdict fix for commit a08ca6d212841c65915d84aafd8e5707a73a4595: Review of the documents of DOC-027 at a08ca6d212841c65915d84aafd8e5707a73a4595: fix. The reviewer's sentence matches ticket.py, but qa-release.md still names no `ready` or `not-ready`, which the ticket's 'Accepted when' asks.
- 2026-12-30, code-reviewer: verdict accept for commit 94d37a2b8b2fc2f323e17227496a2b34c7e0d581: Second look at the documents of DOC-027 at 94d37a2b: accept; qa-release.md names ready and not-ready, as ticket.py takes them, and both role files' heads are unchanged.
- 2026-12-30, orchestrator: The three lines above are the documents' reviewer's own, twice, and between them nothing of the orchestrator's. Written by doc-keeper-49 (`f2ea9b27` on the integration branch: the reviewer's file names `accept`, `fix`, `reject` and says what `fix` is for); the reviewer found QA's file naming no verdict words; doc-keeper-50 added `ready` and `not-ready` there (`1fba0c87`); the second look accepts at `94d37a2b`. Neither file's head is changed. Merged onto the audit's branch as `96c06d89`, both files as reviewed (the merged tree differs from `94d37a2b` in no file outside the tickets and the audit's records). After the merge: the settings check prints three lines, each with 0 faults.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 96c06d895f2ec18a923df5ffa3a718bcf04080e3: QA of DOC-027 at 96c06d89: ready; both role files name exactly the words `ticket.py log --help` lists, their heads are unchanged, the settings check prints three lines with 0 faults, and no other document tells anyone to use another verdict word.
- 2026-12-30, orchestrator: The line above is QA's own; its checkout was at 5398c3e1. Its note (the reviewer's file does not say which verdict a change outside the ticket's paths gets) is filed as a small ticket of its own.
- 2026-12-30, orchestrator: review to complete. the reviewer accepted the text at 94d37a2b after one fix round, the merged tree equals the reviewed one, and QA found it ready at the merged commit in a checkout of its own
