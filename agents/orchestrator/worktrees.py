"""A look at the disk's room and at the repository's worktrees, and the removal of those whose work has landed.

    python3 agents/orchestrator/worktrees.py [ROOT] [--no-size] [--limit-gb N]     every worktree and the free room
    python3 agents/orchestrator/worktrees.py [ROOT] --dry-run [--with-runs]        what --remove-landed would do
    python3 agents/orchestrator/worktrees.py [ROOT] --remove-landed [--with-runs]  removes the worktrees that can go

ROOT is the checkout the script stands in (default: the one it lies in). Only --remove-landed changes anything.

A worktree can go only when all of this holds; whatever cannot be told keeps it:
- it is not the main checkout, not ROOT, not the checkout this script lies in and no checkout of dev or master;
- no link lies in its path, it is not locked and no other worktree lies inside it;
- its HEAD commit is in origin/dev (as last fetched: the script fetches nothing) or in the branch that ROOT has checked
  out; of a detached one, so is every commit in the reflog of its HEAD, which goes with it;
- `git status` prints nothing for it (an untracked file is work, an ignored one is not), no file of it is marked
  assume-unchanged or skip-worktree, and no merge, rebase, cherry-pick, revert or bisect is in progress;
- git ignores nothing under its agents/runs/ and agents/saved_runs/ (players' saves and notes and landing plans may
  have no other copy), unless --with-runs is given;
- no process has its working directory or an open file below it, or names it in its command line.

Every other ignored file, such as the build's output, is deleted with the folder. The removal is `git worktree remove`
without --force: what git refuses stays. Branches stay, and a folder that is no registered worktree is never touched.
A worktree that is still in use but holds nothing of its own looks finished: lock it (`git worktree lock`).

Processes are read from /proc. One of this user that may not be read keeps every worktree; such a process of another
user is passed over, and so is process 1, the machine's own (the cloud machines do not let even root read its folder).

--limit-gb N (or the variable WORKTREES_LIMIT_GB) sets the free room under which the WARNING line appears.
Exit code 0: enough room after the work; 1: the room is under the limit; 2: refused.
"""
import argparse
import contextlib
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

GB = 1024 ** 3
LIMIT_GB = 15  # a full build with tests takes about 6 GB; under this much free room no build or landing is started
LIMIT_VARIABLE = "WORKTREES_LIMIT_GB"
DEV = "refs/remotes/origin/dev"
LASTING = ("refs/heads/dev", "refs/heads/master")  # their checkouts are where landings are made: idle is not finished
RUNS = ("agents/runs", "agents/saved_runs")  # what git ignores there may be the only copy
# what lies in a worktree's git folder while an operation is half done
PROGRESS = ("MERGE_HEAD", "rebase-merge", "rebase-apply", "CHERRY_PICK_HEAD", "REVERT_HEAD", "sequencer", "BISECT_LOG")
PROC = Path("/proc")
REPO = Path(__file__).resolve().parents[2]
REDIRECTS = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR")  # a hook sets them: -C must decide


class No(Exception):
    """Why nothing is listed or removed."""


def git(folder: str, *words: str) -> subprocess.CompletedProcess:
    env = {name: value for name, value in os.environ.items() if name not in REDIRECTS}
    # --no-optional-locks: `status` writes no index, so the list and --dry-run only read
    return subprocess.run(["git", "--no-optional-locks", "-C", folder, *words], capture_output=True, env=env)


def text(bytes_: bytes) -> str:
    return bytes_.decode(errors="surrogateescape").rstrip("\n")


def checkout_of(folder: str) -> str | None:
    """The top folder of the checkout that `folder` lies in."""
    done = git(folder, "rev-parse", "--show-toplevel")
    return None if done.returncode else os.path.realpath(text(done.stdout))


