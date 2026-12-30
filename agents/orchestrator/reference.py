#!/usr/bin/env python3
"""Writes the reference pages in docs/ops/reference/ from the files that hold the facts.

    python3 agents/orchestrator/reference.py [ROOT]           writes the six pages
    python3 agents/orchestrator/reference.py [ROOT] --check   writes nothing; exit 1 names each page that differs or is missing

Run it after changing one of the sources, and commit the pages with the change. ROOT is the folder to read and write
(this repository when not given). It reads files only: it runs and imports none of the scripts it describes, starts
nothing and uses no network. The same files give the same bytes on every machine and on every day.

A source whose tables cannot be read ends the run with exit code 1 and one line, and no page is written. So does a
source that could leave a page wrong without changing it: a table of ticket.py changed after its assignment, an
option whose name is not a plain string, a ticket cell of the register that is not ids and ranges, and a function
this script says something about whose text is not the one the sentence was written for (the *_SHA256 constants
below: read the function, put the sentence right, set the constant to the fingerprint the line gives). A script
whose text cannot be read is only listed as such in commands.md, unless a sentence stands on it. A new fact in a
source is on its page only if the page has a place for it: the functions below say which.

A path of the gate's table that names one file which is not in the repository is marked on its page. "In the
repository" is what git's index lists (committed or added), so every checkout of a commit writes the same page,
whatever else lies in it; a folder that is no checkout is read as it lies.
"""
import argparse
import ast
import hashlib
import re
import shlex
import sys
import textwrap
from pathlib import Path

sys.dont_write_bytecode = True  # --check writes nothing, the compiled copy of conf.py included
sys.path.insert(0, str(Path(__file__).resolve().parent))
import conf  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SELF = "agents/orchestrator/reference.py"
FOLDER = "docs/ops/reference"
TICKETS = "agents/tickets/ticket.py"
MODELS = "agents/config/models.yaml"
ROUTING = "agents/config/test-routing.yaml"
RESOURCES = "agents/config/resources.yaml"
PRE_PUSH = "agents/orchestrator/pre_push.py"
LOCKS = "agents/orchestrator/locks.py"
RISKS = "agents/results/audit-dec30/risks.md"
SCRIPTS = "agents/orchestrator"  # every script in it but conf.py, which is only imported
OTHER_SCRIPTS = [TICKETS, "tests/docs_check.py", "tests/evidence_check.py", "tests/tools_check.py", "agents/teams/worktree.sh"]
OPTION = re.compile(r"(?<![\w-])--[A-Za-z][\w-]*")


class No(Exception):
    """Why a page cannot be written."""


class Changed(No):
    """A function a page's sentence is about is not the one it was written for. The line names its own file."""


def read(root: Path, file: str) -> str:
    return (root / file).read_text(encoding="utf-8")


def cell(value: object) -> str:
    """A plain value as a table's cell; `-` where there is none."""
    if isinstance(value, bool):
        return "yes" if value else "no"
    text = " ".join(str("" if value is None else value).split()).replace("|", "\\|")
    return text or "-"


def code(value: object) -> str:
    return f"`{cell(value)}`"


def codes(values: list, none: str = "-", between: str = ", ") -> str:
    return between.join(code(value) for value in values or []) or none


def table(head: list[str], rows: list[list[str]]) -> str:
    lines = [head, ["---"] * len(head), *rows]
    return "\n".join("| " + " | ".join(line) + " |" for line in lines)


def settings(head: str, mapping: dict) -> str:
    return table([head, "Value"], [[code(name), cell(value)] for name, value in mapping.items()])


def page(title: str, sources: list[str], *blocks: str, live: tuple[str, ...] = (), then: str = "") -> str:
    named = [code(source) for source in sources]
    named = (", ".join(named[:-1]) + " and " + named[-1] if len(named) > 1 else named[0]) + then
    top = [f"# {title}",
           f"This page is written by `{SELF}` from {named} and is not edited by hand: change the source, then run "
           f"`python3 {SELF}`."]
    if live:
        top.append("The live state: " + " and ".join(f"`{command}`" for command in live) + ".")
    return "\n\n".join([*top, *blocks]) + "\n"


# Sentences about what a function does: each is pinned to the function's text

