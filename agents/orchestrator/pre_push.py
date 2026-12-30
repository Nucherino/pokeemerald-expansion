"""The checks a change needs before it goes to `dev` or `master`: lists them, runs them, keeps a record of each.

    python3 agents/orchestrator/pre_push.py --list [--base REF]        the checks this change needs, and which path asked for each
    python3 agents/orchestrator/pre_push.py [--base REF] [--only NAME] runs them (the tree must be committed); one record per check
    python3 agents/orchestrator/pre_push.py --skip NAME --by WHO --why "..."   a second party leaves one check out for this commit
    python3 agents/orchestrator/pre_push.py --approve NAME --by WHO --why "..." [--base REF]   a second party's word for the guarded files changed
    python3 agents/orchestrator/pre_push.py --gate BASE TIP --ref REF [--remote NAME]   what .githooks/pre-push asks: may TIP go to REF? (exit 1: no)

Which checks: agents/config/test-routing.yaml. Every rule that names a changed path adds its checks; a changed path
no rule names gets every check; a change whose start is not known gets every check.

A commit is not judged by its own table alone. The gate takes the table the branch holds now (BASE's) as well as
the pushed one: a check either asks for is needed, a check the branch's table asks for must have run as that table
defines it (the same command, judged by its lines), and the second parties are the branch's. A push that changes
the table itself (anything but its comments) is asked for every check of both tables. So a push cannot empty the
table, redefine a check or name its own second party for itself, neither at once nor for the push after it;
changing a check's entry in the table (its command, its kind, its lines) takes a second party's word for that
commit (--skip). A branch that holds no table yet gets every check.

The table's `guards` name the files a check or the gate runs from: a push can change the script a check runs together
with what it checks, and the script's own pass says nothing then. A push that changes a guarded file needs
agents/results/checks/COMMIT/guard-NAME.json (--approve) in the pushed commit, by one of the branch's second parties,
with a reason, naming exactly the files of that guard the push changes. The guards of the branch's table and of the
pushed one both count, so a push cannot drop a guard for itself. A table that has `guards` is whole only while every
script and test folder that a check's command names is guarded. When the change's start is not known, every guarded
file the commit holds counts as changed.

A check has passed only when its command ended with exit code 0 AND its output has the line a pass prints AND none
of the lines a fault prints. Its record is agents/results/checks/COMMIT/NAME.json: the commit it ran on, the
command, the times, the exit code, the state (passed, failed, skipped) with the reason, the ROM's sha1 when one is
built, the lines it was judged on and the last lines it printed. A check that did not run has no record, and no
record is never a pass. The gate judges a record again from what it holds: a record that says `passed` beside
another command, another exit code or lines that do not pass is refused. A check that plays the ROM counts only
with the sha1 of the ROM the build's record names; `--only` runs such a check only after that build.

The gate reads the records from the commit that is pushed, not from the folder on disk. They may be for the pushed
commit itself or for an ancestor from which the pushed commit differs only by files under agents/results/checks/
(so the records can be committed after the checks ran; a later run or `--skip` writes for that same commit). The
records are for one commit: a merge commit is another commit and needs its own run, so bring work to `dev` by
fast-forward. A check left out counts only with the name of a second party and a reason. The tool cannot know who
typed that name.

`master` takes a push only while the routing file allows it AND the pushed commit is already in the remote's `dev`
as this checkout last saw it: what opens `master` has been through `dev`'s gate first, in an earlier push, with
every check (it changes the table). `master`'s own table judges as well, over everything since `master`: a batch
of several pushes to `dev` needs its checks run once more for the whole of it (`--base origin/master`), and those
records pushed to `dev`, before it goes to `master`. A build that was left out leaves no ROM to tie a play check
to: the play checks then need a second party's word too.

What this is, and is not: a hook on this machine that keeps an unchecked change from being pushed by mistake. It
is not GitHub's branch protection: `git push --no-verify`, a checkout without the hook installed
(`git config core.hooksPath .githooks`), a record written by hand in the right form, or a commit that changes this
script or what it runs from (the hook's file, conf.py; the hook runs the scripts of the checkout that pushes, so a
changed script can stop asking for the guards too) all get past it. A guard covers the files it names, not what
those files import or read. Rules that hold on GitHub are the owner's setting there.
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
RESOURCES = "agents/config/resources.yaml"
DEFINES = ("command", "kind", "tier", "pass", "fail", "equal", "needs_rom")  # what a check is
RECORDS = "agents/results/checks"
ZEROS = "0" * 40
KEPT_LINES = 20


class No(Exception):
    """Why the checks cannot be listed, run or judged."""


def git(*words: str, root: Path = REPO) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *words], capture_output=True, text=True)


def routing(root: Path = REPO) -> dict:
    """The routing file, or No with its first fault. Nothing is routed by a table that is not whole."""
    return whole(conf.load(root / ROUTING), conf.load(root / RESOURCES).get("job_kinds"))


def table_at(commit: str | None, root: Path = REPO) -> dict | None:
    """The routing table as a commit holds it. None: the commit is not known, or holds none that can be used."""
    if not commit or commit == ZEROS:
        return None
    table, kinds = git("show", f"{commit}:{ROUTING}", root=root), git("show", f"{commit}:{RESOURCES}", root=root)
    if table.returncode or kinds.returncode:
        return None
    try:
        return whole(conf.loads(table.stdout, ROUTING), conf.loads(kinds.stdout, RESOURCES).get("job_kinds"))
    except (No, conf.ConfError, AttributeError, TypeError):
        return None


def whole(table, kinds) -> dict:
    if not isinstance(table, dict) or not isinstance(kinds, dict):
        raise No(f"{ROUTING} or {RESOURCES} is not a table")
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
    if "guards" in table:  # a table from before the guards stays whole: the gate still reads it as a branch's table
        guarded_in_full(table)
    return table


def guarded_in_full(table: dict) -> None:
    """No unless every guard is whole and every script and test folder a check's command names has one."""
    guards, names = table["guards"], set()
    if not isinstance(guards, list):
        raise No(f"{ROUTING}: `guards` is not a list")
    for guard in guards:
        if (not isinstance(guard, dict) or not re.fullmatch(r"[a-z0-9-]+", str(guard.get("name", ""))) or guard["name"] in names
                or not isinstance(guard.get("paths"), list) or not guard["paths"] or not all(isinstance(glob, str) for glob in guard["paths"])
                or not str(guard.get("why", "")).strip()):
            raise No(f"{ROUTING}: every guard has a name of its own (small letters, digits, -), paths and a why")
        names.add(guard["name"])
    globs = [pattern(glob) for guard in guards for glob in guard["paths"]]
    for name, check in table["checks"].items():
        for word in check["command"]:
            if word.startswith("-") or not ("/" in word or word.endswith((".py", ".sh"))):
                continue
            word = word.removeprefix("./").rstrip("/")
            # a folder of tests (no dot in its last name) is guarded as a whole: what lies in it and below it
            files = [word] if "." in word.rsplit("/", 1)[-1] else [f"{word}/file", f"{word}/folder/file"]
            if not all(any(glob.fullmatch(file) for glob in globs) for file in files):
                raise No(f"{ROUTING}: no guard names {word}, which the check {name} runs")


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


