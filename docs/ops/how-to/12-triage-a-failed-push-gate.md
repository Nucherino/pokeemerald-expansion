# Find out why the gate refused a push

The hook judges a push to `dev` or `master` and prints one line per problem, starting `no push to <ref>:`.
A refused push sends nothing. Do not go round the gate: no `git push --no-verify`, no record written or edited
by hand. The questions the gate asks, in order, as a picture:
[which checks does a push need](../diagrams/1-push-gate.md).

## Preconditions

- You have the printed lines.
- The commit you pushed is checked out.
- A refusal with no `no push to` line and no traceback is from Git or GitHub, not from this gate
  ([`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "The checks on GitHub").

## Command or action

1. Keep the lines.
2. Ask the gate again without pushing. This only reads:

```sh
python3 agents/orchestrator/pre_push.py --gate "$(git rev-parse origin/dev)" "$(git rev-parse HEAD)" \
    --ref refs/heads/dev
```

For `master`, use `origin/master`, `--ref refs/heads/master` and add `--remote origin`. Give full ids, as the
hook does: given a name such as `HEAD`, the script may look for records under that name.

3. Find each line below. `NAME` is a check's name.

### The push itself

| The line says | Look at | Allowed next |
|---|---|---|
| `<ref> is not deleted from here` | your push command | nothing: the branch stays |
| `not a fast-forward: ...` | fetch; `git log --oneline HEAD..origin/dev` | work from the tip; new records |
| `no push to master: ...` | `master` in the routing table | the owner decides |
| `master takes only what the remote's dev already holds ...` | is it on `dev`? | push to `dev` first |
| the routing table `here is not the one in the pushed commit` | what is checked out | check out that commit |
| `the pushed commit has no ...`, or a fault of the table | the table | report it |

### A record is missing

`NAME: no record for <commit> in the pushed commit ...`

- Look at `agents/results/checks/<commit>/`. A record on disk and not committed does not count: commit it.
- A new commit or a merge commit has no records of its own, even when an older commit passed.
- `dev` may already hold it: `git fetch origin dev`, then
  `git ls-tree --name-only origin/dev agents/results/checks/<commit>/`. If it does, bring it from `dev`
  ([run the push gate](10-run-the-push-gate.md), step 3) instead of running the check.
- Else: [run the check](10-run-the-push-gate.md) with `--only NAME`, commit the record.
- With `; its part records do not count: ...` added: the table (the pushed one or the branch's) names no such
  parts. The whole check is needed.

### A record is there and is not a pass

| After `NAME:` | Look at | Allowed next |
|---|---|---|
| `failed: ...` | `why`, `last_lines` | see below |
| `its record is for another commit or another check` | `commit`, `check` | run the check again |
| `its record cannot be read` | the file | run the check again |
| `its record is of another command ...` | `command`, `kind` | run the check again |
| `its record says passed ...` | the lines it holds | run the check again |
| `it ran on a tree with changes ...` | `git status` | remove the cause, run again |
| `it played a ROM ... does not name ...` | `rom_sha1` here and in `build.json` | `--only build` ([guide 10](10-run-the-push-gate.md), step 3), then run again |
| `this push takes it out of the table or changes what it runs ...` | the table's diff | report it |

- **`failed`**: copy the record first. If the change is at fault, fix it in a new commit and run for that commit.
  If the cause is outside the commit (no emulator, a lock), run `--only NAME` again. If you think the check is at
  fault, see [a changed check script](16-investigate-a-check-script-change.md).
- **Run again** (a check or a part): a record that `HEAD` or `dev` holds stays, and the new one beside it is the
  one the gate reads ([run the push gate](10-run-the-push-gate.md), "Preconditions").
- **`build` rebuilds the ROM.** Never run it while a simulation, a story check or a player runs. Look first:
  [run the push gate](10-run-the-push-gate.md), "Preconditions".
- **The table line** ends by naming a second party's decision, or a table change in another push. Neither is the
  builder's to decide.

### A check was left out

`NAME: left out without the name of a second party (...) and a reason`

The record says `skipped`, and the name is not a second party's or the reason is empty. Only a second party
(the branch's `second_parties`) decides that a check is left out, never the one who built the change. Ask one,
or run the check. Never type someone else's name.

### A guarded file

A line that starts `guard NAME:` says that a second party's word is missing or does not fit this commit and these
files. See [a changed check script](16-investigate-a-check-script-change.md).

### A set of parts

| After `NAME:` | Meaning |
|---|---|
| `... no part of its <n> words has this name` | a part file's name is not one of `K` from 1 to `N` |
| `its part records are of more than one N ...` | the line says: keep those of one `N` |
| `part K/N: no record ...` | that share has not run |
| `part K/N: its record is of another part or of other words ...` | the file is not that share's run |
| `part K/N: a part is not left out by itself ...` | a skip is for the whole check, by a second party |
| `part K/N:` and a line from the table above | as above, for this part |

Next: run the part again with `--only NAME --part K/N` and the same `--base`. A whole record `NAME.json` that
is there is judged alone, also when it failed. Before you take a record file out, ask the orchestrator, and
never take out one that `dev` holds.

## Expected result

The repeated question prints nothing and exits 0 when the gate would let the push through. Else it prints the
lines and exits 1. From a throwaway repository:

```text
no push to refs/heads/dev: play: failed: exit code 1
no push to refs/heads/dev: guard check-scripts: the push changes tests/evidence_check.py and ...
```

## Evidence to inspect

Tests in [`test_pre_push.py`](../../../agents/orchestrator/tests/test_pre_push.py):

- the push itself: `test_the_hook_refuses_what_is_not_a_fast_forward_master_and_a_deletion`,
  `test_master_takes_only_what_dev_already_holds`, `test_the_table_that_is_pushed_is_the_table_that_is_used`;
- records: `test_records_are_for_one_commit`, `test_a_record_by_hand_must_at_least_say_the_right_things`,
  `test_a_check_that_leaves_a_file_in_the_tree`,
  `test_what_plays_the_rom_counts_only_with_the_rom_that_was_built`;
- the table and skips: `test_a_check_taken_out_or_redefined_needs_a_second_partys_word`,
  `test_a_push_does_not_name_its_own_second_party`;
- parts: `test_a_set_of_parts_that_does_not_fit_together`.

## If it fails

- The repeated question passes and the push is still refused: your `origin/dev` is old. The hook asks with the
  remote's commit. Fetch and ask again.
- A traceback, or a line you do not find here: keep the output and give it to the orchestrator. The source of
  every line is [`pre_push.py`](../../../agents/orchestrator/pre_push.py).

## Blast radius

The question reads only. A refused push changes nothing on the remote.

## Rollback

Nothing reached the remote, so there is nothing to roll back there. For records, see
[run the push gate](10-run-the-push-gate.md), "Rollback".

## Escalation

- The orchestrator: a fault of the table, a record that differs from the one `dev` holds under its name, a line
  you cannot explain.
- A second party (the owner, `code-reviewer`, `qa-release`; never the builder): a check to leave out, a word
  on guarded files.
- The owner: a push to `master` that the table does not allow.