def fingerprint(text: str, function: str) -> str | None:
    """sha256 of the lines of a function (`name`, or `Class.name`) as `ast` gives them; None when it is not there."""
    body, node = ast.parse(text).body, None
    for name in function.split("."):
        found = [one for one in body if isinstance(one, (ast.FunctionDef, ast.ClassDef)) and one.name == name]
        if not found:
            return None
        node, body = found[-1], found[-1].body
    first = min([node.lineno, *(mark.lineno for mark in node.decorator_list)])
    return hashlib.sha256("\n".join(text.split("\n")[first - 1:node.end_lineno]).encode("utf-8")).hexdigest()


def unchanged(root: Path, file: str, *pins: tuple[str, str]) -> None:
    """Changed, unless each (function, constant) of `file` still has the fingerprint the constant holds."""
    try:
        text = read(root, file)
        found = [(function, constant, fingerprint(text, function)) for function, constant in pins]
    except (OSError, ValueError, SyntaxError):
        raise Changed(f"{file} cannot be read, so what the page says of its functions cannot be checked") from None
    faults = []
    for function, constant, new in found:
        old = globals()[constant]
        if new is None:
            faults.append(f"{function}() is not in {file}: put right the sentence about it and {constant} in {SELF}")
        elif new != old:
            faults.append(f"{function}() in {file} has changed: read it, put right the sentence about it in {SELF} if need be, "
                          f"and set {constant} there from {old} to {new}")
    if faults:
        raise Changed("; ".join(faults))


# The ticket's states, read from the text of ticket.py

TABLES = ["ORDER", "HELD", "CLOSED", "STATES", "MOVES", "NEEDS_WHY", "SIZES", "PRIORITIES", "FIELDS", "SETTABLE", "TEAMS", "OWNER_TEAMS"]


MUTATORS = {"append", "extend", "insert", "remove", "pop", "popitem", "clear", "sort", "reverse", "update", "setdefault",
            "__setitem__", "__delitem__"}


def base(node: ast.expr) -> str | None:
    """The name a target or a method's owner starts from: MOVES for MOVES["review"] and MOVES.get("review")."""
    while True:
        if isinstance(node, (ast.Subscript, ast.Attribute, ast.Starred)):
            node = node.value
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "get":
            node = node.func.value
        else:
            return node.id if isinstance(node, ast.Name) else None


def changes(tree: ast.Module, tables: set[str], assignments: set[int]) -> list[tuple[int, str]]:
    """(line, table) of everything in the text, functions included, that changes one of the tables: another assignment,
    an assignment or `del` into it, or a method that changes a list or a mapping. A change through a second name for
    the table is not seen."""
    out = []
    for node in ast.walk(tree):
        name = None
        if isinstance(node, (ast.Name, ast.Subscript, ast.Attribute)) and isinstance(node.ctx, (ast.Store, ast.Del)):
            name = None if id(node) in assignments else base(node)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in MUTATORS:
            name = base(node.func.value)
        if name in tables:
            out.append((node.lineno, name))
    return sorted(out)


def ticket_tables(text: str) -> dict:
    """The tables as ticket.py's text gives them: lists and mappings of plain values, the names of other such tables,
    a starred list and a sum of lists. Nothing is run."""
    tree, assigned, assignments = ast.parse(text), {}, set()
    for node in tree.body:
        for target in node.targets if isinstance(node, ast.Assign) else []:
            if isinstance(target, ast.Name) and target.id not in assigned:
                assigned[target.id] = node.value
                assignments.add(id(target))
    used = set()

    def value(node: ast.expr | None, seen: tuple[str, ...]):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, (ast.List, ast.Tuple)):
            out = []
            for item in node.elts:
                out += value(item.value, seen) if isinstance(item, ast.Starred) else [value(item, seen)]
            return out
        if isinstance(node, ast.Dict):
            return {value(key, seen): value(held, seen) for key, held in zip(node.keys, node.values)}
        if isinstance(node, ast.Name) and node.id in assigned and node.id not in seen:
            used.add(node.id)
            return value(assigned[node.id], (*seen, node.id))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            return value(node.left, seen) + value(node.right, seen)
        raise No(f"the table {seen[0]} cannot be read from the text")

    out = {}
    for name in TABLES:
        if name not in assigned:
            raise No(f"the table {name} is not there")
        out[name] = value(assigned[name], (name,))
    if found := changes(tree, used | set(TABLES), assignments):
        line, name = found[0]
        raise No(f"the table {name} is changed after its assignment, at line {line}: the page would not show the change")
    return out


