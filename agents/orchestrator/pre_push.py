"""The checks a change needs before it goes to `dev` or `master`: lists them, runs them, keeps a record of each.

    python3 agents/orchestrator/pre_push.py --list [--base REF]        the checks this change needs, and which path asked for each
    python3 agents/orchestrator/pre_push.py [--base REF] [--only NAME] runs them (the tree must be committed); one record per check
    python3 agents/orchestrator/pre_push.py --skip NAME --by WHO --why "..."   a second party leaves one check out for this commit
    python3 agents/orchestrator/pre_push.py --gate BASE TIP --ref REF  what .githooks/pre-push asks: may TIP go to REF? (exit 1: no)

Which checks: agents/config/test-routing.yaml. Every rule that names a changed path adds its checks; a changed path
no rule names gets every check; a change whose start is not known gets every check.

A check has passed only when its command ended with exit code 0 AND its output has the line a pass prints AND none
of the lines a fault prints. Its record is agents/results/checks/COMMIT/NAME.json: the commit it ran on, the
command, the times, the exit code, the state (passed, failed, skipped) with the reason, the ROM's sha1 when one is
built, and the last lines it printed. A check that did not run has no record, and no record is never a pass.

The gate reads the records from the commit that is pushed, not from the folder on disk. They may be for the pushed
commit itself or for an ancestor from which the pushed commit differs only by files under agents/results/checks/
(so the records can be committed after the checks ran). A check left out counts only with the name of a second
party (the routing file lists them) and a reason. The tool cannot know who typed that name.

What this is, and is not: a hook on this machine that keeps an unchecked change from being pushed by mistake. It
is not GitHub's branch protection: `git push --no-verify`, a checkout without the hook installed
(`git config core.hooksPath .githooks`), or a record written by hand all get past it. Rules that hold on GitHub
are the owner's setting there.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402
import locks  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
ROUTING = "agents/config/test-routing.yaml"
RECORDS = "agents/results/checks"
ZEROS = "0" * 40
KEPT_LINES = 20


class No(Exception):
    """Why the checks cannot be listed, run or judged."""


def git(*words: str, root: Path = REPO) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *words], capture_output=True, text=True)


def routing(root: Path = REPO) -> dict:
    """The routing file, or No with its first fault. Nothing is routed by a table that is not whole."""
    table = conf.load(root / ROUTING)
    kinds = conf.load(root / "agents/config/resources.yaml")["job_kinds"]
    checks = table.get("checks")
    if not isinstance(checks, dict) or not checks:
        raise No(f"{ROUTING} names no checks")
    for name, check in checks.items():
        if not isinstance(check, dict) or check.get("tier") not in table.get("tiers", []) or check.get("kind") not in kinds:
            raise No(f"{ROUTING}: the check {name} needs a tier of {table.get('tiers')} and a kind of job from agents/config/resources.yaml")
        if not isinstance(check.get("command"), list) or not check["command"] or not all(isinstance(word, str) for word in check["command"]):
            raise No(f"{ROUTING}: the check {name} has no command")
        if not isinstance(check.get("pass"), str) or not check["pass"].strip():
            raise No(f"{ROUTING}: the check {name} does not say which line a passing run prints")
        for key in ("pass", "fail", "equal"):
            try:
                groups = re.compile(check[key]).groups if check.get(key) is not None else None
            except (re.error, TypeError):
                raise No(f"{ROUTING}: the check {name}: its `{key}` is not a pattern") from None
            if key == "equal" and groups not in (None, 2):
                raise No(f"{ROUTING}: the check {name}: `equal` needs two numbers in brackets")
    listed = [name for rule in table.get("rules", []) for name in rule.get("checks", [])] + list(table.get("always", []))
    unknown = sorted({name for name in listed if name not in checks})
    if unknown:
        raise No(f"{ROUTING} routes to checks it does not define: {', '.join(unknown)}")
    for rule in table.get("rules", []):
        if not isinstance(rule.get("paths"), list) or not rule["paths"] or not isinstance(rule.get("checks"), list) or not str(rule.get("why", "")).strip():
            raise No(f"{ROUTING}: every rule has paths, checks (which may be empty) and a why")
    return table


def pattern(glob: str) -> re.Pattern:
    """`**` is any folders, `*` is anything but a slash; everything else is itself."""
    out, at = "", 0
    while at < len(glob):
        if glob.startswith("**/", at):
            out, at = out + "(?:.*/)?", at + 3
        elif glob.startswith("**", at):
            out, at = out + ".*", at + 2
        elif glob[at] == "*":
            out, at = out + "[^/]*", at + 1
        else:
            out, at = out + re.escape(glob[at]), at + 1
    return re.compile(out)


def needed(paths: list[str] | None, table: dict) -> tuple[dict[str, list[str]], list[str]]:
    """The checks, each with the reasons it is needed, in the order they run; and the paths no rule names.
    `paths` None: the change's start is not known, so everything is needed."""
    reasons: dict[str, list[str]] = {name: ["run for every change"] for name in table.get("always", [])}
    unknown = []
    if paths is None:
        for name in table["checks"]:
            reasons.setdefault(name, []).append("the change's start is not known: every check")
    for path in paths or []:
        hit = False
        for rule in table["rules"]:
            if any(pattern(glob).fullmatch(path) for glob in rule["paths"]) and not any(pattern(glob).fullmatch(path) for glob in rule.get("except", [])):
                hit = True
                for name in rule["checks"]:
                    reasons.setdefault(name, [])
                    if not any(reason.startswith(f"{rule['why']}: ") for reason in reasons[name]):
                        reasons[name].append(f"{rule['why']}: {path}")
        if not hit:
            unknown.append(path)
    for path in unknown:
        for name in table["checks"]:
            reasons.setdefault(name, []).append(f"no rule knows {path}: every check")
    if any(table["checks"][name].get("needs_rom") for name in reasons) and "build" in table["checks"]:
        reasons.setdefault("build", []).append("a needed check plays or reads the built ROM")
    order = sorted(reasons, key=lambda name: (table["tiers"].index(table["checks"][name]["tier"]), name != "build", list(table["checks"]).index(name)))
    return {name: reasons[name] for name in order}, unknown


