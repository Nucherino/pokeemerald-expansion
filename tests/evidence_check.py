"""Check that stored evidence and the simulator's hashed files are unchanged: python3 tests/evidence_check.py

Against two commits, with git only: the audit's commit (BASE), and origin/dev as this machine last fetched it (DEV),
when the clone has it. What dev already holds is as fixed as what the audit's commit holds. The first line of the
output says which were used; without origin/dev it is the audit's commit alone, and what was stored after it is not
watched. DEV is that very ref, never a tag or a branch of the same name. A clone where something stands where that ref
would be and cannot be read as a commit with its trees is not checked (exit code 3).
Watched, of each of the two commits:
- every file it holds under agents/saved_runs/, agents/results/, agents/sim/calibration/ or agents/mcp/saves/, and
  each of FILES: it is still there with the same bytes and the same mode;
- every ticket that is closed in it (agents/tickets/archive/): it still has its text after the header, lines only
  added. A ticket that was reopened is read in agents/tickets/open/ (before the migration of Dec 29: agents/tickets/).
It looks twice, at the working tree and at what the last commit (HEAD) holds: a committed change is found though the
file on disk was put back. A link in place of one of these files, or of a folder above it, is a fault, whatever is
behind it.
Not watched: a file that neither commit holds (a new one, also once it is committed here, until a fetched origin/dev
holds it) but for those PINNED names; and everything outside those places, so the rest of app/ and the open tickets.
A branch that is behind the fetched origin/dev lacks what dev gained since: that is reported as missing or altered
until the branch takes dev in.
Known limit: of a closed ticket only the text is compared, not the header or the mode, and lines may be added anywhere
in it (a ticket's Log grows, and a reopened one moves), so a line put between others is not found.
PINNED names records written since the audit's commit that are kept as they are, also where origin/dev is missing.
ALLOWED names what may differ from either commit: add a line there, with the date and the reason, for a change that
is meant to be.

Exit code 0: nothing changed. 1: each changed or missing path is printed. 3: not run, BASE is not in this clone (a
shallow clone), or something stands where DEV should be that cannot be read as a commit, or a tree of DEV's commit
cannot be read. Not run is not a pass.
The last line counts what is changed or missing. A clone without origin/dev that has no fault ends with 0 too, but its
last line has no such count: it says that nothing differs from the audit's commit and that it was not compared with
origin/dev. The push gate reads a pass from the count, so it does not count that run.
"""
import errno
import os
import stat
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "68370714b716c6b235dfa4ff12cc7248724be942"  # the audit's commit
DEV = "refs/remotes/origin/dev"  # dev as last fetched; the full name, so that no branch or tag `origin/dev` is taken
FOLDERS = ["agents/saved_runs", "agents/results", "agents/sim/calibration", "agents/mcp/saves"]
# The simulator: what makes its hash (with agents/mcp/saves/route101-bag.sav), its harness and its part of the game.
FILES = ["agents/sim/sim.py", "agents/sim/real_teams.py", "agents/mcp/harness.lua", "app/src/monotype/sim.c",
         "app/include/monotype_sim.h"]
ARCHIVE = "agents/tickets/archive"
# path: (what may happen to it, since when, why). "grows": lines may be added, none taken out or altered.
# "differs": anything.
ALLOWED = {
    "agents/results/rounds.md": ("grows", "Dec 29", "each round of work adds its row"),
    # The games and the tries of rounds 1 to 4. Every run of agents/players/playthrough.py ends in its report(), with or
    # without --report. That writes these tables, and with them agent_reports.md and gym_attempts.md, again from the
    # games on one machine alone: agent_reports.md even where there is no game, the others where there are games or
    # tries to put in them. keep.sh runs --report while a batch plays and commits the four on the machine's branch.
    # Brought to dev like that, the other rounds' rows would be gone: so rows may be added here, and the two digests
    # may not change at all. A round that is meant to change them adds its line here, with its date.
    "agents/results/gym_attempts.csv": ("grows", "Dec 29", "a round's collection adds its rows"),
    "agents/results/playthrough_runs.csv": ("grows", "Dec 29", "a round's collection adds its rows"),
    # The documents of the audit of Dec 30, rewritten as it goes. These lines go when that audit ends.
    **{f"agents/results/audit-dec30/{name}": ("differs", "Dec 30", "the audit of Dec 30 is still writing it")
       for name in ("ledger.md", "plan.md", "registry.md", "risks.md", "baseline/tests.md")},
}
# Records written after the audit's commit and kept as they are: path -> the id git gives its bytes
# (`git hash-object PATH`). A new one is reported missing in the last commit until it is committed.
PINNED = {
    "agents/results/architecture-audit.md": "b8424f935f6bd10a7731fce2cf9f0dccd613f38a",  # the audit of Dec 29, as its plan stood when the fixes began
}


def git(*args: str, **more) -> bytes:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True, **more).stdout


LINK = "120000"  # the mode git gives a link