# What the page says of move(): the column "A move to it needs `--why`" and the sentences under "## States".
MOVE_SHA256 = "5f63f4463ee3504d4afa21c0b993859b41570bfbccc99f5d7d59825a74dce796"
# What the page says of set_field(): the column "Changed with `ticket.py set`".
SET_FIELD_SHA256 = "e3b4403e18242ffca8869ad72ddf02b6507f5d1dbe1746cd474fd0ca8dc0bbc5"


def ticket_states(root: Path) -> str:
    t = ticket_tables(read(root, TICKETS))
    unchanged(root, TICKETS, ("move", "MOVE_SHA256"), ("set_field", "SET_FIELD_SHA256"))

    def kind(state: str) -> str:
        words = [f"step {t['ORDER'].index(state) + 1}"] if state in t["ORDER"] else []
        words += ["held"] if state in t["HELD"] else []
        words += ["closed"] if state in t["CLOSED"] else []
        return ", ".join(words) or "-"

    states = table(["State", "Kind", "May move to", "A move to it needs `--why`"],
                   [[code(s), kind(s), codes(t["MOVES"][s]), cell(s in t["NEEDS_WHY"])] for s in t["STATES"]])
    return page(
        "A ticket's states and fields", [TICKETS],
        "## States", "A held state also moves back to the state in its `resume` field, and to `rejected` only where that state may be rejected.",
        "Once a ticket's Log holds a verdict line, a move to `review` or `complete` names a commit (`--commit`) and is "
        "refused unless the newest verdict of the reviewer, and for `complete` also that of `qa-release` where there is "
        "one, is `accept` or `ready` for that commit, or for one with the same files under the ticket's paths.",
        states,
        "## Fields", table(["Field", "Changed with `ticket.py set`"], [[code(f), cell(f in t["SETTABLE"])] for f in t["FIELDS"]]),
        "## Sizes and priorities", table(["Field", "Values"], [[code("size"), codes(t["SIZES"])], [code("priority"), codes(t["PRIORITIES"])]]),
        "## Teams", table(["Team that finds it", "Id prefix"], [[code(team), code(prefix)] for team, prefix in t["TEAMS"].items()]),
        table(["Owner teams"], [[code(team)] for team in t["OWNER_TEAMS"]]),
        live=(f"python3 {TICKETS} check",))


# The seats and their models

def header(text: str, file: str) -> dict[str, str]:
    """The fields of a role file between its first two `---` lines."""
    lines = text.split("\n")
    if lines[0] != "---" or "---" not in lines[1:]:
        raise No(f"{file} has no header between two --- lines")
    fields, name = {}, None
    for line in lines[1:lines.index("---", 1)]:
        if found := re.match(r"([A-Za-z]+):(.*)", line):
            name, fields[found[1]] = found[1], found[2].strip()
        elif name:
            fields[name] += " " + line.strip()
    return fields


def seats_and_models(root: Path) -> str:
    models = conf.load(root / MODELS)
    roles = models["role_files"]
    file_of = {seat: file for file, entry in roles.items() for seat in entry["seats"]}
    seats = table(["Seat", "Model family", "Effort", "Role file"],
                  [[code(seat), cell(model), cell(effort), code(file_of[seat]) if seat in file_of else "none"]
                   for seat, (model, effort) in models["seats"].items()])
    headers = {file: header(read(root, file), file) for file in roles}
    names = list(dict.fromkeys(name for fields in headers.values() for name in fields))
    role_files = table(["Role file", *names], [[code(file), *(cell(fields.get(name)) for name in names)] for file, fields in headers.items()])
    bare = table(["Seat", "Started by", "Launcher"],
                 [[code(seat), cell(entry.get("started_by")), code(entry["launcher"]) if "launcher" in entry else "-"]
                  for seat, entry in models["no_role_file"].items()])
    return page(
        "Seats and models", [MODELS],
        f"The table is in force: {cell(models['in_force'])}, as of {cell(models['as_of'])}.",
        "## Seats", "An effort of `session` is the main session's own.", seats,
        "## Role files", "Each row is the role file's own header.", role_files,
        "## Seats without a role file", bare,
        live=("python3 agents/orchestrator/check_config.py",), then=" and the headers of the role files it names")


# The push gate