def changed(base: str | None, tip: str, root: Path = REPO) -> list[str] | None:
    """The paths that differ between base and tip (a renamed file counts under both names); None when base is not
    known. The checks' own records are left out: they are what the checks wrote, not what they check."""
    if not base or base == ZEROS or git("cat-file", "-e", f"{base}^{{commit}}", root=root).returncode:
        return None
    listed = git("diff", "--name-only", "--no-renames", base, tip, root=root)
    if listed.returncode:
        return None
    return [line for line in listed.stdout.splitlines() if line and not line.startswith(f"{RECORDS}/")]


def judge(check: dict, exit_code: int, output: str) -> tuple[str, str]:
    """(state, why): passed only on exit code 0 with the pass line and without a fault line."""
    text = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", output)
    if exit_code == locks.LOCK_TIMEOUT:
        return "failed", "lock-timeout: it could not have its locks in time and did not run"
    if exit_code == locks.TIMED_OUT:
        return "failed", "timed-out: it ran longer than its kind of job may and was stopped"
    if exit_code != 0:
        return "failed", f"exit code {exit_code}"
    fault = re.search(check["fail"], text, re.M) if check.get("fail") else None
    if fault:
        line = text[text.rfind("\n", 0, fault.start()) + 1:].split("\n", 1)[0]
        return "failed", f"exit code 0, and its output has a line no passing run prints: {line.strip()[:200]}"
    if check.get("equal"):
        pair = re.search(check["equal"], text, re.M)
        if not pair:
            return "failed", f"exit code 0, and its output has no line like /{check['equal']}/"
        if pair.group(1) != pair.group(2):
            return "failed", f"exit code 0, and not everything passed: {pair.group(0)[:200]}"
    if not re.search(check["pass"], text, re.M):
        return "failed", f"exit code 0, and its output does not have the line a passing run prints (/{check['pass']}/)"
    return "passed", ""