def guarded(base: str | None, tip: str, table: dict, older: dict | None, root: Path = REPO) -> dict[str, tuple[list[str], str]]:
    """For each guard, of the branch's table or of the pushed one, that covers a changed path: those paths and why it
    is guarded. A change whose start is not known counts as a change of every file the commit holds."""
    words = ["ls-tree", "-r", "--name-only", "-z", tip] if changed(base, tip, root) is None else ["diff", "--name-only", "--no-renames", "-z", base, tip]
    paths = [path for path in git(*words, root=root).stdout.split("\0") if path and not path.startswith(f"{RECORDS}/")]  # -z: no name is quoted
    found: dict[str, tuple[list[str], str]] = {}
    for guard in [*(older or {}).get("guards", []), *table.get("guards", [])]:
        hit = {path for path in paths if any(pattern(glob).fullmatch(path) for glob in guard["paths"])}
        if hit:
            had, why = found.get(guard["name"], ([], guard["why"]))
            found[guard["name"]] = (sorted(hit | set(had)), why)
    return found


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


def judged_on(check: dict, text: str) -> list[str]:
    """The lines a pass was read from (the pass line, the line with the two numbers): they may stand above the last lines kept."""
    lines = []
    for key in ("pass", "equal"):
        found = re.search(check[key], text, re.M) if check.get(key) else None
        if found:
            line = text[text.rfind("\n", 0, found.start()) + 1:].split("\n", 1)[0][:300]
            lines += [line] if line not in lines else []
    return lines


