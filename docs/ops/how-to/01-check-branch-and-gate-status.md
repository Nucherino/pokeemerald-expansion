# Check a branch's status and its records

Find out what a push of your commit would be asked, what is already recorded and whether the hook is on.
Every command here only reads. The gate's reference is
[`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Which checks for which change".

## Preconditions

- You are at the repository's root.
- `origin/dev` is current (fetch first). The script reads it as your clone last saw it; it does not fetch.
- Your work is committed. `--list` compares commits, so it does not list a change that is not committed.

## Command or action

Outputs below are from Dec 30. `...` marks what was cut. Your ids, numbers and branch differ.

1. The branch and the tree:

```sh
git status --short --branch
```

```text
## t/DOC-013
```

2. How many commits `dev` does not have:

```sh
git log --oneline origin/dev..HEAD | wc -l
```

```text
43
```

3. What the push would be asked: the checks, why each, and the guards.

```sh
python3 agents/orchestrator/pre_push.py --list
```

```text
docs (quick): python3 tests/docs_check.py
    run for every change
    the push changes the table of checks: every check, each as the branch's table has it
...
guard gate: a second party's word (--approve gate): the gate, its hook and this table: ...
    agents/config/test-routing.yaml
    agents/orchestrator/pre_push.py
...
20 of 20 checks for the change from origin/dev to HEAD. The hook is installed in this checkout (...).
```

For a batch that goes to `master`, add `--base origin/master`.

4. Which commit the records are for. Commits that add only records are walked past. This calls the script's
   own function:

```sh
python3 - <<'EOF'
import sys
sys.path.insert(0, "agents/orchestrator")
import pre_push
print(pre_push.covered(pre_push.head()))
EOF
```

```text
dc058b064db5ab59d281d97ddacbb0f251e1b206
```

5. Which commits have records, and the state of each record of one of them:

```sh
ls agents/results/checks/
```

```text
...
239fcb8f1a0c350c03d37a591b7ba6c46de210b4
...
renamed-commits.tsv
```

```sh
python3 - agents/results/checks/239fcb8f1a0c350c03d37a591b7ba6c46de210b4 <<'EOF'
import json, pathlib, sys
for path in sorted(pathlib.Path(sys.argv[1]).glob("*.json")):
    r = json.loads(path.read_text())
    print(path.stem, r["state"], r.get("seconds", "-"), r.get("by", ""))
EOF
```

```text
build skipped - owner
calibration-check passed 47.7
...
unit-tests skipped - owner
```

6. Whether `dev` already holds that commit's records (no output: it does not):

```sh
git ls-tree --name-only origin/dev agents/results/checks/239fcb8f1a0c350c03d37a591b7ba6c46de210b4/
```

```text
agents/results/checks/239fcb8f1a0c350c03d37a591b7ba6c46de210b4/build.json
...
```

7. Whether the hook is installed in this clone:

```sh
git config --get core.hooksPath
```

```text
.githooks
```

`.githooks`, or another spelling of this checkout's own `.githooks` folder (with a `/` after it, or its full
path), means it is installed. Anything else, or nothing, means the script reads it as not installed, also the
full path of another checkout's `.githooks` (git still runs a hook from there). `--list` says which in its last
line, and a run of the checks says so there when it is not.

## Expected result

- `--list` ends with how many checks of the table the change needs, and whether the hook is installed.
- A record's state is `passed`, `failed` or `skipped` (left out, with the name of who decided). Only a
  second party decides that: the owner, `code-reviewer` or `qa-release`, never the one who built the change.
- No file for a check: it did not run. No record is never a pass.
- Records count for one commit. A new commit or a merge commit needs its own.
- A file that says `passed` is not the gate's verdict. The gate judges it again:
  [why a push is refused](12-triage-a-failed-push-gate.md).

## Evidence to inspect

- In a record: `why`, `command`, `exit_code`, `tree_clean`, `rom_sha1`, `judged_on`, `last_lines`. A skip
  has `by` and `why`. A file `guard-NAME.json` is a second party's word and lists its `paths`.
  A `.run-N` before `.json` marks a later record of the same name; the highest number is the newest.
- [`test_pre_push.py`](../../../agents/orchestrator/tests/test_pre_push.py):
  `test_a_checked_change_goes_to_dev_and_an_unchecked_one_does_not` shows the list and the records;
  `test_a_branch_without_a_table_gets_every_check` shows a start the script does not know.

## If it fails

- `refused: ...` (exit code 2): the line names the fault. For a table that is not whole or a file that cannot
  be read, report it; do not edit the table to quiet it.
- `refused: --base ... git knows no commit of this name ...`: fetch, or correct the name.
- `from an unknown start` in the last line: this clone has no `origin/dev`, so every check is listed. Fetch.
- `NOT installed`: see "Set up a machine" in [`docs/WORKFLOWS.md`](../../WORKFLOWS.md). It changes the clone's
  Git configuration, so it is done by whoever sets the clone up.
- A records folder names a commit your clone does not have: `agents/results/checks/renamed-commits.tsv` gives
  old and new ids. The gate does not translate them: it reads only the folder of the id step 4 prints.

## Blast radius

None on the repository. Python may write its cache folder, which Git ignores.

## Rollback

Nothing to roll back.

## Escalation

Tell the orchestrator when `--list` is refused, when a record that `dev` holds says `failed`, or when a clone
without the hook has pushed to `dev` or `master`.