def at(commit: str, *paths: str) -> dict[str, tuple[str, str]]:
    """path -> (mode, id) of what git holds at a commit, for every file and link under the paths (none: everything)."""
    entries = git("ls-tree", "-r", "-z", commit, "--", *paths).decode().split("\0")
    return {path: (meta.split()[0], meta.split()[2]) for meta, path in (e.split("\t", 1) for e in entries if e)}


BROKEN = "git cannot read the ref: it is broken, or points to nothing"


def in_its_place() -> str:
    """Why DEV cannot be read, where something stands in its place; "" where nothing does. git says "no such ref" of a
    link to nowhere, a link loop, a folder and some bad lines of packed-refs, as of a ref that was never there."""
    common = ROOT / git("rev-parse", "--git-common-dir").decode().rstrip("\n")
    for name in way(DEV):  # the folders above it, from the top, then the ref
        path = common / name
        try:
            folder = stat.S_ISDIR(path.stat().st_mode)  # of a link: what it leads to
        except FileNotFoundError:
            if path.is_symlink():
                return f"{name} is a link to nowhere"
            break  # nothing there; packed-refs may still name it
        except OSError as error:
            return f"{name} is a link loop" if error.errno == errno.ELOOP else f"{name}: {error.strerror}"
        if name == DEV:
            return f"{name} is a folder" if folder else BROKEN
        if not folder:
            return f"{name} is a file where a folder should be"
    packed = common / "packed-refs"
    try:
        lines = packed.read_bytes()
    except FileNotFoundError:
        return "packed-refs is a link to nowhere" if packed.is_symlink() else ""
    except OSError as error:
        return f"packed-refs: {error.strerror}"
    # A word that holds the name is another ref's, such as a tag that ends in it, only if it starts "refs/" and is a name
    # git allows. Whatever else holds it is taken for DEV's own line, spoilt beside the name (a NUL, a ".lock", the id
    # glued on). Damage inside the name, or that leaves another name git allows, is not told apart.
    for word in lines.split():
        if DEV.encode() not in word:
            continue
        if (word == DEV.encode() or not word.startswith(b"refs/") or b"\0" in word  # no argument may hold a NUL
                or subprocess.run(["git", "check-ref-format", os.fsdecode(word)], cwd=ROOT).returncode):
            return "packed-refs has a line with its name, and git cannot read it"
    return ""


def fetched_dev() -> tuple[str, str]:
    """(the commit DEV names, "") in this clone, ("", "") where it has no such ref, ("", why) where something stands
    in the ref's place and it cannot be read as a commit."""
    def ask(*args: str):
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)

    # show-ref takes that very name. rev-parse alone, where git reads no such ref, takes a tag or branch of the name.
    exact = ask("show-ref", "--verify", "--quiet", DEV)
    if exact.returncode == 1:  # git reads no such ref: there is none, or it cannot read what is there
        return "", in_its_place()
    if exact.returncode == 0:
        commit = ask("rev-parse", "--verify", "--quiet", f"{DEV}^{{commit}}")
        if commit.returncode == 0:
            return commit.stdout.strip(), ""
    named = ask("rev-parse", "--verify", "--quiet", DEV)  # the id the ref holds, whether the object is there or not
    if named.returncode:
        return "", BROKEN
    name = named.stdout.strip()
    kind = ask("cat-file", "-t", name).stdout.strip()
    if kind not in ("", "commit"):
        return "", f"it names a {kind}, {name[:10]}"
    return "", f"the object it names, {name[:10]}, is not in this clone or is damaged"


def way(path: str) -> list[str]:
    """The folders above a path, from the top, then the path."""
    parts = path.split("/")
    return ["/".join(parts[:i]) for i in range(1, len(parts) + 1)]


def on_disk(paths: list[str]) -> dict[str, tuple[str, str]]:
    """As `at`, of these paths in the working tree. A link on the way to one is listed under its own name."""
    # core.filemode false: a disk that keeps no modes, so none is compared there
    modes = git("config", "--type=bool", "--default=true", "core.filemode").strip() == b"true"
    state, there = {}, []
    for path in paths:
        link = next((part for part in way(path) if (ROOT / part).is_symlink()), None)
        if link:
            state[link] = (LINK, "")
        elif (ROOT / path).is_file():
            there.append(path)
    # --no-filters: the bytes on disk, which are what the simulator hashes
    ids = git("hash-object", "--no-filters", "--stdin-paths", input="\n".join(there).encode()).decode().split()
    for path, blob in zip(there, ids):
        mode = "100755" if (ROOT / path).stat().st_mode & 0o100 else "100644"
        state[path] = (mode if modes else "", blob)
    return state


def reopened(path: str) -> list[str]:
    """Where a ticket that was closed is read once it is reopened: open/ since the migration of Dec 29, the folder
    itself before it."""
    return [f"agents/tickets/open/{Path(path).name}", f"agents/tickets/{Path(path).name}"]


def only_added(old: list, new: list) -> bool:
    """Every old line is still there, in its order."""
    rest = iter(new)
    return all(line in rest for line in old)