def rom_sha1(root: Path = REPO) -> str:
    rom = root / "app/pokeemerald.gba"
    return hashlib.sha1(rom.read_bytes()).hexdigest() if rom.is_file() else "no ROM built"


def vouches(record: dict, check: dict) -> str:
    """'' when a record that says `passed` is one of this check as it is defined; else what does not fit."""
    if record.get("command") != check["command"] or record.get("kind") != check["kind"]:
        return "its record is of another command than the table defines for it"
    if record.get("exit_code") != 0 or type(record.get("exit_code")) is not int:
        return f"its record says passed with exit code {record.get('exit_code')}"
    lines = [line for line in [*(record.get("judged_on") or []), *(record.get("last_lines") or [])] if isinstance(line, str)]
    state, why = judge(check, 0, "\n".join(lines))
    if state != "passed":
        return f"its record says passed, and the lines it holds do not: {why}"
    if record.get("tree_clean") is not True:
        return "it ran on a tree with changes that were not committed"
    return ""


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
    plain = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", output)
    record = {"check": name, "commit": commit, "state": state, "why": why, "command": check["command"], "kind": check["kind"], "exit_code": code,
              "started": started, "ended": stamp(), "seconds": round(time.monotonic() - clock, 1), "tree_clean": not dirty(root),
              "rom_sha1": rom_sha1(root), "judged_on": judged_on(check, plain),
              "last_lines": [line[:300] for line in plain.splitlines() if line.strip()][-KEPT_LINES:]}
    write_record(root, commit, name, record)
    return record


def run(base: str, only: str | None, root: Path = REPO) -> int:
    table = routing(root)
    if dirty(root):
        raise No(f"commit first: a record is for a commit, and this tree has changes ({dirty(root)[0]})")
    commit = covered(head(root), root)  # after the records were committed, a later run is still for the commit they are for
    checks, unknown = both(changed(base, commit, root), table, table_at(base, root))
    checks = {name: reasons for name, reasons in checks.items() if name in table["checks"]}  # one the pushed table lost cannot run: the gate asks a second party
    if only:
        if only not in checks:
            raise No(f"{only} is not a check this change needs ({', '.join(checks)})")
        if table["checks"][only].get("needs_rom") and only != "build":
            built = root / RECORDS / commit / "build.json"
            try:
                record = json.loads(built.read_text())
            except (OSError, ValueError):
                record = {}
            if not isinstance(record, dict) or record.get("state") != "passed" or record.get("commit") != commit or record.get("rom_sha1") != rom_sha1(root):
                raise No(f"{only} plays the ROM: run the build for this commit first (--only build); its record must name the ROM that is here now")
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
    """The commit the records must be for: tip, or the nearest ancestor that tip differs from only by check records.
    Only a commit with one parent is walked past: a merge is a commit of its own."""
    commit = tip
    while True:
        parents = git("rev-list", "--parents", "-n", "1", commit, root=root).stdout.split()[1:]
        if len(parents) != 1:
            return commit
        files = git("diff", "--name-only", "--no-renames", parents[0], commit, root=root).stdout.splitlines()
        if not files or not all(path.startswith(f"{RECORDS}/") for path in files):
            return commit
        commit = parents[0]


def both(paths: list[str] | None, table: dict, older: dict | None) -> tuple[dict[str, list[str]], list[str]]:
    """The checks the pushed table asks for and those the branch's own table asks for, in the order they run.
    `older` None: the branch holds no table, so every check of the pushed one."""
    checks, unknown = needed(paths, table)
    if older is None:
        for name in table["checks"]:
            checks.setdefault(name, []).append("the branch holds no table of its own yet: every check")
    else:
        for name, reasons in asked(paths, table, older).items():
            checks.setdefault(name, []).append(reasons[0])
    known = list(table["checks"])
    place = lambda name: ((table["tiers"].index(table["checks"][name]["tier"]), name != "build", known.index(name)) if name in known else (len(table["tiers"]), True, 0))  # noqa: E731
    return {name: checks[name] for name in sorted(checks, key=place)}, unknown