# What the page says of needed(): "A changed path that no rule names gets every check.", "Run for every change",
# "Tiers, in the order they run" and "only those of every change".
NEEDED_SHA256 = "d9f7773931cce437388f4888e6e64512466b118a2f192eea8d45874fec10d9c5"
# What the page says of gate() and unapproved(): "A push that changes a guarded file needs a second party's word."
GATE_SHA256 = "e104948774837bbf813ea28ccc88112709ab087f36df0ae32f084e1ea7af4945"
UNAPPROVED_SHA256 = "a214febcd377b86a7370bbc9c33e94e1f6e970aa3ad7fa135f70cd6f65408a8f"


def repository_files(root: Path) -> set[str] | None:
    """The files git's index lists for the checkout at `root`, read from its bytes (no program is started); None when
    `root` is not a checkout. No for an index that does not list every file by itself (split or sparse)."""
    git = root / ".git"
    try:
        if git.is_file():  # a linked worktree: the file names the folder
            git = root / git.read_text(encoding="utf-8").removeprefix("gitdir:").strip()
        if not git.is_dir():
            return None
        data = (git / "index").read_bytes()
        version, count = int.from_bytes(data[4:8], "big"), int.from_bytes(data[8:12], "big")
        if data[:4] != b"DIRC" or version not in (2, 3, 4):
            raise ValueError
        names, name, at = set(), b"", 12
        for _ in range(count):  # 62 bytes of numbers, 2 more with the extended flag, then the name and its NUL
            start = at + (64 if data[at + 60] & 0x40 else 62)
            if version == 4:  # the name is the one before with its end cut off (a varint) and another put on
                byte, start = data[start], start + 1
                cut = byte & 127
                while byte & 128:
                    byte, start = data[start], start + 1
                    cut = ((cut + 1) << 7) + (byte & 127)
                end = data.index(0, start)
                name, at = name[:len(name) - cut] + data[start:end], end + 1
            else:  # an entry is filled with NULs to a multiple of 8 bytes
                end = data.index(0, start)
                name, at = data[start:end], at + (end - at + 8) // 8 * 8
            names.add(name.decode("utf-8", "surrogateescape"))
        while at < len(data) - 20:  # the extensions, before the checksum
            if data[at:at + 4] in (b"link", b"sdir"):
                raise No("git's index is split or sparse, so the page cannot tell which files are in the repository")
            at += 8 + int.from_bytes(data[at + 4:at + 8], "big")
    except (OSError, ValueError, IndexError):
        raise No("git's index of this checkout cannot be read") from None
    return names


def table_paths(values: list, root: Path, files: set[str] | None) -> str:
    """The paths of a guard or a rule, as codes() writes them: patterns, files and folders. A name that is none of these
    in the repository stands outside a code span with a note, so that no reader and no check takes it for a file."""
    out = []
    for value in values or []:
        name = str(value).rstrip("/")
        there = "*" in name or ((root / name).exists() if files is None else
                                name in files or any(file.startswith(name + "/") for file in files))
        out.append(code(value) if there else re.sub(r"([\\`*_\[\]<>~])", r"\\\1", cell(value)) + " (no such file today)")
    return ", ".join(out) or "-"


def push_gate_checks(root: Path) -> str:
    routing = conf.load(root / ROUTING)
    unchanged(root, PRE_PUSH, ("needed", "NEEDED_SHA256"), ("gate", "GATE_SHA256"), ("unapproved", "UNAPPROVED_SHA256"))
    checks = table(["Check", "Tier", "Kind of job", "Command", "Needs the ROM", "Parts"],
                   [[code(name), cell(check["tier"]), code(check["kind"]), code(shlex.join(check["command"])),
                     cell(bool(check.get("needs_rom"))), cell(", ".join(check.get("parts", [])))]
                    for name, check in routing["checks"].items()])
    files = repository_files(root)
    rules = table(["Paths", "Except", "Checks", "Why"],
                  [[table_paths(rule["paths"], root, files), table_paths(rule.get("except"), root, files),
                    codes(rule["checks"], "only those of every change"), cell(rule["why"])] for rule in routing["rules"]])
    guards = table(["Guard", "Paths", "Why"],
                   [[code(guard["name"]), table_paths(guard["paths"], root, files), cell(guard["why"])]
                    for guard in routing.get("guards", [])])
    return page(
        "The push gate's checks", [ROUTING],
        table(["Setting", "Value"], [
            ["As of", cell(routing["as_of"])],
            ["Tiers, in the order they run", codes(routing["tiers"])],
            ["Run for every change", codes(routing["always"])],
            ["Second parties", codes(routing["second_parties"])],
            ["`master` takes pushes", cell(routing["master"]["pushes_allowed"])]]),
        "## Checks", checks,
        "## Which paths ask for which check", "A changed path that no rule names gets every check.", rules,
        "## Guards", "A push that changes a guarded file needs a second party's word.", guards,
        live=("python3 agents/orchestrator/pre_push.py --list",))


