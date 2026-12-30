# 13. Verify a round's evidence

Check that the stored evidence of a round is whole, with two scripts that write nothing. The example is round 4
(`r4`). What a round's files are and what a manifest counts: [`WORKFLOWS.md`](../../WORKFLOWS.md), "A round's
evidence".

## Preconditions

- You are at the repository's root, with `python3` and `git`. Anyone may run these commands.
- The commit the evidence check compares with is in your clone:

```
git cat-file -t 68370714
```

```
commit
```

## Command or action

1. Is the round complete and shown comparable?

```
python3 agents/orchestrator/aggregate.py r4 --check
echo $?
```

2. Are the stored files still what they were?

```
python3 tests/evidence_check.py
echo $?
```

Keep `--check`. Without it, `aggregate.py` writes the round's `manifest.json`, which is a stored result.
`--from-branch` copies files in. Collecting a round is the orchestrator's step.

## Expected result

Command 1, for `r4`:

```
round r4: complete: yes; comparable: unknown
games: 126 of 126 planned found, 0 missing, 0 failed or without their files; 959 interview answers, 2186 pictures
jobs: 0 planned, 0 missing, 0 failed
GAP: no game of the round records its commit, rom_sha1, model, effort, temper, slot, ...
GAP: the round's commit is unknown
...
GAP: not shown comparable: whether every game and job ran on one commit and one ROM is not recorded
1
```

(Shortened at `...`: the end of one long line, and four `GAP` lines.)

**Exit code 1 is the right answer for `r4`.** Nothing is missing, but no file records which commit and ROM the
games ran on. Do not fill those facts in. An empty `missing` list is not a pass.

| Exit code of `--check` | Meaning |
|---|---|
| 0 | complete and shown comparable |
| 1 | one of the two is not so; the lines say which |
| 2 | `refused:`, nothing was judged |

Command 2:

```
4135 stored files and 251 closed tickets against 68370714b7, 1 later records: 0 changed or missing
0
```

The counts change only when the script's compare commit or its lists change.

## Evidence to inspect

- [`round.json`](../../../agents/results/rounds/r4/round.json): what was planned, and what is recorded.
- [`manifest.json`](../../../agents/results/rounds/r4/manifest.json): every game and job. `--check` does not read
  it: it collects again from the stored files. Compare its two verdicts with the first line of command 1:

```
grep -E '"(complete|comparable)"' agents/results/rounds/r4/manifest.json
```

```
 "complete": "yes",
 "comparable": "unknown",
```

- [`rounds.md`](../../../agents/results/rounds.md): the round's row, with what it cost and found.

**What command 2 does not see.** It watches the files that existed at its compare commit, and a few named later
ones. Round 4's folder is newer than that commit: this prints nothing.

```
git ls-tree -r --name-only 68370714 -- agents/results/rounds
```

For newer files, look for changes that are not committed, then for stored files that your own commits changed,
removed, moved or turned into links since your branch left `origin/dev` (as last fetched). A moved file shows as
`D` at its old path. In an unchanged checkout both print nothing.

```
git status --short -- agents/results agents/saved_runs
git diff --no-renames --diff-filter=MDT --name-status origin/dev...HEAD -- agents/results agents/saved_runs
```

## If it fails

| You see | Do |
|---|---|
| `MISSING` or `FAILED` lines, exit 1 | Report the lines as printed. Do not edit `round.json` or a job's record |
| `refused:`, exit 2 | Read the reason; check the round's name |
| `changed`, `missing` or another fault, then exit 1 | A stored file differs: guide 15, verify a frozen surface |
| `not run: ...`, exit 3 | **Not run is not a pass.** The script names the command that fetches the history |

An example of `refused:` (there is no round `r9`):

```
python3 agents/orchestrator/aggregate.py r9 --check
```

```
refused: agents/results/rounds/r9/round.json is missing or does not describe the round r9
```

## Blast radius

None: with `--check`, `aggregate.py` writes nothing, and the evidence check only reads. The push gate also runs
the evidence check on every push ([`test-routing.yaml`](../../../agents/config/test-routing.yaml), `always`).

## Rollback

Nothing to roll back: every command here only reads.

## Escalation

Take a failure to the orchestrator: the command, its exit code, its output, and the commit you are on
(`git rev-parse --short HEAD`). A stored file that differs is not yours to repair.
