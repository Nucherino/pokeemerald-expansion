# The orchestrator, the audit of Dec 31: the last follow-ups, from the reviews of TLS-218, TLS-219 and TLS-230, the writers and reviewers of DOC-018, and the audit's own way of working

## The evidence check after the audit: the audit's five lines go, and a file that may differ is still a file
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: `tests/evidence_check.py`, `ALLOWED` (read Dec 31): five files of `agents/results/audit-dec30/` (ledger.md, plan.md, registry.md, risks.md, baseline/tests.md) may differ "while the audit of Dec 30 is still writing" them, and the comment above them says "These lines go when that audit ends"; the audit ends with its last landing. The review of TLS-219 (Dec 31; its Log): the kind "differs" lets a file be deleted or replaced by a link without a line, where "grows" does not (the builder: "a deleted brief would not be flagged"; the reviewer tried a deleted and a linked `agents/sim/calibration/MACHINE.md` in a made-up repository)
paths: tests/evidence_check.py, tests/tools_check.py, tests/README.md
tests: python3 tests/tools_check.py Evidence; python3 tests/tools_check.py; python3 tests/evidence_check.py

### What
The evidence check holds stored files to their bytes. Two things in its list of exceptions are now out of
date or wider than meant. The audit's five records were allowed to change while the audit wrote them; after
its last landing they are stored results like any other. And a file whose kind is "differs" may also vanish
or become a link, which no exception was written to allow.

### Expected outcome
After the audit's last landing its five records are held to their bytes like every stored result. A file
that may differ must still be there as a plain file: a deleted one, or a link in its place, is named.

### Proposed change
`tests/evidence_check.py`: the five lines of the audit leave `ALLOWED` (first make sure that `dev` holds the
audit's last versions, so that the check has something to hold them to); the kind "differs" keeps meaning
"other bytes" and no longer covers a missing file or a link. The tests of the class Evidence in
`tests/tools_check.py` that hold the list (written by TLS-219) follow, each as strict as before, and gain a
deleted and a linked file. One sentence of the tests guide if its row names the list.

### Accepted when
- On a made-up repository as the class Evidence builds one: a changed audit record is named; a deleted and a
  linked file of kind "differs" are named; a changed `agents/sim/calibration/MACHINE.md` is still no fault.
- The new tests fail on the script before; no older test is removed or weakened.
- On the repository after the audit's last landing: `0 changed or missing`.
- A second party's word is recorded for the guard over check scripts at the push.

## The guard over paid work: what the players' starters load beyond the files it names
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: yes
evidence: the review of TLS-218 (Dec 31; its Log) and the review of DOC-018's last corrections (Dec 31; its Log): `agents/players/interview.py`, lines 25 and 26, puts `agents/mcp` on the module path and imports `play.common` (so `agents/mcp/play/common.py` and `agents/mcp/play/__init__.py` run in a guarded starter), and no guard of `agents/config/test-routing.yaml` names either (the reviewers asked the gate's own pattern function: an empty list for both); a new package `agents/players/backup/__init__.py` would be loaded in place of the guarded `backup.py` and asks no guard either. The owner named exactly four files for this guard on Dec 30 (the ledger of the audit, section 4, rows O52 and O67), so widening it is the owner's
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md, docs/WORKFLOWS.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check

### What
The push gate asks a second party's word when a file changes that decides whether paid work may start, or
that starts it. Since TLS-218 it names fourteen files. Two things a guarded starter loads are still outside:
the shared names and tables of the play tools, which the interviewer imports directly, and a folder that
could take the place of the backup script. Both sets of documents say so openly since DOC-018.

### Expected outcome
The owner decides whether the guard grows again, and how far: the two named files, the whole folder of the
play tools that a starter imports, or nothing (the limit stays written where it is).

### Proposed change
If the owner says yes: the guard `approvals` gains the lines the owner chose, the test that holds the list
follows, the generated page is written again by its script, and the commands document's list and the two
sets' sentences on what the guard does not name are corrected in the same commit (their writers are told).

### Accepted when
- The owner's choice is recorded on this ticket with its date.
- The test that holds the guard's list fails on the table before and passes after; old against new over all
  tracked paths: only the chosen paths gain the guard, no check is lost.
- A second party's word is recorded for the guards `gate` and `approvals` at the push.

