#!/usr/bin/env python3
"""The orchestrator's steps after a reviewer's accept, in their order. It stops at the first refusal.

    python3 agents/orchestrator/workflows/after_accept.py merge ID --worktree PATH --message FILE --accept FILE
            [--check "CMD"]... [--also PATH]... [--looked-at "WORDS"] [--repo DIR]
    python3 agents/orchestrator/workflows/after_accept.py close ID --commit SHA --ready FILE [--line "WORDS"] [--repo DIR]

`merge`: the ticket is implementing or testing and the change stays under its paths (and --also); the change becomes
one commit (merge_ticket.py, with its checks); the ticket goes to testing, takes the reviewer's words (--accept) as
an accept for that commit (under the ticket's reviewer; when it names none, code-reviewer, who becomes it) and a line
of the orchestrator's, and goes to review.
`close`, after QA: QA's words (--ready) as `ready` for the commit, a line, complete.

The ticket's calls are tried first on a copy of agents/tickets outside git. Only when all pass there are they made
in the real folder. A refusal on the copy, or at the first real call, takes the commit back where HEAD is still that
commit. A refusal at a later real call keeps it and prints the calls made and left. The ticket files are left for the
orchestrator to commit. It starts nothing, pushes nothing, records no yes and removes no worktree.
"""
import argparse
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

import diff_check
import merge_ticket
from diff_check import Stop, git

REVIEWER = "code-reviewer"


class HalfDone(Stop):
    """Some of the calls are in the real folder."""


class Wrote(Stop):
    """A call that failed after it had written its ticket (the tool says `not finished`)."""


def tool(folder: Path, call: list[str], env: dict | None) -> None:
    run = subprocess.run([sys.executable, "-B", str(folder / "ticket.py"), *call], capture_output=True, env=env,
                         encoding="utf-8", errors="replace")
    if run.returncode:
        kind = Wrote if run.stderr.startswith("not finished:") else Stop
        raise kind(f"the ticket tool, at `{' '.join(call)[:120]}`: {(run.stdout + run.stderr).strip()}")


def typed(calls: list[list[str]]) -> str:
    return "".join(f"\n  {shlex.join(['python3', 'agents/tickets/ticket.py', *call])}" for call in calls) or "\n  none"


def moves(repo: Path, calls: list[list[str]], sha: str) -> None:
    """All the calls, which are about commit `sha`: the tool tries them on a copy first. A refusal there, or at the
    first real call, leaves the real folder as it was (Stop). Later, HalfDone says what is made and what is left."""
    real = repo / "agents" / "tickets"
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "agents" / "tickets"
        shutil.copytree(real, copy, symlinks=True, ignore=shutil.ignore_patterns("__pycache__"))
        # the copy is outside git, and the tool asks git about the commit the calls name
        env = {**os.environ, "GIT_DIR": merge_ticket.folders_of(repo)[0], "GIT_WORK_TREE": str(repo)}
        for call in calls:
            tool(copy, call, env)
    for done, call in enumerate(calls):
        try:
            tool(real, call, None)
        except BaseException as why:  # the folder changed between the trial and now, or it was stopped by hand
            made = done + isinstance(why, Wrote)
            if not made and isinstance(why, Stop):
                raise
            raise HalfDone(f"{why}\nHALF DONE for commit {sha}: all calls passed on the copy, {made} of {len(calls)} "
                           f"are in the real folder. Made:{typed(calls[:made])}\nLeft, to be typed in {repo}:"
                           f"{typed(calls[made:])}") from why


def words(path: Path, what: str, verdict: str) -> str:
    """The file's words as one line. A report in JSON that gives a verdict has to give this one."""
    text = " ".join(path.read_text().split())
    if not text:
        raise Stop(f"{path} is empty: it holds {what}")
    try:
        report = json.loads(path.read_text())
    except ValueError:
        return text
    if isinstance(report, dict) and report.get("verdict", verdict) != verdict:
        raise Stop(f"{path} gives the verdict {report['verdict']!r}, and only {verdict!r} is recorded here")
    return text


def take_back(repo: Path, sha: str) -> None:
    """Says what became of the commit. It never raises: the refusal that led here is the one that counts."""
    try:
        head = git(repo, "rev-parse", "HEAD").strip()
        if head != sha:
            print(f"the commit {sha} is NOT taken back: HEAD has moved on to {head[:10]} since. No ticket line names it",
                  file=sys.stderr)
            return
        before = git(repo, "rev-parse", f"{sha}^").strip()  # its parent, whatever HEAD was when the run began
        git(repo, "reset", "-q", "--keep", before)
    except (Stop, OSError) as why:
        print(f"the commit {sha} is NOT taken back: {why}", file=sys.stderr)
    else:
        print(f"the commit {sha[:10]} is taken back: the checkout is at {before[:10]} as before", file=sys.stderr)


def ticket(repo: Path, ticket_id: str, states: tuple) -> tuple:
    tickets = diff_check.tickets_of(repo)
    try:
        _, fields = tickets.find(ticket_id)
    except tickets.No as why:
        raise Stop(str(why)) from None
    if fields["status"] not in states:
        raise Stop(f"{ticket_id} is {fields['status']}, and this step needs it {' or '.join(states)}")
    return tickets, fields


