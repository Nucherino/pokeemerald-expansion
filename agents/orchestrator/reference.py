#!/usr/bin/env python3
"""Writes the reference pages in docs/ops/reference/ from the files that hold the facts.

    python3 agents/orchestrator/reference.py [ROOT]           writes the six pages
    python3 agents/orchestrator/reference.py [ROOT] --check   writes nothing; exit 1 names each page that differs or is missing

Run it after changing one of the sources, and commit the pages with the change. ROOT is the folder to read and write
(this repository when not given). It reads files only: it runs and imports none of the scripts it describes, starts
nothing and uses no network. The same files give the same bytes on every machine and on every day.

A source whose tables cannot be read ends the run with exit code 1 and one line, and no page is written. So does a
source that could leave a page wrong without changing it: a table of ticket.py changed after its assignment or used
in a way that could change it (handed_on), an option whose name is not a plain string, a heading of the register that
begins with a number (NUMBERED) and is not one of its paths in order, a line of an entry that reads as its Since line
(SINCE) and is not that one row, a ticket cell that cannot be read, and a function this script says something about
whose text is not the one the sentence was written for (the *_SHA256 constants below: read the function, put the sentence
right, set the constant to the fingerprint the line gives). DOCUMENTS_SHA256 holds one for every name that ticket.py's
documents_only() reads, and a name more or less ends the run too. A script whose text cannot be read is only listed as
such in commands.md, unless a sentence stands on it. A new fact in a source is on its page only if the page has a
place for it: the functions below say which.

A path of the gate's table that names one file which is not in the repository is marked on its page. "In the
repository" is what git's index lists (committed or added), so every checkout of a commit writes the same page,
whatever else lies in it; a folder that is no checkout is read as it lies. The index decides: a file it lists and
the disk lacks keeps its code span, and tests/docs_check.py then names it as missing.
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

def sha256(text: str, nodes: list[ast.stmt]) -> str:
    """sha256 of the lines of these statements of `text`, as `ast` gives them, a `def` with its decorators."""
    lines, out = text.split("\n"), []
    for node in nodes:
        first = min([node.lineno, *(mark.lineno for mark in getattr(node, "decorator_list", []))])
        out += lines[first - 1:node.end_lineno]
    return hashlib.sha256("\n".join(out).encode("utf-8")).hexdigest()


def fingerprint(text: str, function: str) -> str | None:
    """sha256 of the lines of a function (`name`, or `Class.name`) as `ast` gives them; None when it is not there."""
    body, node = ast.parse(text).body, None
    for name in function.split("."):
        found = [one for one in body if isinstance(one, (ast.FunctionDef, ast.ClassDef)) and one.name == name]
        if not found:
            return None
        node, body = found[-1], found[-1].body
    return sha256(text, [node])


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


def statements(tree: ast.Module, name: str) -> list[ast.stmt]:
    """The statements at the top of a script that give `name` its value or change it by that name: a `def` or `class` of
    it, an import that brings it, an assignment or a changing method (changes()), and a `def` that declares it `global`.
    Not seen: a list or mapping changed inside a function without `global`."""
    out = []
    for top in tree.body:
        if isinstance(top, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            found = top.name == name or any(isinstance(node, ast.Global) and name in node.names for node in ast.walk(top))
        else:
            found = bool(changes(top, {name}, set())) or any(
                isinstance(node, ast.alias) and (node.asname or node.name).split(".")[0] == name
                or isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.name == name
                for node in ast.walk(top))
        if found:
            out.append(top)
    return out


def reads(tree: ast.Module, first: str) -> dict[str, list[ast.stmt]]:
    """`first` and every name it reads, itself or through another, that the script gives a value at its top, each with
    the statements() of it. The names are taken from the code, so a new one cannot be left out; built-ins and local
    names that the top of the script does not give a value are not among them."""
    out, todo = {}, [first]
    while todo:
        name = todo.pop()
        if name not in out and (found := statements(tree, name)):
            out[name] = found
            todo += [node.id for top in found for node in ast.walk(top) if isinstance(node, ast.Name)]
    return out


def unchanged_reads(root: Path, file: str, first: str, constant: str) -> None:
    """Changed, unless `first`() of `file` reads just the names that the mapping `constant` holds (reads()), each with
    the fingerprint held for it there."""
    text = read(root, file)
    found, old = reads(ast.parse(text), first), globals()[constant]
    if first not in found:
        raise Changed(f"{first}() is not in {file}: put right the sentence about it and {constant} in {SELF}")
    faults, right = [], f"put right the sentence about {first}() in {SELF} if need be"
    for name in sorted({*found, *old}):
        if name not in found:
            faults.append(f"{first}() in {file} no longer reads {name}: {right}, and take \"{name}\" out of {constant} there")
            continue
        new = sha256(text, found[name])
        called = name + "()" if isinstance(found[name][-1], ast.FunctionDef) else name
        if name not in old:
            faults.append(f"{first}() in {file} now reads {called}: read it, {right}, "
                          f"and add \"{name}\": \"{new}\" to {constant} there")
        elif new != old[name]:
            faults.append(f"{called} in {file} has changed: read it, {right}, "
                          f"and set {constant}[\"{name}\"] there from {old[name]} to {new}")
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
    """(line, table) of everything in the text, functions included, that changes one of the tables by its name: another
    assignment, an assignment or `del` into it, or a method that changes a list or a mapping. handed_on() looks for
    the ways that do not name it."""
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


# Built-ins that only read a table they are given, or copy what it holds into something of their own
COPIERS = {"sorted", "list", "tuple", "set", "frozenset", "enumerate", "zip", "reversed", "any", "all"}
PICKERS = {"max", "min", "sum"}  # these can give an argument back as it is: a read only of their one positional argument
LOOKERS = {"len", "bool", "str", "repr", "print"}


def depth(value: object) -> int:
    """How many lists and mappings lie inside one another: 0 for a plain value, 2 for a mapping of lists."""
    held = value.values() if isinstance(value, dict) else value if isinstance(value, list) else None
    return 0 if held is None else 1 + max(map(depth, held), default=0)


def handed_on(tree: ast.Module, tables: dict[str, object], own: list[ast.expr]) -> list[tuple[int, str, str]]:
    """(line, table, what happens) of everything that could change a table without naming it in the change: an import
    that brings its name (or every name), an attribute of that name (a module's), `globals`, and any use of the table,
    or of a list inside it, that is not one of the ways to read it known here. So a second name, a loop over the lists
    it holds, `dict.update(TABLE, ...)` and a call of a function from elsewhere are all found. A function of this text
    that is handed one is followed into it, once for each depth it is handed. `min`, `max` and `sum` may be given a
    table as their one positional argument only, and `join` must be a written string's. `own` are the values of the
    tables' own assignments, which may name one another. Not seen: a change by `exec`, `eval`, `getattr`, `setattr`,
    `vars()["SIZES"]` or `locals()["SIZES"]` with the name in a string; one by another object's method called `extend`
    or `add_argument`, which are trusted by their names; a loop over a slice of a list of lists that changes the rows
    (`for row in SIZES[:]: row.append(...)`); one through a helper that is decorated, assigned again or defined twice,
    which is followed as its last `def` reads; and one through a built-in name defined again other than by a `def` at
    the top of this text (`len = fill`, an import), which is trusted by its name."""
    parent = {id(child): node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
    functions = {node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)}
    mine = {id(node) for value in own for node in ast.walk(value)}
    out, followed = [], set()
    unseen = "is handed on where it could be changed unseen"

    def use(node: ast.expr, deep: int, keys: bool, table: str) -> None:
        """`node` gives a list or mapping of `table`, `deep` of them inside one another; `keys`: a loop over it gives
        a mapping's keys and not what it holds."""
        up = parent[id(node)]
        plain = deep == 1 or keys  # what a loop over it gives cannot be changed
        if isinstance(up, ast.Subscript) and node is up.value:
            if deep > 1:
                use(up, deep - 1, False, table)
            return
        if isinstance(up, ast.Attribute):
            call = parent[id(up)]
            if isinstance(call, ast.Call) and call.func is up:
                if up.attr == "get" and deep > 1:
                    return use(call, deep - 1, False, table)
                if up.attr in ("get", "keys", "index", "count") or up.attr in ("values", "items", "copy") and deep == 1:
                    return
        elif isinstance(up, (ast.Compare, ast.UnaryOp, ast.FormattedValue, ast.Expr)):
            return
        elif isinstance(up, (ast.If, ast.While, ast.Assert, ast.IfExp)) and node is up.test:
            return
        elif isinstance(up, ast.BoolOp) or isinstance(up, ast.IfExp):
            return use(up, deep, keys, table)  # it gives the table itself on
        elif isinstance(up, (ast.For, ast.AsyncFor, ast.comprehension)):
            if node is not up.iter or plain:
                return
        elif isinstance(up, ast.Starred) and plain or isinstance(up, ast.BinOp) and deep == 1:
            return
        elif isinstance(up, ast.AugAssign) and node is up.value and deep == 1:
            return
        elif isinstance(up, ast.Dict) and deep == 1 and any(key is None and held is node for key, held in zip(up.keys, up.values)):
            return
        elif isinstance(up, (ast.Call, ast.keyword)):
            call = up if isinstance(up, ast.Call) else parent[id(up)]
            func = call.func if isinstance(call, ast.Call) else None
            if isinstance(func, ast.Attribute):
                written = isinstance(func.value, ast.JoinedStr) or (
                    isinstance(func.value, ast.Constant) and isinstance(func.value.value, str))
                if func.attr == "join" and written or func.attr == "extend" and deep == 1:
                    return
                if func.attr == "add_argument" and isinstance(up, ast.keyword) and up.arg == "choices":
                    return
            elif isinstance(func, ast.Name) and func.id in functions:
                return follow(functions[func.id], call, up, node, deep, keys, table)
            elif isinstance(func, ast.Name) and isinstance(up, ast.Call) and (
                    func.id in LOOKERS or func.id in COPIERS and plain or func.id == "dict" and deep == 1
                    or func.id in PICKERS and plain and up.args == [node]):
                return
        out.append((node.lineno, table, unseen))

    def follow(function: ast.FunctionDef, call: ast.Call, up: ast.AST, node: ast.expr, deep: int, keys: bool, table: str) -> None:
        positional = [one.arg for one in (*function.args.posonlyargs, *function.args.args)]
        name = None
        if isinstance(up, ast.keyword):
            name = up.arg if up.arg in [*positional, *(one.arg for one in function.args.kwonlyargs)] else None
        elif not any(isinstance(one, ast.Starred) for one in call.args) and call.args.index(node) < len(positional):
            name = positional[call.args.index(node)]
        if name is None:
            out.append((node.lineno, table, unseen))
        elif (function.name, name, table, deep, keys) not in followed:  # an inner list passes where the mapping may not
            followed.add((function.name, name, table, deep, keys))
            out.extend((line, table, unseen) for line, _ in changes(function, {name}, set()))
            for one in ast.walk(function):
                if isinstance(one, ast.Name) and one.id == name and isinstance(one.ctx, ast.Load):
                    use(one, deep, keys, table)

    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in tables and isinstance(node.ctx, ast.Load) and id(node) not in mine:
            if deep := depth(tables[node.id]):
                use(node, deep, isinstance(tables[node.id], dict), node.id)
        elif isinstance(node, ast.Attribute) and node.attr in tables:
            out.append((node.lineno, node.attr, "is reached as an attribute, so another name of this module could change it"))
        elif isinstance(node, ast.Name) and node.id == "globals":
            out.append((node.lineno, "*", "can be changed through `globals`"))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                brought = (alias.asname or alias.name).split(".")[0]
                if brought == "*" or brought in tables:
                    out.append((node.lineno, brought, "comes in by an import"))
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
    watched = used | set(TABLES)
    if found := changes(tree, watched, assignments):
        line, name = found[0]
        raise No(f"the table {name} is changed after its assignment, at line {line}: the page would not show the change")
    held = {name: value(assigned[name], (name,)) for name in watched}
    if found := handed_on(tree, held, [assigned[name] for name in watched]):
        line, name, how = found[0]
        what = "a table of every name" if name == "*" else f"the table {name}"
        raise No(f"{what} {how}, at line {line}: the page might not show what it holds")
    return out


# What the page says of move(): the column "A move to it needs `--why`" and the sentences under "## States".
MOVE_SHA256 = "fce192a5a7039142adf73ee8b2e1c9d8a6fc1ad552bee0e6e7531be833f65c49"
# What the page says of set_field(): the column "Changed with `ticket.py set`" and the sentence under "## Fields".
SET_FIELD_SHA256 = "368fcd9fc1b8e1c168d24d43168dbcad4b5b7493cbbebae2e27f8c1b897859c6"
# What the page says of unyes(): the sentence under the table of "## States".
UNYES_SHA256 = "a6e0f2f0ff62f2e69d3cdf1e0a5b2cc56103e619ce412c4b9dd8cedbbafc9688"
# What the page says of documents_only(): the sentences under "## States" on which tickets close without QA's `ready`.
# One fingerprint for each name it reads (reads()). Read those sentences against the changed code before renewing one.
DOCUMENTS_SHA256 = {
    "documents_only": "218a7f562b6c574e1fa8660b848b2b30bedff7f50f8d1ea5cad72b90ccbe724e",
    "DOCUMENT": "f3dcdbe1b5938a5c85ec3d879292090510fa08df9175dbb2f18cca2cd7a9c2dd",
    "RECORDS": "83f6e583502b0669854832d222332127cf4fb9e8424c491ab098228b93b0c2d6",
    "STEERING": "0e96561336cc749b837cf5b11a2cdc27197c17dfc7090c52e498db16f57f4ff5",
    "HERE": "31701891196b39cb92e11d9535a06f3b340f6562de3d14af1369aac47f8a1823",
    "reach": "395e148ee25c5147e302d336dce87b43f34ff94b96168e1c3a10336e00d52e81",
    "paths_fault": "11d1d0cc324255940c0300d3dc9b3295d2fd59f2ccf2f7e5eb52bf8287f65853",
    "names": "54463a073d9c19cb535be4e07e8c28e7fa5195563a27c2d22d2694541469563b",
    "plain_path": "3093a6c447a7dc6c8c696d6a2e780af53adf8f577ee5bb216442abd557a32587",
    "PATH": "bd3de3bced8bae86db95b7d8179f7f7858f13fe11f09f6ef52643975cb776c6b",
    "NONE": "b1aa7bb1d49c8941dd695fd1a0b05eb206e4084ff47baf2f9b822ccb666c458c",
    "UNKNOWN": "90b1d50f1b297997b6eeb4b244a83c317ddb92671013c7eac90a45bb7dee2b33",
    "re": "66ec018201fb03f10df19f1a56a1264beb2654e8f07c2f163f023ebd53a751e4",
    "Path": "6d69f2ac09017b8a49d050ab336e953b8fa02ae08c24396916ea7ea42418e627",
}


def ticket_states(root: Path) -> str:
    t = ticket_tables(read(root, TICKETS))
    unchanged(root, TICKETS, ("move", "MOVE_SHA256"), ("set_field", "SET_FIELD_SHA256"), ("unyes", "UNYES_SHA256"))
    unchanged_reads(root, TICKETS, "documents_only", "DOCUMENTS_SHA256")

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
        "one, is `accept` or `ready` for that commit, or for one with the same files under the ticket's paths; a verdict "
        "logged before `set ID paths` was last run counts only for the commit it names. A move to `complete` is also "
        "refused unless the newest verdict of `qa-release` is `ready`, except for a ticket whose paths are all documents "
        "or records: a file ending `.md`, or anything under `docs/`, `agents/results/` or `agents/tickets/proposals/`. "
        "Nothing in a `.claude/` folder is either, whatever its ending or letter case, and nor is a pattern that stops "
        "inside that name. Of a pattern (a path with `*`, `?` or `[`) the folders are read only from the text before the "
        "first such mark: a `.claude/` named after it is not seen, so `docs/*/.claude/a.py` counts as a record.",
        "A move to `complete` that asks for QA's `ready` is also refused where the QA seat (`qa-release`, with or without "
        "a number) is the ticket's builder or reviewer, or was its builder as a line of its Log says.",
        states,
        "`unyes ID --why TEXT` is not a `move` and is not in the table: it takes the owner's yes back from a `proposed` or "
        "`approved` ticket, and takes an `approved` one back to `proposed` in the same step.",
        "## Fields",
        "Under a recorded yes of the owner, `set` refuses `title` and `tests`, and takes `paths` only where every entry "
        "of the new list is an entry of the old one and the list is not empty; `unyes ID --why TEXT` takes the yes back.",
        "`set` refuses the QA seat's name, with or without a number, as `assignee` or `reviewer`, and `check` names a "
        "ticket that is not closed and has that seat there, or had it as builder. The tool knows names, not agents: it "
        "cannot prove that QA was a third agent.",
        table(["Field", "Changed with `ticket.py set`"], [[code(f), cell(f in t["SETTABLE"])] for f in t["FIELDS"]]),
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
GATE_SHA256 = "010442f79f72b46d26677cdaa152faafe0648ff9c445bcc33775fc8d1114e13b"
UNAPPROVED_SHA256 = "fb6b1b97cd9e5210b1f16672061c1dab3db803ea4b524a2c0dff2f603926605c"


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
IN_THE_WAY_SHA256 = "4160f4d88d742fc67d3d75d17cfa016e3ea4ff16852384751e7ff2caf9c7bb18"


def queue_and_locks(root: Path) -> str:
    resources = conf.load(root / RESOURCES)
    unchanged(root, LOCKS, ("Locks.in_the_way", "IN_THE_WAY_SHA256"))
    kinds = table(["Kind", "Priority", "Emulators", "Cores", "Groups", "Time limit, minutes", "Retries", "Needs a model", "Left running", "Commit", "Reads", "May run"],
                  [[code(name), code(kind["priority"]), cell(kind["emulators"]), cell(kind["cores"]), codes(kind["groups"]),
                    cell(kind["minutes"]), cell(kind["retries"]), cell(kind["needs_model"]), codes(kind.get("detached")),
                    code(kind["commit"]) if "commit" in kind else "-", code(kind["reads"]) if "reads" in kind else "-",
                    codes([shlex.join(command["start"]) for command in kind["commands"]], between="; ")]
                   for name, kind in resources["job_kinds"].items()])
    spending = resources["spending"]  # named entry by entry: the owner's words are never copied
    covers = spending.get("covers") or {}
    approval = table(["Spending approval", "Value"], [
        ["Approved", cell(spending["approved"])],
        ["Since", cell(spending.get("approved_on"))],
        ["Kinds of job covered whatever their round (`covers`)", codes(covers.get("kinds"), "nothing")],
        ["Pool slots at once", cell(covers.get("machines"))],
        ["Until", cell(covers.get("until"))],
        ["Marks, in weighted tokens", cell("; ".join(f"{mark:,}" for mark in spending.get("marks") or []))]])
    built = spending.get("builders") or {}
    builders = table(["Builders' machines (`builders`)", "Value"], [
        ["Kinds of job", codes(built.get("kinds"), "nothing")],
        ["Pool slots at once, the checks' counted in them", cell(built.get("machines"))],
        ["Until", cell(built.get("until"))],
        ["The owner's yes of", cell(built.get("approved_on"))]]) if built else "No builder's machine is covered (`spending.builders`)."
    rounds = table(["Paid round (`rounds`)", "Kinds of job", "Pool slots at once", "Until", "The owner's yes of"],
                   [[code(one["round"]), codes(one["kinds"]), cell(one["machines"]), cell(one["until"]), cell(one["approved_on"])]
                    for one in spending.get("rounds") or []]) if spending.get("rounds") else "No paid round is recorded (`spending.rounds`)."
    return page(
        "The queue and the locks", [RESOURCES],
        f"As of {cell(resources['as_of'])}.",
        "## Kinds of job", kinds,
        "Commit: `any` lets a pool machine run the kind on a commit that `dev` does not hold yet, and `on dev` runs it only on "
        "a commit that `dev` holds (a kind without the setting is read as `on dev`).",
        "Reads: `everything` compares every tracked file with the job's commit, not only the SOURCES of "
        "`agents/orchestrator/run_job.py` (`whole_checkout` there says what is left out), and no other word runs.",
        "## Groups", "One checkout holds a group for one job at a time.",
        table(["Group", "What it holds"], [[code(name), cell(held)] for name, held in resources["groups"].items()]),
        "## Order of priorities", table(["Place", "Priority"], [[str(at), code(name)] for at, name in enumerate(resources["priorities"], 1)]),
        "## This machine", settings("Setting of `machine`", resources["machine"]),
        "## Waiting for a lock", settings("Setting of `locks`", resources["locks"]),
        "## The pool", settings("Setting of `pool`", resources["pool"]),
        "## Spending", approval, builders,
        "A job of any other kind is covered only by the entry that names its round and its kind.", rounds,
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
        "or cost tokens.",
        *blocks)


# The unsafe paths, from the audit's register

ROWS = ["Status", "Disposition", "Tickets"]
PATHS = 15  # the register is the list of the fifteen unsafe paths
MARKS = r"[^A-Za-z\d\n]*"  # spaces and punctuation within a line
# A heading whose text begins with a number, alone or after "Path" or "No.", whatever marks stand between; a date
# written yyyy-mm-dd is not taken for one
NUMBERED = re.compile(rf"^[ \t>]*(?:[-*+][ \t]+)?#{{1,6}}{MARKS}(?:(?:unsafe{MARKS})?paths?{MARKS})?"
                      rf"(?:(?:no|nr|number)(?![A-Za-z]){MARKS})?(?!\d{{4}}-\d\d-\d\d)\d.*", re.M | re.I)
# A line that reads as meant for an entry's Since line: it begins with the word, after any marks of a bullet, a number,
# a quote, a heading or a row; the first cell of a row holds it; or it stands before `(` or `:` near the line's start
SINCE = re.compile(r"^(?:"
                   r"(?:[^A-Za-z\d\n]|\d{1,3}[.)]|\[x\])*since(?![A-Za-z])"
                   r"|[ \t>]*(?:[-*+][ \t]+)?\|?[^|\n]*(?<![A-Za-z])since(?![A-Za-z])[^|\n]*\|"
                   r"|[^|\n]{0,60}?(?<![A-Za-z])since[*_`~ \t]*[(:]"
                   r").*", re.M | re.I)
SINCE_ROW = re.compile(r"\| *Since \(([^()]+)\) *\| *(.*?\S) *\|[ \t]*")


def register(text: str) -> list[tuple[int, str, dict[str, str]]]:
    """(number, title, its rows) of each path under "The register". "Since" among the rows is `(when) what`, and is
    there only for a path that has the line. No for a numbered heading anywhere in the file that is not read as a path,
    and for a line of an entry that reads as its Since line and is not that one row."""
    found = re.search(r"^## The register\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    starts = [found.start(1) + one.start() for one in re.finditer(r"^### ", found[1], re.M)] if found else []
    if not starts:
        raise No("it has no entry under a heading `## The register`")

    def line(at: int) -> str:
        return f"line {text.count(chr(10), 0, at) + 1}"

    for heading in NUMBERED.finditer(text):
        if heading.start() not in starts:
            raise No(f"{line(heading.start())}: the heading `{heading[0].strip()}` is not read as a path: a path is "
                     "`### N. Title` under `## The register`")
    if len(starts) > PATHS:
        raise No(f"{line(starts[PATHS])}: a path more than the {PATHS} of the register's list")
    out = []
    for place, (start, entry) in enumerate(zip(starts, re.split(r"^### ", found[1], flags=re.M)[1:]), 1):
        heading = entry.split("\n", 1)[0].strip()
        title = re.fullmatch(rf"{place}\. (.+)", heading)
        if not title:
            raise No(f"path {place}: its heading is not `### {place}. Title`, {line(start)} reads `### {heading}`")
        rows = dict(re.findall(rf"^\| *({'|'.join(ROWS)}) *\| *(.*?) *\|[ \t]*$", entry, re.M))
        if lacks := [name for name in ROWS if not rows.get(name)]:
            raise No(f"path {place}: the row {', '.join(lacks)} is missing")
        since = list(SINCE.finditer(entry))
        if since:
            said = SINCE_ROW.fullmatch(since[0][0])
            if len(since) > 1 or not said:
                wrong = next((one for one in since if not SINCE_ROW.fullmatch(one[0])), since[-1])
                raise No(f"path {place}: {line(start + len('### ') + wrong.start())}: its Since line is not one row "
                         f"`| Since (when) | what |`: {wrong[0][:60]}")
            rows["Since"] = f"({said[1]}) {said[2]}"
        out.append((place, title[1], rows))
    return out


def read_at(text: str) -> str:
    """The commit of `master` that the register's head says Status was read at; '' when it names none in these words."""
    head = " ".join(text.split("\n## The register\n")[0].split())
    found = sorted(set(re.findall(r"commit on `master` \(`([0-9a-f]{7,40})`\)", head)))
    if len(found) > 1:
        raise No(f"its head names more than one commit of `master`: {', '.join(found)}")
    return "".join(found)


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

    rows, text = [], read(root, RISKS)
    for number, title, said in register(text):
        ids = ticket_ids(said["Tickets"])
        if ids is None:
            raise No(f"path {number}: its Tickets row cannot be read as ticket ids and ranges: {said['Tickets']}")
        rows.append([str(number), said_in(title), said_in(said["Status"]), said_in(said["Disposition"]),
                     ", ".join(ids) or f"none (the register says: {said_in(said['Tickets'])})",
                     said_in(said["Since"]) if "Since" in said else "none (the register has no `Since` line)"])
    commit = read_at(text)
    unchanged(root, TICKETS, ("tickets", "TICKETS_SHA256"))
    return page(
        "The unsafe paths", [RISKS],
        f"Status was read at commit `{commit}` of `master`." if commit else
        "The register's head does not name, in the words this page reads, the commit Status was read at.",
        "Status and Disposition are what the audit recorded, not today's. Since is the register's own line on what "
        "changed afterwards, as of the time it names. A ticket's state today is read on "
        "[the board](../../../agents/tickets/BOARD.md) and in [the closed tickets](../../../agents/tickets/CLOSED.md), "
        f"and `python3 {TICKETS} check` reads every ticket.",
        table(["Number", "Path", "Status", "Disposition", "Tickets", "Since"], rows))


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