def asked(paths: list[str] | None, table: dict, older: dict) -> dict[str, list[str]]:
    """The checks the branch's own table asks for. A push that changes the table (anything but its comments) is
    asked for every check of both tables: else one push could change a rule or a check that this push's paths do
    not need, and the next push would be judged by the weaker table."""
    if table != older:
        return {name: ["the push changes the table of checks: every check, each as the branch's table has it"] for name in [*older["checks"], *table["checks"]]}
    return {name: ["the table the branch holds now asks for it" + (f" ({reasons[0]})" if reasons else "")] for name, reasons in needed(paths, older)[0].items()}


def gate(base: str, tip: str, ref: str, root: Path = REPO, remote: str | None = None) -> list[str]:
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
    if ref.endswith("/master"):
        if table.get("master", {}).get("pushes_allowed") is not True:
            problems.append(f"no push to master: {table.get('master', {}).get('why', 'it is not allowed in ' + ROUTING)}")
        seen = f"refs/remotes/{remote}/dev" if remote and re.fullmatch(r"[A-Za-z0-9._-]+", remote) else None
        if not seen or git("merge-base", "--is-ancestor", tip, seen, root=root).returncode:
            problems.append("master takes only what the remote's dev already holds (as this checkout last saw it): push to dev first, in a push of its own")
    if base != ZEROS and git("merge-base", "--is-ancestor", base, tip, root=root).returncode:
        return problems + [f"not a fast-forward: {ref} has commits this push would drop"]
    older = table_at(base, root)
    checks, _ = both(changed(base, tip, root), table, older)
    asked_before = set(asked(changed(base, tip, root), table, older)) if older else set()
    second_parties = (older or table).get("second_parties", [])  # a push does not name its own second party
    commit = covered(tip, root)
    records = {}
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
        records[name] = record
        if record.get("commit") != commit or record.get("check") != name:
            problems.append(f"{name}: its record is for another commit or another check")
        elif record.get("state") == "skipped":
            if record.get("by") not in second_parties or not str(record.get("why", "")).strip():
                problems.append(f"{name}: left out without the name of a second party ({', '.join(second_parties)}) and a reason")
        elif record.get("state") != "passed":
            problems.append(f"{name}: {record.get('state')}: {record.get('why')}")
        else:
            defined = [table["checks"].get(name)] + ([older["checks"][name]] if name in asked_before and name in older["checks"] else [])  # a check the push adds has one definition
            if None in defined or any({key: one.get(key) for key in DEFINES} != {key: defined[0].get(key) for key in DEFINES} for one in defined):
                problems.append(f"{name}: this push takes it out of the table or changes what it runs, and the branch's table asks for it: "
                                f"a second party leaves it out for this commit (--skip), or the table changes in a push that does not need it")
            elif fault := vouches(record, defined[0]):
                problems.append(f"{name}: {fault}")
    built = records.get("build", {})
    for name, record in records.items():
        if name != "build" and record.get("state") == "passed" and (table["checks"].get(name) or {}).get("needs_rom"):
            if built.get("state") != "passed" or built.get("rom_sha1") != record.get("rom_sha1") or not re.fullmatch(r"[0-9a-f]{40}", str(record.get("rom_sha1"))):
                problems.append(f"{name}: it played a ROM ({str(record.get('rom_sha1'))[:10]}) that the build's record for this commit does not name "
                                f"({str(built.get('rom_sha1', 'no passing build'))[:10]})")
    for name, (paths, _) in guarded(base, tip, table, older, root).items():
        if fault := unapproved(name, paths, commit, tip, second_parties, root):
            problems.append(f"guard {name}: {fault}")
    return problems