def say(ticket_id: str, by: str, text: str, commit: str = "", verdict: str = "") -> list[str]:
    """One `log` call. Everything after `--` is text to the tool, also where it starts with a dash."""
    word = ["--verdict", verdict, "--commit", commit] if verdict else []
    return ["log", f"--by={by}", *word, "--", ticket_id, text]


def merge(a: argparse.Namespace, repo: Path) -> None:
    worktree = a.worktree.resolve()
    tickets, fields = ticket(repo, a.id, ("implementing", "testing"))
    accept = words(a.accept, "the reviewer's own words", "accept")
    subject = next(iter(a.message.read_text().strip().split("\n")), "")
    if not re.search(rf"(?<![A-Za-z0-9]){re.escape(a.id)}(?![0-9])", subject):
        raise Stop(f"the message's first line does not hold {a.id}: {subject!r}")
    taken = merge_ticket.snapshot(repo, worktree)
    base, tip, files = taken
    specs = tickets.pathspecs(", ".join([fields["paths"], *a.also]))
    inside = set(diff_check.changed(repo, base, tip, specs)) if specs else set()
    if outside := [name for name in files if name not in inside]:
        raise Stop(f"outside the paths of {a.id} ({fields['paths']}): {', '.join(outside)}. "
                   "Nothing is changed; --also PATH takes one in")
    sha, files, others = merge_ticket.merge(repo, taken, a.message, a.check, a.looked_at)
    checks = "; ".join(dict.fromkeys([*a.check, merge_ticket.ALWAYS]))
    line = f"merged as one commit, {sha[:10]} ({len(files)} files); checks passed before it: {checks}."
    if others:
        line += (f" Changed by others since the worktree was made: {', '.join(others)}. Looked at: "
                 f"{' '.join(a.looked_at.split())}")
    named = fields["reviewer"] not in ("-", "unknown")
    reviewer = fields["reviewer"] if named else REVIEWER
    calls = [["move", "--", a.id, "testing"]] if fields["status"] == "implementing" else []
    calls += [say(a.id, reviewer, accept, sha, "accept"), say(a.id, "orchestrator", line),
              *([] if named else [["set", "--", a.id, "reviewer", reviewer]]),
              ["move", f"--commit={sha}", "--", a.id, "review"]]
    try:
        moves(repo, calls, sha)
    except HalfDone:
        raise  # the ticket holds lines that name the commit: it stays
    except BaseException as why:
        print(why, file=sys.stderr)  # before the commit is touched
        take_back(repo, sha)
        raise Stop(f"{a.id} is not moved") from why
    print(f"{a.id} is in review with {sha} on {merge_ticket.branch_of(repo)}. Commit agents/tickets; push when you decide to.")
    print(f"when the worktree is no longer needed: {merge_ticket.removal(repo, worktree)}")


def close(a: argparse.Namespace, repo: Path) -> None:
    ticket(repo, a.id, ("review",))
    ready = words(a.ready, "QA's own words", "ready")
    sha = ""
    if re.fullmatch(r"[0-9a-fA-F]{4,40}", a.commit):  # as the ticket tool asks: a name means whatever is there now
        sha = git(repo, "rev-parse", "--verify", "--quiet", "--end-of-options", f"{a.commit}^{{commit}}", ok=(0, 1, 128)).strip()
    if not sha or not sha.startswith(a.commit.lower()):
        raise Stop(f"{a.commit!r} is not the id of a commit this repository has")
    line = " ".join(a.line.split()) or f"QA's ready recorded for commit {sha[:10]}."
    moves(repo, [say(a.id, "qa-release", ready, sha, "ready"), say(a.id, "orchestrator", line),
                 ["move", f"--commit={sha}", f"--why={line}", "--", a.id, "complete"]], sha)
    print(f"{a.id} is complete. Commit agents/tickets.")


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                     allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", required=True)
    m = commands.add_parser("merge", allow_abbrev=False)
    m.add_argument("id")
    m.add_argument("--worktree", type=Path, required=True)
    m.add_argument("--accept", type=Path, required=True)
    m.add_argument("--also", action="append", default=[])
    merge_ticket.options(m)
    c = commands.add_parser("close", allow_abbrev=False)
    c.add_argument("id")
    c.add_argument("--commit", required=True)
    c.add_argument("--ready", type=Path, required=True)
    c.add_argument("--line", default="")
    c.add_argument("--repo", type=Path, default=diff_check.REPO)
    valued = (*merge_ticket.VALUED, "--worktree", "--accept", "--also", "--commit", "--ready", "--line")
    a = parser.parse_args(merge_ticket.as_text(sys.argv[1:] if arguments is None else arguments, valued))
    merge_ticket.clean_environment()
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    try:
        (merge if a.command == "merge" else close)(a, a.repo.resolve())
    except (Stop, OSError, UnicodeError) as why:
        print(f"refused: {why}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
