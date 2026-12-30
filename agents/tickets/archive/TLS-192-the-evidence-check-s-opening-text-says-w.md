---
id: TLS-192
team: tools
owner_team: engineering
title: The evidence check's opening text says which lost tree is "not run"
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: found by the reviewers of TLS-183, TLS-175 and TLS-182, and by the second landing
evidence: the second look at the documents of TLS-183, Dec 30, at `2d6a31bc`: in a made-up repository a lost tree of `docs/` that `origin/dev` shares ends in a traceback with exit code 1, and a lost tree of `agents/results` ends with 3; lines 7 and 30 of `tests/evidence_check.py` say that a tree of dev's commit that cannot be read is "not run"; the first look, at `601a5e19`: a `packed-refs` cut in the middle of a line prints "the audit's commit is not in this clone (a shallow clone?)" with exit code 3 in a clone that is not shallow
depends_on: -
paths: tests/evidence_check.py
assignee: coder-97
reviewer: code-reviewer
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The script's opening text promises "not run" (exit code 3) for any tree of dev's commit that cannot be read.
The code gives 3 only for a tree it needs to list that commit's watched files; a lost tree elsewhere, such as
`docs/`, ends in a traceback with exit code 1. `tests/README.md` and `docs/WORKFLOWS.md` say it right since
TLS-183; the script's own text does not. And where git cannot read the refs at all, the line that is printed
speaks of a shallow clone.

## Expected outcome
The opening text of the script says what the code does, in the words `tests/README.md` uses.

## Proposed change
- The two sentences of the opening text that speak of a tree of dev's commit (the paragraph on the two commits
  and the paragraph on exit codes) name it as a tree needed to list that commit's watched files, and name the
  limit: a lost tree outside that listing ends in a traceback with 1.
- The opening text names among its limits that the line for a clone whose refs git cannot read speaks of a
  shallow clone.
- No line of code changes and no message changes.

## Accepted when
- `git diff` of `tests/evidence_check.py` shows lines of the opening text only; the code before and after is
  the same by a comparison of the syntax trees, with the opening text left out; `python3 tests/tools_check.py`
  passes unchanged.
- A reviewer reads each changed sentence against the code, and tries the two cases in a made-up repository (a
  lost tree inside the listing and one outside it).
- `python3 agents/orchestrator/reference.py --check` says 0 differ, or the page it names is written again at
  the merge.

## Decided
2026-12-30: complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as 50573675, and found ready by QA on the merged state 0f5d5bf5


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aa.md.
- 2026-12-30, orchestrator: proposed to approved. a correction of the opening text of the evidence check, found by the reviewer of TLS-183's documents; no line of code and no message changes; approved under CLAUDE.md (tool fixes and documents are built without asking) and reported to the owner in the questions page, point 26
- 2026-12-30, the orchestrator: assignee set to 'coder-97' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-97: 2026-12-30, coder-97: opening text of tests/evidence_check.py only (commit 8225d535): a tree needed to list DEV's commit's watched files gives "not run"; two limits named (other lost trees: traceback, 1; unreadable refs: the shallow-clone line, 3). Same syntax tree without the opening text; tools_check 120 OK, evidence_check 0 changed, reference 0 differ, docs_check 0, orchestrator tests 532 OK.
- 2026-12-30, code-reviewer: verdict accept for commit 8225d53590f8dbf2df066afbd7094b316b154822: Review of TLS-192 at 8225d535: accept. Opening text only (same syntax tree without the docstring); lost tree inside and outside the listing and a cut packed-refs behave as the text says; tools_check 120 OK, evidence check 0 changed or missing, reference and docs checks clean. Two notes, nothing to fix.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-97, `8225d535`) and its reviewer's own (accept: each changed sentence tried in a made-up origin and clone; the code is the same by its syntax tree). Merged on the audit's branch as `50573675`, the file the same as at the reviewed tip; tools_check 120 OK, reference --check 0 differ, docs_check 0 missing, evidence check 0 changed before the commit. Decided on the two notes: the builder kept to the narrower words of tests/README.md (a lost tree held only by dev or only by the audit's commit is read by no listing and ends with 0), which is right; the two documents' sentences stay true and are not changed, so this ticket has no documents of its own.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged as 50573675; QA follows in a checkout of its own
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 0f5d5bf5cbea9ac17d53831ba782b66552bcf91e: QA of TLS-192 at 50573675: ready; same syntax tree without the opening text; lost tree inside (3) and outside (1) the listing and a cut packed-refs (shallow line, 3, in a complete clone) behave as the text says.
- 2026-12-30, orchestrator: The line above is QA's own (the agent qa-d1, which built and reviewed none of the batch, in a checkout of its own at `0f5d5bf5`): every claimed result was reproduced, the new tests fail on the old code, and nothing that was refused before passes now. No finding.
- 2026-12-30, orchestrator: review to complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as 50573675, and found ready by QA on the merged state 0f5d5bf5