def head(root: Path = REPO) -> str:
    return git("rev-parse", "HEAD", root=root).stdout.strip()


def dirty(root: Path = REPO) -> list[str]:
    """Changed or new files that are not check records."""
    listed = git("status", "--porcelain", "--untracked-files=all", root=root).stdout.splitlines()
    return [line[3:] for line in listed if not line[3:].startswith(f"{RECORDS}/")]


def stamp() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def write_record(root: Path, commit: str, name: str, record: dict) -> Path:
    path = root / RECORDS / commit / f"{name}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=1) + "\n")
    return path


def run_check(name: str, check: dict, commit: str, root: Path = REPO) -> dict:
    """Runs one check under its kind's locks and writes its record."""
    started, clock = stamp(), time.monotonic()
    with tempfile.TemporaryFile("w+", errors="replace") as out:
        code = locks.run(f"check-{name}-{commit[:10]}", check["kind"], check["command"], root=root, output=out)
        out.seek(0)
        output = out.read()
    state, why = judge(check, code, output)
    rom = root / "app/pokeemerald.gba"
    plain = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", output)
    record = {"check": name, "commit": commit, "state": state, "why": why, "command": check["command"], "kind": check["kind"], "exit_code": code,
              "started": started, "ended": stamp(), "seconds": round(time.monotonic() - clock, 1), "tree_clean": not dirty(root),
              "rom_sha1": hashlib.sha1(rom.read_bytes()).hexdigest() if rom.is_file() else "no ROM built",
              "last_lines": [line[:300] for line in plain.splitlines() if line.strip()][-KEPT_LINES:]}
    write_record(root, commit, name, record)
    return record


def run(base: str, only: str | None, root: Path = REPO) -> int:
    table = routing(root)
    if dirty(root):
        raise No(f"commit first: a record is for a commit, and this tree has changes ({dirty(root)[0]})")
    commit = head(root)
    checks, unknown = needed(changed(base, commit, root), table)
    if only:
        if only not in checks:
            raise No(f"{only} is not a check this change needs ({', '.join(checks)})")
        checks = {only: checks[only]}
    failed, stopped_at = [], None
    for name in checks:
        tier = table["checks"][name]["tier"]
        if failed and tier != stopped_at:
            print(f"{name}: not run (a check of the tier {stopped_at} failed); no record")
            continue
        record = run_check(name, table["checks"][name], commit, root)
        print(f"{name}: {record['state']} in {record['seconds']} s" + (f": {record['why']}" if record["why"] else ""), flush=True)
        if record["state"] != "passed":
            failed.append(name)
            stopped_at = tier
    print(f"{len(checks) - len(failed)} of {len(checks)} checks passed for {commit[:10]}" + (f"; failed: {', '.join(failed)}" if failed else "")
          + f". The records are in {RECORDS}/{commit}/: commit them before the push.")
    return 1 if failed else 0


def covered(tip: str, root: Path = REPO) -> str:
    """The commit the records must be for: tip, or the nearest ancestor that tip differs from only by check records."""
    commit = tip
    while True:
        parent = git("rev-parse", "--verify", "--quiet", f"{commit}^", root=root)
        if parent.returncode:
            return commit
        files = git("diff", "--name-only", "--no-renames", parent.stdout.strip(), commit, root=root).stdout.splitlines()
        if not files or not all(path.startswith(f"{RECORDS}/") for path in files):
            return commit
        commit = parent.stdout.strip()