def registered(root: str) -> list[dict]:
    """Every worktree git knows of, the main checkout first: {"worktree": path, "HEAD": ..., "branch": ...}."""
    done = git(root, "worktree", "list", "--porcelain", "-z")
    if done.returncode:
        raise No(f"git worktree list failed: {text(done.stderr)}")
    entries, entry = [], {}
    for field in done.stdout.decode(errors="surrogateescape").split("\0"):
        if field:
            name, _, value = field.partition(" ")
            entry[name] = value
        elif entry:
            entries.append(entry)
            entry = {}
    return entries


def targets(root: str) -> list[str]:
    """The refs that hold landed work: origin/dev and ROOT's current branch, those that are there."""
    found = [DEV] if not git(root, "rev-parse", "--verify", "--quiet", f"{DEV}^{{commit}}").returncode else []
    branch = git(root, "symbolic-ref", "--quiet", "HEAD")
    return found if branch.returncode else [*found, text(branch.stdout)]


def landed(root: str, head: str, refs: list[str]) -> bool | None:
    """Whether `head` is in one of the refs; None when git cannot tell."""
    codes = [git(root, "merge-base", "--is-ancestor", head, ref).returncode for ref in refs]
    if 0 in codes:
        return True
    return False if codes and set(codes) == {1} else None


def holds_work(folder: str) -> bool | None:
    # a folder that lost its .git file would answer for the checkout around it
    if checkout_of(folder) != os.path.realpath(folder):
        return None
    done = git(folder, "status", "--porcelain", "--untracked-files=normal", "--ignore-submodules=none")
    return None if done.returncode else bool(done.stdout.strip())


def lies_in(path: str, folder: str) -> bool:
    return path == folder or path.startswith(folder.rstrip(os.sep) + os.sep)


def paths_of(process: Path):
    """A process's working directory and every file it has open."""
    yield os.readlink(process / "cwd")
    for number in os.listdir(process / "fd"):
        with contextlib.suppress(FileNotFoundError):  # closed in the meantime
            yield os.readlink(process / "fd" / number)


def processes_inside(folder: str) -> tuple[list[int], str | None]:
    """The processes that work in `folder`, have a file open in it or name it, and why that cannot be told (or None)."""
    try:
        names = [name for name in os.listdir(PROC) if name.isdigit()]
    except OSError:
        names = []
    if str(os.getpid()) not in names:
        return [], f"{PROC} cannot be read"
    named = re.compile(re.escape(os.fsencode(folder)) + rb"(?![\w-])")  # the folder, not one whose name goes on
    inside, unread = [], []
    for name in names:
        try:
            if any(lies_in(path, folder) for path in paths_of(PROC / name)) \
                    or named.search((PROC / name / "cmdline").read_bytes()):
                inside.append(int(name))
        except (FileNotFoundError, ProcessLookupError):
            continue  # it has ended
        except OSError:
            if name == "1":
                continue  # started with the machine, before any worktree
            try:
                if os.stat(PROC / name).st_uid == os.geteuid():
                    unread.append(name)
            except FileNotFoundError:
                continue
            except OSError:
                unread.append(name)
    return sorted(inside), f"process {unread[0]} cannot be read" if unread else None


def size_of(folder: str) -> int:
    total = 0
    for here, _, files in os.walk(folder):  # follows no link
        for name in files:
            try:
                total += os.lstat(os.path.join(here, name)).st_size
            except OSError:
                pass  # gone in the meantime
    return total


def marked(folder: str) -> bool | None:
    """Whether a file is marked assume-unchanged or skip-worktree: `git status` says nothing of a change to it."""
    done = git(folder, "ls-files", "-v", "-z")
    if done.returncode:
        return None
    return any(line[:1].islower() or line[:1] == b"S" for line in done.stdout.split(b"\0"))


def ignored_runs(folder: str) -> dict[str, int] | None:
    """The bytes git ignores in each of RUNS that holds any such file."""
    done = git(folder, "ls-files", "-z", "--others", "--ignored", "--exclude-standard", "--", *RUNS)
    if done.returncode:
        return None
    found = {}
    for name in filter(None, done.stdout.split(b"\0")):
        name = os.fsdecode(name)
        path = os.path.join(folder, name)
        top = "/".join(name.split("/")[:2])
        size = 0
        with contextlib.suppress(OSError):  # a folder is listed for a repository inside
            size = size_of(path) if os.path.isdir(path) and not os.path.islink(path) else os.lstat(path).st_size
        found[top] = found.get(top, 0) + size
    return found