def faults(state: dict, read, files: dict, tickets: dict) -> list[str]:
    """What is wrong in one state, the working tree's or a commit's. read(path) gives the bytes a path has there."""
    def link_to(path: str):
        return next((part for part in way(path) if state.get(part, ("",))[0] == LINK), None)

    def text(ticket: bytes) -> list[bytes]:
        return ticket.split(b"---\n", 2)[-1].splitlines()

    out = []
    for path, (mode, was) in files.items():
        may = ALLOWED.get(path, ("",))[0]
        if may == "differs":
            continue
        if link_to(path):
            out.append(f"a link where a file was: {link_to(path)}")
            continue
        if path not in state:
            out.append(f"missing: {path}")
            continue
        mode_now, now = state[path]
        if mode_now and mode_now != mode:
            out.append(f"mode changed ({mode} to {mode_now}): {path}")
        if now == was:
            continue
        if may != "grows":
            out.append(f"changed: {path}")
        # with their endings: a line whose ending changed is an altered line
        elif not only_added(git("cat-file", "blob", was).splitlines(True), read(path).splitlines(True)):
            out.append(f"lines taken out or altered: {path}")
    for path, was in PINNED.items():
        if link_to(path):
            out.append(f"a link where a file was: {link_to(path)}")
        elif path not in state:
            out.append(f"missing: {path}")
        elif state[path][1] != was:
            out.append(f"changed (a record kept as it is): {path}")
    for path, (_, was) in tickets.items():
        if ALLOWED.get(path, ("",))[0] == "differs":
            continue
        now = next((p for p in (path, *reopened(path)) if p in state or link_to(p)), None)
        if now is None:
            out.append(f"missing: {path}")
        elif link_to(now):
            out.append(f"a link where a file was: {link_to(now)}")
        elif state[now][1] != was and not only_added(text(git("cat-file", "blob", was)), text(read(now))):
            out.append(f"text taken out or altered: {path}")
    return list(dict.fromkeys(out))  # a linked folder is named once, not once for every file behind it


def main() -> int:
    if subprocess.run(["git", "cat-file", "-e", f"{BASE}^{{commit}}"], cwd=ROOT, capture_output=True).returncode:
        print(f"not run: the audit's commit {BASE[:10]} is not in this clone (a shallow clone?). `git fetch --unshallow` brings it.")
        return 3
    dev, unreadable = fetched_dev()
    if unreadable:  # to go on would leave out what dev holds, and pass
        print(f"not run: {DEV} is there but cannot be read as a commit ({unreadable}). "
              "Delete the ref, then `git fetch origin dev:refs/remotes/origin/dev`.")
        return 3
    # without its trees dev's files cannot be listed: a damaged or partial clone
    listed = ["git", "ls-tree", "-r", dev, "--", *FOLDERS, *FILES, ARCHIVE]
    if dev and subprocess.run(listed, cwd=ROOT, capture_output=True).returncode:
        print(f"not run: {DEV} names {dev[:10]}, and a tree of that commit is not in this clone or is damaged. "
              "Clone again, or try `git fetch --refetch origin`.")
        return 3
    print(f"compared with the audit's commit {BASE[:10]} and with origin/dev as last fetched, {dev[:10]}" if dev else
          f"no origin/dev in this clone: compared with the audit's commit {BASE[:10]} only")
    # name -> (its stored files, its closed tickets)
    held = {name: (at(commit, *FOLDERS, *FILES), at(commit, ARCHIVE))
            for name, commit in ((BASE[:10], BASE), (f"origin/dev {dev[:10]}", dev)) if commit}
    paths = list(PINNED)
    for files, tickets in held.values():
        paths += [*files, *tickets, *(place for path in tickets for place in reopened(path))]
    disk = on_disk(list(dict.fromkeys(paths)))
    head = at("HEAD")
    found = {}
    for where, state, read in (("in the working tree", disk, lambda path: (ROOT / path).read_bytes()),
                               ("in the last commit", head, lambda path: git("cat-file", "blob", head[path][1]))):
        # a fault that both comparisons find is one fault
        for fault in dict.fromkeys(f for files, tickets in held.values() for f in faults(state, read, files, tickets)):
            found.setdefault(fault, []).append(where)
    bad = [f"{fault} ({' and '.join(where)})" for fault, where in found.items()]
    print(*bad, sep="\n", end="\n" if bad else "")
    counted = ", ".join(f"{len(files)} stored files and {len(tickets)} closed tickets against {name}"
                        for name, (files, tickets) in held.items())
    count = f"{len(bad)} changed or missing"
    if not (dev or bad):  # the push gate reads a pass from this count: only a run that compared with dev may print 0 of it
        count = ("nothing differs from the audit's commit. Not compared with origin/dev, so the push gate does not count "
                 "this run: `git fetch origin dev:refs/remotes/origin/dev` brings the comparison")
    print(f"{counted}, {len(PINNED)} later records: {count}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
