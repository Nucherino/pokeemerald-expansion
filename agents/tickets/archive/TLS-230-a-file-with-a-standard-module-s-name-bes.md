---
id: TLS-230
team: tools
owner_team: engineering
title: A file with a standard module's name beside a script the build runs is a fault of the settings check
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews of TLS-180 and TLS-215 (Dec 30, 21:35 UTC)
evidence: the code review of TLS-215 at `d0806baf` (Dec 30), its note: a new module such as `app/dev_scripts/struct.py` would be loaded by the build, because Python puts a script's own folder first, and is under no guard; the build's scripts import only standard modules (read by the builder and the reviewer); `agents/orchestrator/check_config.py` already faults a tracked Python file outside `app/` that has a standard module's name (TLS-196); the owner's O40: the guard names the scripts the build runs, and ordinary game work asks no second party's word
depends_on: TLS-212
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, docs/WORKFLOWS.md, agents/README.md, agents/orchestrator/README.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/ops/reference/teams.md
assignee: coder-215
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_check_config test_routing; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
A script that the build runs loads its modules from its own folder first. All of them load only standard
modules today, so the one way to make the build run other code without touching a guarded file is a new file
beside such a script that has a standard module's name. The settings check looks for such names only outside
`app/`.

## Expected outcome
The settings check faults a tracked file with a standard module's name in a folder of a script the build
runs. No guard changes and no file of the game is changed: ordinary game work asks no more than today.

## Proposed change
The check that reads the names of the tracked Python files also reads the folders of the scripts the build
runs (found from the make files as the test of TLS-215 finds them, or named in a short list that a test holds
against that finding). It reads names only.

## Accepted when
- Tests in made-up repositories: `struct.py` beside a build script is a fault; an ordinary new script there is
  none; the repository as it is: every line ends "0 faults".
- Old script against new: every older fault is still named.

