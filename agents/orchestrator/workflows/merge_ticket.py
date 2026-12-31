#!/usr/bin/env python3
"""A builder's worktree as ONE commit on the main checkout's branch, with the orchestrator's own message.

    python3 agents/orchestrator/workflows/merge_ticket.py WORKTREE --message FILE [--check "CMD"]...
                                                          [--looked-at "WORDS"] [--repo DIR]

The worktree is taken as it is at this moment: all it holds beyond the commit it was made from, its own commits, what
is not committed and new files. Its commits do not go in. That nothing in it changed after the reviewer's accept is
for whoever runs this to see to. A file that somebody else changed since the worktree was made would not be as the
worktree has it: it is named and nothing is done, unless --looked-at says these were read. The checks, and always
`python3 tests/docs_check.py`, run on the merged files before the commit; after a failure they are taken out again where that
can be done, and the run says so where it cannot.
Refused before anything is written: a detached HEAD, changes in the checkout, a conflict, a merge that would write a
file the change does not hold, and a file git does not track where the change would write. It pushes nothing and
removes no worktree. It does not use the ticket tool: after_accept.py does.
"""
import argparse
import os
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

from diff_check import REPO, Stop, changed, git

ALWAYS = "python3 tests/docs_check.py"
LAST_LINES = 20  # of a check that failed


def clean_environment() -> None:
    """A hook or a caller may point git somewhere else; every git call here names its own folder."""
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"):
        os.environ.pop(name, None)


def as_text(argv: list[str], options: tuple) -> list[str]:
    """`--option VALUE` as one word, so that a value that starts with a dash stays a value."""
    out, rest = [], iter(argv)
    for word in rest:
        value = next(rest, None) if word in options else None
        out.append(word if value is None else f"{word}={value}")
    return out


def folders_of(where: Path) -> list[str]:
    return git(where, "rev-parse", "--path-format=absolute", "--git-dir", "--git-common-dir").split("\n")[:2]


def dirty(repo: Path) -> str:
    return git(repo, "status", "--porcelain", "--untracked-files=no").rstrip()


def branch_of(repo: Path) -> str:
    name = git(repo, "symbolic-ref", "-q", "--short", "HEAD", ok=(0, 1)).strip()
    if not name:
        raise Stop(f"HEAD of {repo} is detached: the commit would be on no branch")
    return name


def rewritten(repo: Path) -> list[str]:
    """The tracked files that are not as the index has them."""
    return [name for name in git(repo, "diff", "-z", "--no-renames", "--name-only").split("\0") if name]


def in_the_way(repo: Path, added: list[str]) -> list[str]:
    """What git does not track where the change would write a new path. Git writes over an ignored file without a
    word, so this is asked before."""
    spots = {name for name in added if os.path.lexists(repo / name)}  # a folder here: with all that is in it
    for name in added:
        spots |= {str(up) for up in PurePosixPath(name).parents[:-1]  # a file where a folder has to be
                  if os.path.lexists(repo / up) and (os.path.islink(repo / up) or not os.path.isdir(repo / up))}
    if not spots:
        return []
    found = git(repo, "--literal-pathspecs", "ls-files", "-o", "-z", "--", *sorted(spots))  # ignored ones too
    return [name for name in found.split("\0") if name]


def snapshot(repo: Path, worktree: Path) -> tuple[str, str, list[str]]:
    """(the commit the worktree was made from, a commit of all it holds now, the files of its change). Neither the
    worktree nor its index is written: a copy of the index takes the files that are not committed."""
    own, common = folders_of(repo)
    if own != common:
        raise Stop(f"{repo} is a linked worktree, not the main checkout")
    if not worktree.is_dir():
        raise Stop(f"there is no folder {worktree}")
    theirs, shared = folders_of(worktree)
    if shared != common or theirs == common:
        raise Stop(f"{worktree} is not a linked worktree of {repo}")
    base = git(repo, "merge-base", "HEAD", git(worktree, "rev-parse", "HEAD").strip()).strip()
    with tempfile.TemporaryDirectory() as tmp:
        index = Path(tmp) / "index"
        shutil.copy2(Path(theirs) / "index", index)  # with its time: git trusts a file that is older than the index
        env = {**os.environ, "GIT_INDEX_FILE": str(index)}
        git(worktree, "add", "-A", env=env)
        tree = git(worktree, "write-tree", env=env).strip()
    tip = git(worktree, "commit-tree", tree, "-p", base, "-m", "the worktree as it is at the merge").strip()
    files = changed(repo, base, tip, [])
    if not files:
        raise Stop(f"{worktree} holds no change against the commit it was made from ({base[:10]})")
    return base, tip, files


def take_out(repo: Path, head: str, merged: str) -> None:
    """Undoes what was put into the checkout, which is `head` against `merged`: a file turned into a folder or back is
    handled too. What was written to other files meanwhile is not ours to undo."""
    applied = set(changed(repo, head, merged, []))
    if ours := [name for name in rewritten(repo) if name in applied]:  # read-tree will not touch a rewritten file
        git(repo, "--literal-pathspecs", "restore", "--worktree", "--", *ours)
    git(repo, "read-tree", "-m", "-u", merged, "HEAD")
    if left := dirty(repo):
        print(f"these were changed while the checks ran and are left as they are:\n{left}", file=sys.stderr)