def unapproved(name: str, paths: list[str], commit: str, tip: str, second_parties: list[str], root: Path = REPO) -> str:
    """'' when the pushed commit holds a second party's word for exactly these guarded paths; else what is missing."""
    ask = f"(pre_push.py --approve {name} --by WHO --why \"...\", one of {', '.join(second_parties)})"
    shown = git("show", f"{tip}:{RECORDS}/{commit}/guard-{name}.json", root=root)
    if shown.returncode:
        return f"the push changes {', '.join(paths)} and the pushed commit holds no second party's word for {commit[:10]} {ask}"
    try:
        record = json.loads(shown.stdout)
        assert isinstance(record, dict)
    except (ValueError, AssertionError):
        return "its record cannot be read"
    if record.get("commit") != commit or record.get("guard") != name or record.get("state") != "approved":
        return f"its record is not a word for this guard and for {commit[:10]} {ask}"
    if record.get("by") not in second_parties or not isinstance(record.get("why"), str) or not record["why"].strip():
        return f"its record lacks the name of a second party ({', '.join(second_parties)}) or a reason"
    if record.get("paths") != paths:
        return f"its word is for other paths than the push changes: it names {record.get('paths')}, the push changes {', '.join(paths)} {ask}"
    return ""


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base", default="origin/dev", help="where the change starts (default: origin/dev)")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--only")
    parser.add_argument("--skip")
    parser.add_argument("--approve")
    parser.add_argument("--by")
    parser.add_argument("--why")
    parser.add_argument("--gate", nargs=2, metavar=("BASE", "TIP"))
    parser.add_argument("--ref", default="refs/heads/dev")
    parser.add_argument("--remote", help="the remote's name, as the hook gets it (a push to master is read against its dev)")
    args = parser.parse_args(arguments)
    try:
        if args.gate:
            problems = gate(args.gate[0], args.gate[1], args.ref, remote=args.remote)
            for problem in problems:
                print(f"no push to {args.ref}: {problem}", file=sys.stderr)
            return 1 if problems else 0
        table = routing()
        base = git("rev-parse", "--verify", "--quiet", f"{args.base}^{{commit}}").stdout.strip() or None
        older = table_at(base)
        if args.skip:
            parties = (older or table).get("second_parties", [])
            if args.skip not in {**table["checks"], **(older or {}).get("checks", {})} or args.by not in parties or not (args.why or "").strip():
                raise No(f"a check is left out with its name, --by one of {', '.join(parties)} and --why with the reason")
            commit = covered(head())
            path = write_record(REPO, commit, args.skip, {"check": args.skip, "commit": commit, "state": "skipped", "by": args.by, "why": args.why.strip(),
                                                          "recorded": stamp()})
            print(f"{args.skip}: left out for {commit[:10]} by {args.by}; the record is {path.relative_to(REPO)}")
            return 0
        if args.approve:
            parties = (older or table).get("second_parties", [])
            if args.by not in parties or not (args.why or "").strip():
                raise No(f"a word on guarded files is given with the guard's name, --by one of {', '.join(parties)} and --why with the reason")
            commit = covered(head())
            asks = guarded(base, commit, table, older)
            if args.approve not in asks:
                raise No(f"the change from {args.base if base else 'an unknown start'} to {commit[:10]} touches no path of a guard named {args.approve}"
                         + (f" (it asks for: {', '.join(asks)})" if asks else " (it touches no guarded path)"))
            paths = asks[args.approve][0]
            path = write_record(REPO, commit, f"guard-{args.approve}", {"guard": args.approve, "commit": commit, "state": "approved", "by": args.by,
                                                                        "why": args.why.strip(), "paths": paths, "recorded": stamp()})
            print(f"guard {args.approve}: approved for {commit[:10]} by {args.by}, for\n    " + "\n    ".join(paths) + f"\nThe record is {path.relative_to(REPO)}")
            return 0
        if args.list:
            checks, unknown = both(changed(base, "HEAD"), table, older)
            for name, reasons in checks.items():
                check = table["checks"].get(name) or older["checks"][name]
                print(f"{name} ({check['tier']}): {' '.join(check['command'])}\n    " + "\n    ".join(reasons[:4]) + (f"\n    and {len(reasons) - 4} more" if len(reasons) > 4 else ""))
            for name, (paths, why) in guarded(base, "HEAD", table, older).items():
                print(f"guard {name}: a second party's word (--approve {name}): {why}\n    " + "\n    ".join(paths[:8]) + (f"\n    and {len(paths) - 8} more" if len(paths) > 8 else ""))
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
