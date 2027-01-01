# Run the push gate

Run the checks a change needs and keep a record of each. A run writes files, can build the ROM and plays it.
The rules in full: [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Which checks for which change".
The whole path as a picture: [which checks does a push need](../diagrams/1-push-gate.md).

**Who runs it:** whoever brings a change to `dev`. The repository gives that to the orchestrator
([`CLAUDE.md`](../../../CLAUDE.md), "Rules for changes").

## Preconditions

- The change is committed, and `origin/dev` is current: fetch it (`git fetch origin dev`). The script reads
  `dev`'s records as last fetched and fetches nothing.
- **Never rebuild the ROM while a simulation, a story check or a player runs.** `build` is such a rebuild.
  Look first:

```sh
python3 agents/orchestrator/locks.py busy
```

It prints nothing (exit code 0) when nothing plays this checkout's ROM, else one line (exit code 1). Exit code 0
with a `locks.py busy: ...` or `locks.py busy could not look ...` line on the error output is not a clear answer:
do not build, and give the line to the orchestrator.

- The compiler and the emulator are set up ([`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Set up a machine").
- Records that the branch or `dev` holds need no care: a run never writes over one or under its name, and does
  not run a check again whose newest record there is a pass. Where only `dev` holds that pass, the line says so and
  how to bring it (step 3; [status](01-check-branch-and-gate-status.md), step 6, shows what `dev` holds).

## Command or action

### 1. List the checks (reads)

Start with [`--list`](01-check-branch-and-gate-status.md). This shows the least any change is asked:

```sh
python3 agents/orchestrator/pre_push.py --list --base HEAD
```

```text
docs (quick): python3 tests/docs_check.py
    run for every change
...
3 of 20 checks for the change from HEAD to HEAD. The hook is installed in this checkout (...).
```

### 2. Know what it costs (reads)

The command prints each check's tier, whether it needs the built ROM, and the seconds in one stored set of
records (its folder is named for a commit id from before Dec 30's rename):

```sh
python3 - <<'EOF'
import json, sys
sys.path.insert(0, "agents/orchestrator")
import pre_push
folder = "agents/results/checks/6eb092b0315dae1be9f48e2ed2bbeff0f248638b"
for name, check in pre_push.routing()["checks"].items():
    try:
        seconds = json.load(open(f"{folder}/{name}.json")).get("seconds")
    except FileNotFoundError:
        seconds = "no record"
    print(check["tier"], name, "needs-ROM" if check.get("needs_rom") else "-", seconds)
EOF
```

```text
quick docs - 0.2
quick evidence - 2.4
quick tickets - 0.1
quick config - 0.3
quick orchestrator-tests - 57.8
quick game-tables - no record
quick tools - 23.5
quick sets - 0.3
quick sim-tests - 0.6
quick calibration-tests - 1.9
quick calibration-check - 51.1
build build - 1.7
build unit-tests - 558.2
build palettes needs-ROM 5.8
play smoke needs-ROM 62.9
play server needs-ROM 48.8
play play-tools needs-ROM 730.7
play harness needs-ROM 11.4
play double-ko needs-ROM 21.3
play story needs-ROM no record
```

- Minutes, not seconds: `unit-tests` (about 9) and `play-tools` (about 12). `story` is longer still.
- `build` took 1.7 s there. A build that has more to compile takes longer.
- That set holds no `game-tables` record (the check is newer than it) and no `story` record. Two others hold a whole run, 6923.2 s and 8715.7 s:
  `agents/results/checks/1d7ffb0a7139c1b410de439a0654858890f77908/story.json` and
  `agents/results/checks/9c55710bf1c4251050c41b52700d6e03b4554179/story.json`. One part of nine (two types) took
  709.1 s on one machine on Dec 30: `agents/results/audit-dec30/baseline/trial/`.

### 3. Run (writes records)

Every check the change needs, in the order quick, build, play. A check whose committed record is a pass, in the
branch or on `dev`, is not run again (one line says so):

```sh
python3 agents/orchestrator/pre_push.py
```

One check, `NAME` as `--list` prints it:

```sh
python3 agents/orchestrator/pre_push.py --only NAME
```

A check that needs the ROM runs with `--only` where a passing build record for the commit names the ROM that is
here. Else it is refused, and the line says what comes first:

- Neither the branch nor `dev` holds a passing build record: `--only build` builds and records the build.
- The branch holds one: `--only build` only makes the ROM here and writes no record.
- Only `dev` holds one: bring it (below), then run the check again.

A build that gives another ROM than the recorded one is refused: report it. Nothing that plays the ROM runs on
this machine for that commit. Such a check runs on a machine whose build gives the recorded ROM (the one that made
the record does); where there is none, a second party decides whether it is left out (`--skip`).

**Bring a record from `dev`.** `dev` holds the records together with the commit they are for, so take `dev` in,
without a merge commit. Commit your own records first (not one that `dev` holds under its name with other content:
step 4), then:

```sh
git rebase origin/dev
```

With no commit of your own this is a fast-forward. Your commits of records only are put on top of `dev`'s, and
they still count as the commit before them. Where `dev` has moved on with other changes, the next run is for its
newest commit. Git does not go over an uncommitted file that `dev` holds under the same name: such a file is not
committed (step 4); report it, move it out of the repository, then rebase. Do not merge: a merge commit is another
commit, and no record counts for it. Do not copy `dev`'s files into a commit of your own: it stands beside `dev`'s,
and no push can send it.

`--base REF` sets where the change starts (default `origin/dev`; for a batch to `master`, `origin/master`).

### 4. Commit the records, then push

First look at what the run wrote:

```sh
git status --short agents/results/checks
git fetch origin dev
git status --porcelain --untracked-files=all -- agents/results/checks | cut -c4- | while read -r file; do
  git cat-file -e "origin/dev:$file" 2>/dev/null && ! git show "origin/dev:$file" | cmp -s - "$file" &&
    echo "dev holds another: $file"
done
```

It must show new files only (lines starting `??`), and the loop must print no `dev holds another:` line: `dev` may
hold a new file's name with other content, which `git status` does not show. A changed file (`M`) is a committed
record written over, which the gate itself never does. If `origin/dev` holds a changed file, do not commit it: report
it to the orchestrator.
A changed record that has not reached `dev` may be committed again once you know what wrote it, and that it was
not edited by hand; otherwise give it to the orchestrator.

A `dev holds another:` line names a new file that `dev` holds under the same name with other content (written
before you fetched `dev`'s): do not commit it, report it to the orchestrator.

Then commit the folder `agents/results/checks/<commit>/` in a commit that adds only records. It still counts as
the commit before it. Push by fast-forward; the hook judges the push.

### 5. A check in parts

A check with `parts` (today `story`) can be shared over machines. Starting a cloud machine for a part needs the
owner's dated approval ([guide 14](14-escalate-owner-gated-work.md)); the one recorded on Dec 30 (`spending` in
[`resources.yaml`](../../../agents/config/resources.yaml)) covers script-only check jobs, on ten slots at once.
It does not replace a job's own yes: every queue entry that runs off this machine also needs the owner's dated yes
in the entry itself (one yes can serve many script-only check jobs).

```sh
python3 agents/orchestrator/pre_push.py --without story
python3 agents/orchestrator/pre_push.py --only story --part K/N
```

- `--without story` runs every other needed check. Then run each `K` from 1 to `N`. As in step 3, a check or a
  part whose committed record is a pass, in the branch or on `dev`, is not run again.
- One `N` for all parts of a commit, and the same `--base` in every run.
- A part runs only where this commit's build record names the ROM that is there.
- Copy the part files of all machines into one plain commit. A merge is a commit of its own.
- A set counts only when the branch's own table already names the same parts. Look:

```sh
git show origin/dev:agents/config/test-routing.yaml | grep -c '^    parts:'
```

```text
1
```

`1`: `dev`'s table names the parts of one check, so a set of the same parts counts for a push to `dev`. With `0`
it would not: the push would need the whole `story` check once.

On Dec 30 the story check ran in five parts on five check machines. How, and what has not been tried on a real
machine: [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Which checks for which change".

## Expected result

One line per check, then a count. From a throwaway repository with made-up checks, where one failed:

```text
lint: passed in 0.0 s
evidence: passed in 0.0 s
units: passed in 0.0 s
play: failed in 0.0 s: exit code 1
3 of 4 checks passed for ce3249f9d2; failed: play. The records are in ...: commit them before the push.
```

Exit code: 0 all passed, 1 a check failed, 2 the script refused to run.

## Evidence to inspect

- `agents/results/checks/<commit>/NAME.json`, or `NAME.part-K-of-N.json` for a part.
- [`test_pre_push.py`](../../../agents/orchestrator/tests/test_pre_push.py):
  `test_a_checked_change_goes_to_dev_and_an_unchecked_one_does_not`,
  `test_a_failed_check_stops_the_run_and_the_push`,
  `test_what_plays_the_rom_counts_only_with_the_rom_that_was_built`,
  `test_a_full_set_of_parts_goes_to_dev`,
  `test_a_part_that_cannot_be_is_refused_before_anything_runs`,
  `test_the_push_that_names_the_parts_needs_the_whole_check`.

## If it fails

| Line | Next |
|---|---|
| `refused: commit first: ...` | commit, then run |
| `refused: NAME is not a check this change needs (...)` | use a name from `--list`, with the same `--base` |
| `refused: NAME plays the ROM: run the build for this commit first ...` | run `--only build`, then the check |
| `refused: NAME plays the ROM: origin/dev holds the passing build record ... bring it from dev ...` | bring the record (step 3), then run the check again |
| `refused: NAME plays the ROM: the build record the branch holds ... names ... and the ROM here is ...` | the ROM here is not the recorded one (it may be left from another commit): `--only build`, which builds this commit here and leaves that record, then the check |
| `refused: the build here gives another ROM ...` | this machine's build of the commit differs from the recorded one (the branch's or `dev`'s, as the line says): nothing that plays the ROM runs here for this commit; report it (step 3 says where such a check runs) |
| `NAME: not run: origin/dev holds its passing record ... This branch does not hold it ...` | bring the record before the push (step 3) |
| `NAME: origin/dev holds FILE, which this branch does not; this record is ... beside it` | `dev`'s record of that name is another run (a failure or a skip). The new record is the newer one; commit it, then bring `dev`'s too (step 3), so the branch holds both |
| `NAME: not run (a check of the tier ... failed); no record` | settle the failure in the earlier tier |
| `lock-timeout` or `timed-out` | [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks" |
| in `build.json`: `no build now: ...`, from `locks.py` | wait for what it names; do not stop another's job |

The script does not keep a check's whole output. For a `failed` check, copy its record file out of the
repository before you run it again: the new run writes over it unless `HEAD` or `dev` (as last fetched) holds it.
Then see [a refused push](12-triage-a-failed-push-gate.md), or
[a changed check script](16-investigate-a-check-script-change.md) when you think the check is wrong.

## Blast radius

- Records in this checkout. `build` writes this checkout's ROM.
- Checks that play the ROM start emulators, take the machine's locks and load its cores.
- Nothing is pushed.

## Rollback

No rollback is defined. The script removes no record. A check whose newest record that `HEAD` or `dev` (as last
fetched) holds is a pass the gate would count is not run again (step 3 names the one exception, the build that is
run again to make the ROM here). A newer failure or skip that `dev` holds is the newest, so the check runs. Any other
later run of the same check for the same commit writes beside a record that `HEAD` or `dev` holds
(`NAME.run-2.json`), and over the newest one when it is only in the folder.

## Escalation

Tell the orchestrator when a check cannot run on this machine. Leaving a check out is a second party's decision
(`second_parties` in [`test-routing.yaml`](../../../agents/config/test-routing.yaml): the owner,
`code-reviewer`, `qa-release`), never the builder's.
