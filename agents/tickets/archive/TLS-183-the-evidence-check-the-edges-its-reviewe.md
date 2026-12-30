---
id: TLS-183
team: tools
owner_team: engineering
title: The evidence check: the edges its reviewers left open
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews of TLS-165, TLS-141 and TLS-182
evidence: the two reviews of TLS-165 (its Log, Dec 30, commits 53da69d6 and 6cd4320f): each case tried by a reviewer in a made-up clone, on the old script and on the new one
depends_on: TLS-165
paths: tests/evidence_check.py, tests/tools_check.py, tests/README.md
assignee: coder-90
reviewer: code-reviewer
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py
tokens: 0
---

## What
TLS-165 made the evidence check say "not run" for a `dev` it cannot read. Its reviewers tried more damaged
clones than the ticket named and left these as they are:
- A file of `dev` that the check has to read and whose blob is missing ends in a traceback with exit code 1.
  It fails closed, but it is no line a person can act on.
- A named pipe where the ref's file should be makes the check hang, before the change as after it.
- A loose branch `origin/dev/x`, which leaves a folder in the ref's place, gets "not run" with the advice
  `Delete the ref`; the same branch in `packed-refs` passes. The advice does not fit a folder.
- The advice of the "not run" line, `git fetch origin`, creates no `origin/dev` in a clone made with one branch
  only. `git fetch origin dev:refs/remotes/origin/dev` does, in such a clone and in an ordinary one (tried by
  the orchestrator in made-up repositories, git 2.43).
- A line of `packed-refs` damaged into another valid name still reads as no `origin/dev`. No rule can tell that
  line from another branch's; the script's comment says so and its opening text and the README row do not.

## Expected outcome
Every damaged clone a reviewer made ends in one line and an exit code a person can act on, within seconds, and
the advice in that line works in the clone it is given in. What the check cannot see is said where a person reads
what the check does.

## Proposed change
- A missing blob of `dev` is "not run" (exit code 3) with a line that names the file.
- What stands in the ref's place is looked at without being opened, so a named pipe, a socket or a device is one
  more thing that "cannot be read as a commit".
- The advice names the command that creates the ref in every clone, and for a folder says what to remove.
- The opening text and the README row name the damage that is not detected.
- Nothing that fails today passes afterwards, and nothing that says "not run" today passes.

## Accepted when
- A test in a made-up clone for each of the first four points, failing without the change (the pipe's test has a
  time limit of its own); the existing tests pass unchanged.
- `python3 tests/evidence_check.py` prints on the repository what it prints today.

