"""The checks a change needs before it goes to `dev` or `master`: lists them, runs them, keeps a record of each.

    python3 agents/orchestrator/pre_push.py --list [--base REF]        the checks this change needs, and which path asked for each
    python3 agents/orchestrator/pre_push.py [--base REF] [--only NAME] runs them (the tree must be committed); one record per check
    python3 agents/orchestrator/pre_push.py --only NAME --part K/N [--base REF]   one of N shares of a check that has `parts`, with a record of its own
    python3 agents/orchestrator/pre_push.py --without NAME [--base REF]   every needed check but that one, whose parts run elsewhere
    python3 agents/orchestrator/pre_push.py --skip NAME --by WHO --why "..."   a second party leaves one check out for this commit
    python3 agents/orchestrator/pre_push.py --approve NAME --by WHO --why "..." [--base REF]   a second party's word for the guarded files changed
    python3 agents/orchestrator/pre_push.py --gate BASE TIP --ref REF [--remote NAME]   what .githooks/pre-push asks: may TIP go to REF? (exit 1: no)

Which checks: agents/config/test-routing.yaml. Every rule that names a changed path adds its checks; a changed path
no rule names gets every check; a change whose start is not known gets every check. Refused, with one line that says
why, before anything is run or written: a `--base` that git does not know (the default, origin/dev, may be missing:
the start is not known then) and an empty name for `--only`, `--skip` or `--approve`. A changed file whose name is
not UTF-8 refuses the list, a run, `--approve` and the gate the same way.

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
pushed one both count, so a push cannot drop a guard for itself. When the change's start is not known, every guarded
file the commit holds counts as changed.

Guarded, by the table's guards: `gate`, the gate's files, hook and table; `gate-inputs`, what the gate and the
build run from (GNUmakefile, makefile, Makefile, app/GNUmakefile, app/makefile, app/Makefile and
agents/config/resources.yaml); `approvals`, what decides whether a job that costs money may start; `check-scripts`,
the scripts the checks run; `test-folders`, the tests that three checks discover; `unit-tests`, the tests inside the game
(tests/unit/). Of the pushed table, every script, module and test folder of this repository that a check's command
names has to be in a guard, or the table is not whole: as a path, a folder with or without the slash, `-m module`,
`--option=path` or `NAME=path`, a value written onto a one-letter option, a dotted name given to unittest. A guard's
name is small letters, digits and hyphens, a letter first. Not guarded: what a guarded file imports, reads or runs,
apart from the files named above (the .mk files the Makefiles include, a module put beside a script), and what a
command reaches without naming it (`unittest discover` with no folder, code given with -c, a file a script picks).

A check has passed only when its command ended with exit code 0 AND its output has the line a pass prints AND none
of the lines a fault prints. Its record is agents/results/checks/COMMIT/NAME.json: the commit it ran on, the
command, the times, the exit code, the state (passed, failed, skipped) with the reason, the ROM's sha1 when one is
built, the lines it was judged on and the last lines it printed. A check that did not run has no record, and no
record is never a pass. The gate judges a record again from what it holds: a record that says `passed` beside
another command, another exit code or lines that do not pass is refused. A check that plays the ROM counts only
with the sha1 of the ROM the build's record names; `--only` runs such a check only after that build.

A check whose table entry names `parts` (the words its command can be run with) can be shared out over machines. Part
K of N runs the table's command with its share of the words after it (`share`) and writes NAME.part-K-of-N.json: a
record as above, with the part. The gate takes the whole record, NAME.json, when there is one, whatever it says; when
there is none, a full set of parts: one N, each K from 1 to N, each judged like a record. A set counts only when the
branch's own table names the same parts in the same order: the push that adds or changes them needs the whole check
once. Where the check has `equal`, the number it counts must be the number of words it was run with.

A record that the branch's history holds (the file is committed at HEAD) is a stored result and is never written over.
A new record of the same name goes beside it, NAME.run-2.json, then run-3 and so on (part records and guard words
alike), and the one with the highest number is the newest, which the gate reads. A check whose newest committed record
is a pass the gate would count (or a full set of part records) is not run: one line says so with the record's time.
After a record of a skip or a failure it runs. A committed build that passed is run only to make the ROM here, when
this one is another or none and a check that plays it is still to run (or with --only build): no record is written,
and a build that gives another ROM than the record names is refused. A second party's word for another list of paths
(the run before `master`) is a file beside the first; the gate takes any of them that names exactly the paths the
push changes, unless one of them is not UTF-8 text, which refuses the push. The highest-numbered file of a name is
written again when it is only in the folder, not committed: no file left there stays newer than a later run.

A run reads dev's records of the commit too (refs/remotes/origin/dev as last fetched: the script fetches nothing),
because a push to dev is a fast-forward and holds them. Beside HEAD's, they number the next record: no new one takes
a name dev holds, and a line says where dev's is. A check whose newest record of the two is a pass on dev is not
run, and a build record that only dev holds is brought from there before a check plays the ROM: one line says how.
The gate itself judges the pushed commit alone.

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

A builder's machine (its slot is in git's settings, `git config monotype.buildSlot N`, or a branch named
claude/build-slot-N is checked out) pushes claude/build-slot-N and nothing else, whatever records a commit holds: there
the hook asks about every push, and --gate refuses each other ref, a deletion and a push that is no fast-forward.

What this is, and is not: a hook on this machine that keeps an unchecked change from being pushed by mistake. It
is not GitHub's branch protection: `git push --no-verify`, a checkout without the hook installed
(`git config core.hooksPath .githooks`), a record written by hand in the right form, or a commit that changes this
script or what it runs from (the hook's file, conf.py; the hook runs the scripts of the checkout that pushes, so a
changed script can stop asking for the guards too) all get past it. A guard covers the files it names, not what
those files import or read (above: what is not guarded). Rules that hold on GitHub are the owner's setting there.
"""
import argparse
import hashlib
import json
import os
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
DEV = "refs/remotes/origin/dev"  # dev as this checkout last fetched it; the script fetches nothing
SEEN = ("HEAD", DEV)  # what a run looks at: the branch's records, and dev's beside them
ZEROS = "0" * 40
# Python's -m: alone, with its module attached, or after other one-letter options; and uv's --module
MODULE = re.compile(r"-[bBdEhiIOPqRsSuvVx]*m(.*)|--module(?:=(.*))?")
KEPT_LINES = 20
BUILD_SLOT = "monotype.buildSlot"  # in git's settings of a builder's machine: its slot (agents/orchestrator/BUILDER.md, step 1)
BUILD_BRANCH = re.compile(r"claude/build-slot-([1-9][0-9]?)")
INSTALL = "git config core.hooksPath .githooks"  # the line of agents/mcp/cloud_setup.sh too
NO_HOOK = f"The hook is NOT installed in this checkout, so a push to dev or master from here is not checked. Install it: {INSTALL}"
AGAIN = r"\.run-([2-9]|[1-9][0-9]+)"  # in a record's name, after one that the branch's history holds
NO_RECORD = "no record"
REDEFINED = ("this push takes it out of the table or changes what it runs, and the branch's table asks for it: "
             "a second party leaves it out for this commit (--skip), or the table changes in a push that does not need it")