def run_checks(repo: Path, checks: list[str]) -> None:
    for command in dict.fromkeys([*checks, ALWAYS]):
        run = subprocess.run(["bash", "-e", "-o", "pipefail", "-c", command], cwd=repo, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
        lines = run.stdout.rstrip().split("\n")
        if run.returncode:
            raise Stop(f"the check failed (exit code {run.returncode}): {command}\n" + "\n".join(lines[-LAST_LINES:]))
        print(f"passed: {command}: {lines[-1][:200]}")


def merge(repo: Path, taken: tuple, message: Path, checks: list[str], looked_at: str = "") -> tuple[str, list[str], list[str]]:
    """`taken` is what snapshot() gave. (the new commit, the files of the change, those of them that are not as the
    worktree has them)."""
    branch_of(repo)
    if dirty(repo):
        raise Stop(f"the main checkout has changes, and nothing is merged onto them:\n{dirty(repo)}")
    if not message.is_file() or not message.read_text().strip():
        raise Stop(f"{message} is not a file with the commit's message")
    base, tip, files = taken
    head = git(repo, "rev-parse", "HEAD").strip()
    merged, *conflicts = git(repo, "merge-tree", "--write-tree", "--no-messages", "--name-only", f"--merge-base={base}",
                             head, tip, ok=(0, 1)).rstrip("\n").split("\n")
    if conflicts:
        raise Stop("the change does not go onto the branch without a conflict, and nothing is changed: " + ", ".join(conflicts))
    if not changed(repo, head, merged, []):
        raise Stop("the branch holds this change already: there is nothing to commit")
    if elsewhere := [name for name in changed(repo, head, merged, []) if name not in files]:
        raise Stop("the merge would write files the change does not hold (the branch has moved a file the change is in): "
                   f"{', '.join(elsewhere)}. Nothing is changed")
    others = changed(repo, merged, tip, [f":(literal){name}" for name in files])
    if others and not looked_at.strip():
        shown = " ".join(map(shlex.quote, others))
        raise Stop("changed by somebody else since the worktree was made, so the reviewer's word does not cover: "
                   f"{', '.join(others)}\nLook with `git -C {shlex.quote(str(repo))} diff {base[:10]} {head[:10]} -- {shown}`, "
                   "then give --looked-at \"WORDS\". Nothing is changed.")
    added = git(repo, "diff-tree", "-r", "-z", "--no-renames", "--name-only", "--diff-filter=A", head, merged)
    if untracked := in_the_way(repo, [name for name in added.split("\0") if name]):
        raise Stop(f"the change writes where the checkout has files that git does not track: {', '.join(untracked)}. "
                   "Move them away; nothing is changed")
    git(repo, "update-index", "-q", "--refresh")
    git(repo, "read-tree", "-m", "-u", head, merged)
    try:
        run_checks(repo, checks)
        if git(repo, "rev-parse", "HEAD").strip() != head or git(repo, "write-tree").strip() != merged:
            raise Stop("HEAD or the index changed while the checks ran: nothing is committed")
        if left := rewritten(repo):
            raise Stop(f"files were rewritten while the checks ran, and the commit would not hold that: {', '.join(left)}. "
                       "Nothing is committed")
        # commit-tree, so that the id comes from the command that made the commit; it signs only when told to
        signed = git(repo, "config", "--type=bool", "--get", "commit.gpgsign", ok=(0, 1)).strip() == "true"
        sha = git(repo, "commit-tree", merged, "-p", head, *(["-S"] if signed else []), "-F", str(message.resolve())).strip()
        git(repo, "update-ref", "-m", f"merge_ticket: {sha}", "HEAD", sha, head)  # refused when HEAD has moved
    except BaseException as why:  # also when it is stopped by hand
        try:
            take_out(repo, head, merged)
        except (Stop, OSError) as also:  # it never takes the place of why we are here
            raise Stop(f"{why if isinstance(why, Stop) else repr(why)}\nAnd the change could not be taken out again: it is "
                       f"STILL STAGED in {repo} (the guide, \"When a run did not finish\"). {also}") from why
        raise
    return sha, files, others


def removal(repo: Path, worktree: Path) -> str:
    """The line that removes the worktree, for whoever runs it: with what is not committed in it, which is merged."""
    return f"git -C {shlex.quote(str(repo))} worktree remove --force {shlex.quote(str(worktree))}"


def options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--message", type=Path, required=True)
    parser.add_argument("--check", action="append", default=[])
    parser.add_argument("--looked-at", default="")
    parser.add_argument("--repo", type=Path, default=REPO)


VALUED = ("--message", "--check", "--looked-at", "--repo")


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                     allow_abbrev=False)
    parser.add_argument("worktree", type=Path)
    options(parser)
    a = parser.parse_args(as_text(sys.argv[1:] if arguments is None else arguments, VALUED))
    clean_environment()
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))  # so that a stop takes the files out again
    repo, worktree = a.repo.resolve(), a.worktree.resolve()
    try:
        sha, files, others = merge(repo, snapshot(repo, worktree), a.message, a.check, a.looked_at)
        branch = branch_of(repo)
    except (Stop, OSError, UnicodeError) as why:
        print(f"refused: {why}", file=sys.stderr)
        return 1
    print(f"{sha} on {branch}: {len(files)} files; " + (f"not as in the worktree: {', '.join(others)}" if others else "each as in the worktree"))
    print(f"when the worktree is no longer needed: {removal(repo, worktree)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
