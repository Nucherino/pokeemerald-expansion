---
id: TLS-195
team: tools
owner_team: engineering
title: The evidence check: a stored file on disk that cannot be read, and the guides' line for an unreadable packed-refs
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: found by QA of nine merged tool fixes and by the reviewers of TLS-154 and TLS-129
evidence: QA of TLS-183, Dec 30, at `0f5d5bf5`, in made-up clones: a stored file, a closed ticket or a folder of a saved run on disk with no read permission ends `tests/evidence_check.py` in a traceback with exit code 1 (`CalledProcessError ... git hash-object`, `PermissionError ... game.sav`), old script and new alike, while the script's opening text and `docs/WORKFLOWS.md` say a file the check has to compare and cannot read is "not run" (3); a `packed-refs` with no read permission prints the shallow-clone line (3), and `git fetch --unshallow`, which that line advises, fails in a complete clone, while guides 13 and 15 say the line says "Put that right"; a named pipe where a compared loose object or `.git/HEAD` stands still hangs the check
depends_on: -
paths: tests/evidence_check.py, tests/tools_check.py
assignee: coder-146
reviewer: code-reviewer
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
TLS-183 made the evidence check end with "not run" (exit code 3) where git cannot give it a file to compare.
QA found three places where what is written is more than what the script does. A stored file on disk that the
check may not read ends in a traceback with 1, not in "not run": that fails closed, and it was so before, but
the opening text and the documents say otherwise. Two how-to guides name the wrong line for a `packed-refs`
that may not be read. And the limit on hanging names only a symbolic ref that leads to a pipe, while a pipe in
place of a compared loose object or of `.git/HEAD` hangs the check too.

## Expected outcome
Every sentence about the check's "not run" lines is true of the script: in its opening text, in
`tests/README.md`, in `docs/WORKFLOWS.md` and in the two guides. A file on disk that cannot be read ends the
check with one line that names the file, not with a traceback.

## Proposed change
- A stored file, a closed ticket or a folder on disk that the check has to read and may not: "not run" with 3
  and one line that names the first such path, or a failure with 1 and such a line; the builder says which and
  why, and nothing that fails today may pass.
- The opening text and `tests/README.md` name the pipes that still hang the check (a compared loose object,
  `.git/HEAD`), or the check no longer hangs on them.
- Guides 13 and 15: the sentence for a `packed-refs` that may not be read says what the script prints (the
  line that speaks of a shallow clone, whose advised fetch fails in a complete clone), and "Put that right" is
  named for the case that prints it (a folder of refs that may not be read).
- No case that ends with 1 today ends with 0.

## Accepted when
- New tests in `tests/tools_check.py`, in made-up clones as its class Evidence builds them, each failing
  without the change: a stored file, a closed ticket and a saved run's folder that may not be read (skipped
  with a reason where the test runs with rights that read everything).
- A reviewer runs each changed sentence of the documents against the script in a made-up clone.
- `python3 tests/tools_check.py` passes; `python3 tests/evidence_check.py` says 0 changed or missing.