def gate(base: str, tip: str, ref: str, root: Path = REPO) -> list[str]:
    """Why tip may not go to ref; an empty list when it may."""
    if tip == ZEROS:
        return [f"{ref} is not deleted from here"]
    try:
        show = git("show", f"{tip}:{ROUTING}", root=root)
        if show.returncode:
            return [f"the pushed commit has no {ROUTING}, so nothing says which checks it needs"]
        table = routing(root)  # the working tree's table must be whole too; the pushed one is compared below
        if show.stdout != (root / ROUTING).read_text():
            return [f"{ROUTING} here is not the one in the pushed commit: check out the commit that is pushed"]
    except (No, conf.ConfError, OSError) as why:
        return [str(why)]
    problems = []
    if ref.endswith("/master") and table.get("master", {}).get("pushes_allowed") is not True:
        problems.append(f"no push to master: {table.get('master', {}).get('why', 'it is not allowed in ' + ROUTING)}")
    if base != ZEROS and git("merge-base", "--is-ancestor", base, tip, root=root).returncode:
        return problems + [f"not a fast-forward: {ref} has commits this push would drop"]
    checks, _ = needed(changed(base, tip, root), table)
    commit = covered(tip, root)
    for name in checks:
        shown = git("show", f"{tip}:{RECORDS}/{commit}/{name}.json", root=root)
        if shown.returncode:
            problems.append(f"{name}: no record for {commit[:10]} in the pushed commit (a check without a record has not passed)")
            continue
        try:
            record = json.loads(shown.stdout)
            assert isinstance(record, dict)
        except (ValueError, AssertionError):
            problems.append(f"{name}: its record cannot be read")
            continue
        if record.get("commit") != commit or record.get("check") != name:
            problems.append(f"{name}: its record is for another commit or another check")
        elif record.get("state") == "skipped":
            if record.get("by") not in table.get("second_parties", []) or not str(record.get("why", "")).strip():
                problems.append(f"{name}: left out without the name of a second party ({', '.join(table.get('second_parties', []))}) and a reason")
        elif record.get("state") != "passed":
            problems.append(f"{name}: {record.get('state')}: {record.get('why')}")
        elif record.get("tree_clean") is not True:
            problems.append(f"{name}: it ran on a tree with changes that were not committed")
    return problems


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base", default="origin/dev", help="where the change starts (default: origin/dev)")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--only")
    parser.add_argument("--skip")
    parser.add_argument("--by")
    parser.add_argument("--why")
    parser.add_argument("--gate", nargs=2, metavar=("BASE", "TIP"))
    parser.add_argument("--ref", default="refs/heads/dev")
    args = parser.parse_args(arguments)
    try:
        if args.gate:
            problems = gate(args.gate[0], args.gate[1], args.ref)
            for problem in problems:
                print(f"no push to {args.ref}: {problem}", file=sys.stderr)
            return 1 if problems else 0
        table = routing()
        base = git("rev-parse", "--verify", "--quiet", f"{args.base}^{{commit}}").stdout.strip() or None
        if args.skip:
            if args.skip not in table["checks"] or args.by not in table.get("second_parties", []) or not (args.why or "").strip():
                raise No(f"a check is left out with its name, --by one of {', '.join(table.get('second_parties', []))} and --why with the reason")
            path = write_record(REPO, head(), args.skip, {"check": args.skip, "commit": head(), "state": "skipped", "by": args.by, "why": args.why.strip(),
                                                          "recorded": stamp()})
            print(f"{args.skip}: left out for {head()[:10]} by {args.by}; the record is {path.relative_to(REPO)}")
            return 0
        if args.list:
            checks, unknown = needed(changed(base, "HEAD"), table)
            for name, reasons in checks.items():
                check = table["checks"][name]
                print(f"{name} ({check['tier']}): {' '.join(check['command'])}\n    " + "\n    ".join(reasons[:4]) + (f"\n    and {len(reasons) - 4} more" if len(reasons) > 4 else ""))
            hook = git("config", "--get", "core.hooksPath").stdout.strip()
            print(f"{len(checks)} of {len(table['checks'])} checks for the change from {args.base if base else 'an unknown start'} to HEAD"
                  + (f"; {len(unknown)} paths no rule knows" if unknown else "")
                  + f". The hook is {'installed' if hook == '.githooks' else 'NOT installed'} in this checkout (git config core.hooksPath .githooks).")
            return 0
        return run(base, args.only)
    except (No, conf.ConfError, OSError) as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
