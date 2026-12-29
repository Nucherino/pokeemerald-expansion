"""Check that stored evidence and the simulator's hashed files are unchanged: python3 tests/evidence_check.py

Against the audit's commit (BASE), with git only:
- every file that was then under agents/saved_runs/, agents/results/, agents/sim/calibration/ or agents/mcp/saves/,
  and each of FILES, is still there with the same bytes;
- every ticket that was then closed (agents/tickets/archive/) still has its text after the header, lines only added.
  A ticket that was reopened is read in agents/tickets/.
New files are fine, and are not watched: PINNED names records written since then that are kept as they are.
ALLOWED names what may differ: add a line there, with the date and the reason, for a change that is meant to be.

Exit code 0: nothing changed. 1: each changed or missing path is printed. 3: not run, BASE is not in this clone (a
shallow clone). Not run is not a pass.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "68370714b716c6b235dfa4ff12cc7248724be942"  # the audit's commit
FOLDERS = ["agents/saved_runs", "agents/results", "agents/sim/calibration", "agents/mcp/saves"]
# The simulator: what makes its hash (with agents/mcp/saves/route101-bag.sav), its harness and its part of the game.
FILES = ["agents/sim/sim.py", "agents/sim/real_teams.py", "agents/mcp/harness.lua", "app/src/monotype/sim.c",
         "app/include/monotype_sim.h"]
ARCHIVE = "agents/tickets/archive"
# path: (what may happen to it, since when, why). "grows": lines may be added, none taken out or altered.
# "differs": anything.
ALLOWED = {
    "agents/results/rounds.md": ("grows", "Dec 29", "each round of work adds its row"),
    # The games and the tries of rounds 1 to 4. `playthrough.py --report` writes these tables, and with them
    # agent_reports.md and gym_attempts.md, again from the games on one machine alone, and keep.sh commits that on the
    # machine's branch. Brought to dev like that, the other rounds' rows would be gone: so rows may be added here, and
    # the two digests may not change at all. A round that is meant to change them adds its line here, with its date.
    "agents/results/gym_attempts.csv": ("grows", "Dec 29", "a round's collection adds its rows"),
    "agents/results/playthrough_runs.csv": ("grows", "Dec 29", "a round's collection adds its rows"),
}
# Records written after the audit's commit and kept as they are: path -> the id git gives its bytes
# (`git hash-object PATH`).
PINNED = {
    "agents/results/architecture-audit.md": "b8424f935f6bd10a7731fce2cf9f0dccd613f38a",  # the audit of Dec 29, as its plan stood when the fixes began
}


def git(*args: str, **more) -> bytes:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True, **more).stdout


def at_base(*paths: str) -> dict[str, str]:
    """path -> what git held there at BASE, for every file under the paths."""
    entries = git("ls-tree", "-r", "-z", BASE, "--", *paths).decode().split("\0")
    return {path: meta.split()[2] for meta, path in (e.split("\t", 1) for e in entries if e)}


def only_added(old: list, new: list) -> bool:
    """Every old line is still there, in its order."""
    rest = iter(new)
    return all(line in rest for line in old)


def changed_files(files: dict[str, str]) -> list[str]:
    there = [path for path in files if (ROOT / path).is_file()]
    # --no-filters: the bytes on disk, which are what the simulator hashes
    now = dict(zip(there, git("hash-object", "--no-filters", "--stdin-paths", input="\n".join(there).encode()).decode().split()))
    out = []
    for path, was in files.items():
        may = ALLOWED.get(path, ("",))[0]
        if now.get(path) == was or may == "differs":
            continue
        if path not in now:
            out.append(f"missing: {path}")
        elif may != "grows":
            out.append(f"changed: {path}")
        elif not only_added(git("cat-file", "blob", was).splitlines(), (ROOT / path).read_bytes().splitlines()):
            out.append(f"lines taken out or altered: {path}")
    return out


def changed_pinned() -> list[str]:
    there = [path for path in PINNED if (ROOT / path).is_file()]
    now = dict(zip(there, git("hash-object", "--no-filters", "--stdin-paths", input="\n".join(there).encode()).decode().split()))
    return [f"missing: {path}" if path not in now else f"changed (a record kept as it is): {path}"
            for path, was in PINNED.items() if now.get(path) != was]


def changed_tickets(tickets: dict[str, str]) -> list[str]:
    def text(ticket: bytes) -> list[bytes]:
        return ticket.split(b"---\n", 2)[-1].splitlines()

    out = []
    for path, was in tickets.items():
        if ALLOWED.get(path, ("",))[0] == "differs":
            continue
        now = next((f for f in (ROOT / path, ROOT / "agents/tickets" / Path(path).name) if f.is_file()), None)
        if now is None:
            out.append(f"missing: {path}")
        elif not only_added(text(git("cat-file", "blob", was)), text(now.read_bytes())):
            out.append(f"text taken out or altered: {path}")
    return out


def main() -> int:
    if subprocess.run(["git", "cat-file", "-e", f"{BASE}^{{commit}}"], cwd=ROOT, capture_output=True).returncode:
        print(f"not run: the audit's commit {BASE[:10]} is not in this clone (a shallow clone?). `git fetch --unshallow` brings it.")
        return 3
    files, tickets = at_base(*FOLDERS, *FILES), at_base(ARCHIVE)
    bad = changed_files(files) + changed_pinned() + changed_tickets(tickets)
    print(*bad, sep="\n", end="\n" if bad else "")
    print(f"{len(files)} stored files and {len(tickets)} closed tickets against {BASE[:10]}, {len(PINNED)} later records: "
          f"{len(bad)} changed or missing")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