## Decided
2026-12-30: complete. QA: ready at 38e95653, no must-fix; reviewer's accept counts for the same files; closed on the audit's branch, not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ab.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up of the kind the owner's answer O27 names (a tool fix or a document that needs no yes), found by QA of the merged batch on Dec 30 with runs in made-up folders; approved under CLAUDE.md (tool fixes and documents are built without asking) and reported to the owner in the questions page, point 26; its paths name no frozen surface of the audit; built under the three-party rule
- 2026-12-30, orchestrator: At the assignment: the documents leave the ticket's paths (tests/README.md, docs/WORKFLOWS.md and the two guides of docs/ops/how-to/, 13 and 15). Since Dec 30, 16:50 UTC the documents of a batch's code tickets are written by one writer at a time, after the code is accepted; the builder gives the old and the new sentence for each place in its report, and the merge's one commit still carries the documents. The builder is told one rule for a test or a file outside the paths that would have to change: stop and say so. A note from DOC-030's review for this line: the documents check takes a folder's path with a placeholder for missing where the same path with a file name passes; that is tests/docs_check.py, not this ticket's script: kept as a note only.
- 2026-12-30, the orchestrator: paths set to 'tests/evidence_check.py, tests/tools_check.py' (it was 'tests/evidence_check.py, tests/tools_check.py, tests/README.md, docs/WORKFLOWS.md, docs/ops/how-to/13-verify-a-rounds-evidence.md, docs/ops/how-to/15-verify-a-frozen-surface.md').
- 2026-12-30, the orchestrator: assignee set to 'coder-146' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-146: TLS-195: tests/evidence_check.py now ends with 3 and one line naming the path for a file or folder on disk it may not read (it was a traceback, 1), and its opening text names the hanging pipes and the unreadable packed-refs line; 4 tests added. tools_check OK (144 run, 3 skipped as root; they pass with read-all rights dropped), docs_check and check_config clean; evidence_check prints as the base's, 0 changed at dev daba5eda, 24 missing since dev moved. Commit 8a4fef78. Accident: a failed probe ran a recursive owner-permission chmod up to / (see report).
- 2026-12-30, code-reviewer: verdict accept for commit 8a4fef78aab709b3467c1409655b498f93ca95c8: Review of TLS-195 at 8a4fef78: accept. New tests fail on the base script (failures=3, errors=2 without read override) and under three deliberate breaks; 29 made-up states show none going from 1 or 3 to 0; documents left to the writer, and the builder's proposed sentences were not tried (not given to the reviewer).
- 2026-12-30, orchestrator: The two lines above are the builder's own and the reviewer's own (2 agents, 223,343 tokens). Accepted at 8a4fef78; nothing inside the two paths to put right. A stored file, a closed ticket or a saved game's folder that may not be read ended the evidence check with a traceback and 1; now it ends with 3 ("not run", which the gate counts as failed) and one line that names the first such path. On this repository the check prints as before. The three tests that need a file root cannot read are SKIPPED when the tests run as root, as they do on this machine and on a check machine: the builder and the reviewer ran them with those rights dropped (`setpriv --bounding-set=-dac_override,-dac_read_search --inh-caps=-all -- python3 tests/tools_check.py Evidence`: 49 tests, OK; on the script before: failures=3, errors=2). What stays as it was, said in the opening text: a named pipe where git itself opens a file of the clone's `.git` hangs the check (old and new alike). The orchestrator's decisions on the notes: (1) the documents (tests/README.md, docs/WORKFLOWS.md, guides 13 and 15: a fifth message of exit code 3; which unreadable folder of refs prints `Put that right`; the hanging pipes) are written by the batch's one writer, and the reviewer of that pass runs each changed sentence, as the ticket asks; (2) on Python 3.14 a refused look at a folder would, the builder believes, answer 'missing' with 1 and not the new line: nothing passes that did not before; kept as a known limit with the ticket; (3) an unreadable file on the list of files that may differ is reported as one the check has to compare: it fails closed; kept. THE BUILDER'S ACCIDENT ON THE SHARED MACHINE (its report's first lines; 18:38:53 to 18:39:20 UTC): a probe script of its own ran `chmod -R u+rwX` from the wrong folders, up to the machine's root. What the orchestrator found afterwards: every worktree's `git status` is empty (git watches the modes here), so no tracked file's mode or content changed; the evidence check says 0 changed or missing; the built ROM has its sha1; 6,330 object files of the shared `.git` had gone from read-only to writable and were given back the mode git writes (0444); four copies of the builder's script lay outside its worktree, of which the orchestrator removed the one in its own scratch folder and could not remove three (`/new.py`, `/tmp/new.py`, `/tmp/claude-0/s/new.py`: the machine's safety check refused, and it was not worked around; they are copies of tests/evidence_check.py as committed at 8a4fef78 and are told to the owner). The change itself is not touched by the accident. It is in the ledger as an incident of its own, with what it asks of the briefs.
- 2026-12-30, doc-keeper-122: TLS-195 committed in /home/user/wt/docs-j5 as 6cb266a8. Message is the one line only, as asked (no ids in a public repo). Changed: tests/README.md (row of evidence_check.py: the on-disk case in exit 3, what that line names, the pipe limits, the unreadable packed-refs). Guides 13 and 15: five messages not four, REASON and the new line added, the "Put that right" sentence rewritten. Tried in made-up clones with rights dropped (all scratch removed, no process left): the unreadable file, ticket and folder; refs/remotes, refs/remotes/origin, packed-refs; the named pipes (each hang killed at 8 s); giving the right back ends with 0. Not tried: Python 3.14; README's older limit about a packed-refs that lost your branch's line (not this ticket's). docs_check: 83 documents checked, 0 missing paths, 0 stale commands. reference --check: 6 reference pages checked, 0 differ. ticket.py check: 411 tickets, 0 faults. git status --short: empty. check_config: 0 faults. No untrue sentence found in the script's own opening text.
- 2026-12-30, code-reviewer: verdict accept for commit 6cb266a81fa86c0b260622479f1fba5929843c93: Review of the documents of TLS-195 at 6cb266a8: accept. The changed sentences were run in made-up clones with rights dropped and print what the pages say; five exit-3 messages; the Evidence tests 49 OK; docs_check, reference --check and ticket.py check clean; nothing to fix.
- 2026-12-30, orchestrator: The two lines above are the writer's and the documents' reviewer's own (the pass on the branch t/docs-j5: two writers one after the other, one reviewer; 3 agents, 438,088 tokens for both tickets). Merged with its documents as ONE commit, 03882150062182bad32c538302845c922eb803bb: each of its 5 files as at the reviewed tip, and evidence_check.py and tools_check.py byte for byte as at the commit the code's reviewer accepted (8a4fef78).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: Tests on the merged state, in a checkout of its own at 03882150 (20:25:11 to 20:25:56 UTC): `python3 tests/tools_check.py`: 'Ran 144 tests in 44.888s', OK (skipped=4); `python3 tests/evidence_check.py`: 0 changed or missing; before them in the main checkout: reference.py --check 0 differ, the documents' check 83 documents 0/0, the ticket check 0 faults.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 38e9565384a641d023aa56335a3c2c71c2de5402: QA of TLS-195 at 03882150: ready; unreadable stored file, ticket or folder: one line, exit 3 (was traceback, 1); other states print the same lines; no new exit 0; new tests fail on the old script; tools_check 144 OK (4 skipped), Evidence 49 OK with rights dropped; no must-fix.
- 2026-12-30, orchestrator: The line above is QA's own: one of three QA agents that built and reviewed none of the batch, each in a checkout of its own at 38e95653 (the commit its line names is this ticket's merge, which that tip holds). No must-fix and no should-fix. One note, about records and not about the change: the message of the merge commit 03882150 and the claim given to QA say more than the change in two places. A folder of refs that the check may not read already ended the old script with the same one line and exit code 3, so that is no change; and a named pipe among the stored files does not make the check wait (it is reported as missing, exit code 1): the pipes that make it wait are those in `.git`, as the tests' guide says. The commit's message stays as it is (history is not rewritten) and this line corrects it; the slip is the orchestrator's and is counted in the ledger. QA's housekeeping: its own tries left 18 git processes waiting on made-up pipes for a few minutes; it stopped them by process id. Closed on QA's word on the audit's branch; not yet on dev.
- 2026-12-30, the orchestrator: review to complete. QA: ready at 38e95653, no must-fix; reviewer's accept counts for the same files; closed on the audit's branch, not yet on dev