## Decided
2026-12-30: complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as 3fe0cc80, and found ready by QA on the merged state 0f5d5bf5


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-u.md.
- 2026-12-30, orchestrator: proposed to approved. a fix of the evidence check's own edges and of the advice in its lines, found by the two reviewers of TLS-165 and tried by them in made-up clones; it adds no rule and loosens none (nothing that fails or says 'not run' today may pass afterwards); no decision about the game, the story or paid work; approved under CLAUDE.md (bug fixes and tool fixes are built without asking) and told to the owner in the questions page, point 26; its paths name no frozen surface; it waits for TLS-165 and for the other tickets of tests/tools_check.py, one after the other
- 2026-12-30, orchestrator: From the last round of TLS-165 (coder-79, `20740309`): the fourth point of this ticket (the advice of the 'not run' line) is built there, with a test that runs the printed command in a clone of one branch; if that round is accepted, this ticket's builder leaves the point out. One thing more for this ticket, the coder's remark: in a clone of one branch a later plain `git fetch` does not refresh `origin/dev`, so the comparison goes stale unless the command is run again; the README row or the line may say so. Also from that round: the 'not run' advice is tested with a damaged loose ref only, not with a damaged line of `packed-refs`.
- 2026-12-30, orchestrator: From the last review of TLS-165 (at `20740309`): (1) for a damaged line of `packed-refs` the advice 'Delete the ref' cannot be followed with git: `git update-ref -d` ends with 0 and leaves the line, and the advised fetch then fails with 'packed refname is dangerous' until the line is taken out by hand; the line of advice should say so for that case. (2) The advised command has no leading `+`, so by git's rules it would refuse a rewritten `dev` (not tried; `dev` cannot be rewritten on GitHub since the branch rules of Dec 30).
- 2026-12-30, orchestrator: One more for this ticket, from the documents' reviewer of TLS-165 (Dec 30): the script's advice 'Delete the ref' does not work when the bad ref is a line of packed-refs. In a made-up clone `git update-ref -d` ended with 0, the advised fetch then ended with 128 ('packed refname is dangerous'), and it worked after the line was taken out of packed-refs by hand. The guides 13 and 15 quote the script's line as it is, so they change with it.
- 2026-12-30, orchestrator: From QA of TLS-165 (Dec 30, at `0a81a9fc`), three points more: (1) in a clone made with one branch only, `git fetch --refetch origin` ends 0 and the check still says 'not run', because that fetch does not bring `dev`; the line that offers it also offers 'Clone again'. (2) 'Delete the ref': `git update-ref -d` refuses a broken loose ref ('reference broken'), and without deleting the file the advised fetch fails ('did not send all necessary objects'); a person deletes the file by hand. Say so in the line. (3) A tag of the name origin/dev (the ticket asked for it), and a broken tag or a broken branch of that name, now end 0 where the old script failed; the gate judges each such run failed because the pass words are missing, but GitHub's check reads the exit code alone. Decide here whether a run that was not compared with `dev` may end 0 at all when the caller is a check, and say it in the script's opening text.
- 2026-12-30, orchestrator: The orchestrator's ruling before the build, on point (3) of the line above: no exit code changes. A clone without `refs/remotes/origin/dev` ends 0 without the count, as TLS-165 decided, as the opening text says and as the gate already refuses to count; a tag or a branch that is only named like it is not that ref, broken or not. The opening text gains one sentence for a caller that reads the exit code alone (the checks on GitHub run the script after a full-depth checkout, which brings the ref): such a caller is told to read the last line's count, as the gate does. The fourth point of 'What' is built already (TLS-165's last round); this ticket's builder leaves it out and builds the first three, the fifth, and the advice for the three cases the notes name (a bad line of packed-refs, a broken loose ref that `git update-ref -d` refuses, and the tree message's fetch in a clone of one branch).
- 2026-12-30, orchestrator: assignee set to 'coder-90' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-90: TLS-183 (coder-90, 439cedbf): a blob the check cannot read is "not run" (3); a pipe, socket or device in the ref's or packed-refs' place no longer hangs it; each advice names what to remove and a fetch that works; opening text extended. tools_check 120 OK, evidence_check unchanged on the repository, docs_check and reference OK; orchestrator tests not run; documents to the writer.
- 2026-12-30, code-reviewer: verdict accept for commit 439cedbf9912fee35ac664063474c3cc89b20f6e: Review of TLS-183 at 439cedbf: accept. Old against new in made-up clones: the lost blob and the pipe now end in 'not run' within seconds and the advice mends each clone tried; tools_check 120 OK; six deliberate breaks each failed their test. Left for the merge: the tests/README.md row (undetected damage, lost blob). Notes: a symref leading to a pipe still hangs; a lost HEAD tree still ends in a traceback.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-90, `439cedbf`) and its reviewer's own (accept: old script against new in made-up clones of one branch; nothing that failed or said 'not run' before ends 0 with the count now; the whole output on the repository is identical; no existing test removed or weakened; six deliberate breaks each failed their test). Seven older tests had their expected advice line changed, because the advice itself changed (the old one could not be followed: `git update-ref -d` fails on such a ref); each still asserts the exact new line. The reviewer's two notes are decided here and not built: a symbolic ref that leads to a pipe still hangs the check, and a lost tree of HEAD still ends in a traceback with 1. Both are damage made by hand, both were so before, and neither lets a push through (a hang is no pass, and 1 is a failure); the documents name them as limits. For the writer at the merge: the row of the script in tests/README.md (the reviewer's should-fix, which the builder left out without saying so), docs/WORKFLOWS.md's row of the evidence check, and the two guides that quote the script's lines (how-to 13 and 15). tests/evidence_check.py is a check script: a second party's sentence for the guard `check-scripts` is asked of QA.
- 2026-12-30, code-reviewer: verdict fix for commit 601a5e1915864272cba93063ed1efdf1aaa49f80: Review of the documents of TLS-183 at 601a5e1915864272cba93063ed1efdf1aaa49f80: fix. One must-fix: tests/README.md's evidence_check.py row promises 'not run' for a lost tree and limits the traceback to trees origin/dev does not share, but a lost tree shared by HEAD and origin/dev outside the watched places (docs/) ends in a traceback with 1. The other changed sentences that were tried or read held; reference --check, docs_check and ticket.py check clean; tools_check 120 OK.
- 2026-12-30, code-reviewer: verdict accept for commit 2d6a31bc6d6da1f72b806d9d18f9ff5c034e6803: Second look at the documents of TLS-183 at 2d6a31bc6d6da1f72b806d9d18f9ff5c034e6803: accept. The finding on the lost-tree limit is fixed and true in made-up repositories (tests/README.md, docs/WORKFLOWS.md); docs_check, reference --check and ticket.py check pass; one note: the script's opening text still says any tree of DEV's commit is 'not run' (code, not changed).
- 2026-12-30, orchestrator: The two lines above are the own words of the reviewer of this ticket's documents (written by doc-keeper-55 at `601a5e19`, one finding fixed by doc-keeper-56 at `2d6a31bc`; neither built or reviewed the code). Merged on the audit's branch as `3fe0cc80`: the code as reviewed at `439cedbf` and the documents as accepted at `2d6a31bc`, each of the six files the same as at the reviewed tip; before the commit: tools_check 120 tests OK, reference --check 0 differ, docs_check 0 missing, check_config 0 faults, evidence check 0 changed. Decided on the notes: the script's opening text on a lost tree and the 'shallow clone?' line for refs git cannot read are TLS-192 (text only, filed); nothing else is open here.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged with its documents as 3fe0cc80; QA follows in a checkout of its own
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 3fe0cc8080d9b967db7ef55b5ba30da617fc41d7: QA of TLS-183 at 3fe0cc80: ready; 7 new tests fail on the old script, pipe/socket/device end in 3, nothing failing now passes; should-fix: an unreadable file on disk still tracebacks (1), guides wrongly give 'Put that right' for an unreadable packed-refs.
- 2026-12-30, orchestrator: The line above is QA's own (the agent qa-d1, which built and reviewed none of the batch, in a checkout of its own at `0f5d5bf5`): every claimed result was reproduced, the new tests fail on the old code, and nothing that was refused before passes now. Two should-fix findings go to TLS-195, approved: a stored file on disk that may not be read still ends in a traceback with 1 (as before the change; it fails closed) while the texts say `not run`, and guides 13 and 15 name the wrong line for a `packed-refs` that may not be read. QA's two notes: a `packed-refs` linked to a device now ends with 3 where it ended with 1 or 0, never a pass; a pipe in place of a compared loose object or of `.git/HEAD` still hangs the check (TLS-195 names it). QA's checkout was at `0f5d5bf5`, where this ticket's script also holds TLS-192's opening text (the same code by its syntax tree, which QA compared itself); its verdict is stored for this ticket's own commit, as its line says.
- 2026-12-30, orchestrator: review to complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as 3fe0cc80, and found ready by QA on the merged state 0f5d5bf5