## The gate asks the settings check when a file appears beside a script the build runs
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the build and the review of TLS-230 (Dec 31; its Log): since TLS-230 `agents/orchestrator/check_config.py` faults a file with the name of a module of Python's standard library in six folders of `app/` where the build runs a script, but the gate's table does not ask the check `config` for such a path (the reviewer: `needs('app/json.py')` has no `config`; `needs('app/tools/misc/Makefile')` is build, docs, evidence, smoke, story, tickets, unit-tests), so a push that adds such a file is not asked for the check that would name it; a build script started from a new folder through a tool's make file is caught by the list test only at its next run
depends_on: TLS-230
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md, docs/WORKFLOWS.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_check_config test_reference; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/check_config.py

### What
TLS-230 taught the settings check to fault a file that would shadow a standard module beside a script of the
build. The gate decides from a change's paths which checks a push needs, and for those folders it does not
ask for the settings check. So the fault exists, but a push that brings it is not asked to run it.

### Expected outcome
A push that adds or changes a Python file in one of the build's script folders, or a tool's make file, is
asked for the settings check (and the orchestrator's tests where the list test lives).

### Proposed change
`agents/config/test-routing.yaml`: the check `config` (and `orchestrator-tests` for the make files) also
names those paths; a test in `test_routing.py` holds them against the folders `check_config.py` lists; the
generated page follows; one row of the commands document's table "Which checks for which change".

### Accepted when
- `needs('app/json.py')` and `needs('app/tools/misc/Makefile')` hold `config`; no path loses a check (old
  against new over all tracked paths).
- The new test fails on the table before and passes after.
- A second party's word is recorded for the guard `gate` at the push.

## The push gate looks at the records `dev` holds, not only at those of the checkout
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 2
needs_owner: no
evidence: two writers and a reviewer of DOC-018 (Dec 31; its Log; guide 10 of the operations set now states the limit as a rule): in `agents/orchestrator/pre_push.py`, `write_record` never writes over a record that HEAD holds but does not look at `origin/dev`, so a checkout that lacks dev's record commit writes a new record under the same name as dev's; `run` raises "run the build for this commit first (--only build)" also when only `dev` holds the commit's build record, where a build here can give another ROM than that record names; `passed_before` and `held()` look at HEAD alone. Read from the code by each of them, not tried with a push
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, docs/ops/how-to/10-run-the-push-gate.md, docs/ops/how-to/12-triage-a-failed-push-gate.md, docs/WORKFLOWS.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_pre_push test_routing; python3 agents/orchestrator/pre_push.py --list

### What
A check's record is a file in the commit it speaks of. The gate protects the records its own checkout
holds. Records that only `dev` holds (a landing's records, when the working branch was not brought up to
date) are invisible to it: a second run writes a second record under the same name, and its advice to build
first is wrong where `dev` already holds the build's record. Today a guide tells the reader what to do by
hand, and one case has no defined way at all.

### Expected outcome
Where `dev` holds a record for the commit, the gate says so and does not write another under its name; its
advice names the case (bring the record from `dev`) and no longer tells the reader to build. The case guide
10 calls "no way is defined" gets a defined way.

### Proposed change
`agents/orchestrator/pre_push.py`: `write_record`, `passed_before` and `run` also read the records of
`refs/remotes/origin/dev` for the commit (as last fetched; no fetch by the script), with tests in a made-up
repository for each case. Guides 10 and 12 and the commands document replace the rule for the reader by what
the script now does.

### Accepted when
- In a made-up repository: with a record only on `dev`, a second run writes none under the same name and
  prints where the record is; with a build record only on `dev`, the refusal names that case.
- The new tests fail on the script before; every older test passes unchanged.
- A second party's word is recorded for the guard `gate` at the push.

## The documents check with `--since`: a file name without a dot, and a path part too long for the disk
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: read and tried by the orchestrator (Dec 31) after notes of the reviews of the `--since` listing: in `tests/docs_check.py`, `since()` builds its table of bare file names only from names that hold a dot (`"." in short`), so a unique name without one (a script without an ending, a make file) is not followed; `look()` asks `(ROOT / name).exists()` for each word in backticks, and that call raises `[Errno 36] File name too long` for a path part over 255 characters (tried on this machine with Python 3.13: the call alone, not the whole check), which nothing catches. Neither was seen on a tracked document
paths: tests/docs_check.py, tests/tools_check.py
tests: python3 tests/tools_check.py DocumentsSince; python3 tests/tools_check.py; python3 tests/docs_check.py

### What
The documents check can list what a change since a commit left stale. Two narrow inputs are read wrongly:
a file known by a name without a dot is never matched, and an over-long path part stops the check with
Python's own error. Neither is a fault of today's documents.

### Expected outcome
A unique tracked file name is followed with or without a dot. An over-long path part is one line that names
the document, and the check goes on.

### Proposed change
`tests/docs_check.py`: the name matcher takes unique tracked names without a dot (never a common word: only
names that are a tracked file's whole name and appear in backticks); the path test catches the system's
"name too long" error. Two tests in the class DocumentsSince.

### Accepted when
- The two new tests fail on the script before and pass after; on the repository: 0 missing paths, 0 stale
  commands, and no new line for a common word.
- A second party's word is recorded for the guard over check scripts at the push.

## The worktree script refuses an id that is no ticket being built
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: a writer of DOC-018 (Dec 31; its Log), who read `agents/teams/worktree.sh` whole: `ID=$1` is never checked against a ticket, so a mistyped id makes a folder and a branch; the script's opening text gives a removal only "When the branch is merged". In the audit the orchestrator made the worktrees for documents branches and for QA's checkouts by hand with git, because the script takes a ticket's id alone
paths: agents/teams/worktree.sh, tests/tools_check.py, agents/teams/README.md, docs/ops/how-to/04-assign-a-builder.md
tests: python3 tests/tools_check.py; bash -n agents/teams/worktree.sh

### What
A builder's worktree is made by a small script from a ticket's id. The script takes any word: a typing
mistake leaves a folder and a branch that belong to no ticket. It also knows only one kind of worktree,
where the audit needed three (a builder's, a documents branch, a checkout for QA).

### Expected outcome
The script makes a worktree only for a ticket that the ticket tool knows and that is being built, says what
it did not do otherwise, and can make the other two kinds by a named option.

### Proposed change
`agents/teams/worktree.sh`: read the ticket's state with the ticket tool (reading only); refuse an unknown
id or a ticket that is not `implementing`; options for a documents branch and for a detached checkout at a
commit. A test in the tools' check with a made-up repository. The teams' guide and guide 04 follow.

### Accepted when
- In a made-up repository: an unknown id and a ticket in `proposed` are refused with a line and leave no
  folder and no branch; a ticket in `implementing` gets its worktree as today.
- The new test fails on the script before.

## The audit's workflow scripts become tools of the repository
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: no
evidence: `agents/results/audit-dec30/tools/README.md` (Dec 31): the scripts the audit ran its tickets with (one ticket from builder to documents, documents in parts and in lanes, QA of a batch with reviewers' looks at later changes, the merge of a ticket as one commit, the comparison of a ticket's files with its reviewer's commit, calls of the ticket tool from a script) are stored there as records, with the session's paths taken out; nothing runs them, no test holds them, and the gate's table names none of them. The owner confirmed this way of working on Dec 30 (the ledger, section 4, rows O71 to O78) and plans rounds of every team next (row O86)
paths: agents/orchestrator/workflows/, agents/orchestrator/tests/test_workflows.py, agents/config/test-routing.yaml, agents/orchestrator/README.md, agents/teams/README.md, docs/WORKFLOWS.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_workflows test_routing; python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py

### What
The audit's orchestrator wrote its own scripts for the steps every ticket goes through, and kept the order
of those steps by hand. A later session that builds many tickets (the rounds the owner plans) would have to
start from the stored copies, find its own paths in them, and learn their order from a guide's paragraph.
What is kept by hand is also what went wrong in the audit: a base commit left as a stand-in, a worktree
not removed, a verdict about an older commit.

### Expected outcome
The scripts live in a folder of the orchestrator's tools, take the session's scratch folder and the
machine's state as arguments, and are held by tests where they are Python. One command runs the steps after
an accept in their fixed order (own lines, merge as one commit, compare the files, the checks on the merged
state, the moves) and stops at the first refusal. The teams' guide names them where it describes a round.

### Proposed change
A folder `agents/orchestrator/workflows/` with the workflow scripts (ticket line, documents in parts and in
lanes, QA of a batch) and the Python helpers (`merge_ticket.py`, `diff_check.py`, `tk.py`, the check of the
two sets of documents) from the stored copies, their paths as arguments; a script `after_accept.py` for the
fixed order after a reviewer's accept; tests for the Python helpers in made-up repositories; the gate's
table gives the folder its checks. No script starts a cloud session, a player or a simulation, and none
writes an approval. The stored copies stay as records.

### Accepted when
- In a made-up repository: `merge_ticket.py` makes one commit that equals the reviewed tip file by file and
  refuses on a changed checkout; `diff_check.py` names a file changed after a reviewer's verdict;
  `after_accept.py` stops at the ticket tool's first refusal and leaves no half-done move.
- The settings check and the documents check pass; the gate's table asks `orchestrator-tests` for the folder.
- The teams' guide and the commands document name the scripts; a reviewer follows the guide's steps once
  with a made-up ticket.
