# Verify a frozen surface

Show that what the evidence check holds was not changed, and compare the other files that the audit of Dec 30 froze
with its fingerprints. Two lists name these files:

- **Watched by a check:** [`tests/evidence_check.py`](../../../tests/evidence_check.py). Its first lines and its
  lists (`FOLDERS`, `FILES`, `ALLOWED`, `PINNED`) say exactly what. The push gate does not run it: it asks every
  push for the check's record ([`pre_push.py`](../../../agents/orchestrator/pre_push.py), `gate`).
- **Frozen by the audit of Dec 30, for its own length:**
  [the ledger](../../../agents/results/audit-dec30/ledger.md), section 3, with a fingerprint for each surface.

A change made through a generator, a fixture, a script or a build step **is a change of the file.** The commands
here compare bytes, not who wrote them. For example, a players' report run writes the stored tables again, and
generated files under `app/` (rule 3 of [`CLAUDE.md`](../../../CLAUDE.md)) are part of the game's source.

## Preconditions

- You are at the repository's root, with `git`, `python3` and `sha1sum`. Anyone may run these commands.
- The audit's compare commit is in your clone:

```
git cat-file -t 68370714
```

```
commit
```

- `origin/dev` has been fetched. This prints its commit's id, which is different for you:

```
git rev-parse --verify origin/dev
```

```
d5928b5788ae962e58021f9ac197312bcee04335
```

- Nothing is built for this guide. The ROM's row needs a ROM that is already there.

## Command or action

| Surface | Command | Expected value recorded in | The check watches it |
|---|---|---|---|
| Stored results, saved games, calibration data, closed tickets | 1 | the audit's commit and `origin/dev` | yes |
| The game's source, `app/` | 2 | ledger, section 3 | `sim.c`, `monotype_sim.h` only |
| `app/Makefile` | 3 | ledger, section 3 | no |
| The simulator's files | 1 and 3 | ledger, section 3 | yes |
| `.claude/settings.json` | 3 | ledger, section 3 (start) and section 4, O21 (one change) | no |
| The ROM, `app/pokeemerald.gba` | 4 | ledger, section 3; a check's record | no |

1. What the check watches:

```
python3 tests/evidence_check.py
```

2. The game's source: committed differences from the compare commit, then what is not committed.

```
git diff --stat 68370714 HEAD -- app
git status --short -- app
```

3. Fingerprints of single files:

```
sha1sum app/Makefile
sha1sum agents/sim/sim.py agents/sim/real_teams.py
sha1sum .claude/settings.json
git status --short -- agents/sim agents/mcp/saves agents/results agents/saved_runs .claude
```

4. The ROM, only where one is built:

```
sha1sum app/pokeemerald.gba
grep '"rom_sha1"' agents/results/audit-dec30/baseline/checks/build.json
```

## Expected result

Command 1:

```
compared with the audit's commit 68370714b7 and with origin/dev as last fetched, d5928b5788
4135 stored files and 251 closed tickets against 68370714b7, 4191 stored files and 274 closed tickets against origin/dev d5928b5788, 1 later records: 0 changed or missing
```

The id of `origin/dev` and the counts against it move with each fetch.

Command 2: the first line prints the one difference the ledger records; the second prints nothing.

```
 app/Makefile | 12 ++++++++++++
 1 file changed, 12 insertions(+)
```

Command 3: compare each value with the ledger (`.claude/settings.json`: with the value under "Evidence to
inspect"). The hashes are cut short here. The last line prints nothing.

```
52565ff7...  app/Makefile
13716b7e...  agents/sim/sim.py
0cd94ba3...  agents/sim/real_teams.py
b5cd8983...  .claude/settings.json
```

Command 4 needs a build. In a checkout without one, the first line prints:

```
sha1sum: app/pokeemerald.gba: No such file or directory
```

The second prints the ROM that the audit's build check recorded (cut short here):

```
 "rom_sha1": "015f9ed3...",
```

With a built ROM, compare the two. A recorded ROM belongs to the source it was built from: the same field in a
check's record under `agents/results/checks/` is for that record's commit.

## Evidence to inspect

- [The ledger](../../../agents/results/audit-dec30/ledger.md), section 3: the fingerprints, at the start and
  "Now". Section 4 holds the owner's approvals. `.claude/settings.json` changed once, on the owner's yes of Dec 30
  recorded there as O21 (it replaces O4): the two rules of the play line were taken out. The file's sha1 is since
  `b5cd898327a430f1eee888e0da1654409b0027de`, not the start value `fd792a1a...`.
- [The audit's risks](../../../agents/results/audit-dec30/risks.md): what is not held, path by path.
- What the commands do not see:
  - the evidence check does not watch a file that neither the audit's commit nor the fetched `origin/dev` holds
    (beyond `PINNED`);
  - `agents/sim/` as a whole is not frozen by these fingerprints: only the files named above;
  - `git status` does not list files that git ignores.

## If it fails

A value that differs, a listed path, or a line from `git status` that you cannot explain. One case first: a
branch that is behind the fetched `origin/dev` lacks what `dev` gained since, and command 1 reports that as
missing or altered. It is not a fault of the stored files. If `git rev-list --count HEAD..origin/dev` does not
print `0`, take `origin/dev` into your own branch and run command 1 again. For what is left:

1. Stop. Do not restore, rewrite or regenerate the file, and do not edit the check or its lists.
2. Check the ledger for an approved change (section 4) and its "Now" value.
3. Report it as it is, with the command and its output. The orchestrator has a red check put right before
   anything else ([`CLAUDE.md`](../../../CLAUDE.md), rules 1 and 7).

`not run: ...` from command 1 (exit code 3) is not a pass. It has five messages. `WHY` stands for the script's
reason, `REASON` for the system's, `ID` for the first ten characters of an object's id, `PATH` for a file of the
repository and `XX/REST` for its object's file:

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
work in the clone, tell the orchestrator first. A first line `no origin/dev in this clone: ...` means that only the
audit's commit was compared, also with exit 0. With no fault the last line then says so in place of the count, and
the push gate does not count the run: run `git fetch origin dev:refs/remotes/origin/dev`, then command 1 again.
Where the last line goes on `after you remove by hand ...`, a packed ref below the name `origin/dev` is in the way
of that fetch: remove what the line names first.

The repository defines no command that puts a changed frozen file back.

A change that someone wants in a frozen surface goes as a ticket, not as an edit. Whether it needs the owner's yes:
[`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks", the list "What stays closed without the owner's yes",
and [`CLAUDE.md`](../../../CLAUDE.md), "Who decides". If it does:
[guide 14, escalate owner-gated work](14-escalate-owner-gated-work.md).

## Blast radius

None from the commands under "Command or action": each only reads. A removal by hand, a fetch or a merge under "If
it fails" changes your clone and your branch. Building a ROM to get a fingerprint is not part of this guide
([`CLAUDE.md`](../../../CLAUDE.md), rule 2: never rebuild while a simulation, a story check or a player runs).

## Rollback

The commands under "Command or action" only read: nothing to roll back. The removal by hand, the fetch and the
merge under "If it fails" write to your clone and your branch; this guide defines no rollback for them.

## Escalation

To the orchestrator: the surface, the command, its output and the commit (`git rev-parse --short HEAD`). What
needs the owner goes to the owner through the orchestrator.