def reflog_landed(root: str, own: str, refs: list[str]) -> bool | None:
    """Whether every commit in the reflog of a worktree's HEAD (`own` is its git folder) is in one of the refs."""
    try:
        lines = Path(own, "logs", "HEAD").read_bytes().splitlines()
    except OSError:
        return None
    ids = set()
    for line in lines:
        words = line.split(b" ", 2)
        if len(words) < 3 or not all(re.fullmatch(rb"[0-9a-f]{40,64}", word) for word in words[:2]):
            return None
        ids.update(word.decode() for word in words[:2] if word.strip(b"0"))
    if not ids or not refs:
        return None
    done = git(root, "rev-list", "--max-count=1", *sorted(ids), "--not", *refs)
    return None if done.returncode else not done.stdout.strip()


def judge(entry: dict, entries: list[dict], root: str, refs: list[str], with_runs: bool) -> tuple[list, list, str]:
    """(what is so about this worktree, why it stays, its ignored runs): it can go only when the second is empty."""
    path = entry["worktree"]
    folder = os.path.realpath(path)
    branch = entry.get("branch", "").removeprefix("refs/heads/")
    facts = [f"branch {branch}" if branch else "bare" if "bare" in entry else f"detached at {entry.get('HEAD', '')[:10]}"]
    stays, runs = [], ""
    if entry is entries[0]:
        stays.append("the main checkout")
    if folder in (root, os.path.realpath(REPO)):
        stays.append("the checkout this script runs in")
    if entry.get("branch") in LASTING:
        stays.append("a lasting branch's checkout")
    if "locked" in entry:
        stays.append(f"locked ({entry['locked']})" if entry["locked"] else "locked")
    if os.path.islink(path) or folder != path:
        # git would empty the folder it leads to and then fail, so git is not asked anything there
        stays.append("its folder is a link, or lies behind one")
        return facts, stays, runs
    if not os.path.isdir(folder):
        stays.append("its folder is not there (`git worktree prune` drops such an entry)")
        return facts, stays, runs

    names = " or ".join(ref.removeprefix("refs/remotes/").removeprefix("refs/heads/") for ref in refs)
    found = landed(root, entry.get("HEAD", ""), refs)
    if found:
        facts.append(f"head in {names}")
    else:
        stays.append(f"head not in {names}" if found is False else "cannot tell whether its head is landed")

    work = holds_work(folder)  # None also when the folder answers for another checkout: nothing more is asked then
    if work is None:
        stays.append("cannot tell whether it holds work")
    else:
        if work:
            stays.append("uncommitted or untracked files")
        hidden = marked(folder)
        if hidden is not False:
            stays.append("files marked assume-unchanged or skip-worktree" if hidden else "cannot tell how its files are marked")
        if not work and hidden is False:
            facts.append("no uncommitted work")

        done = git(folder, "rev-parse", "--absolute-git-dir")
        own = "" if done.returncode else text(done.stdout)
        if not own:
            stays.append("cannot tell whether an operation is in progress")
        else:
            half = [name for name in PROGRESS if os.path.lexists(os.path.join(own, name))]
            if half:
                stays.append(f"an operation is in progress ({', '.join(half)})")
        if not branch:
            past = reflog_landed(root, own, refs) if own else None
            if not past:
                stays.append(f"its reflog holds a commit that is not in {names}" if past is False
                             else "cannot tell what its reflog holds")

        held = ignored_runs(folder)
        if held is None:
            stays.append("cannot tell what it holds under agents/runs")
        elif held:
            runs = ", ".join(f"{name} {amount(size)}" for name, size in sorted(held.items()))
            if with_runs:
                facts.append(f"ignored files that go with it: {runs}")
            else:
                stays.append(f"ignored files that may be the only copy ({runs}; --with-runs deletes them)")

    inside, why = processes_inside(folder)
    if inside:
        more = f" and {len(inside) - 3} more" if len(inside) > 3 else ""
        stays.append(f"a process inside (pid {', '.join(map(str, inside[:3]))}{more})")
    elif why:
        stays.append(f"cannot tell whether a process is inside: {why}")
    else:
        facts.append("no process inside")

    nested = [other["worktree"] for other in entries if other is not entry
              and (lies_in(other["worktree"], folder) or lies_in(os.path.realpath(other["worktree"]), folder))]
    if nested and entry is not entries[0]:
        stays.append(f"another worktree lies inside it ({nested[0]})")
    return facts, stays, runs


