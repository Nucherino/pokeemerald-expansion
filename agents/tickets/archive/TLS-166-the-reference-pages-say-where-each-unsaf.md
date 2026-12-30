---
id: TLS-166
team: tools
owner_team: engineering
title: The reference pages say where each unsafe path stands today, and the script sees a table changed by another way
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA left for follow-up tickets (the reference script, the workflow's test)
evidence: the Log of TLS-144, QA's line of Dec 30 (four points for a follow-up ticket); agents/results/audit-dec30/risks.md, the line "Since" of each path (added Dec 30)
depends_on: TLS-144
paths: agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/, agents/README.md
assignee: coder-104
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_reference.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
The page `docs/ops/reference/unsafe-paths.md` shows each path's status as the register's `Status` line has it: read
at the commit on `master` at the audit's start. The register now also has a line `Since` for each path, which says
what the audit's tickets changed afterwards; the page does not show it, so an engineer reads a status that is no
longer the whole truth. QA of TLS-144 also left four points: the page of commands holds a fixed sentence about the
how-to guides that the script cannot check; a table of a source that is changed through a loop, a second name,
`dict.update` or an import passes the script's look at that source; a sixteenth path under a later heading of the
register is left out without a word; and a heading `###16.` without a space is read as part of path 15.

## Expected outcome
The unsafe-paths page gives, for each of the fifteen paths, the status as read and what changed since, each from
the register's own line. A register or a source that the script cannot read as it expects ends the run with a line
that says what it found.

## Proposed change
- `unsafe_paths` reads the register's `Since` line where a path has one and shows it in a column of its own; a
  path without one shows that it has none. The page's first lines say which commit the status was read at.
- A path heading the script cannot read (no space after the number, a number out of order, a sixteenth path
  anywhere in the file) ends the run and names the line.
- The look at a source's table refuses, or at least names, a table that the source changes after it is written
  (a loop, a second name, `dict.update`, an import), for the tables the pages are written from.
- The fixed sentence about the how-to guides on the page of commands is either checked against the folder
  (`docs/ops/how-to/`) or leaves the page.
- `agents/README.md`: the sentence on `reference.py` says what is true of it after this change.

## Accepted when
- New tests, each failing without the change: a register with a `Since` line shows it on the page and one
  without shows none; a heading `###16.` and a sixteenth path under a later heading end the run with the line
  named; a made-up source whose table is changed by each of the four ways is refused or named.
- `python3 agents/orchestrator/reference.py --check`: 0 differ after the pages are written again; the fifteen
  rows of the unsafe-paths page hold the register's `Status` and `Since` word for word.
- The 24 existing tests pass unchanged.

## Decided
2026-12-30: complete. QA found it ready on the merged state (`fd73b723`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-k.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, the orchestrator: depends_on set to 'TLS-144' (it was '-').
- 2026-12-30, orchestrator: From the review of TLS-189 (Dec 30, at `0af48f79`), three notes on `agents/orchestrator/reference.py`: (1) `repository_files` reads git's index by hand and takes every entry to hold a 20-byte hash: in a checkout made with `--object-format=sha256` it returns garbage names without a refusal, so existing files would be marked '(no such file today)' (this repository is SHA-1; refuse the other format in one line, as the split and sparse index are refused); (2) `table_paths` escapes `|` twice in an absent name (`a\\|b`), which would split the table's cell; (3) a file that the index lists and the disk lacks keeps its code span, and the documents check then names it missing: that follows the decision that the index decides, say it in the script's text. Build (1) and (2) with a test each if this ticket touches those functions.
- 2026-12-30, orchestrator: assignee set to 'coder-104' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-104: TLS-166 built at 3c1cc41d: the unsafe-paths page shows each path's Since line and the commit Status was read at; unreadable path headings, a 16th path, odd Since lines and a ticket.py table handed on, looped, imported or dict.update'd end the run with the line named; how-to sentence removed. test_reference 35 OK, reference --check 0 differ, docs_check and evidence_check clean. TLS-189 notes (1), (2) not built (functions untouched), (3) written.
- 2026-12-30, code-reviewer: verdict accept for commit 3c1cc41dc3ecff408c1bdc9794a3e0893e645796: Review of TLS-166 at 3c1cc41d: accept; 35 tests OK, pages 0 differ, 15 of 15 rows match the register; two should-fix gaps in handed_on (min/max/sum can return the table itself; the follow memo ignores depth), notes on odd Since and heading forms, and two documents to complete at the merge.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-104, `3c1cc41d`) and its reviewer's own (accept, with two should-fix gaps: `min`, `max` and `sum` are taken as reads although they can hand back the table itself, and the memo of followed helpers leaves out how deep the helper was given the table). Decided: although the verdict is accept, a second coder (coder-107) closes both gaps with a test each before the merge, because the script's own text and the README's sentence promise that such a use is refused; with them two of the reviewer's notes: a `Since` line written as a bullet or under another name must not be passed over in silence, and a sixteenth heading in another spelling (`### 16: X`, `### Path 16. X`) must end the run too. Accepted as built: the fixed sentence about the how-to guides leaves the page of commands (the script cannot check what the guides say); a sixteenth path ends the run wherever it stands; notes (1) and (2) of TLS-189's review stay open because their functions were not touched (this repository's ids are SHA-1, and no guarded name holds a bar): they are named here so that the next ticket that touches `repository_files` or `table_paths` takes them. The reviewer's second look is at the fixer's commit.
- 2026-12-30, coder-107: TLS-166 fix round (ca8b27c3): min/max/sum, the helper memo, a non-string join, other spellings of a Since line and of a numbered heading now end the run; test_reference 41 OK, --check 0 differ, docs and evidence checks pass; still unseen: another object's extend/add_argument and a slice of a list of lists.
- 2026-12-30, code-reviewer: verdict accept for commit ca8b27c3c6a468dc73b49df116b6db5bb94f388c: Review of the fix round (ca8b27c3): accept. The four findings are fixed and each has a test that fails without its fix; 41 tests pass, reference.py --check 0 differ, the 15 rows hold Status and Since word for word. Notes only: a `Since` wording such as `Changed since Dec 30 - held` and a sixteenth heading in words or Roman numerals are still not seen.
- 2026-12-30, orchestrator: The two lines above are the fixer's (coder-107, `ca8b27c3`, who built none of the first commit) and the reviewer's second look (accept: each of the four points has a test that fails without its fix; the reviewer's own inputs and three more are refused; the real register still gives fifteen rows with Status and Since word for word). Decided on what stays open, each named in the script's own text: another object's `extend` or `add_argument` trusted by its name, a slice of a list of lists, a `Since` wording that neither begins with the word nor has a bracket or a colon after it, and a sixteenth heading in words or Roman numerals. They stay: the script reads two files that a reviewer reads too, and a new form ends in a refusal or in a page a reviewer sees. The documents' sentence and the page's note are the writer's at the merge.
- 2026-12-30, code-reviewer: verdict accept for commit ace6bd58b2842d76fc334e5d9dc37b7df258be17: Review of the documents of TLS-166 at ace6bd58: accept. The changed sentences of docs/WORKFLOWS.md and the reference README match reference.py and the routing table (tried in made-up folders); reference.py --check, docs_check.py and ticket.py check clean; test_reference 41 OK.
- 2026-12-30, orchestrator: The line above is the documents reviewer's own (an agent that wrote none of them and built none of the code): accept, notes only. The documents were written by doc-keeper-64 on the integration branch `t/w3j` (`966a13e4`: docs/WORKFLOWS.md 'Reference pages' and the note on row 1 of the reference pages' README; the writer took the fixer's sentence and made it exact in two places, and removed a sentence that TLS-120's closure had made untrue). Merged on the audit's branch as `e0f314fd`: the code as reviewed at `ca8b27c3`, the documents as reviewed at `ace6bd58`, and the two generated pages written by the script. One difference from what the reviewers saw: the page of unsafe paths was written again from the register, whose line for path 14 the orchestrator had corrected in `404b770e` on QA's note; a reviewer is asked for a second look at exactly that before this ticket moves on. The reviewer's note that the orchestrator's README has no row for `reference.py` goes to DOC-031's writer.
- 2026-12-30, code-reviewer: verdict accept for commit 8160b73891d61623f2408cd791d91f3667737b23: Second look at the merge of TLS-166 at 8160b738: accept; under the ticket's paths only path 14's Since sentence differs from ace6bd58, word for word the register's; code and README equal ca8b27c3; --check 0 differ, 41 tests OK.
- 2026-12-30, orchestrator: The line above is a reviewer's own (an agent that built none of it and wrote none of its documents), asked for exactly this: whether `8160b738` holds under this ticket's paths what was reviewed. It compared the four paths with `ace6bd58` (one file, one row, the Since cell only, and that cell is the register's row word for word; the Status cell is the same) and the code with `ca8b27c3` (no difference), and ran the page check and the 41 tests. It did not judge whether the register's corrected sentence is true of `fleet.sh`: that sentence is QA's wording from its run of the script with stand-ins (TLS-129's Log). The move to review names `8160b738` because the folder of generated pages, which is in this ticket's paths, also changed with TLS-191's merge.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit fd73b723f1847a063ce8b5d9a7be32a3f183b6b3: QA of TLS-166 at e0f314fd: ready; 41 tests OK, pages 0 differ, 15/15 Status, Disposition and Since word for word, refusals write no page. Should-fix: a loop over a slice of a list of lists passes and the script's text does not name it. Notes: vars()/locals() and redefined helpers unseen.
- 2026-12-30, orchestrator: The line above is QA's own (an agent that built and reviewed none of it, in a checkout of its own at `fd73b723`): ready, no must-fix. Its should-fix corrects a line of the orchestrator above: 'each named in the script's own text' is not true of one limit. A loop over a SLICE of a list of lists that changes the rows is not refused, and the script's text does not say so (it says a loop over the lists a table holds is found); `ticket.py` has no table that is a list of lists today. The sentence, and with it `vars()` and `locals()` as twins of the refused `globals()`, comes into the script's text with TLS-177, whose paths hold the script. QA's notes: a sentence of docs/WORKFLOWS.md and one of agents/README.md say a little more than the script does (to DOC-031); forms of the register that were unseen before this ticket too (a second Status row wins; a path's heading in bold joins the path above; a heading written another way) stay: the register is one file that the orchestrator writes and a reviewer reads, and today each path has its Since row, so a lost heading is refused.
- 2026-12-30, orchestrator: review to complete. QA found it ready on the merged state (`fd73b723`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change
