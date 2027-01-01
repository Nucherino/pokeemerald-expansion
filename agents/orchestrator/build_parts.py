"""Builders on machines of their own: the way a machine's work and report go onto its branch, and the way they come back.

    python3 agents/orchestrator/build_parts.py publish --branch claude/build-slot-N --report FILE [--remote NAME]     on a builder's machine, at the end
    python3 agents/orchestrator/build_parts.py list [--remote NAME]     on the orchestrator's machine: what each fetched branch holds
    python3 agents/orchestrator/build_parts.py merge --into BRANCH REF ...     there too: the accepted ones, in the order given, into the landing branch

A builder's brief is agents/orchestrator/BUILDER.md; the order of events is in docs/WORKFLOWS.md, "Builders on machines
of their own". Nothing here starts a machine, a session or a check, writes the queue or a ticket, or fetches for `list`
and `merge`. Only `publish` pushes, and only the machine's own branch. It is a script beside gate_parts.py and not a
word of it: that one moves the records of ONE commit and may never merge (a record counts for no merge), this one moves
commits. What both need (git's calls, a commit made without touching the checkout) is taken from there.

The report is one JSON file, agents/results/builds/TICKET.from-XXXXXXXX.json (the first eight digits of COMMIT, where
the work began), added by the last commit of the branch and by nothing else. Its fields, all of them and no other:
    ticket    the ticket's id                          slot      the machine's slot, a number
    from      COMMIT: the full id the work began at    commit    the full id of the last commit of the work
    summary   the builder's own words, a few lines
    checks    a list: {"command", "exit_code", "result"}, the result being the line that counts (empty when nothing ran)
    review    {"verdict", "commit", "fix_rounds", "findings"}: accept, fix or reject as the reviewer said last, or
              not-reviewed; the commit the reviewer read last (null when not reviewed); 0 to 2; and a list of {"finding", "must_fix", "fixed"}
    not_done  what was not done or not checked ("nothing" when it is so)
    minutes   how long the machine worked on it
Refused: a field that is missing, unknown or of another form (a text that is no valid Unicode too); an accept of another commit than `commit`, or beside a
must-fix that is not fixed; a work in which any one commit changes a file outside the ticket's paths (as COMMIT's own
ticket file names them) or one of KEPT, the files of the orchestrator alone. Every commit is asked, not the sum of them:
what one commit adds and a later one takes out is merged with them, and stays in the history. And a `from` that no
fetched branch but a builder's own holds: it is not where the orchestrator had the work begin, and a commit before it
would be asked by nobody. `publish` asks this before it pushes, `list` and `merge` ask
it again of the branch: a machine could have pushed by hand.

`publish` needs the checkout to be that slot's builder's machine (git's setting monotype.buildSlot) with the hook
installed, and nothing in it that is not committed. It leaves the checkout as it is. It never forces: a branch that holds
commits which the work does not start from is refused, for they may be another ticket's that nobody merged yet.

`merge` reads every branch first and merges none when one of them is not published whole or has no accept. BRANCH is the
one checked out, and never dev, master or a machine's. What a branch brings beside the ticket's paths, because it began
at a commit BRANCH does not hold, is refused too. At the first conflict it puts the checkout back to before that merge,
names the files and stops: what was merged before it stays. That a reviewer accepted is the machine's own word; the
orchestrator's reading of the change comes before this. Nor does it ask whether the report's checks passed: `list` shows it.
Exit code 0: done, or every branch reads. 1: a conflict, or a branch of the list that does not read. 2: refused.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(1, str(Path(__file__).resolve().parents[1] / "tickets"))
import pre_push  # noqa: E402
import ticket as tickets  # noqa: E402
from gate_parts import REPO, No, ancestor, blob_of, commit_of, commit_with, git, said  # noqa: E402

REPORTS = "agents/results/builds"
SHA = re.compile(r"[0-9a-f]{40}")
TICKET = re.compile(r"[A-Z]{2,5}-[0-9]{1,4}")
REF = re.compile(rf"(?:refs/remotes/)?(?:[A-Za-z0-9._-]+/)?{pre_push.BUILD_BRANCH.pattern}")
VERDICTS = ("accept", "fix", "reject", "not-reviewed")  # a reviewer's three words, as agents/tickets/ticket.py takes them, and none
MOST_ROUNDS = 2  # a fix round is another build and another review; after two the ticket goes back to the orchestrator
# the orchestrator's alone, also where a ticket's paths hold their folder
KEPT = ["agents/tickets/open", "agents/tickets/archive", "agents/tickets/BOARD.md", "agents/tickets/CLOSED.md",
        "agents/orchestrator/queue.json", "agents/orchestrator/authorized_jobs.json", REPORTS]
NOT_INTO = re.compile(r"dev|master|main|claude/(?:build|check|pool)-slot-.*")


# -- the report ----------------------------------------------------------------------------------------------------
def text(value) -> bool:
    return string(value) and bool(value.strip())


def string(value) -> bool:
    """A text that can be printed: JSON may hold half a character ("\\ud800"), at which print() stops."""
    return isinstance(value, str) and not re.search(r"[\ud800-\udfff]", value)


def number(value) -> bool:
    return type(value) in (int, float) and 0 <= value < float("inf")


FIELDS = {
    "ticket": lambda value: isinstance(value, str) and bool(TICKET.fullmatch(value)),
    "slot": lambda value: type(value) is int and 1 <= value <= 99,
    "from": lambda value: isinstance(value, str) and bool(SHA.fullmatch(value)),
    "commit": lambda value: isinstance(value, str) and bool(SHA.fullmatch(value)),
    "summary": text,
    "checks": lambda value: isinstance(value, list),
    "review": lambda value: isinstance(value, dict),
    "not_done": text,
    "minutes": number,
}
CHECK = {"command": text, "exit_code": lambda value: type(value) is int, "result": string}
REVIEW = {
    "verdict": lambda value: value in VERDICTS,
    "commit": lambda value: value is None or isinstance(value, str) and bool(SHA.fullmatch(value)),
    "fix_rounds": lambda value: type(value) is int and 0 <= value <= MOST_ROUNDS,
    "findings": lambda value: isinstance(value, list),
}
FINDING = {"finding": text, "must_fix": lambda value: type(value) is bool, "fixed": lambda value: type(value) is bool}


def form_fault(value, fields: dict, where: str) -> str:
    if not isinstance(value, dict):
        return f"{where} is not a list of fields"
    if missing := [name for name in fields if name not in value]:
        return f"{where} has no {', '.join(missing)}"
    if unknown := [str(name) for name in value if name not in fields]:
        return f"{where} has a field that is not defined: {line(', '.join(unknown))}"
    if wrong := [name for name, right in fields.items() if not right(value[name])]:
        return f"{where}: {wrong[0]} is not of its form ({json.dumps(value[wrong[0]])[:80]})"
    return ""


def report_fault(report) -> str:
    """'' when the report is whole by itself: every field there, each of its form, and the verdict fitting the rest."""
    if why := form_fault(report, FIELDS, "the report"):
        return why
    for fields, where, those in ((CHECK, "a check of the report", report["checks"]), (REVIEW, "the report's review", [report["review"]])):
        if why := next((why for one in those if (why := form_fault(one, fields, where))), ""):
            return why
    review = report["review"]
    if why := next((why for one in review["findings"] if (why := form_fault(one, FINDING, "a finding of the report"))), ""):
        return why
    if (review["commit"] is None) != (review["verdict"] == "not-reviewed"):
        return "the report's review names a commit when there was a review, and null when there was none"
    if review["verdict"] == "accept":
        if review["commit"] != report["commit"]:
            return f"the report says accept of {review['commit'][:10]}, and the work ends at {report['commit'][:10]}"
        if open_ones := [one["finding"] for one in review["findings"] if one["must_fix"] and not one["fixed"]]:
            return f"the report says accept beside a must-fix that is not fixed: {line(open_ones[0])[:120]}"
        if not report["checks"]:
            return "the report says accept and names no check that ran"
    return ""


def report_path(report: dict) -> str:
    return f"{REPORTS}/{report['ticket']}.from-{report['from'][:8]}.json"


def line(words: str) -> str:
    """The words on one line, what is not printable (a terminal's control characters) as its escape."""
    return "".join(sign if sign.isprintable() else sign.encode("unicode_escape").decode() for sign in " ".join(words.split()))


def files_between(old: str, new: str, *more: str) -> list[str]:
    return [name for name in said("diff", "--name-only", "--no-renames", "-z", old, new, *more).split("\0") if name]


def outside(report: dict, held: str, kept: list[str]) -> list[str]:
    """The files that are not the ticket's to change and that a commit of the work changes, each with the first such
    commit. Asked is every commit that `held` does not hold, a merge against each of its parents: a file that one commit
    adds and the next removes shows in no comparison of the two ends, and is in the history all the same."""
    began, name = report["from"], report["ticket"]
    there = [path for path in said("ls-tree", "-r", "--name-only", began, "--", "agents/tickets/open").splitlines()
             if re.fullmatch(rf"agents/tickets/open/{name}(?:-.*)?\.md", path)]
    if len(there) != 1:
        raise No(f"{began[:10]} does not hold one open ticket {name}, so nothing says which paths are its")
    found = re.search(r"(?m)^paths: *(.*)$", said("show", f"{began}:{there[0]}").split("\n---", 1)[0])
    paths = found[1] if found else ""
    if why := tickets.paths_fault(paths):
        raise No(f"{name}: {why}")
    other: dict[str, str] = {}
    for row in said("rev-list", "--reverse", "--topo-order", "--parents", report["commit"], f"^{held}").splitlines():
        commit, *parents = row.split()
        for parent in parents or [said("hash-object", "-t", "tree", "/dev/null").strip()]:  # a commit without a parent adds all it holds
            allowed = set(files_between(parent, commit, "--", *tickets.pathspecs(paths)))
            barred = set(files_between(parent, commit, "--", *kept))
            for path in files_between(parent, commit):
                if path in barred or (path not in allowed and not path.startswith(f"{REPORTS}/")):
                    other.setdefault(path, commit)
    return [f"{path} (in {commit[:10]})" for path, commit in other.items()]


def work_fault(report: dict) -> str:
    """'' when the commits the report names are here and each commit of the work changes the ticket's own files alone."""
    for name in ("from", "commit"):
        commit_of(report[name])
    if not ancestor(report["from"], report["commit"]):
        return f"the work ({report['commit'][:10]}) does not start from {report['from'][:10]}"
    holders = said("for-each-ref", "--format=%(refname)", "--contains", report["from"], "refs/remotes").splitlines()
    if all("/claude/build-slot-" in ref for ref in holders):
        return f"the report's from, {report['from'][:10]}, is on no fetched branch but a builder's own: it is COMMIT, where the work began, and FROM is fetched"
    if other := outside(report, report["from"], KEPT):
        return f"the work changes what is not the ticket's: {', '.join(other[:5])}" + (f" and {len(other) - 5} more" if len(other) > 5 else "")
    return ""


def published(ref: str) -> tuple[dict, str]:
    """(the report, the branch's last commit) of a builder's branch, or No with why it is not published whole."""
    tip, slot = commit_of(ref), REF.fullmatch(ref)[1]
    _, *parents = said("rev-list", "--parents", "-n", "1", tip).split()
    added = said("diff", "--name-status", "--no-renames", parents[0], tip).splitlines() if len(parents) == 1 else []
    if len(added) != 1 or not added[0].startswith(f"A\t{REPORTS}/"):
        raise No(f"no report: its last commit {tip[:10]} is not one that adds a report and nothing else")
    path = added[0][2:]
    try:
        report = json.loads(git("cat-file", "blob", f"{tip}:{path}").stdout)
    except (ValueError, RecursionError):
        raise No(f"{path} cannot be read as JSON") from None
    if why := report_fault(report):
        raise No(why)
    if (report_path(report), str(report["slot"]), report["commit"]) != (path, slot, parents[0]):
        raise No(f"the report names another ticket, slot, start or commit than where it lies ({path}, slot {slot}, on {parents[0][:10]})")
    if why := work_fault(report):
        raise No(why)
    return report, tip


# -- the three words -----------------------------------------------------------------------------------------------
def publish(args) -> int:
    slot = pre_push.BUILD_BRANCH.fullmatch(args.branch)
    if not slot:
        raise No(f"{args.branch} is not a builder's own branch (claude/build-slot-N)")
    if git("config", "--get", pre_push.BUILD_SLOT).returncode or pre_push.build_branch(REPO) != args.branch:
        raise No(f"this checkout is not the builder's machine of {args.branch}: `git config {pre_push.BUILD_SLOT} {slot[1]}` says so (BUILDER.md, step 1)")
    if not pre_push.hooked():
        raise No(f"the hook is not installed here: {pre_push.INSTALL}")
    if dirty := said("status", "--porcelain", "--untracked-files=all"):
        raise No(f"the checkout holds what is not committed: {dirty.splitlines()[0]}")
    try:
        report = json.loads(args.report.read_bytes())
    except (ValueError, RecursionError):
        raise No(f"{args.report} cannot be read as JSON") from None
    if why := report_fault(report):
        raise No(why)
    head = pre_push.head(REPO)
    if report["commit"] != head or str(report["slot"]) != slot[1]:
        raise No(f"the report is of {report['commit'][:10]} on slot {report['slot']}, and this is {head[:10]} on slot {slot[1]}")
    if why := work_fault(report):
        raise No(why)
    path = report_path(report)
    if not git("cat-file", "-e", f"{head}:{path}").returncode:
        raise No(f"{path} is in the work already: a report is added once, by this script")
    target = f"refs/heads/{args.branch}"
    there = said("ls-remote", args.remote, target).split()
    if there:
        said("fetch", "--quiet", "--no-tags", args.remote, target)
        if not ancestor(there[0], head):
            old = git("show", f"{there[0]}:{path}")
            if not old.returncode and json.loads(old.stdout) == report:
                print(f"already published: {args.branch} holds this report as {there[0]}")
                return 0
            raise No(f"{args.branch} holds {there[0][:10]}, which this work does not start from: nothing is pushed over it. "
                     "The orchestrator merges that branch, or deletes it, before the slot's next ticket")
    args.report.write_text(json.dumps(report, indent=1) + "\n")  # as it is stored
    verdict = report["review"]["verdict"]
    made = commit_with({path: blob_of(args.report)}, head, [head], f"{report['ticket']}: the builder's report ({verdict}, {report['minutes']} minutes)")
    said("push", "--quiet", args.remote, f"{made}:{target}")
    print(f"{report['ticket']}: {verdict}, {report['minutes']} minutes; published on {args.branch} as {made}")
    return 0


def listing(args) -> int:
    refs = said("for-each-ref", "--format=%(refname)", f"refs/remotes/{args.remote}/claude/build-slot-*").splitlines()
    refs = sorted((ref for ref in refs if REF.fullmatch(ref)), key=lambda ref: int(REF.fullmatch(ref)[1]))
    unread = 0
    for ref in refs:
        name = ref.removeprefix("refs/remotes/")
        try:
            report, tip = published(ref)
        except No as why:
            unread += 1
            print(f"{name}: NOT PUBLISHED: {line(str(why))}")
            continue
        review, bad = report["review"], [one for one in report["checks"] if one["exit_code"]]
        rounds = f" after {review['fix_rounds']} fix round{'s' * (review['fix_rounds'] != 1)}" if review["commit"] else ""
        print(f"{name}: {report['ticket']}: {review['verdict']}{rounds}; {len(report['checks']) - len(bad)} of {len(report['checks'])} checks ended with 0; "
              f"{len(files_between(report['from'], report['commit']))} files changed from {report['from'][:10]}; {report['minutes']} minutes; its last commit is {tip[:10]}"
              + ("; merged here already" if ancestor(tip, "HEAD") else ""))
        print(f"  summary: {line(report['summary'])[:400]}")
        for one in bad:
            print(f"  exit code {one['exit_code']}: {line(one['command'])[:120]}: {line(one['result'])[:200]}")
        for one in review["findings"]:
            print(f"  {'must-fix' if one['must_fix'] else 'finding'}, {'fixed' if one['fixed'] else 'NOT fixed'}: {line(one['finding'])[:300]}")
        print(f"  not done: {line(report['not_done'])[:400]}")
    print(f"{len(refs)} builders' branches fetched from {args.remote}: {len(refs) - unread} published, {unread} not")
    return 1 if unread else 0


def merge(args) -> int:
    branch = f"refs/heads/{args.into.removeprefix('refs/heads/')}"
    if NOT_INTO.fullmatch(branch.removeprefix("refs/heads/")):
        raise No(f"{args.into} is no landing branch: this script merges into neither dev nor master, nor into a machine's branch")
    if pre_push.build_branch(REPO) is not None:
        raise No("this is a builder's machine, and only the orchestrator's merges")
    here = git("symbolic-ref", "--quiet", "HEAD").stdout.decode().strip()  # whole: git's short form of dev is heads/dev where a tag has that name too
    if here != branch:
        raise No(f"{args.into} is not the branch that is checked out ({here or 'none is'}): check it out first")
    if dirty := said("status", "--porcelain", "--untracked-files=all"):
        raise No(f"the checkout holds what is not committed: {dirty.splitlines()[0]}")
    if odd := [ref for ref in args.refs if not REF.fullmatch(ref)]:
        raise No(f"{odd[0]} is not a builder's branch (origin/claude/build-slot-N)")
    found = []
    for ref in args.refs:  # all of them, before anything is merged
        try:
            report, tip = published(ref)
            if report["review"]["verdict"] != "accept":
                raise No(f"its reviewer's verdict is {report['review']['verdict']}")
            if other := outside(report, "HEAD", KEPT[:-1]):  # an earlier report of the ticket may come along
                raise No(f"it brings what is not the ticket's and not in {args.into}, from before its start {report['from'][:10]}: {', '.join(other[:5])}")
        except No as why:
            raise No(f"{ref}: {why}. Nothing is merged") from None
        if any(tip == other for _, _, other in found):
            raise No(f"{ref} is named twice. Nothing is merged")
        found.append((ref, report, tip))
    merged = []
    for ref, report, tip in found:
        name = report["ticket"]
        if ancestor(tip, "HEAD"):
            print(f"{name} ({ref}): {args.into} holds it already")
            continue
        done = git("merge", "--no-ff", "--no-edit", "-m", f"Merge {name} from {ref.removeprefix('refs/remotes/')} into {args.into}", tip)
        if done.returncode:
            files = [path for path in git("diff", "--name-only", "--diff-filter=U", "-z").stdout.decode(errors="replace").split("\0") if path]
            git("merge", "--abort")
            why = f"a conflict in {', '.join(files)}" if files else f"git merge failed: {line((done.stderr + done.stdout).decode(errors='replace'))[-300:]}"
            print(f"STOPPED at {name} ({ref}): {why}. Nothing of it is in {args.into}; merged before it: {', '.join(merged) or 'none'}; "
                  f"not tried: {', '.join(one['ticket'] for _, one, _ in found[found.index((ref, report, tip)) + 1:]) or 'none'}")
            return 1
        merged.append(name)
        print(f"{name} ({ref}): merged into {args.into} as {pre_push.head(REPO)[:10]}")
    print(f"{len(merged)} merged into {args.into}. Nothing is pushed")
    return 0


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    words = parser.add_subparsers(dest="word", required=True)
    p = words.add_parser("publish")
    p.add_argument("--branch", required=True, help="this machine's own branch, claude/build-slot-N")
    p.add_argument("--report", required=True, type=Path, help="the report, a JSON file outside what git tracks")
    p.add_argument("--remote", default="origin")
    i = words.add_parser("list")
    i.add_argument("--remote", default="origin", help="whose fetched branches are read (nothing is fetched)")
    m = words.add_parser("merge")
    m.add_argument("--into", required=True, metavar="BRANCH", help="the landing branch, which is checked out")
    m.add_argument("refs", nargs="+", metavar="REF", help="the accepted builders' branches, in the order they are merged")
    args = parser.parse_args(arguments)
    try:
        return {"publish": publish, "list": listing, "merge": merge}[args.word](args)
    except (No, pre_push.No, tickets.No, OSError, ValueError) as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