# The queue and the locks

# What the page says of Locks.in_the_way(): "One checkout holds a group for one job at a time."
IN_THE_WAY_SHA256 = "bfe4a59ba8864ef2e43ff830b47daa1d8e7a54883e9404e948e564e859d6fa33"


def queue_and_locks(root: Path) -> str:
    resources = conf.load(root / RESOURCES)
    unchanged(root, LOCKS, ("Locks.in_the_way", "IN_THE_WAY_SHA256"))
    kinds = table(["Kind", "Priority", "Emulators", "Cores", "Groups", "Time limit, minutes", "Retries", "Needs a model", "Left running", "May run"],
                  [[code(name), code(kind["priority"]), cell(kind["emulators"]), cell(kind["cores"]), codes(kind["groups"]),
                    cell(kind["minutes"]), cell(kind["retries"]), cell(kind["needs_model"]), codes(kind.get("detached")),
                    codes([shlex.join(command["start"]) for command in kind["commands"]], between="; ")]
                   for name, kind in resources["job_kinds"].items()])
    spending = resources["spending"]  # named entry by entry: the owner's words are never copied
    covers = spending.get("covers") or {}
    approval = table(["Spending approval", "Value"], [
        ["Approved", cell(spending["approved"])],
        ["Since", cell(spending.get("approved_on"))],
        ["Kinds of job it covers", codes(covers.get("kinds"), "nothing")],
        ["Pool slots at once", cell(covers.get("machines"))],
        ["Until", cell(covers.get("until"))],
        ["Marks, in weighted tokens", cell("; ".join(f"{mark:,}" for mark in spending.get("marks") or []))]])
    return page(
        "The queue and the locks", [RESOURCES],
        f"As of {cell(resources['as_of'])}.",
        "## Kinds of job", kinds,
        "## Groups", "One checkout holds a group for one job at a time.",
        table(["Group", "What it holds"], [[code(name), cell(held)] for name, held in resources["groups"].items()]),
        "## Order of priorities", table(["Place", "Priority"], [[str(at), code(name)] for at, name in enumerate(resources["priorities"], 1)]),
        "## This machine", settings("Setting of `machine`", resources["machine"]),
        "## Waiting for a lock", settings("Setting of `locks`", resources["locks"]),
        "## The pool", settings("Setting of `pool`", resources["pool"]),
        "## Spending", approval,
        live=("python3 agents/orchestrator/scheduler.py status", "python3 agents/orchestrator/locks.py status"))


# The scripts' commands, read from their text

def usage(file: str, text: str) -> list[str]:
    """The lines at the top of a script that show how it is called, as they stand."""
    call = re.compile(rf"(?:python3|uv run|sh|bash)\s+{re.escape(file)}(?![\w./-])")
    if not file.endswith(".py"):
        top = []
        for line in text.split("\n"):
            if not line.startswith("#"):
                break
            top.append(line[1:].strip())
        return [line for line in top if call.search(line)]
    for paragraph in re.split(r"\n\s*\n", ast.get_docstring(ast.parse(text), clean=False) or ""):
        if call.search(paragraph):
            return textwrap.dedent(paragraph.strip("\n")).split("\n")
    return []