class No(Exception):
    """Why the checks cannot be listed, run or judged."""


class Problem(str):
    """One reason of the gate: its sentence, and beside it what it is, so that no caller has to read the words.
    `check`: the check it is about, or None. `part`: "K/N" when it is about that one part, or None. `kind`:
    delete (the push deletes the branch), table (the routing table cannot be used), master (no such push to master),
    history (not a fast-forward), not-run (no record that counts), unreadable (the record does not read),
    another-commit (of another commit or check), another-share (of another part or other words), part-names (a part
    record's name fits no part), part-sizes (parts of more than one N), skip (left out as it may not be), failed,
    not-passed (another state than passed and failed), redefined (the push takes the check out or changes what it
    runs), not-vouched (says passed and does not hold), another-rom (played a ROM the build's record does not name),
    guard (guarded files without a second party's word), builder (a builder's machine pushes something else than new
    commits onto its own branch)."""

    def __new__(cls, text: str, kind: str, check: str | None = None, part: str | None = None) -> "Problem":
        problem = super().__new__(cls, text)
        problem.kind, problem.check, problem.part = kind, check, part
        return problem


def git(*words: str, root: Path = REPO) -> subprocess.CompletedProcess:
    # quotePath: a listing without -z quotes a name that is not plain ASCII, however the checkout is set, so it always reads
    return subprocess.run(["git", "-C", str(root), "-c", "core.quotePath=true", *words], capture_output=True, text=True)


def file_names(*words: str, root: Path = REPO) -> list[str]:
    """The file names of a -z listing of git, read as bytes; No for one that is not UTF-8: no rule, guard or record
    can be held against it. A listing that git refuses names nothing."""
    found = []
    for name in subprocess.run(["git", "-C", str(root), *words], capture_output=True).stdout.split(b"\0"):
        try:
            found.append(name.decode("utf-8"))
        except UnicodeDecodeError:
            raise No(f"a file's name is not UTF-8, so nothing can be held against it: {repr(name)[1:]}; give the file another name") from None
    return [name for name in found if name]


def hooked() -> bool:
    """Whether core.hooksPath names this checkout's .githooks, in any spelling (a relative one is read from the
    checkout's root, as git reads it). False when git cannot be run or the setting cannot be read."""
    try:
        said = git("config", "--type=path", "--get", "core.hooksPath")
        return said.returncode == 0 and os.path.samefile(REPO / said.stdout.removesuffix("\n"), REPO / ".githooks")
    except (OSError, ValueError):
        return False


def build_branch(root: Path = REPO) -> str | None:
    """The one branch this checkout may push when it is a builder's machine; None when it is none. It is one when git's
    setting BUILD_SLOT is there, or when a builder's branch is checked out. Where the two disagree, or the setting is no
    slot or cannot be read, '': no branch at all."""
    said, here = git("config", "--get-all", BUILD_SLOT, root=root), git("symbolic-ref", "--quiet", "HEAD", root=root).stdout.strip().removeprefix("refs/heads/")
    names = {f"claude/build-slot-{value}" for value in said.stdout.splitlines()}
    if here.startswith("claude/build-slot-"):
        names.add(here)
    if said.returncode == 1 and not names:  # 1: the setting is not there
        return None
    return min(names) if said.returncode in (0, 1) and len(names) == 1 and BUILD_BRANCH.fullmatch(min(names)) else ""


def builder_fault(own: str, base: str, tip: str, ref: str, root: Path = REPO) -> list[Problem]:
    """Why a builder's machine may not push this; empty for new commits on top of its own branch."""
    if not own or ref != f"refs/heads/{own}":
        which = own or f"which one cannot be told: git's setting {BUILD_SLOT} and the branch that is checked out do not name one slot"
        return [Problem(f"this is a builder's machine, and it pushes its own branch only ({which})", "builder")]
    if tip == ZEROS:
        return [Problem(f"{ref} is not deleted from a builder's machine", "builder")]
    if base != ZEROS and git("merge-base", "--is-ancestor", base, tip, root=root).returncode:
        return [Problem(f"not a fast-forward: {ref} has commits this push would drop, or that are not fetched here", "builder")]
    return []