def limit_of(given: str | None) -> float:
    value = given if given is not None else os.environ.get(LIMIT_VARIABLE) or str(LIMIT_GB)
    try:
        limit = float(value)
    except ValueError:
        limit = math.nan
    if not 0 <= limit < math.inf:
        raise No(f"the limit is a number of GB, not {value!r}")
    return limit


def gigabytes(size: int) -> str:
    return f"{size / GB:.1f} GB"


def amount(size: int) -> str:
    """A size that may be small."""
    return gigabytes(size) if size >= GB / 10 else f"{size / 1024 ** 2:.1f} MB" if size >= 1024 ** 2 / 10 else f"{size} bytes"


def look(args: argparse.Namespace) -> int:
    limit = limit_of(args.limit_gb)
    start = str(args.root)
    root = checkout_of(start)
    if root is None:
        raise No(f"{start} is not in a checkout of git")
    entries, refs = registered(root), targets(root)
    removing = args.remove_landed and not args.dry_run
    gone, room = 0, 0
    for entry in entries:
        path = entry["worktree"]
        size = None if args.no_size or os.path.islink(path) or not os.path.isdir(path) else size_of(path)
        facts, stays, runs = judge(entry, entries, root, refs, args.with_runs)  # after the size, which takes its time
        said = "" if size is None else gigabytes(size)
        if removing and not stays:
            done = git(root, "worktree", "remove", "--", path)
            if done.returncode:
                stays.append(f"git refused: {' '.join(text(done.stderr).split())}")
        if not stays:
            gone, room = gone + 1, room + (size or 0)
        if not (args.remove_landed or args.dry_run):
            verdict = "stays: " + "; ".join(stays) if stays else "can go"
            print(f"{path}: {'; '.join([*([said] if said else []), *facts, verdict])}")
        elif stays:
            print(f"kept: {path}: {'; '.join(stays)}")
        else:
            about = "; ".join([*([said] if said else []), *([f"with its ignored {runs}"] if runs else [])])
            print(f"{'removed' if removing else 'would remove'}: {path}" + (f" ({about})" if about else ""))
        sys.stdout.flush()

    total = "" if args.no_size else f" ({gigabytes(room)})"
    verb = "removed" if removing else "would remove" if args.remove_landed or args.dry_run else "can go:"
    print(f"{verb} {gone} of {len(entries)} worktrees{total}")
    free = shutil.disk_usage(root).free
    print(f"free room: {gigabytes(free)} (limit {limit:g} GB)")
    if free < limit * GB:
        print(f"WARNING: under {limit:g} GB free: make room before a build or a landing")
        return 1
    return 0


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                     allow_abbrev=False)  # no half-typed word removes anything
    parser.add_argument("root", nargs="?", default=REPO, metavar="ROOT")
    parser.add_argument("--remove-landed", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--with-runs", action="store_true", help="remove also one with ignored files under agents/runs or saved_runs")
    parser.add_argument("--no-size", action="store_true", help="do not add up the folders' sizes")
    parser.add_argument("--limit-gb", metavar="N")
    args = parser.parse_args(arguments)
    try:
        return look(args)
    except (No, OSError) as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="backslashreplace")  # a path that is no UTF-8 is still printed
    sys.exit(main())