def defined(text: str) -> list[str]:
    """The options a Python script gives add_argument, in the text's order. A name is a plain string, a choice between
    two, or the variable of a `for` over a list of plain strings written there; No for anything else."""
    tree = ast.parse(text)
    called = {id(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call)}
    found = []

    def fault(node: ast.AST, why: str) -> No:
        return No(f"line {node.lineno}: {why}, so the page could not list every option")

    def strings(node: ast.expr, loops: dict) -> list[ast.Constant] | None:
        if isinstance(node, ast.Constant):
            return [node] if isinstance(node.value, str) else None
        if isinstance(node, ast.IfExp):
            one, other = strings(node.body, loops), strings(node.orelse, loops)
            return None if one is None or other is None else one + other
        return loops.get(node.id) if isinstance(node, ast.Name) else None

    def visit(node: ast.AST, loops: dict) -> None:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda, ast.ListComp, ast.SetComp,
                             ast.DictComp, ast.GeneratorExp)):
            loops = {}
        if isinstance(node, ast.For) and isinstance(node.target, ast.Name):
            items = [strings(item, {}) for item in node.iter.elts] if isinstance(node.iter, (ast.List, ast.Tuple)) else [None]
            again = any(isinstance(one, ast.Name) and one.id == node.target.id and isinstance(one.ctx, ast.Store)
                        for part in node.body for one in ast.walk(part))
            loops = {**loops, node.target.id: None if again or None in items else [one for item in items for one in item]}
        if isinstance(node, ast.Attribute) and node.attr == "add_argument" and id(node) not in called:
            raise fault(node, "add_argument is given another name")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "add_argument":
            for argument in node.args:
                parts = strings(argument, loops)
                if parts is None:
                    raise fault(argument, "the name of an option is not a plain string")
                found.extend(((node.lineno, node.col_offset, part.lineno, part.col_offset), part.value)
                             for part in parts if part.value.startswith("--"))
        for child in ast.iter_child_nodes(node):
            visit(child, loops)

    visit(tree, {})
    return [option for _, option in sorted(found)]


def commands(root: Path) -> str:
    own = sorted(path.relative_to(root).as_posix() for path in (root / SCRIPTS).glob("*.py") if path.name != "conf.py")
    blocks = []
    for file in [*own, *OTHER_SCRIPTS]:
        blocks.append(f"## `{file}`")
        try:
            text = read(root, file)
            lines = usage(file, text)
            options = defined(text) if file.endswith(".py") else []
        except (OSError, ValueError, SyntaxError):
            blocks.append("Its text cannot be read.")
            continue
        except No as why:
            raise No(f"{file}: {why}") from None
        options = list(dict.fromkeys(options + OPTION.findall("\n".join(lines))))
        blocks.append("\n".join(["```text", *lines, "```"]) if lines else "No usage line at the top of the file.")
        blocks.append("Options: " + codes(options, "none") + ".")
    return page(
        "The scripts' commands", [SCRIPTS + "/", *OTHER_SCRIPTS],
        "This page lists what the scripts accept and is not a list of things to run: a command may write, start a job "
        "or cost tokens, and the how-to guides of this set of documents say which may be run when and by whom.",
        *blocks)


# The unsafe paths, from the audit's register

ROWS = ["Status", "Disposition", "Tickets"]


