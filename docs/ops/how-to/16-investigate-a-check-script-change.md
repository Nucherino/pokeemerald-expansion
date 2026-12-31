# Look into a change to a check's own script

A changed check can pass what it should refuse, and its own pass then says nothing. So the gate guards the files
a check runs from: a push that changes one needs a second party's word for exactly those files. The files that
decide whether a job that costs money may start, the scripts that start its paid sessions, three files that these
load or start (`backup.py` and `keep.sh` in `agents/players/`, and the players' tool server
`agents/mcp/mcp_server.py`) and the queue's file `agents/orchestrator/queue.json` are guarded in the same way
(guard `approvals`).

Two limits of that guard. What the tool server itself imports or starts is not named: a guard covers the files it
names. Nor is `agents/mcp/play/common.py`, which `interview.py` imports itself, or a package, a folder `backup`
beside `backup.py` (there is none today), which Python would load in its place. And every push to `dev` or
`master` that changes the queue's file needs this word, so a landing that used check machines needs it for each
push that records its jobs or their events. Whoever gives it reads the queue's changed lines first: for a landing
they should hold that check's jobs (`gate-part`, script only, no model) and their events, and no job that starts
players or a model.

**A test or a check is never changed only so that it passes.**

## Preconditions

- The change is committed, and `origin/dev` is current.
- You know whether you built it. Whoever built a change never gives the word for it.

## Command or action

### 1. Which guarded files changed (reads)

```sh
python3 agents/orchestrator/pre_push.py --list
```

After the checks, one block per guard (Dec 30, cut with `...`):

```text
...
guard gate: a second party's word (--approve gate): the gate, its hook and this table: ...
    agents/config/test-routing.yaml
    agents/orchestrator/pre_push.py
guard gate-inputs: a second party's word (--approve gate-inputs): what the gate and the build run from: ...
    agents/config/resources.yaml
guard check-scripts: a second party's word (--approve check-scripts): the scripts the checks run: ...
    agents/orchestrator/check_config.py
    agents/tickets/ticket.py
    tests/evidence_check.py
    tests/tools_check.py
...
```

`--list` shows at most 8 paths of a guard, then `and N more`. This prints every one, with the script's own
functions. For `master`, give `origin/master` in place of `origin/dev`.

```sh
python3 - origin/dev <<'EOF'
import sys
sys.path.insert(0, "agents/orchestrator")
import pre_push
base = pre_push.git("rev-parse", sys.argv[1]).stdout.strip()
commit = pre_push.covered(pre_push.head())
guards = pre_push.guarded(base, commit, pre_push.routing(), pre_push.table_at(base))
for name, (paths, _) in guards.items():
    print(name, *paths, sep="\n    ")
EOF
```

```text
gate
    agents/config/test-routing.yaml
    agents/orchestrator/pre_push.py
gate-inputs
    agents/config/resources.yaml
check-scripts
    agents/orchestrator/check_config.py
    agents/tickets/ticket.py
    tests/evidence_check.py
    tests/tools_check.py
test-folders
    agents/orchestrator/tests/lost-slot.json
...
    agents/orchestrator/tests/test_tickets.py
```