def routing(root: Path = REPO) -> dict:
    """The routing file, or No with its first fault. Nothing is routed by a table that is not whole."""
    return whole(conf.load(root / ROUTING), conf.load(root / RESOURCES).get("job_kinds"), root)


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


def whole(table, kinds, root: Path | None = None) -> dict:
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
        if "parts" in check:  # plain words: an option or a path among them would change what the command does
            parts = check["parts"]
            if not isinstance(parts, list) or not parts or not all(isinstance(word, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", word) for word in parts) or len(set(parts)) != len(parts):
                raise No(f"{ROUTING}: the check {name}: `parts` is a list of plain words, each one once")
    listed = [name for rule in table.get("rules", []) for name in rule.get("checks", [])] + list(table.get("always", []))
    unknown = sorted({name for name in listed if name not in checks})
    if unknown:
        raise No(f"{ROUTING} routes to checks it does not define: {', '.join(unknown)}")
    for rule in table.get("rules", []):
        if not isinstance(rule.get("paths"), list) or not rule["paths"] or not isinstance(rule.get("checks"), list) or not str(rule.get("why", "")).strip():
            raise No(f"{ROUTING}: every rule has paths, checks (which may be empty) and a why")
    if "guards" in table:  # a table from before the guards stays whole: the gate still reads it as a branch's table
        guarded_in_full(table, root)
    return table


def module_file(name: str, root: Path) -> str:
    """The file of this repository that `-m name` runs; '' when there is none (unittest, a library)."""
    path = name.replace(".", "/")
    return next((file for file in (f"{path}.py", f"{path}/__main__.py") if name and os.path.isfile(root / file)), "")


def dotted(name: str, root: Path) -> str:
    """The file or folder behind a dotted name that unittest takes: a module, a package, a class or a test in one."""
    parts = name.split(".")
    if not all(part.isidentifier() for part in parts):
        return ""
    for end in range(len(parts), 0, -1):
        path = "/".join(parts[:end])
        if os.path.isfile(root / f"{path}.py"):
            return f"{path}.py"
        if os.path.isdir(root / path):
            return path
    return ""


def named(command: list[str], root: Path) -> list[str]:
    """The files and folders of this repository that a command names, in the forms Python and the shell's tools take."""
    found, tests, module_next = [], False, False
    for word in command:
        said = None if module_next else MODULE.fullmatch(word)
        module = word if module_next else said and (said[1] or said[2])
        module_next = bool(said) and not module
        if module:
            tests = tests or module == "unittest"
            if file := module_file(module, root):  # else the word is read as any other: a script's own -m takes a path
                found.append(file)
                continue
        if "=" in word:  # --option=value, and NAME=value as make takes it
            values = [word, word.split("=", 1)[1]]
        elif not word.startswith("-"):
            values = [word]
        else:  # a value written onto a one-letter option (-scases), also after other letters (-vscases)
            values = [] if word.startswith("--") else [word[at:] for at in range(2, len(word))]
        for value in values:
            full = os.path.normpath(os.path.join(root, value))
            path = Path(os.path.relpath(full, root)).as_posix()
            if value and path != ".." and not path.startswith("../") and os.path.exists(full):
                found.append(path)
            elif tests:
                found.append(dotted(value, root))
    return [path for path in dict.fromkeys(found) if path]


def guarded_in_full(table: dict, root: Path | None = REPO) -> None:
    """No unless every guard is whole and every script, module and test folder a check's command names has one.
    `root`: where the named files are looked for. None, for the table a commit holds: only the words with a slash, .py
    or .sh, and any name of small letters, digits and hyphens. The stricter rules are for the table that is pushed: a
    branch's table that stopped being whole would no longer count, and its second parties with it."""
    guards, names = table["guards"], set()
    if not isinstance(guards, list):
        raise No(f"{ROUTING}: `guards` is not a list")
    shape = r"[a-z0-9-]+" if root is None else r"[a-z][a-z0-9-]*"
    for guard in guards:
        if (not isinstance(guard, dict) or not re.fullmatch(shape, str(guard.get("name", ""))) or guard["name"] in names
                or not isinstance(guard.get("paths"), list) or not guard["paths"] or not all(isinstance(glob, str) for glob in guard["paths"])
                or not str(guard.get("why", "")).strip()):
            raise No(f"{ROUTING}: every guard has a name of its own (small letters, digits, -, a letter first), paths and a why")
        names.add(guard["name"])
    globs = [pattern(glob) for guard in guards for glob in guard["paths"]]
    for name, check in table["checks"].items():
        words = [word.removeprefix("./").rstrip("/") for word in check["command"] if not word.startswith("-") and ("/" in word or word.endswith((".py", ".sh")))]
        wanted = [(word, "." not in word.rsplit("/", 1)[-1]) for word in words]  # (a path, whether it is a folder)
        if root is not None:
            wanted += [(path, os.path.isdir(root / path)) for path in named(check["command"], root)]
        for path, folder in wanted:
            # a folder of tests is guarded as a whole: what lies in it and below it
            files = [f"{path}/file", f"{path}/folder/file"] if folder else [path]
            if not all(any(glob.fullmatch(file) for glob in globs) for file in files):
                raise No(f"{ROUTING}: no guard names {path}, which the check {name} runs")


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
    file_names("diff", "--name-only", "--no-renames", "-z", base, tip, root=root)  # No for a name that is not UTF-8
    listed = git("diff", "--name-only", "--no-renames", base, tip, root=root)
    if listed.returncode:
        return None
    return [line for line in listed.stdout.splitlines() if line and not line.startswith(f"{RECORDS}/")]


def guarded(base: str | None, tip: str, table: dict, older: dict | None, root: Path = REPO) -> dict[str, tuple[list[str], str]]:
    """For each guard, of the branch's table or of the pushed one, that covers a changed path: those paths and why it
    is guarded. A change whose start is not known counts as a change of every file the commit holds."""
    words = ["ls-tree", "-r", "--name-only", "-z", tip] if changed(base, tip, root) is None else ["diff", "--name-only", "--no-renames", "-z", base, tip]
    paths = [path for path in file_names(*words, root=root) if not path.startswith(f"{RECORDS}/")]  # -z: no name is quoted
    found: dict[str, tuple[list[str], str]] = {}
    for guard in [*(older or {}).get("guards", []), *table.get("guards", [])]:
        hit = {path for path in paths if any(pattern(glob).fullmatch(path) for glob in guard["paths"])}
        if hit:
            had, why = found.get(guard["name"], ([], guard["why"]))
            found[guard["name"]] = (sorted(hit | set(had)), why)
    return found


def share(words: list[str], k: int, n: int) -> list[str]:
    """Share K of N: every N-th word from the K-th on, in the table's order. The runner and the gate both ask here."""
    return words[k - 1::n]


def judge(check: dict, exit_code: int, output: str, words: list[str] | None = None) -> tuple[str, str]:
    """(state, why): passed only on exit code 0 with the pass line and without a fault line. `words`: the share a part
    was run with; None: the whole check, which plays every word of its `parts`."""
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
        ran_with = words or check.get("parts")
        if ran_with and pair.group(2) != str(len(ran_with)):
            return "failed", f"exit code 0, and it counted {pair.group(2)[:20]} where it should have run {len(ran_with)}: {pair.group(0)[:200]}"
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


def vouches(record: dict, check: dict, words: list[str] | None = None) -> str:
    """'' when a record that says `passed` is one of this check as it is defined (`words`: of the part with this
    share); else what does not fit."""
    if record.get("command") != [*check["command"], *(words or [])] or record.get("kind") != check["kind"]:
        return "its record is of another command than the table defines for it"
    if record.get("exit_code") != 0 or type(record.get("exit_code")) is not int:
        return f"its record says passed with exit code {record.get('exit_code')}"
    for key in ("judged_on", "last_lines"):  # a record broken by hand is refused with a sentence, not a traceback
        if not isinstance(record.get(key, []), list):
            return f"its record says passed, and the lines it holds do not read: `{key}` is not a list"
    lines = [line for line in [*record.get("judged_on", []), *record.get("last_lines", [])] if isinstance(line, str)]
    state, why = judge(check, 0, "\n".join(lines), words)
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


def numbered(files: list[str], stem: str) -> list[str]:
    """Of these file names, the records called `stem`, oldest first: STEM.json, then STEM.run-2.json and so on."""
    found = {}
    for file in files:
        if said := re.fullmatch(rf"{re.escape(stem)}(?:{AGAIN})?\.json", file):
            found[int(said[1] or 1)] = file
    return [found[run] for run in sorted(found)]


def held(tip: str | tuple[str, ...], commit: str, root: Path = REPO) -> list[str]:
    """The names of the files that `tip` holds in the records' folder of `commit`; of several tips, each name once.
    A tip git does not know (origin/dev before a first fetch) holds none."""
    tips = (tip,) if isinstance(tip, str) else tip
    listed = [path for one in tips for path in file_names("ls-tree", "--name-only", "-z", one, f"{RECORDS}/{commit}/", root=root)]
    return list(dict.fromkeys(path.rsplit("/", 1)[-1] for path in listed))


def only_dev(commit: str, stem: str, root: Path = REPO) -> list[str]:
    """The files of this name (its later runs and its parts too) that dev holds and the branch does not."""
    mine = held("HEAD", commit, root)
    said = rf"{re.escape(stem)}(?:[.]part-[0-9]+-of-[0-9]+)?(?:{AGAIN})?[.]json"
    return [file for file in held(DEV, commit, root) if file not in mine and re.fullmatch(said, file)]


def bring(commit: str, files: list[str]) -> str:
    """How these records of dev get into the branch: dev is taken in without a merge commit, which no record counts
    for. (A commit of copies of the files would stand beside dev's, and no push could send it.)"""
    paths = " ".join(f"{RECORDS}/{commit}/{file}" for file in files)
    return f"bring it from dev, which holds {paths}: commit your own records, then git rebase origin/dev (no merge: no record counts for a merge commit)"


def newest_here(commit: str, stem: str, root: Path = REPO, also: str | None = None) -> dict:
    """The newest record of this name in the folder, committed or not; empty when there is none that reads.
    `also`: a tip whose record counts when its number is higher than every one in the folder."""
    here = [path.name for path in (root / RECORDS / commit).glob("*.json")]
    files = numbered([*here, *(held(also, commit, root) if also else [])], stem)
    if files and files[-1] not in here:
        return record_at(also, commit, stem, root)[0] or {}
    try:
        record = json.loads((root / RECORDS / commit / files[-1]).read_text()) if files else {}
    except (OSError, ValueError):
        return {}
    return record if isinstance(record, dict) else {}


def write_record(root: Path, commit: str, name: str, record: dict) -> Path:
    """Never over a record that HEAD or dev holds, nor under its name. The gate reads the highest number, so the
    folder's files count too: the highest one is written again when neither holds it, else the new one goes beside
    it. So no file left in the folder stays newer than this record. Where dev holds one the branch does not, a line
    says where."""
    folder, stored = root / RECORDS / commit, held(SEEN, commit, root)
    files = numbered([*stored, *(path.name for path in folder.glob("*.json"))], name)
    if not files:
        path = folder / f"{name}.json"
    elif files[-1] not in stored:
        path = folder / files[-1]
    else:
        path = folder / f"{name}.run-{int(re.search(rf'(?:{AGAIN})?[.]json$', files[-1])[1] or 1) + 1}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=1) + "\n")
    if theirs := numbered(only_dev(commit, name, root), name):
        print(f"{name}: origin/dev holds {RECORDS}/{commit}/{theirs[-1]}, which this branch does not; this record is {path.name}, "
              f"beside it. To have dev's too, {bring(commit, theirs)}")
    return path


def the_part(text: str, name: str, check: dict) -> tuple[int, int]:
    """(K, N) of --part K/N, or No."""
    parts, said = check.get("parts"), re.fullmatch(r"([1-9][0-9]{0,5})/([1-9][0-9]{0,5})", text)
    if not parts:
        raise No(f"{name} has no `parts` in {ROUTING}: it runs as a whole")
    if not said or not int(said[1]) <= int(said[2]) <= len(parts):
        raise No(f"--part {text}: K/N, with N from 1 to {len(parts)} (the words of {name}) and K from 1 to N")
    return int(said[1]), int(said[2])


def same_parts(name: str, table: dict, older: dict | None) -> bool:
    """Whether a set of part records can count: the branch's own table names the same parts, in the same order."""
    parts = table["checks"].get(name, {}).get("parts")
    return bool(parts) and older is not None and older["checks"].get(name, {}).get("parts") == parts


def passed_before(name: str, table: dict, older: dict | None, commit: str, root: Path = REPO, part: tuple[int, int] | None = None,
                  at: str | tuple[str, ...] = "HEAD") -> str:
    """The time of the pass that `at` holds for the check or the part, when the gate would count it; else ''. With
    SEEN: the newest record of the branch's and dev's, as a push to dev would hold them."""
    check = table["checks"][name]
    words = share(check["parts"], *part) if part else None
    record, fault = record_at(at, commit, f"{name}.part-{part[0]}-of-{part[1]}" if part else name, root)
    records = [record] if record else []
    if not part and fault == NO_RECORD and check.get("parts"):  # no whole record: a full set of parts counts as one
        found, faults = part_records(name, table, older, at, commit, root)
        records = [] if faults else list(found.values())
    elif not record or record.get("check") != name or record.get("commit") != commit or record.get("state") != "passed" or vouches(record, check, words):
        return ""
    if name != "build" and check.get("needs_rom"):
        built = newest_here(commit, "build", root, None if at == "HEAD" else DEV)
        if built.get("state") != "passed" or any(one.get("rom_sha1") != built.get("rom_sha1") or not re.fullmatch(r"[0-9a-f]{40}", str(one.get("rom_sha1")))
                                                 for one in records):
            return ""
    return max((str(one.get("ended")) for one in records), default="")


def run_check(name: str, check: dict, commit: str, root: Path = REPO, part: tuple[int, int] | None = None, keep: bool = True) -> dict:
    """Runs one check, or one part (K, N) of it, under its kind's locks and writes its record (`keep`)."""
    words = share(check["parts"], *part) if part else None
    command, file = [*check["command"], *(words or [])], f"{name}.part-{part[0]}-of-{part[1]}" if part else name
    started, clock = stamp(), time.monotonic()
    with tempfile.TemporaryFile("w+", errors="replace") as out:
        code = locks.run(f"check-{file}-{commit[:10]}", check["kind"], command, root=root, output=out)
        out.seek(0)
        output = out.read()
    state, why = judge(check, code, output, words)
    plain = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", output)
    record = {"check": name, "commit": commit, "state": state, "why": why, "command": command, "kind": check["kind"], "exit_code": code,
              "started": started, "ended": stamp(), "seconds": round(time.monotonic() - clock, 1), "tree_clean": not dirty(root),
              "rom_sha1": rom_sha1(root), "judged_on": judged_on(check, plain),
              "last_lines": [line[:300] for line in plain.splitlines() if line.strip()][-KEPT_LINES:]}
    if part:
        record["part"] = {"k": part[0], "n": part[1], "words": words}
    if keep:
        write_record(root, commit, file, record)
    return record


def run(base: str | None, only: str | None, root: Path = REPO, part: str | None = None, without: str | None = None) -> int:
    table = routing(root)
    if dirty(root):
        raise No(f"commit first: a record is for a commit, and this tree has changes ({dirty(root)[0]})")
    commit = covered(head(root), root)  # after the records were committed, a later run is still for the commit they are for
    older, share_of = table_at(base, root), None
    checks, unknown = both(changed(base, commit, root), table, older)
    checks = {name: reasons for name, reasons in checks.items() if name in table["checks"]}  # one the pushed table lost cannot run: the gate asks a second party
    for name in (only, without):
        if name and name not in checks:
            raise No(f"{name} is not a check this change needs ({', '.join(checks)})")
    if without:
        if not table["checks"][without].get("parts"):
            raise No(f"{without} has no `parts` in {ROUTING}: it runs with the others, or a second party leaves it out (--skip)")
        checks = {name: reasons for name, reasons in checks.items() if name != without}
    if only:
        share_of = the_part(part, only, table["checks"][only]) if part is not None else None
        if table["checks"][only].get("needs_rom") and only != "build" and not passed_before(only, table, older, commit, root, share_of, SEEN):
            record, rom = newest_here(commit, "build", root), rom_sha1(root)
            if record.get("state") != "passed" or record.get("commit") != commit or record.get("rom_sha1") != rom:
                theirs, newest = only_dev(commit, "build", root), numbered(held(SEEN, commit, root), "build")
                if newest and newest[-1] in theirs and (record_at(SEEN, commit, "build", root)[0] or {}).get("state") == "passed":
                    raise No(f"{only} plays the ROM: origin/dev holds the passing build record for {commit[:10]}, and this branch does not: "
                             f"{bring(commit, theirs)}, then run this again")
                stored = record_at("HEAD", commit, "build", root)[0] or {}
                if stored.get("state") == "passed" and stored.get("rom_sha1") != rom and rom != "no ROM built":
                    raise No(f"{only} plays the ROM: the build record the branch holds for {commit[:10]} names {str(stored.get('rom_sha1'))[:10]} and the ROM here is {rom[:10]}. "
                             "--only build builds the commit here and leaves that record")
                raise No(f"{only} plays the ROM: run the build for this commit first (--only build); its record must name the ROM that is here now")
        checks = {only: checks[only]}
    failed, stopped_at, not_run = [], None, 0
    for name in checks:
        tier, label = table["checks"][name]["tier"], f"{name} part {part}" if share_of else name
        before = passed_before(name, table, older, commit, root, share_of, SEEN)
        mine = passed_before(name, table, older, commit, root, share_of) if before else ""
        before, theirs = mine or before, []  # theirs: the files to bring, when only dev's make it a pass
        if before and not mine:
            theirs = only_dev(commit, f"{name}.part-{share_of[0]}-of-{share_of[1]}" if share_of else name, root)
            theirs += only_dev(commit, "build", root) if name != "build" and table["checks"][name].get("needs_rom") else []
        holder = "origin/dev" if theirs else "the branch"
        stored = (record_at(SEEN, commit, name, root)[0] or {}).get("rom_sha1") if before and name == "build" else None
        # a build that passed is run again only to make the ROM here, for what is still to play it
        rebuild = stored is not None and stored != rom_sha1(root) and (only == "build" or any(
            other != "build" and table["checks"][other].get("needs_rom") and not passed_before(other, table, older, commit, root, None, SEEN) for other in checks))
        if before and not rebuild:
            print(f"{label}: not run: {holder} holds its passing record for {commit[:10]}, of {before}; no record is written"
                  + (f". This branch does not hold it: before the push, {bring(commit, theirs)}" if theirs else ""))
            continue
        if failed and tier != stopped_at:
            print(f"{name}: not run (a check of the tier {stopped_at} failed); no record")
            not_run += 1
            continue
        record = run_check(name, table["checks"][name], commit, root, share_of, keep=not rebuild)
        if rebuild and record["state"] == "passed" and record["rom_sha1"] != stored:
            raise No(f"the build here gives another ROM ({record['rom_sha1'][:10]}) than the one the build record {holder} holds for {commit[:10]} names "
                     f"({str(stored)[:10]}): no record of the build is written, and nothing that plays the ROM runs here for this commit")
        print(f"{label}: {record['state']} in {record['seconds']} s" + (f": {record['why']}" if record["why"] else "")
              + (f"; {holder} holds its passing record of {before}, so none is written" if rebuild else "")
              + (f". To have it in this branch, {bring(commit, theirs)}" if rebuild and theirs else ""), flush=True)
        if record["state"] != "passed":
            failed.append(name)
            stopped_at = tier
    print(f"{len(checks) - len(failed) - not_run} of {len(checks)} {f'part ({part} of {only})' if share_of else 'checks'} passed for {commit[:10]}" + (f"; failed: {', '.join(failed)}" if failed else "")
          + (f"; {not_run} not run" if not_run else "") + f". The records are in {RECORDS}/{commit}/: commit them before the push.")
    parted = without or (only if share_of else None)
    if parted and not same_parts(parted, table, older):
        print(f"{parted}: the branch's own table does not name the same parts yet, so part records do not count for this push: it needs the whole check once (--only {parted}).")
    if without:
        print(f"{without}: not run; its parts are still to come: python3 agents/orchestrator/pre_push.py {f'--base {base} ' if base else ''}--only {without} --part K/N, "
              f"for each K from 1 to one N (at most {len(table['checks'][without]['parts'])}).")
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
    """Why tip may not go to ref; an empty list when it may. Each reason is a Problem: a text, with what it is. On a
    builder's machine nothing but its own branch is pushed, whatever records a commit holds."""
    try:
        if (own := build_branch(root)) is not None:
            return builder_fault(own, base, tip, ref, root)
    except OSError as why:  # without git nothing is known of this checkout, and nothing goes
        return [Problem(str(why), "table")]
    if tip == ZEROS:
        return [Problem(f"{ref} is not deleted from here", "delete")]
    try:
        show = git("show", f"{tip}:{ROUTING}", root=root)
        if show.returncode:
            return [Problem(f"the pushed commit has no {ROUTING}, so nothing says which checks it needs", "table")]
        table = routing(root)  # the working tree's table must be whole too; the pushed one is compared below
        if show.stdout != (root / ROUTING).read_text():
            return [Problem(f"{ROUTING} here is not the one in the pushed commit: check out the commit that is pushed", "table")]
    except (No, conf.ConfError, OSError) as why:
        return [Problem(str(why), "table")]
    problems = []
    if ref.endswith("/master"):
        if table.get("master", {}).get("pushes_allowed") is not True:
            problems.append(Problem(f"no push to master: {table.get('master', {}).get('why', 'it is not allowed in ' + ROUTING)}", "master"))
        seen = f"refs/remotes/{remote}/dev" if remote and re.fullmatch(r"[A-Za-z0-9._-]+", remote) else None
        if not seen or git("merge-base", "--is-ancestor", tip, seen, root=root).returncode:
            problems.append(Problem("master takes only what the remote's dev already holds (as this checkout last saw it): push to dev first, in a push of its own", "master"))
    if base != ZEROS and git("merge-base", "--is-ancestor", base, tip, root=root).returncode:
        return problems + [Problem(f"not a fast-forward: {ref} has commits this push would drop", "history")]
    older = table_at(base, root)
    checks, _ = both(changed(base, tip, root), table, older)
    asked_before = set(asked(changed(base, tip, root), table, older)) if older else set()
    second_parties = (older or table).get("second_parties", [])  # a push does not name its own second party
    commit = covered(tip, root)
    records, parts = {}, {}
    for name in checks:
        defined = [table["checks"].get(name)] + ([older["checks"][name]] if name in asked_before and name in older["checks"] else [])  # a check the push adds has one definition
        redefined = None in defined or any({key: one.get(key) for key in DEFINES} != {key: defined[0].get(key) for key in DEFINES} for one in defined)
        record, fault = record_at(tip, commit, name, root)
        if record is None:
            if fault == NO_RECORD:  # a whole record, whatever it says, is judged alone; without one the parts are
                parts[name], faults = part_records(name, table, older, tip, commit, root)
                problems += [Problem(f"{name}: {one}", one.kind, name, one.part) for one in faults]
                if parts[name] and redefined:
                    problems.append(Problem(f"{name}: {REDEFINED}", "redefined", name))
            else:
                problems.append(Problem(f"{name}: {fault}", "unreadable", name))
            continue
        records[name] = record
        if record.get("commit") != commit or record.get("check") != name:
            problems.append(Problem(f"{name}: its record is for another commit or another check", "another-commit", name))
        elif record.get("state") == "skipped":
            if record.get("by") not in second_parties or not str(record.get("why", "")).strip():
                problems.append(Problem(f"{name}: left out without the name of a second party ({', '.join(second_parties)}) and a reason", "skip", name))
        elif record.get("state") != "passed":
            problems.append(Problem(f"{name}: {record.get('state')}: {record.get('why')}", "failed" if record.get("state") == "failed" else "not-passed", name))
        elif redefined:
            problems.append(Problem(f"{name}: {REDEFINED}", "redefined", name))
        elif fault := vouches(record, defined[0]):
            problems.append(Problem(f"{name}: {fault}", "not-vouched", name))
    built = records.get("build", {})
    for name, which, record in [*((name, None, record) for name, record in records.items()),
                                *((name, which, record) for name, those in parts.items() for which, record in those.items())]:
        if name != "build" and record.get("state") == "passed" and (table["checks"].get(name) or {}).get("needs_rom"):
            if built.get("state") != "passed" or built.get("rom_sha1") != record.get("rom_sha1") or not re.fullmatch(r"[0-9a-f]{40}", str(record.get("rom_sha1"))):
                label = f"{name}: part {which}" if which else name
                problems.append(Problem(f"{label}: it played a ROM ({str(record.get('rom_sha1'))[:10]}) that the build's record for this commit does not name "
                                        f"({str(built.get('rom_sha1', 'no passing build'))[:10]})", "another-rom", name, which))
    for name, (paths, _) in guarded(base, tip, table, older, root).items():
        if fault := unapproved(name, paths, commit, tip, second_parties, root):
            problems.append(Problem(f"guard {name}: {fault}", "guard"))
    return problems


def not_text(commit: str, file: str) -> str:
    """The gate's reason for a committed record whose bytes git() cannot give as text: it does not read, and here is where."""
    return f"its record cannot be read: {RECORDS}/{commit}/{file} is not UTF-8 text"


def record_at(tip: str | tuple[str, ...], commit: str, file: str, root: Path = REPO) -> tuple[dict | None, str]:
    """(the newest record of this name, '') as the pushed commit holds it, or (None, why there is none). Of several
    tips: the highest number of all, read from the first that holds it."""
    files = numbered(held(tip, commit, root), file)
    if not files:
        return None, NO_RECORD
    if not isinstance(tip, str):
        tip = next(one for one in tip if files[-1] in held(one, commit, root))
    try:
        shown = git("show", f"{tip}:{RECORDS}/{commit}/{files[-1]}", root=root)
    except UnicodeDecodeError:
        return None, not_text(commit, files[-1])
    if shown.returncode:
        return None, NO_RECORD
    try:
        record = json.loads(shown.stdout)
    except ValueError:
        record = None
    return (record, "") if isinstance(record, dict) else (None, "its record cannot be read")


def part_records(name: str, table: dict, older: dict | None, tip: str | tuple[str, ...], commit: str, root: Path = REPO) -> tuple[dict[str, dict], list[Problem]]:
    """The part records of a check without a whole record, by "K/N", and why they are not a full set that passes."""
    stems = (re.sub(rf"{AGAIN}$", "", file.removesuffix(".json")) for file in held(tip, commit, root) if file.endswith(".json"))
    files = list(dict.fromkeys(stem for stem in stems if stem.startswith(f"{name}.part-")))
    none = f"no record for {commit[:10]} in the pushed commit (a check without a record has not passed)"
    if not files:
        return {}, [Problem(none, "not-run", name)]
    words = table["checks"].get(name, {}).get("parts")
    if not words:
        return {}, [Problem(f"{none}; its part records do not count: the table names no parts for it", "not-run", name)]
    if not same_parts(name, table, older):
        return {}, [Problem(f"{none}; its part records do not count: the branch's own table does not name the same parts for it, so this push needs the whole check", "not-run", name)]
    found = {file: re.fullmatch(r"part-([1-9][0-9]*)-of-([1-9][0-9]*)", file.removeprefix(f"{name}.")) for file in files}
    if odd := [file for file, said in found.items() if not said or not int(said[1]) <= int(said[2]) <= len(words)]:
        return {}, [Problem(f"{', '.join(odd)}: no part of its {len(words)} words has this name", "part-names", name)]
    sizes = sorted({int(said[2]) for said in found.values()})
    if len(sizes) > 1:
        return {}, [Problem(f"its part records are of more than one N ({', '.join(map(str, sizes))}) and make no set: keep those of one N", "part-sizes", name)]
    n, records, faults = sizes[0], {}, []
    for k in range(1, n + 1):
        record, fault = record_at(tip, commit, f"{name}.part-{k}-of-{n}", root)
        mine = share(words, k, n)
        kind = "not-run" if fault == NO_RECORD else "unreadable"
        if record is not None:
            records[f"{k}/{n}"] = record
            if record.get("commit") != commit or record.get("check") != name:
                kind, fault = "another-commit", "its record is for another commit or another check"
            elif record.get("part") != {"k": k, "n": n, "words": mine}:
                kind, fault = "another-share", f"its record is of another part or of other words than its share ({' '.join(mine)})"
            elif record.get("state") == "skipped":
                kind, fault = "skip", f"a part is not left out by itself: a second party leaves out the whole check (--skip {name})"
            elif record.get("state") != "passed":
                kind, fault = "failed" if record.get("state") == "failed" else "not-passed", f"{record.get('state')}: {record.get('why')}"
            else:
                kind, fault = "not-vouched", vouches(record, table["checks"][name], mine)
        if fault:
            faults.append(Problem(f"part {k}/{n}: " + (none if fault == NO_RECORD else fault), kind, name, f"{k}/{n}"))
    return records, faults


def unapproved(name: str, paths: list[str], commit: str, tip: str, second_parties: list[str], root: Path = REPO) -> str:
    """'' when the pushed commit holds a second party's word for exactly these guarded paths; else what is missing.
    There may be a word for each list of paths (a push to dev, the batch to master): any of them may be the one,
    unless one of them is not UTF-8 text."""
    ask = f"(pre_push.py --approve {name} --by WHO --why \"...\", one of {', '.join(second_parties)})"

    def fault(file: str) -> str:
        shown = git("show", f"{tip}:{RECORDS}/{commit}/{file}", root=root)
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

    faults = []
    for file in numbered(held(tip, commit, root), f"guard-{name}"):
        try:
            faults.append(fault(file))
        except UnicodeDecodeError:  # refused whatever another word says: such a push does not pass beside a good word either
            return not_text(commit, file)
    if not faults:
        return f"the push changes {', '.join(paths)} and the pushed commit holds no second party's word for {commit[:10]} {ask}"
    return "" if "" in faults else faults[-1]


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base", help="where the change starts (default: origin/dev); a name git does not know is refused")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--only")
    parser.add_argument("--part", metavar="K/N", help="with --only: the K-th of N shares of the check's `parts`")
    parser.add_argument("--without", metavar="NAME", help="every needed check but this one, whose parts run elsewhere")
    parser.add_argument("--skip")
    parser.add_argument("--approve")
    parser.add_argument("--by")
    parser.add_argument("--why")
    parser.add_argument("--gate", nargs=2, metavar=("BASE", "TIP"))
    parser.add_argument("--ref", default="refs/heads/dev")
    parser.add_argument("--remote", help="the remote's name, as the hook gets it (a push to master is read against its dev)")
    args = parser.parse_args(arguments)
    said = False  # --list's own last line says whether the hook is installed
    try:
        if "" in (args.only, args.skip, args.approve):
            raise No("--only, --skip and --approve take the name of a check or of a guard, and this one is empty: nothing is run or written")
        if (args.part is not None or args.without is not None) and (args.gate or args.list or args.skip or args.approve):
            raise No("--part and --without are for a run of the checks")
        if args.part is not None and not args.only:
            raise No("--part K/N is a part of one check: name it with --only")
        if args.without is not None and (args.only or not args.without):
            raise No("--without names the one check that is not run, and does not go with --only")
        if args.gate:
            problems = gate(args.gate[0], args.gate[1], args.ref, remote=args.remote)
            for problem in problems:
                print(f"no push to {args.ref}: {problem}", file=sys.stderr)
            return 1 if problems else 0
        table = routing()
        given = args.base is not None
        args.base = args.base if given else "origin/dev"
        base = git("rev-parse", "--verify", "--quiet", f"{args.base}^{{commit}}").stdout.strip() or None
        if given and not base:
            raise No(f"--base {args.base!r}: git knows no commit of this name, so nothing is listed, run or written")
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
                         + (f" (it asks for: {', '.join(map(str, asks))})" if asks else " (it touches no guarded path)"))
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
            print(f"{len(checks)} of {len(table['checks'])} checks for the change from {args.base if base else 'an unknown start'} to HEAD"
                  + (f"; {len(unknown)} paths no rule knows" if unknown else "")
                  + f". The hook is {'installed' if hooked() else 'NOT installed'} in this checkout ({INSTALL}).")
            said = True
            return 0
        return run(base, args.only, part=args.part, without=args.without)
    except (No, conf.ConfError, OSError) as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2
    finally:  # the last line of every way out a person runs, a refusal included; --gate is the hook asking, so a hook is checking that push
        if not (args.gate or said or hooked()) and sys.stdout:
            try:  # a line that cannot be written changes no exit code: left in Python's buffer, it would end the process with 120
                sys.stdout.flush()  # what the way out said goes first; if that fails it stays in the buffer, and Python still reports it
                os.write(sys.stdout.fileno(), f"{NO_HOOK}\n".encode())
            except OSError:
                pass


if __name__ == "__main__":
    sys.exit(main())