## Decided
2026-12-31: complete. QA's ready and a reviewer's look at 7f5a8d94 (Dec 31); nothing must be fixed.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-as.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-31, orchestrator: assignee set to 'coder-215' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. one builder (coder-215) in a worktree of its own; no ticket that is being built shares a path with it
- 2026-12-31, coder-215: TLS-230 built (6e4a4acd): the settings check faults a standard module's name directly in a folder of app/ where the build runs a script (BUILD_FOLDERS, held by a test against the make files); unit tests, check_config, tools, docs, evidence, reference and ticket checks pass; new tests fail on BASE; open: the gate asks no config check for app/json.py or the four tool folders.
- 2026-12-31, code-reviewer: verdict accept for commit 6e4a4acd1aaac7638be40f422356232c75c0926d: Review of TLS-230 at 6e4a4acd: accept; the listed checks pass, no old fault is lost over 82 made-up cases, the tests fail without the change; at the merge, update the five document places that still describe or quote the rule as outside app/ only.
- 2026-12-31, orchestrator: The two lines above are the agents' own (two agents, 209,512 tokens by the workflow's own count; no fix round). Not merged yet: the rule's printed line changes, and five places describe or quote it: docs/WORKFLOWS.md (held by TLS-218's documents now), agents/README.md, agents/orchestrator/README.md, and two pages of DOC-018 (docs/learn/explanation/1-who-may-start-and-decide.md and docs/ops/reference/teams.md quote the line word for word). So this ticket waits until TLS-218 and DOC-018 are in review; then its paths gain the five documents (it is under no recorded yes), one writer writes them on a branch that holds this code, a reviewer reads them, and code and documents are merged as one commit. The reviewer's two notes: (1) the entry `app` of the folder list guards against nothing today (the one script there is a shell script), but follows the ticket's words: it stays; (2) the gate's table asks no `config` check for a new app/json.py or for a tool Makefile that starts a script in a new folder, so such a fault shows only at the next run of the settings check or of the orchestrator's tests: a change of the guarded table, not this ticket's: a proposed follow-up ticket.
- 2026-12-31, orchestrator: paths set to 'agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, docs/WORKFLOWS.md, agents/README.md, agents/orchestrator/README.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/ops/reference/teams.md' (it was 'agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py').
- 2026-12-31, doc-keeper-222: the five document places of TLS-230 written (81a02042..dd6012a7); quoted blocks match the run (script count 206); docs, reference, config and sets checks pass; open: the next row of the WORKFLOWS checks table still names only files outside app/.
- 2026-12-31, code-reviewer: verdict accept for commit dd6012a7bfbbbc4ad4f7a63aeec776417069aed6: Review of TLS-230 at dd6012a7: accept; the five places match the script and its run, checks pass, only the five documents changed; for the merge: the next row of WORKFLOWS' table still names only files outside app/.
- 2026-12-31, orchestrator: The two lines above are the agents' own: the writer of this ticket's five document places (doc-keeper-222) and a reviewer that wrote none of it, on a branch that holds the code as its reviewer accepted it at 6e4a4acd (the two files compared: the same). The reviewer's note, a sixth place in docs/WORKFLOWS.md (the row that begins 'anything but a document in `app/dev_scripts/`': true, but it names only the files outside app/), is not written after the accept: it is passed on to TLS-252, which changes that very row. The quoted blocks' second line now says 206 scripts, as the run prints it today; the number moves with every new script, so the blocks are read against the run once more at the audit's last candidate. Merged next as one commit, code and documents.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. merged as one commit, 8956f803: the two code files and the five documents are the same as at dd6012a7, the commit the reviewer of the documents accepted (the code as accepted at 6e4a4acd)
- 2026-12-31, orchestrator: Tests on the merged state (8956f803, the orchestrator's machine, Dec 31, 03:19 to 03:20 UTC, beside other agents' work): cd agents/orchestrator/tests && python3 -m unittest test_check_config test_routing: Ran 121 tests in 38.357s, OK; python3 agents/orchestrator/check_config.py: five lines, each 0 faults, the fourth naming the six folders of app/; python3 tests/docs_check.py: 85 documents checked, 0 missing paths, 0 stale commands; python3 agents/orchestrator/reference.py --check: 6 reference pages checked, 0 differ; the ticket tool's check: 456 tickets, 0 faults; the two sets: 0 links into the other set; tests/evidence_check.py: 0 changed or missing. git diff --stat dd6012a7 8956f803 over the ticket's seven paths: empty.
- 2026-12-31, orchestrator: testing to review. the tests pass on the merged state; QA runs them again in the next batch
- 2026-12-31, code-reviewer: verdict accept for commit 7f5a8d94b389220280b983f45a2e4719b253691e: Look at the later changes under TLS-230's paths at 7f5a8d94: accept; its sentences stand, both quoted blocks equal the check's output (208 scripts, five lines 0 faults); test_check_config 94 and test_routing 27 tests OK.
- 2026-12-31, qa-release: verdict ready for commit 7f5a8d94b389220280b983f45a2e4719b253691e: QA of TLS-230 at 8956f803: ready; old against new in made-up repositories: stricter only, four new tests fail on the old script, 0 faults here, five document places match the code at 7f5a8d94.
- 2026-12-31, orchestrator: The lines above are a reviewer's look and QA's own verdict at 7f5a8d94: ready, nothing must be fixed.
- 2026-12-31, orchestrator: review to complete. QA's ready and a reviewer's look at 7f5a8d94 (Dec 31); nothing must be fixed.
- 2026-12-31, orchestrator: The owner's answer of Dec 31, 12:26 UTC, on this ticket and one other, which the orchestrator had approved and landed although the owner's rule says to ask first: Heavily recommended: they stay. Both were built, reviewed and tested by three different agents, and all 19 checks passed with them. [The option the owner chose, as it was put to them on Dec 31; answered at 12:26 UTC.]