Which files show depends on what your branch changed. The guards and their paths are `guards` in
[`test-routing.yaml`](../../../agents/config/test-routing.yaml).
What a guard does not cover: [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Which checks for which change".

### 2. Read the change (reads)

For every path step 1 names:

```sh
git diff --stat origin/dev HEAD -- tests/tools_check.py
```

```text
 tests/tools_check.py | 428 ++++++++...-
 1 file changed, 425 insertions(+), 3 deletions(-)
```

Leave out `--stat` to read it. Ask of each part: does the check now refuse less? Look for a test taken out, a
looser pattern, a new entry in a list of allowed changes (`ALLOWED` in `tests/evidence_check.py`).

### 3. A failing check: broken test or real fault?

Do this before anything is changed.

1. **Keep what is left of the original failure.** The script does not keep the whole output. The record holds
   `why`, `judged_on` and `last_lines` (at most 20), and a later run or `--skip` writes over it unless it is
   committed. Copy the record file out of the repository first, for the ticket's evidence.
2. **Inspect the behaviour separately.** Look at the file or behaviour the check names, without the check.
3. If the behaviour is wrong, it is a real fault: fix the change, not the check.
4. If the check is wrong, its correction has a ticket, an independent review and QA
   ([`agents/teams/README.md`](../../../agents/teams/README.md), "A round"). Only the orchestrator writes
   tickets: give it your finding.

Only the `docs`, `evidence` and `tickets` checks are run again for a look: they only read, and run directly
they write no record. They print what the check says of the files as they are now:

```sh
python3 tests/docs_check.py
python3 tests/evidence_check.py
python3 agents/tickets/ticket.py check
```

```text
67 documents checked, 0 missing paths, 0 stale commands
compared with the audit's commit 68370714b7 and with origin/dev as last fetched, d5928b5788
4135 stored files and 251 closed tickets against 68370714b7, 4191 stored files and 274 closed tickets ...
347 tickets, 0 faults
```

The second script prints two lines. Its count line is cut here; it ends with
`1 later records: 0 changed or missing`. The counts and the commit id of `origin/dev` differ over time.

Do not run another check for a look. A check that plays the ROM starts emulators and takes locks.

### 4. Who gives the word

The second parties are those of the branch's table, not of the pushed one:

```sh
git show origin/dev:agents/config/test-routing.yaml | grep '^second_parties'
```

```text
second_parties: [owner, code-reviewer, qa-release]
```

### 5. The word (writes; a second party only)

First: you are one of those names, you did not build the change, you have read the difference of every path
step 1 prints, and the change is committed. Run it once for each guard `--list` names, unless a word that
counts is already there (the look below):

```sh
python3 agents/orchestrator/pre_push.py --approve NAME --by WHO --why "..." [--base REF]
```

It writes `agents/results/checks/<commit>/guard-NAME.json`: `guard`, `commit`, `state` (`approved`), `by`,
`why`, `paths` and `recorded`. Commit it with the records. The script cannot know who typed `WHO`.

The word is for one commit and the files it names. After another commit (other than one that adds only
records) it is given again. A batch for `master` is asked again, counted from `master`
(`--base origin/master`).

**Before you write, look whether `dev` already holds this commit's word** (step 4 of
[status](01-check-branch-and-gate-status.md) gives `<commit>`):

```sh
git ls-tree --name-only origin/dev agents/results/checks/<commit>/
```

No output means it holds nothing for this commit. The list shows file names only; a word's paths are in the
file:

```sh
git show origin/dev:agents/results/checks/<commit>/guard-NAME.json
```

If the list also names `guard-NAME.run-2.json` or a higher number, read each the same way: any of them may be the
one that counts. If the `paths` of one are the paths this push changes, the word already counts. With other
paths, `--approve` writes a file beside them with the next number (`guard-NAME.run-2.json`, then `run-3` and so
on): the words `HEAD` holds stay, and the gate takes any that names exactly the paths the push changes.

## Expected result

From a throwaway repository:

```text
guard check-scripts: approved for ce3249f9d2 by qa-release, for
    tests/evidence_check.py
The record is agents/results/checks/<commit>/guard-check-scripts.json
```

Once the word is committed, the [gate's answer](12-triage-a-failed-push-gate.md) has no `guard` line. The checks
still need records.

## Evidence to inspect

- Tests in [`test_pre_push.py`](../../../agents/orchestrator/tests/test_pre_push.py):
  `test_a_changed_guarded_script_needs_a_second_partys_word`,
  `test_a_word_by_anyone_else_for_other_paths_or_for_another_commit_does_not_count`,
  `test_a_push_cannot_drop_a_guard_for_itself`,
  `test_the_push_that_brings_the_guards_is_asked_by_them`,
  `test_an_unknown_start_asks_every_guard_and_no_name_hides`.
- The closed ticket
  [TLS-107](../../../agents/tickets/archive/TLS-107-a-change-to-a-check-s-own-script-needs-a.md): why the
  guards exist.

## If it fails

- `refused: a word on guarded files is given with ...`: the name is not a second party's, or the reason is empty.
- `refused: ... touches no path of a guard named NAME ...`: the line says which guards the change asks for.
- `its word is for other paths than the push changes ...`: the word was given against another start than the
  push has (another `--base`, or an older `origin/dev`). The second party reads again and gives it with the
  push's base.
- `... holds no second party's word for <commit> ...` although a word was given: it is for an earlier commit,
  as when a later commit changed a guarded file, or it is not committed.
- `refused: --only, --skip and --approve take the name ...`: `NAME` is empty. `refused: --base ... git knows no
  commit of this name ...`: fetch, or correct the name. Nothing is written in either case.
- `refused: a file's name is not UTF-8 ...`: a changed file has such a name. It needs another one.

## Blast radius

`--approve` writes one file. Once it is committed, the gate lets those files of that commit through.

## Rollback

No rollback is defined for a word: the script has no option to withdraw one. A later `--approve` for the same
guard and commit writes over the file only while it is not committed; a committed word stays. If a word looks
wrong, tell the orchestrator before the push.

## Escalation

- The owner, `code-reviewer` or `qa-release` for the word.
- The orchestrator for the ticket, and for a check you think was weakened.
