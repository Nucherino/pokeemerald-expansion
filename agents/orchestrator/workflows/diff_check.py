#!/usr/bin/env python3
"""Do the files under a ticket's paths still read as its reviewer read them? It only reads.

    python3 agents/orchestrator/workflows/diff_check.py TIP ID [ID ...] [--repo DIR]

For each ticket: the files under its paths that differ between the commit of its reviewer's newest verdict and TIP.
One line a ticket. Exit code 1 when a file differs or a ticket has no reviewer's verdict.
"""
import argparse
import importlib.util
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]  # agents/orchestrator/workflows/ is three folders down


class Stop(Exception):
    """Why a command ends without doing what it was asked."""


def git(repo, *words: str, env: dict | None = None, ok: tuple = (0,)) -> str:
    run = subprocess.run(["git", "-C", str(repo), *words], capture_output=True, env=env,
                         encoding="utf-8", errors="surrogateescape")
    if run.returncode not in ok:
        raise Stop(f"git {' '.join(words)[:200]}\n{(run.stdout + run.stderr).strip()[-2000:]}")
    return run.stdout


def tickets_of(repo):
    """The repository's ticket tool as a module, so that a ticket is read the way the tool reads it."""
    spec = importlib.util.spec_from_file_location("ticket_of_repo", Path(repo) / "agents" / "tickets" / "ticket.py")
    module = importlib.util.module_from_spec(spec)
    was, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = was
    return module


def changed(repo, one: str, other: str, specs: list[str]) -> list[str]:
    """The files of these pathspecs that are not the same in two commits or trees."""
    found = git(repo, "diff-tree", "-r", "-z", "--no-renames", "--name-only", one, other, "--", *specs)
    return [name for name in found.split("\0") if name]


def look(repo, tip: str, ticket_id: str) -> tuple[bool, str]:
    """(is the reviewer's word still good for TIP, the line that says it) for one ticket."""
    tickets = tickets_of(repo)
    try:
        path, fields = tickets.find(ticket_id)
    except tickets.No as why:
        return False, f"{ticket_id}: {why}"
    given = [v for v in tickets.verdicts(tickets.body_of(path)) if tickets.person(v[0]) != tickets.person(tickets.QA)]
    if not given:
        return False, f"{ticket_id}: NO REVIEWER VERDICT"
    _, verdict, commit = given[-1]
    specs = tickets.pathspecs(fields["paths"])
    if not specs:
        return False, f"{ticket_id}: its paths name nothing that can be compared"
    differ = changed(repo, commit, tip, specs)
    return not differ, (f"{ticket_id}: {verdict} for {commit[:10]} -> {tip[:10]}: "
                        + ("CHANGED: " + ", ".join(differ) if differ else "same under its paths"))


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tip")
    parser.add_argument("ids", nargs="+", metavar="ID")
    parser.add_argument("--repo", type=Path, default=REPO)
    a = parser.parse_args(arguments)
    good = True
    try:
        tip = git(a.repo, "rev-parse", "--verify", "--end-of-options", f"{a.tip}^{{commit}}").strip()
        for ticket_id in a.ids:
            same, line = look(a.repo, tip, ticket_id)
            good = good and same
            print(line)
    except (Stop, OSError) as why:
        print(f"refused: {why}", file=sys.stderr)
        return 1
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
