---
id: TLS-187
team: tools
owner_team: engineering
title: The workflow's test says where its two readers still differ
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from QA of TLS-167, TLS-135 and TLS-171
evidence: QA of TLS-167 at 72fd07f1 (its Log, Dec 30) and the ticket's reviewer before it: a `run: |` whose first line is only spaces, more of them than the script's indent, and U+FFFE in a comment, are each refused by PyYAML and taken by the test's own reader; both differed before TLS-167 too
depends_on: -
paths: agents/orchestrator/tests/test_ci.py
assignee: coder-86
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_ci.py
tokens: 0
---

## What
The test of the GitHub workflow file reads the file with PyYAML where the package is there and with a reader
of its own where it is not. TLS-167 made the two agree on spaces and comments. QA found two shapes on which
they still differ: PyYAML refuses the file, the test's own reader takes it. Neither lets a shell text through
that the file does not show. The opening text of `test_ci.py` says the test "judges a line the same with and
without PyYAML", which is not true of these two. GitHub's checks are off and have never run.

## Expected outcome
The test gives one answer for a workflow file whether PyYAML is installed or not, or its opening text names the
shapes on which the answers differ.

## Proposed change
- The test's own reader refuses the two shapes as PyYAML does, each with a test that runs with and without the
  package; or, where that cannot be done in a few lines, the opening text names the shape and says which reader
  is the stricter.
- No existing test is changed or removed.

## Accepted when
- For both shapes the test gives the same answer with PyYAML and with it hidden, shown by tests that fail on the
  file as it is; or the opening text names what is left.
- `python3 -m unittest agents/orchestrator/tests/test_ci.py` passes with and without PyYAML.

## Decided
2026-12-30: complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as fcb9d53e, and found ready by QA on the merged state 0f5d5bf5


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-w.md.
- 2026-12-30, orchestrator: proposed to approved. A tool fix that adds no rule: a test's two readers are made to agree on two shapes, or its opening text says where they differ. O27 (the owner, Dec 30).
- 2026-12-30, orchestrator: assignee set to 'coder-86' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-86: TLS-187 (98f30cb6): test_ci.py's two readers now agree on the two shapes (U+FFFE, a long line of spaces above a script) and on a third found while building (such a line after a script); 2 tests added, 19 to 21, pass with PyYAML and with it hidden (1 skip); reference.py --check and docs_check.py pass; the other orchestrator tests not run.
- 2026-12-30, code-reviewer: verdict accept for commit 98f30cb6cdc29d082de762abe24acf951d58a480: Review of TLS-187 at 98f30cb6: accept. test_ci.py passes 21 tests with PyYAML and with it hidden (1 skipped); four one-line breaks each fail the new tests; old/new comparison shows no difference left between the readers on the shapes tried; one note for docs/WORKFLOWS.md on blank lines.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-86, `98f30cb6`) and its reviewer's own (accept: 21 tests with PyYAML and with it hidden; four one-line breaks each fail the new tests). Decided: the third shape the builder found (a long line of spaces after a script's last line) is kept as part of the script, as PyYAML has it, and the document says that such a line under a step that is no check of the table makes a changed step. One sentence of docs/WORKFLOWS.md is written on the integration branch before the merge. The file is in a test folder the gate guards: the push needs a second party's word for `test-folders`.
- 2026-12-30, code-reviewer: verdict accept for commit 4d6f103d39e6e5b66ea3a8e8200cfab0d153fdd5: Review of the documents of TLS-187 at 4d6f103d: accept; the two refused shapes and the kept blank line behave as written.
- 2026-12-30, orchestrator: The line above is the own line of the reviewer of this ticket's documents (written by doc-keeper-57 on the integration branch; the reviewer wrote none of it and built nothing). The writer added that a comment which ended the script keeps a long blank line out of it. Merged on the audit's branch as `fcb9d53e`: the code as its reviewer accepted it and the documents as accepted at `4d6f103d`; reference --check 0 differ, docs_check 0 missing, check_config 0 faults, the ticket check 0 faults and the evidence check 0 changed before the commit. The whole folder of the orchestrator's tests passed on the integration branch with all six fixes together (558 tests, at `a4ca1ef7`).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged with its documents as fcb9d53e; QA follows in a checkout of its own
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 0f5d5bf5cbea9ac17d53831ba782b66552bcf91e: QA of TLS-187 at fcb9d53e: ready; 21 tests with PyYAML and hidden; 2 new fail on the old readers; 29 shapes: old readers differ on 5, new on 0; 700 random blank/comment edits: no difference, nothing newly accepted; .github unchanged.
- 2026-12-30, orchestrator: The line above is QA's own (the agent qa-d2, which built and reviewed none of the batch, in a checkout of its own at `0f5d5bf5`): every claimed result was reproduced, the new tests fail on the old code, and nothing that was refused before passes now. No finding: 29 shapes, on which the old readers differed in 5 and the new in none.
- 2026-12-30, orchestrator: review to complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as fcb9d53e, and found ready by QA on the merged state 0f5d5bf5