def register(text: str) -> list[tuple[int, str, dict[str, str]]]:
    """(number, title, its rows) of each path under "The register"."""
    found = re.search(r"^## The register\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    entries = re.split(r"^### ", found[1], flags=re.M)[1:] if found else []
    if not entries:
        raise No("it has no entry under a heading `## The register`")
    out = []
    for place, entry in enumerate(entries, 1):
        title = re.fullmatch(rf"{place}\. (.+)", entry.split("\n", 1)[0].strip())
        if not title:
            raise No(f"path {place}: its heading is not `### {place}. Title`")
        rows = dict(re.findall(rf"^\| *({'|'.join(ROWS)}) *\| *(.*?) *\|[ \t]*$", entry, re.M))
        if lacks := [name for name in ROWS if not rows.get(name)]:
            raise No(f"path {place}: the row {', '.join(lacks)} is missing")
        out.append((place, title[1], rows))
    return out


ID = r"\b[A-Z]{2,}-\d+\b"
RANGE = r"\b([A-Z]{2,})-(\d+) +to +(?:([A-Z]{2,})-)?(\d+)\b"


def ticket_ids(row: str) -> list[str] | None:
    """Every id of a Tickets cell, a range `A-1 to A-3` (or `A-1 to 3`) as each of its ids. The cell is ids and ranges
    between `,` or `;`, each with a note in brackets if it likes; a cell with no id at all is [] (the page quotes it).
    None: it cannot be read so, and an id could be lost."""
    if not re.search(ID, row):
        return []
    bare = row
    while (shorter := re.sub(r"\([^()]*\)", " ", bare)) != bare:
        bare = shorter
    items = [item.strip() for item in re.split(r"[,;]", bare)]
    if not all(re.fullmatch(f"{ID}|{RANGE}", item) for item in items if item):
        return None
    backwards = []

    def every(found: re.Match) -> str:
        prefix, first, other, last = found.groups()
        if other not in (None, prefix) or int(last) < int(first):
            backwards.append(found[0])
            return found[0]
        return ", ".join(f"{prefix}-{number:0{len(first)}d}" for number in range(int(first), int(last) + 1))

    ids = list(dict.fromkeys(re.findall(ID, re.sub(RANGE, every, row))))
    return None if backwards else ids


# What the page says of tickets(), which `ticket.py check` reads with: "reads every ticket".
TICKETS_SHA256 = "1b059dc7130f4f8a7ba0fbdc5e196f80248254089f7a7e687b2765ebffd97daf"


def unsafe_paths(root: Path) -> str:
    def said_in(value: str) -> str:
        return cell(value.replace("\\|", "|"))  # a `|` the register's own table already marks is not marked twice

    rows = []
    for number, title, said in register(read(root, RISKS)):
        ids = ticket_ids(said["Tickets"])
        if ids is None:
            raise No(f"path {number}: its Tickets row cannot be read as ticket ids and ranges: {said['Tickets']}")
        rows.append([str(number), said_in(title), said_in(said["Status"]), said_in(said["Disposition"]),
                     ", ".join(ids) or f"none (the register says: {said_in(said['Tickets'])})"])
    unchanged(root, TICKETS, ("tickets", "TICKETS_SHA256"))
    return page(
        "The unsafe paths", [RISKS],
        "Status and Disposition are what the audit recorded, not today's: a ticket's state is read on "
        "[the board](../../../agents/tickets/BOARD.md) and in [the closed tickets](../../../agents/tickets/CLOSED.md), "
        f"and `python3 {TICKETS} check` reads every ticket.",
        table(["Number", "Path", "Status", "Disposition", "Tickets"], rows))


PAGES = {  # name: (what writes it, the source a fault is named after)
    "ticket-states.md": (ticket_states, TICKETS),
    "seats-and-models.md": (seats_and_models, f"{MODELS} and its role files"),
    "push-gate-checks.md": (push_gate_checks, ROUTING),
    "queue-and-locks.md": (queue_and_locks, RESOURCES),
    "commands.md": (commands, "the scripts"),
    "unsafe-paths.md": (unsafe_paths, RISKS),
}


def reason(error: Exception, root: Path) -> str:
    """One line, without a folder of this machine."""
    if isinstance(error, OSError):
        file = Path(error.filename or "")
        return f"{error.strerror}: {file.relative_to(root).as_posix() if file.is_relative_to(root) else file.name}"
    if isinstance(error, SyntaxError):
        return f"line {error.lineno} is not Python"
    if isinstance(error, KeyError):
        return f"it has no entry {error}"
    return " ".join(str(error).split())


def pages(root: Path) -> dict[str, bytes]:
    """Every page's path and bytes, or No: none is written when one cannot be."""
    out = {}
    for name, (make, source) in PAGES.items():
        try:
            out[f"{FOLDER}/{name}"] = make(root).encode("utf-8")
        except Changed as changed:
            raise No(f"{name} cannot be written: {changed}") from None
        except (No, OSError, SyntaxError, ValueError, KeyError, TypeError, AttributeError) as error:
            raise No(f"{name} cannot be written: {source}: {reason(error, root)}") from None
    return out


def differs(root: Path, file: str, text: bytes) -> str:
    """'' when the page is what would be written."""
    try:
        return "" if (root / file).read_bytes() == text else "is not what its source gives today"
    except FileNotFoundError:
        return "is missing"
    except OSError:
        return "cannot be read"


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Writes the reference pages from the files that hold the facts.")
    parser.add_argument("root", nargs="?", type=Path, default=ROOT, help="the folder to read and write (this repository)")
    parser.add_argument("--check", action="store_true", help="write nothing; exit 1 when a page differs or is missing")
    args = parser.parse_args(arguments)
    root = args.root.resolve()
    try:
        wanted = pages(root)
    except No as error:
        print(f"reference: {error}")
        return 1
    if args.check:
        faults = [f"{file} {why}" for file, text in wanted.items() if (why := differs(root, file, text))]
        print(*faults, sep="\n", end="\n" if faults else "")
        print(f"{len(wanted)} reference pages checked, {len(faults)} differ"
              + (f": run python3 {SELF} and commit the pages" if faults else ""))
        return 1 if faults else 0
    (root / FOLDER).mkdir(parents=True, exist_ok=True)
    for file, text in wanted.items():
        (root / file).write_bytes(text)
    print(f"{len(wanted)} reference pages written in {FOLDER}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
