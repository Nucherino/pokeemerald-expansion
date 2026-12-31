# Verify a round's evidence

Check that the stored evidence of a round is whole, with two scripts that write nothing. The example is round 4
(`r4`). What a round's files are and what a manifest counts: [`WORKFLOWS.md`](../../WORKFLOWS.md), "A round's
evidence".

## Preconditions

- You are at the repository's root, with `python3` and `git`. Anyone may run these commands.
- The audit's commit, which the evidence check compares with, is in your clone:

```
git cat-file -t 68370714
```

```
commit
```

- `origin/dev` has been fetched. The check compares with it too, as last fetched. This prints its commit's id,
  which is different for you:

```
git rev-parse --verify origin/dev
```

```
d5928b5788ae962e58021f9ac197312bcee04335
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

(Shortened at `...`: the end of one long line, and three `GAP` lines.)

**Exit code 1 is the right answer for `r4`.** Nothing is missing, but no file records which commit and ROM the
games ran on. Do not fill those facts in. An empty `missing` list is not a pass.

| Exit code of `--check` | Meaning |
|---|---|
| 0 | complete and shown comparable |
| 1 | one of the two is not so; the lines say which |
| 2 | `refused:`, nothing was judged |

Command 2:

```
compared with the audit's commit 68370714b7 and with origin/dev as last fetched, d5928b5788
4135 stored files and 251 closed tickets against 68370714b7, 4191 stored files and 274 closed tickets against origin/dev d5928b5788, 1 later records: 0 changed or missing
0
```

The id of `origin/dev` and the counts against it move with each fetch.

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

**What command 2 does not see.** In the places it watches (the script's first lines), it compares with what the
audit's commit and `origin/dev`, as last fetched, hold. A file that neither holds is not watched, but for those the
script's `PINNED` list names (records written since the audit's commit, kept as they are). What lies outside those
places, such as an open ticket, is not watched either. Round 4's files are held by `origin/dev`:

```
git ls-tree -r --name-only origin/dev -- agents/results/rounds/r4
```

```
agents/results/rounds/r4/interviews.json
agents/results/rounds/r4/manifest.json
agents/results/rounds/r4/round.json
```

To see what your checkout has of its own there, look for changes that are not committed, then for what your
branch holds beyond the fetched `origin/dev` (added, changed or removed; commits of `dev` that are not yet pushed
count too). A moved file shows as `D` and `A`. Where
you have neither, both print nothing.

```
git status --short -- agents/results agents/saved_runs
git diff --no-renames --name-status origin/dev...HEAD -- agents/results agents/saved_runs
```

## If it fails

| You see | Do |
|---|---|
| `MISSING`, `FAILED` or `FAULT` lines, exit 1 | Report the lines as printed. Do not edit `round.json`, a job's record or a result file. `not the file its record names`: a result file here is not the one the job's record names. `is not here as a file, and its record names it`: a result file that the job's record names is not here. `is a link or is reached through one`: a link lies where a result file belongs, or on the way to it |
| `refused:`, exit 2 | Read the reason; check the round's name |
| `changed`, `missing` or another fault, then exit 1 | First see below whether your branch is behind `origin/dev`. If it is not, a stored file differs: [guide 15, verify a frozen surface](15-verify-a-frozen-surface.md) |
| `no origin/dev in this clone: compared with the audit's commit 68370714b7 only` | What was stored after the audit's commit is not watched. With no fault the check still ends with 0, but its last line says that it was not compared with `origin/dev`, and the push gate does not count the run. Run `git fetch origin dev:refs/remotes/origin/dev`, then the check again. Where the last line goes on `after you remove by hand ...`, a packed ref below the name `origin/dev` is in the way of that fetch: remove what the line names first |
| `not run: ...`, exit 3 | **Not run is not a pass.** See below |

A branch that is behind the fetched `origin/dev` lacks what `dev` gained since. The check reports that as missing
or altered. It is not a fault of the stored files. This counts the commits your branch lacks (`0`: not behind):

```
git rev-list --count HEAD..origin/dev
```

```
0
```

If it is not 0, take `origin/dev` into your own branch and run the check again. What it still reports is a fault.

Exit code 3 has five messages. `WHY` stands for the script's reason, `REASON` for the system's, `ID` for the
first ten characters of an object's id, `PATH` for a file of the repository and `XX/REST` for its object's file:

```
not run: the audit's commit 68370714b7 is not in this clone (a shallow clone?). `git fetch --unshallow` brings it.
not run: refs/remotes/origin/dev is there but cannot be read as a commit (WHY). Remove WHAT by hand, in the clone's .git (a worktree uses the main checkout's), then `FETCH`.
not run: refs/remotes/origin/dev names ID, and a tree of that commit is not in this clone or is damaged. Clone again, or try `git fetch --refetch origin dev:refs/remotes/origin/dev` (it brings a missing object, not a damaged one).
not run: PATH on disk cannot be read (REASON), and the check has to compare it. Nothing was compared. Run the check again when the file, and each folder above it, can be read.
not run: git cannot read PATH (blob ID), which the check has to compare: the object is not in this clone or is damaged. Remove the file objects/XX/REST in the clone's .git if it is there, then `git fetch --refetch origin dev:refs/remotes/origin/dev`, or clone again. A fetch does not bring what only this clone had.
```

`WHAT` is what the script says to remove. `FETCH` is `git fetch origin dev:refs/remotes/origin/dev`, with
`--refetch` where the object the ref names is lost.

Where `refs/remotes` in the clone's `.git` may not be entered, the line says `Put that right` in place of
`Remove WHAT`. Where `refs/remotes/origin` may not be entered, it says `Remove ...`, but the file it names cannot
be removed, and the message stays. In both cases, give back the right to enter the folder, then run the check
again. A `packed-refs` that may not be read prints neither: it prints the first message, of a shallow clone, and
the `git fetch --unshallow` that message advises fails in a complete clone. Give back the right to read the file,
then run the check again.

Removing what a line names, and fetching, change the clone's `.git`, which all its worktrees share. Where others
work in the clone, tell the orchestrator first.

An example of `refused:` (there is no round `r9`):

```
python3 agents/orchestrator/aggregate.py r9 --check
```

```
refused: agents/results/rounds/r9/round.json is missing or does not describe the round r9
```

## Blast radius

None from the commands under "Command or action": with `--check`, `aggregate.py` writes nothing, and the evidence
check only reads. A removal by hand, a fetch or a merge under "If it fails" changes your clone and your branch. The
push gate does not run the evidence check: it asks every push for the check's record
([`test-routing.yaml`](../../../agents/config/test-routing.yaml), `always`;
[`pre_push.py`](../../../agents/orchestrator/pre_push.py), `gate`).

## Rollback

The commands under "Command or action" only read: nothing to roll back. The removal by hand, the fetch and the
merge under "If it fails" write to your clone and your branch; this guide defines no rollback for them.

## Escalation

Take a failure to the orchestrator: the command, its exit code, its output, and the commit you are on
(`git rev-parse --short HEAD`). A stored file that differs is not yours to repair.
