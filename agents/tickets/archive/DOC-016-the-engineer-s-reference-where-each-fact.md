---
id: DOC-016
team: docs
owner_team: documentation
title: The engineer's reference: where each fact is held, and the pages no document held yet
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: two sets of documents for two readers
evidence: agents/results/audit-dec30/plan.md, section 7; agents/results/audit-dec30/risks.md and registry.md hold facts that no document for readers points to
depends_on: TLS-144
paths: docs/ops/reference/README.md, docs/ops/reference/approvals.md, docs/ops/reference/frozen-surfaces.md, docs/ops/reference/lock-states.md, docs/ops/reference/evidence-manifest.md, docs/ops/reference/teams.md
assignee: doc-keeper-24
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
An engineer who needs a fact (which states a ticket has, what a lock's exit code means, who must say yes to
what) has to know which of a dozen files holds it. Some facts are in no document at all, only in a script's first
lines or in the audit's results.

## Expected outcome
One page that answers "where is it" for fifteen subjects, and five short pages for what had no page: each a table
to look things up in, each row with the file that proves it.

## Proposed change
- `docs/ops/reference/README.md`: for each of these subjects, the one place that holds it and the command that
  prints its state today: the fifteen unsafe paths and their status; ticket states and moves; the ticket tool;
  seats and models (the table in force, and that no proposal is open: the table proposed on Dec 29 came into
  force on Dec 30); frozen files and their fingerprints; the scripts and their options; the push gate's checks;
  who approves what; the queue; lock states; the evidence manifest; the teams and what each depends on. Pages
  that a script writes are named as such (a ticket filed with this one).
- `approvals.md`: one table: the action, who must say yes, where the yes is recorded, which script checks it.
- `frozen-surfaces.md`: each frozen surface, its paths, its fingerprint as the audit of Dec 30 recorded it, and
  the command that shows it unchanged.
- `lock-states.md`: the states of a job under `locks.py` and of a pool job in the queue, with exit codes, what
  ends each state, and what is written where.
- `evidence-manifest.md`: the keys of a round's `round.json` and `manifest.json`, read from
  `agents/orchestrator/aggregate.py` and round 4's files.
- `teams.md`: the groups, seats, lens teams and subsystems in short, and what each depends on, pointing to
  `agents/teams/README.md` and the audit's registry.

## Accepted when
- Every row names the file (and the place in it) that shows it, and the reviewer read each.
- No page tells at length what another document holds: it points there.
- Nothing is given as a fact that could not be read from the repository; what GitHub or the product does and the
  repository cannot show is marked `[UNVERIFIED]`.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-30: complete. merged at 302637d8; the reviewer accepted 6f78e71b (third look) and QA found the merge ready; two should-fix points and two notes go to DOC-018


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, the orchestrator: depends_on set to 'TLS-144' (it was '-').
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-24' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, doc-keeper-24: six reference pages written in docs/ops/reference/ (144d43e4, not pushed); docs_check 0 missing paths, 0 stale commands; every step command run on Dec 30; open: a reviewer's reading, rows in docs/README.md, and a stale step 3 in how-to 14.
- 2026-12-30, code-reviewer: Review of 144d43e4: fix. Commands read-only and matching, docs_check 0/0, scope is the six files; must fix the branch-relative statements about dev (README subject 5, approvals 'in force today'); should fix the queue's start condition for here jobs, a missing token-cost approval row, and the lens table's warning about writes to agents/results/.
- 2026-12-30, doc-keeper-25: the reviewer's four findings on the reference pages fixed in ed7703ba (branch-neutral dev readings, queue conditions, a row for other paid work, lens teams' writes); docs_check 0 missing, 0 stale.
- 2026-12-30, code-reviewer: DOC-016 re-review of ed7703ba: all four findings fixed and true; docs_check 0 missing paths, 0 stale commands; diff is the six new files; accept, four notes.
- 2026-12-30, orchestrator: The four lines above are the writers' and the reviewer's own (two looks; accept at ed7703ba). Not merged yet: two of the pages (approvals.md, frozen-surfaces.md) say what the settings file holds and that the owner's decision on it is open. The owner decided at 07:22 UTC (ledger, O21) and TLS-115 is being built; when it is merged these rows are brought up to date in one more commit, the reviewer reads that commit, and then the pages are merged. The reviewer's four notes of its second look are passed to that round. For DOC-018: the rows docs/README.md needs, and step 3 of guide 14, whose shown output lacks gate-part.
- 2026-12-30, doc-keeper-29: DOC-016 6f78e71b: reference pages show the settings rule as built (O21), reviewer's four notes fixed, commands rerun; docs_check 0/0.
- 2026-12-30, code-reviewer: Review of 6f78e71b (DOC-016): accept; settings statements true, earlier four notes answered, commands print as shown, docs_check 0/0; two notes.
- 2026-12-30, orchestrator: The two lines above are the writer's and the reviewer's own (third look: accept, for the whole of the six pages at 6f78e71b). Between the second look and the third the orchestrator moved the branch onto the audit's tip c138c026: ed7703ba became a72166b7, and `git diff ed7703ba a72166b7` over the six pages prints nothing. Merged at 302637d8: each of the six files is byte for byte the one of 6f78e71b (`cmp`); docs_check 79 documents, 0 missing paths, 0 stale commands; reference.py --check 0 differ; test_reference.py passes. The reviewer's two notes go to DOC-018: frozen-surfaces.md, 'Before a change', says check_config.py fails for any other content right after 'in five lines', but the rule compares the parsed JSON, so another layout with an empty list passes and only the fingerprint changes (the ledger's section 3 has the same wording); two blank lines before '## The surfaces'. Next: QA reads the merged pages.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of 302637d8 (DOC-016): ready; docs_check 83/0/0, evidence 0 changed; should-fix: teams.md output lacks the settings line, frozen-surfaces.md overstates the settings check.
- 2026-12-30, orchestrator: The line above is QA's own (a checkout of its own at 639b8131; all eleven claims checked, ten hold, the first but for one block of output). No must-fix. Its two should-fix points are not built here, because the pages were accepted by the reviewer as they are; they go to DOC-018: teams.md lines 26 and 27 show two of the three lines check_config.py prints (the third, on the settings file, came with TLS-115); frozen-surfaces.md lines 100 to 102 say the settings check fails for any other content, but the rule compares the parsed JSON, so another layout passes (the reviewer's note, the same). QA did not run ticket.py (its brief barred ticket edits and it took the tool as a whole to be barred): the README's rows 2 and 3 were run by the reviewer at 6f78e71b.
- 2026-12-30, orchestrator: review to complete. merged at 302637d8; the reviewer accepted 6f78e71b (third look) and QA found the merge ready; two should-fix points and two notes go to DOC-018
