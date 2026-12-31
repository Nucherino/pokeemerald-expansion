# Frozen surfaces

What the audit of Dec 30 and 31 froze for its own length, with each fingerprint as it recorded it at its start.
What needs the owner's yes today: [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks", the list "What
stays closed without the owner's yes", and [`CLAUDE.md`](../../../CLAUDE.md), "Who decides". Changed since the
start: the settings file, once, on the owner's yes O21 (TLS-115); one file of the calibration data,
`agents/sim/calibration/MACHINE.md`, on the owner's yes O65 (TLS-219); and rows added to
`agents/results/rounds.md`, a stored table that may only grow. The record is [the
ledger](../../../agents/results/audit-dec30/ledger.md), section 3; its "Now" column says what was seen since. How
to run the check and what to do with a difference: [guide 15, verify a frozen
surface](../how-to/15-verify-a-frozen-surface.md).

## The surfaces

"No." is the command below that shows the row.

| Surface | Paths | Fingerprint | No. |
|---|---|---|---|
| The ROM | `app/pokeemerald.gba` | sha1 `015f9ed3b7783a2c8a3d083925d49304634591b3` | 4 |
| The game's source | `app/` | against `68370714`: only `app/Makefile`, 12 lines | 2 |
| The build's guard | `app/Makefile` | sha1 `52565ff794848407cf9f7d5c802675a56cf61302` | 3 |
| The simulator | `agents/sim/sim.py` | sha1 `13716b7eae574c12d2c19beb6125a156f7390c7c` | 1, 3 |
| The simulator's teams | `agents/sim/real_teams.py` | sha1 `0cd94ba3b72aea4323a9153fe44907dafe3faecc` | 1, 3 |
| Calibration data | `agents/sim/calibration/` | 0 changed or missing | 1 |
| Saved games | `agents/saved_runs/`, `agents/mcp/saves/` | 0 changed or missing | 1 |
| Stored results | `agents/results/` | 0 changed or missing | 1 |
| The players' settings | `.claude/settings.json` | sha1 `fd792a1a3613a64c48c6dc647adef19f0662d2d9` at the audit's start; sha1 `b5cd898327a430f1eee888e0da1654409b0027de` since O21 (TLS-115) | 3 |

The check of command 1 also watches what the ledger's table does not list:

| Also watched | Paths | Held to | Where it says so |
|---|---|---|---|
| The simulator's harness and its part of the game | `agents/mcp/harness.lua`, `app/src/monotype/sim.c`, `app/include/monotype_sim.h` | the same bytes and mode | `tests/evidence_check.py`, `FILES` |
| Closed tickets | `agents/tickets/archive/` | text after the header, lines only added | its first lines |

Some stored files may grow or differ: the script's `ALLOWED` list names them.

## The commands

Run them at the repository's root. They only read.

**1. What the evidence check watches**

```
python3 tests/evidence_check.py
```

```
compared with the audit's commit 68370714b7 and with origin/dev as last fetched, d5928b5788
4135 stored files and 251 closed tickets against 68370714b7, 4191 stored files and 274 closed tickets against origin/dev d5928b5788, 1 later records: 0 changed or missing
```

The id of `origin/dev` and the counts against it change with each fetch.

**2. The game's source**

```
git diff --stat 68370714 HEAD -- app
git status --short -- app
```

```
 app/Makefile | 12 ++++++++++++
 1 file changed, 12 insertions(+)
```

The second command prints nothing.

**3. Single files**

```
sha1sum app/Makefile agents/sim/sim.py agents/sim/real_teams.py .claude/settings.json
```

```
52565ff794848407cf9f7d5c802675a56cf61302  app/Makefile
13716b7eae574c12d2c19beb6125a156f7390c7c  agents/sim/sim.py
0cd94ba3b72aea4323a9153fe44907dafe3faecc  agents/sim/real_teams.py
b5cd898327a430f1eee888e0da1654409b0027de  .claude/settings.json
```

**4. The ROM**

A built checkout has the ROM at `app/pokeemerald.gba`. Do not build one for this: a rebuild while a simulation,
a story check or a player runs is forbidden ([`CLAUDE.md`](../../../CLAUDE.md), "Rules for changes", 2).

```
sha1sum app/pokeemerald.gba
grep '"rom_sha1"' agents/results/audit-dec30/baseline/checks/build.json
```

In a checkout without a build, the first prints the line below; the second prints the ROM the audit's build
check recorded.

```
sha1sum: app/pokeemerald.gba: No such file or directory
 "rom_sha1": "015f9ed3b7783a2c8a3d083925d49304634591b3",
```

## Before a change

- Whether it needs the owner's yes: [`docs/WORKFLOWS.md`](../../WORKFLOWS.md), "Jobs and locks", the list "What
  stays closed without the owner's yes", and [`CLAUDE.md`](../../../CLAUDE.md), "Who decides". What a script holds:
  `tests/evidence_check.py` the stored files and the simulator's hashed files; for the settings file,
  `check_config.py` and a second party's word at the push; for `app/Makefile`, a second party's word at the push
  (guard `gate-inputs`). Each action: [Who must say yes](approvals.md).
- `.claude/settings.json` changed once, on the owner's yes O21: both `fleet.sh play` rules were removed and none
  added (TLS-115). No other change is approved. The file is `{"permissions": {"allow": []}}` in five lines.
  `check_config.py` compares the parsed JSON: another key, an entry in the list or a key written twice is a fault,
  while another layout of the same content passes, and only the fingerprint (command 3) changes.
- A change made by a generator, a script or a build step is a change of the file.
