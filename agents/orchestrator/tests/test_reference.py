"""reference.py on made-up sources in a temporary folder, and on this repository's own pages:
python3 -m unittest discover -s agents/orchestrator/tests"""
import ast
import hashlib
import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / "reference.py"
REPO = Path(__file__).resolve().parents[3]
FOLDER = "docs/ops/reference"
PAGES = ["commands.md", "push-gate-checks.md", "queue-and-locks.md", "seats-and-models.md", "ticket-states.md", "unsafe-paths.md"]
# Runs the script and ends it with a fault at the first write, started program or connection.
READ_ONLY = r"""
import os, runpy, sys
sys.dont_write_bytecode = True
def hook(event, args):
    writes = event == "open" and (set(str(args[1])) & set("wax+") or args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT))
    if writes or event.split(".")[0] in ("subprocess", "socket") or event in ("os.mkdir", "os.rename", "os.remove", "os.system", "os.exec"):
        os.write(2, f"not read only: {event} {args}".encode())
        os._exit(9)
sys.addaudithook(hook)
sys.argv = sys.argv[1:]
runpy.run_path(sys.argv[0], run_name="__main__")
"""

SOURCES = {
    "agents/tickets/ticket.py": '''raise SystemExit("the script was run")
TEAMS = {"bugs": "BUG"}
OWNER_TEAMS = ["engineering"]
ORDER = ["approved", "complete"]
HELD = ["blocked"]
CLOSED = ["complete"]
STATES = ORDER + ["rejected"] + HELD
MOVES = {"approved": ["complete", *HELD], "complete": ["approved"], "rejected": ["approved"], "blocked": ["rejected"]}
NEEDS_WHY = ["rejected", *HELD]
SIZES = ["small"]
PRIORITIES = ["low"]
FIELDS = ["id", "title"]
SETTABLE = ["title"]
''',
    "agents/config/models.yaml": '''in_force: true
as_of: "2026-12-30"
seats:
  builder: [sonnet, high]
  player: [haiku, high]
role_files:
  .claude/agents/coder.md:
    seats: [builder]
no_role_file:
  player:
    launcher: agents/players/batch.sh
    started_by: the owner
''',
    ".claude/agents/coder.md": "---\nname: coder\ndescription: Builds a ticket | and reports.\nmodel: sonnet\neffort: high\n---\nYou build.\n",
    "agents/config/test-routing.yaml": '''as_of: "2026-12-30"
master:
  pushes_allowed: true
second_parties: [owner]
tiers: [quick]
checks:
  docs:
    tier: quick
    kind: script-check
    command: [python3, tests/docs_check.py]
    pass: "ok"
guards:
  - name: gate
    paths: [agents/orchestrator/pre_push.py]
    why: "the gate"
always: [docs]
rules:
  - paths: ["docs/**"]
    checks: []
    why: "documents"
''',
    "agents/config/resources.yaml": '''as_of: "2026-12-30"
pool:
  slots: 2
spending:
  approved: true
  approved_on: "2026-12-30"
  owner_words: "Words that stay where they are."
  marks: [1000000]
  covers:
    kinds: [script-check]
    machines: 1
    until: "2026-12-31T19:00:00Z"
machine:
  cores: 4
locks:
  wait_minutes: 10
priorities:
  - blocking-test
groups:
  story: "the story check"
job_kinds:
  script-check:
    priority: blocking-test
    emulators: 0
    cores: 1
    groups: []
    minutes: 20
    retries: 1
    needs_model: false
    commands:
      - start: [python3, tests/docs_check.py]
        rest: ""
''',
    "agents/results/audit-dec30/risks.md": '''# Made up

## The register

### 1. The first path

| | |
|---|---|
| Status | open |
| Tickets | TLS-001 (built), TLS-002 |
| Disposition | proposed |

### 2. The second path

| | |
|---|---|
| Status | partly held |
| Tickets | phase 7 |
| Disposition | built |

## Summary
''',
    "agents/orchestrator/demo.py": '''"""Does a thing.

    python3 agents/orchestrator/demo.py NAME [--fast]     the thing
"""
import argparse
open("the script was run", "w")
parser = argparse.ArgumentParser()
parser.add_argument("--fast", help="not --slow")
for name in ("--from", "--to"):
    parser.add_argument(name)
''',
    "agents/orchestrator/conf.py": '"""Only imported."""\n',
    "tests/docs_check.py": '"""Checks: python3 tests/docs_check.py"""\n',
    "tests/evidence_check.py": '"""Checks: python3 tests/evidence_check.py"""\n',
    "tests/tools_check.py": '"""Checks: python3 tests/tools_check.py"""\n',
    "agents/teams/worktree.sh": "#!/bin/sh\n# A folder:  sh agents/teams/worktree.sh ID [--keep]\n# Says more.\nexit 1\n",
}


# The script pins some of its sentences to a function's text, so the made-up sources hold those functions as this
# repository has them: (file, function, the script's constant, a change inside it: old, new).
PINNED = [
    ("agents/tickets/ticket.py", "move", "MOVE_SHA256", "if state in NEEDS_WHY and not why:", 'if state in NEEDS_WHY and why == "-":'),
    ("agents/tickets/ticket.py", "set_field", "SET_FIELD_SHA256", "if field not in SETTABLE:", "if field == 0:"),
    ("agents/tickets/ticket.py", "unyes", "UNYES_SHA256", 'if was == "approved" else ""', 'if was == "proposed" else ""'),
    ("agents/tickets/ticket.py", "tickets", "TICKETS_SHA256", "for folder in (HERE, *folders())", "for folder in folders()"),
    ("agents/orchestrator/pre_push.py", "needed", "NEEDED_SHA256", "unknown.append(path)", "pass"),
    ("agents/orchestrator/pre_push.py", "gate", "GATE_SHA256", "is not deleted from here", "is deleted"),
    ("agents/orchestrator/pre_push.py", "unapproved", "UNAPPROVED_SHA256", 'return "its record cannot be read"', 'return ""'),
    ("agents/orchestrator/locks.py", "in_the_way", "IN_THE_WAY_SHA256", "and shared:", "or shared:"),
    ("agents/tickets/ticket.py", "documents_only", 'DOCUMENTS_SHA256["documents_only"]', "return not paths_fault(paths) and all(",
     "return all("),
]
# The other names documents_only() reads, itself or through another, each with a made-up change of its definition
READ = {
    "DOCUMENT": ('".md"', '".txt"'),
    "RECORDS": ('"docs/", ', ""),
    "STEERING": ('".claude"', '".agents"'),
    "HERE": (".parent", ".parent.parent"),
    "reach": ('spec.rstrip("/")', "spec"),
    "paths_fault": ("not words or odd", "odd"),
    "names": ("(NONE, UNKNOWN)", "(NONE,)"),
    "plain_path": ('("", ".", "..")', '("", "..")'),
    "PATH": ("[A-Za-z0-9_.]", "[A-Za-z0-9_]"),
    "NONE": ('"-"', '"none"'),
    "UNKNOWN": ('"unknown"', '"?"'),
    "re": ("import re", "import regex as re"),
    "Path": ("import Path", "import PurePath as Path"),
}


def lines_of(text: str, function: str) -> str:
    node = next(node for node in ast.walk(ast.parse(text)) if isinstance(node, ast.FunctionDef) and node.name == function)
    return "\n".join(text.split("\n")[node.lineno - 1:node.end_lineno])


def top_of(text: str, name: str) -> str:
    """The lines of the statement at the top of `text` that defines, assigns or imports `name`."""
    node = next(node for node in ast.parse(text).body if getattr(node, "name", None) == name
                or isinstance(node, ast.Assign) and any(getattr(one, "id", None) == name for one in node.targets)
                or isinstance(node, (ast.Import, ast.ImportFrom)) and any(one.name == name for one in node.names))
    return "\n".join(text.split("\n")[node.lineno - 1:node.end_lineno])


for file, function, *_ in PINNED:
    before = SOURCES.get(file, "class Locks:\n" if function == "in_the_way" else "")
    SOURCES[file] = f"{before}\n{lines_of((REPO / file).read_text(), function)}\n"
for name in READ:
    SOURCES["agents/tickets/ticket.py"] += f"\n{top_of((REPO / 'agents/tickets/ticket.py').read_text(), name)}\n"


def loaded(file: Path):
    """A script of this repository as a module; no compiled copy is written."""
    spec = importlib.util.spec_from_file_location(file.stem, file)
    module = importlib.util.module_from_spec(spec)
    with mock.patch.object(sys, "dont_write_bytecode", True), mock.patch.object(sys, "path", [*sys.path]):
        spec.loader.exec_module(module)
    return module


def run(*words: object) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, SCRIPT, *map(str, words)], capture_output=True, text=True, timeout=60)


def git(folder: Path, *words: str) -> None:
    """git in a made-up folder: the variables a hook sets would point it at this repository."""
    plain = {name: value for name, value in os.environ.items() if not name.startswith("GIT_")}
    subprocess.run(["git", "-C", str(folder), *words], env=plain, capture_output=True, text=True, check=True, timeout=60)


def documents_check(root: Path, doc: str) -> list[str]:
    """What tests/docs_check.py's rule for paths finds missing in a document of the folder `root`."""
    spec = importlib.util.spec_from_file_location("docs_check", REPO / "tests/docs_check.py")
    check = importlib.util.module_from_spec(spec)
    with mock.patch.object(sys, "dont_write_bytecode", True):
        spec.loader.exec_module(check)
    check.ROOT = root
    return check.missing(root / doc)


class Reference(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        for file, text in SOURCES.items():
            (self.root / file).parent.mkdir(parents=True, exist_ok=True)
            (self.root / file).write_text(text)

    def written(self) -> dict[str, str]:
        done = run(self.root)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        return {path.name: path.read_text() for path in sorted((self.root / FOLDER).iterdir())}

    def change(self, file: str, old: str, new: str) -> None:
        text = (self.root / file).read_text()
        self.assertIn(old, text)
        (self.root / file).write_text(text.replace(old, new, 1))

    def assert_changes(self, page: str, file: str, old: str, new: str, shows: str) -> None:
        """This change of a source changes that page and no other, and --check says so until it is written again."""
        before = self.written()
        self.change(file, old, new)
        done = run(self.root, "--check")
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn(f"{FOLDER}/{page} is not what its source gives today", done.stdout)
        after = self.written()
        self.assertEqual([name for name in PAGES if before[name] != after[name]], [page])
        self.assertIn(shows, after[page])
        self.assertNotIn(shows, before[page])

    def test_the_repository(self) -> None:
        done = run("--check")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("6 reference pages checked, 0 differ", done.stdout)

    def test_the_pages(self) -> None:
        pages = self.written()
        self.assertEqual(sorted(pages), PAGES)
        self.assertEqual(pages, self.written())
        for name, text in pages.items():
            self.assertIn("is written by `agents/orchestrator/reference.py`", text, name)
            self.assertNotIn(str(self.root), text, name)
            self.assertNotIn("Words that stay", text, name)
        self.assertIn("| `approved` | step 1 | `complete`, `blocked` | no |", pages["ticket-states.md"])
        self.assertIn("takes an `approved` one back to `proposed` in the same step.", pages["ticket-states.md"])
        self.assertIn("| `builder` | sonnet | high | `.claude/agents/coder.md` |", pages["seats-and-models.md"])
        self.assertIn("Builds a ticket \\| and reports.", pages["seats-and-models.md"])
        self.assertIn("| 1 | The first path | open | proposed | TLS-001, TLS-002 |", pages["unsafe-paths.md"])
        self.assertIn("none (the register says: phase 7)", pages["unsafe-paths.md"])
        commands = pages["commands.md"]
        self.assertIn("python3 agents/orchestrator/demo.py NAME [--fast]     the thing\n", commands)
        self.assertIn("Options: `--fast`, `--from`, `--to`.", commands)
        self.assertIn("A folder:  sh agents/teams/worktree.sh ID [--keep]\n", commands)
        self.assertIn("Options: `--keep`.", commands)
        self.assertNotIn("conf.py", commands)
        self.assertFalse((self.root / "the script was run").exists())

    def test_a_changed_seat(self) -> None:
        self.assert_changes("seats-and-models.md", "agents/config/models.yaml", "[sonnet, high]", "[opus, high]", "| opus |")

    def test_a_changed_role_header(self) -> None:
        self.assert_changes("seats-and-models.md", ".claude/agents/coder.md", "and reports", "and tells", "and tells")

    def test_a_changed_check(self) -> None:
        self.assert_changes("push-gate-checks.md", "agents/config/test-routing.yaml", "tests/docs_check.py]", "tests/other.py]", "tests/other.py")

    def test_a_changed_kind(self) -> None:
        self.assert_changes("queue-and-locks.md", "agents/config/resources.yaml", "minutes: 20", "minutes: 25", "| 25 |")

    def test_the_commit_and_reads_of_each_kind(self) -> None:
        kind = ("  {}:\n    priority: blocking-test\n    emulators: 0\n    cores: 1\n    groups: []\n    minutes: 20\n"
                "    retries: 1\n    needs_model: false\n{}    commands: []\n")
        with (self.root / "agents/config/resources.yaml").open("a") as made_up:  # job_kinds is its last entry
            made_up.write(kind.format("whole", "    commit: any\n    reads: everything\n") + kind.format("held", "    commit: on dev\n"))
        rows = [line[2:-2].split(" | ") for line in self.written()["queue-and-locks.md"].split("\n") if line.startswith("| ")]
        at = [rows[0].index("Commit"), rows[0].index("Reads")]
        shown = {row[0]: [row[place] for place in at] for row in rows if row[0] in ("`script-check`", "`whole`", "`held`")}
        self.assertEqual(shown, {"`script-check`": ["-", "-"], "`whole`": ["`any`", "`everything`"], "`held`": ["`on dev`", "-"]})

    def test_both_parts_of_the_spending_approval(self) -> None:
        page, file = "queue-and-locks.md", "agents/config/resources.yaml"
        self.assertIn("\nNo paid round is recorded (`spending.rounds`).\n", self.written()[page])
        self.assert_changes(page, file, 'until: "2026-12-31T19:00:00Z"', "until: no end day", "| Until | no end day |")
        self.assertIn("\nNo builder's machine is covered (`spending.builders`).\n", self.written()[page])
        self.assert_changes(page, file, "machine:\n", """  builders:
    kinds: [ticket-build]
    machines: 5
    until: no end day
    approved_on: "2027-01-01"
    owner_words: "Words that stay in the settings."
machine:
""", "| Pool slots at once, the checks' counted in them | 5 |")
        self.assertNotIn("No builder's machine", self.written()[page])
        self.assert_changes(page, file, "machine:\n", """  rounds:
    - round: r9
      kinds: [sim-share, idle-sim]
      machines: 12
      until: "2027-01-08T19:00:00Z"
      approved_on: "2027-01-05"
      owner_words: "Words that stay in the settings."
machine:
""", "| `r9` | `sim-share`, `idle-sim` | 12 | 2027-01-08T19:00:00Z | 2027-01-05 |")
        text = self.written()[page]
        self.assertNotIn("Words that stay", text)
        self.assertNotIn("No paid round", text)

    def test_a_changed_ticket_state(self) -> None:
        self.assert_changes("ticket-states.md", "agents/tickets/ticket.py", 'HELD = ["blocked"]', 'HELD = ["blocked", "complete"]',
                            "step 2, held, closed")

    def test_a_changed_option(self) -> None:
        self.assert_changes("commands.md", "agents/orchestrator/demo.py", '"--fast",', '"--quick",', "`--quick`")

    def test_a_changed_register(self) -> None:
        self.assert_changes("unsafe-paths.md", "agents/results/audit-dec30/risks.md", "| open |", "| held |", "| held |")

    def test_a_page_edited_by_hand_or_missing(self) -> None:
        self.written()
        done = run(self.root, "--check")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.change(f"{FOLDER}/commands.md", "the thing", "another thing")
        (self.root / FOLDER / "unsafe-paths.md").unlink()
        done = run(self.root, "--check")
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn(f"{FOLDER}/commands.md is not what its source gives today", done.stdout)
        self.assertIn(f"{FOLDER}/unsafe-paths.md is missing", done.stdout)
        self.assertNotIn("queue-and-locks.md", done.stdout)

    def test_check_reads_only(self) -> None:
        watched = [sys.executable, "-c", READ_ONLY, str(SCRIPT), str(self.root)]
        self.written()
        done = subprocess.run([*watched, "--check"], capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        (self.root / FOLDER / "commands.md").unlink()
        done = subprocess.run([*watched, "--check"], capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        done = subprocess.run(watched, capture_output=True, text=True, timeout=60)  # the watch does see a write
        self.assertEqual(done.returncode, 9, done.stdout + done.stderr)

    def test_a_script_that_cannot_be_read(self) -> None:
        (self.root / "agents/orchestrator/broken.py").write_text("def (:\n")
        (self.root / "agents/orchestrator/demo.py").write_bytes(b"\xff\xfe")
        (self.root / "tests/tools_check.py").unlink()
        commands = self.written()["commands.md"]
        for file in ("agents/orchestrator/broken.py", "agents/orchestrator/demo.py", "tests/tools_check.py"):
            self.assertIn(f"## `{file}`\n\nIts text cannot be read.\n", commands)
        self.assertIn("## `tests/docs_check.py`\n\n```text\n", commands)

    def assert_no_page(self, *words: str) -> None:
        done = run(self.root)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertEqual(len(done.stdout.splitlines()), 1, done.stdout)
        self.assertEqual(done.stderr, "")
        for word in words:
            self.assertIn(word, done.stdout)
        self.assertNotIn(str(self.root), done.stdout)
        self.assertFalse((self.root / FOLDER).exists())

    def test_a_register_entry_without_a_row(self) -> None:
        self.change("agents/results/audit-dec30/risks.md", "| Tickets | phase 7 |\n", "")
        self.assert_no_page("unsafe-paths.md", "path 2: the row Tickets is missing")

    def test_a_table_that_cannot_be_read(self) -> None:
        self.change("agents/tickets/ticket.py", 'SIZES = ["small"]', "SIZES = sizes()")
        self.assert_no_page("agents/tickets/ticket.py", "the table SIZES cannot be read")

    def test_a_source_that_is_missing(self) -> None:
        (self.root / "agents/config/resources.yaml").unlink()
        self.assert_no_page("queue-and-locks.md", "agents/config/resources.yaml")

    def each(self, file: str, texts: list[str]):
        """Each text in turn added at the end of the source; with it, the number of the first line added."""
        source = (self.root / file).read_text()
        for added in texts:
            with self.subTest(added):
                (self.root / file).write_text(source + added + "\n")
                yield added, source.count("\n") + 1

    def test_a_range_of_tickets(self) -> None:
        self.change("agents/results/audit-dec30/risks.md", "TLS-001 (built), TLS-002",
                    "TLS-129 to TLS-131 (built; see `dev`, and more); TLS-099 to 101, TLS-130 (proposed)")
        self.assertIn("| TLS-129, TLS-130, TLS-131, TLS-099, TLS-100, TLS-101 |", self.written()["unsafe-paths.md"])

    def test_a_ticket_cell_that_cannot_be_read(self) -> None:
        register = self.root / "agents/results/audit-dec30/risks.md"
        source = register.read_text()
        for cell in ("TLS-129 to", "TLS-131 to 129", "TLS-129 to BUG-131", "TLS-129-131", "TLS-129/130",
                     "TLS-129 and TLS-130", "phase 7 (after TLS-129)", "TLS-129 (built"):
            with self.subTest(cell):
                register.write_text(source.replace("TLS-001 (built), TLS-002", cell))
                self.assert_no_page("unsafe-paths.md", "agents/results/audit-dec30/risks.md", "path 1: its Tickets row")

    def test_a_bar_in_the_register(self) -> None:
        register = "agents/results/audit-dec30/risks.md"
        self.change(register, "The first path", "A check a | b")
        self.change(register, "| open |", "| open `x \\| y` |")
        self.change(register, "| proposed |", "| proposed | later |")
        self.assertIn("| 1 | A check a \\| b | open `x \\| y` | proposed \\| later | TLS-001, TLS-002 |",
                      self.written()["unsafe-paths.md"])

    def test_a_table_changed_after_its_assignment(self) -> None:
        later = {'MOVES["approved"] = ["complete"]': "MOVES", 'MOVES["approved"].append("blocked")': "MOVES",
                 'MOVES.get("approved").remove("complete")': "MOVES", "MOVES.update({})": "MOVES",
                 'del MOVES["approved"]': "MOVES", 'HELD += ["deferred"]': "HELD", "SIZES = []": "SIZES",
                 'def more():\n    PRIORITIES.insert(0, "now")': "PRIORITIES"}
        for added, line in self.each("agents/tickets/ticket.py", list(later)):
            line += added.count("\n")
            self.assert_no_page("agents/tickets/ticket.py", f"the table {later[added]} is changed after its assignment, at line {line}:")

    def test_an_option_whose_name_is_not_plain(self) -> None:
        added = ['NAMES = ["--a"]\nfor name in NAMES:\n    parser.add_argument(name)',
                 'option = "--a"\nparser.add_argument(option)',
                 'for name in ("a", "b"):\n    parser.add_argument(f"--{name}")',
                 'for name in ("a",):\n    parser.add_argument("--" + name)',
                 'for name in ("--a",):\n    name = name + "b"\n    parser.add_argument(name)',
                 'for name in ("--a",):\n    def give(name):\n        parser.add_argument(name)',
                 'parser.add_argument(*["--a"])',
                 "give = parser.add_argument"]
        for text, line in self.each("agents/orchestrator/demo.py", added):
            line += text.count("\n")
            self.assert_no_page("commands.md", f"agents/orchestrator/demo.py: line {line}:")

    def test_options_of_two_loops_and_a_choice(self) -> None:
        for _ in self.each("agents/orchestrator/demo.py",
                           ['for name in ("--one",):\n    parser.add_argument(name)\nparser.add_argument("--now" if name else "--at")']):
            self.assertIn("Options: `--fast`, `--from`, `--to`, `--one`, `--now`, `--at`.", self.written()["commands.md"])

    def test_a_changed_function(self) -> None:
        for file, function, constant, old, new in PINNED:
            with self.subTest(function):
                source = (self.root / file).read_text()
                self.change(file, old, new)
                prints = [hashlib.sha256(lines_of(text, function).encode()).hexdigest() for text in (source, (self.root / file).read_text())]
                for words in ([], ["--check"]):
                    done = run(self.root, *words)
                    self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
                    self.assertEqual(len(done.stdout.splitlines()), 1, done.stdout)
                    for word in (f"{function}() in {file} has changed", "agents/orchestrator/reference.py",
                                 f"set {constant} there from {prints[0]} to {prints[1]}"):
                        self.assertIn(word, done.stdout)
                self.assertFalse((self.root / FOLDER).exists())
                (self.root / file).write_text(source)

    def test_a_pinned_function_that_is_gone_or_cannot_be_read(self) -> None:
        self.change("agents/orchestrator/pre_push.py", "def needed(", "def wanted(")
        self.assert_no_page("push-gate-checks.md", "needed() is not in agents/orchestrator/pre_push.py", "NEEDED_SHA256")
        (self.root / "agents/orchestrator/pre_push.py").write_text("def (:\n")
        self.assert_no_page("push-gate-checks.md", "agents/orchestrator/pre_push.py cannot be read")

    def test_a_guarded_name_that_no_file_has(self) -> None:
        routing, page = "agents/config/test-routing.yaml", f"{FOLDER}/push-gate-checks.md"
        (self.root / "agents/orchestrator/reference.py").write_text("")  # the page's head names it
        self.change(routing, "paths: [agents/orchestrator/pre_push.py]",  # with the three names of TLS-141's guard
                    'paths: [agents/orchestrator/pre_push.py, GNUmakefile, makefile, app/GNUmakefile, ".githooks/**", agents/teams]')
        self.change(routing, 'paths: ["docs/**"]', 'paths: ["docs/**", tests/__gone__.py]\n    except: [docs/gone.md]')
        text = self.written()["push-gate-checks.md"]
        self.assertIn("| `gate` | `agents/orchestrator/pre_push.py`, GNUmakefile (no such file today), "
                      "makefile (no such file today), app/GNUmakefile (no such file today), `.githooks/**`, `agents/teams` |", text)
        self.assertIn(r"| `docs/**`, tests/\_\_gone\_\_.py (no such file today) | docs/gone.md (no such file today) |", text)
        self.assertEqual(documents_check(self.root, page), [])
        self.change(page, "app/GNUmakefile (no such file today)", "`app/GNUmakefile`")  # the check does see one
        self.assertEqual(documents_check(self.root, page), ["app/GNUmakefile"])

    def test_the_page_follows_git_and_not_what_lies_in_the_folder(self) -> None:
        self.change("agents/config/test-routing.yaml", "paths: [agents/orchestrator/pre_push.py]",
                    "paths: [agents/orchestrator/pre_push.py, GNUmakefile, agents/teams]")
        marked = "`agents/orchestrator/pre_push.py`, GNUmakefile (no such file today), `agents/teams` |"
        kept = tempfile.TemporaryDirectory()  # git's folder lies elsewhere and `.git` is a file, as in a linked worktree
        self.addCleanup(kept.cleanup)
        git(self.root, "init", "--quiet", f"--separate-git-dir={kept.name}/git")
        git(self.root, "add", "--all")
        self.assertIn(marked, self.written()["push-gate-checks.md"])
        (self.root / "GNUmakefile").write_text("")  # in this checkout only
        for version in ("2", "4"):  # the two ways git's index writes a name
            git(self.root, "update-index", "--index-version", version)
            self.assertIn(marked, self.written()["push-gate-checks.md"])
        done = run(self.root, "--check")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        git(self.root, "add", "GNUmakefile")
        for version in ("4", "2"):
            git(self.root, "update-index", "--index-version", version)
            self.assertIn("`GNUmakefile`, `agents/teams` |", self.written()["push-gate-checks.md"])

    def test_an_index_that_does_not_list_every_file(self) -> None:
        git(self.root, "init", "--quiet")
        git(self.root, "add", "--all")
        git(self.root, "update-index", "--split-index")
        self.assert_no_page("push-gate-checks.md", "git's index is split or sparse")
        (self.root / ".git/index").write_bytes(b"cut short")
        self.assert_no_page("push-gate-checks.md", "git's index of this checkout cannot be read")

    def test_what_changed_since(self) -> None:
        register = "agents/results/audit-dec30/risks.md"
        self.change(register, "| proposed |\n", "| proposed |\n| Since (Dec 30, 07:35 UTC) | `x \\| y` is **held** now; so is a | b |\n")
        self.change(register, "# Made up\n", "# Made up\n\nRead at\nthe commit on `master`\n(`0123abc`) by one.\n")
        text = self.written()["unsafe-paths.md"]
        self.assertIn("Status was read at commit `0123abc` of `master`.\n", text)
        self.assertIn("| Number | Path | Status | Disposition | Tickets | Since |", text)
        self.assertIn("| TLS-001, TLS-002 | (Dec 30, 07:35 UTC) `x \\| y` is **held** now; so is a \\| b |\n", text)
        self.assertIn("| none (the register says: phase 7) | none (the register has no `Since` line) |\n", text)

    def test_a_register_that_names_no_commit_or_two(self) -> None:
        self.assertIn("does not name, in the words this page reads, the commit", self.written()["unsafe-paths.md"])
        (self.root / FOLDER / "unsafe-paths.md").unlink()
        self.change("agents/results/audit-dec30/risks.md", "# Made up\n",
                    "# Made up\n\nthe commit on `master` (`0123abc`), then the commit on `master` (`4567def`)\n")
        done = run(self.root)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn("more than one commit of `master`: 0123abc, 4567def", done.stdout)

    def test_a_since_line_that_cannot_be_read(self) -> None:
        register = self.root / "agents/results/audit-dec30/risks.md"
        source = register.read_text()
        good = "| Since (Dec 30) | held |"
        for added in ("| Since | held |", "| Since Dec 30 | held |", "| Since (Dec 30) | |", "| Since (Dec 30) | held",
                      "Since (Dec 30) | held |", "| **Since** (Dec 30) | held |", f"{good}\n{good}"):
            with self.subTest(added):
                register.write_text(source.replace("| proposed |\n", f"| proposed |\n{added}\n"))
                number = source.split("\n").index("| Disposition | proposed |") + 1 + len(added.split("\n"))
                self.assert_no_page("unsafe-paths.md", f"path 1: line {number}: its Since line is not one row")

    def test_a_path_heading_that_cannot_be_read(self) -> None:
        register = self.root / "agents/results/audit-dec30/risks.md"
        source = register.read_text()
        entry = "### {}. One more\n\n| | |\n|---|---|\n| Status | open |\n| Tickets | TLS-003 |\n| Disposition | proposed |\n\n"

        def line_of(text: str, start: str) -> str:
            return f"line {next(at for at, line in enumerate(text.split(chr(10)), 1) if line.startswith(start))}:"

        under = "## The register\n\n"
        later = "## Summary\n"
        for name, old, new, heading in (
                ("no space", later, "###16. Glued\n\n" + later, "###16."),
                ("no space, second", "### 2. ", "###2. ", "###2."),
                ("a sixteenth under a later heading", later, later + "\n" + entry.format(16), "### 16."),
                ("indented", later, "  ### 3. Indented\n\n" + later, "  ### 3."),
                ("another level", later, "#### 3. Deeper\n\n" + later, "#### 3."),
                ("before the register", under, "### 3. Early\n\n" + under, "### 3.")):
            with self.subTest(name):
                text = source.replace(old, new, 1)
                register.write_text(text)
                self.assert_no_page("unsafe-paths.md", line_of(text, heading), "is not read as a path")
        with self.subTest("out of order"):
            text = source.replace("### 2. ", "### 3. ", 1)
            register.write_text(text)
            self.assert_no_page("path 2: its heading is not `### 2. Title`", f"{line_of(text, '### 3.')[:-1]} reads `### 3. The second path`")
        fifteen = source.replace(later, "".join(entry.format(number) for number in range(3, 16)) + later)
        with self.subTest("a sixteenth in the register"):
            text = fifteen.replace(later, entry.format(16) + later)
            register.write_text(text)
            self.assert_no_page("unsafe-paths.md", line_of(text, "### 16."), "a path more than the 15")
        register.write_text(fifteen.replace(later, later + "\n## 2026-12-30 and after\n"))
        self.assertIn("| 15 | One more |", self.written()["unsafe-paths.md"])

    def test_a_table_that_could_be_changed_without_its_name(self) -> None:
        handed = "is handed on where it could be changed unseen"
        ways = [  # what is added at the end of ticket.py, the table named, which of the added lines is named
            ('for row in MOVES.values():\n    row.append("approved")', "MOVES", 1),
            ('for state, row in MOVES.items():\n    row.clear()', "MOVES", 1),
            ('for table in (HELD, SIZES):\n    table.append("big")', "HELD", 1),
            ('[row.clear() for row in [MOVES["approved"]]]', "MOVES", 1),
            ('more = SIZES\nmore.append("big")', "SIZES", 1),
            ('row = MOVES["approved"]\nrow.remove("complete")', "MOVES", 1),
            ('row = MOVES.get("approved") or []\nrow.append("x")', "MOVES", 1),
            ('def grow(more=HELD):\n    more.append("x")', "HELD", 1),
            ('def grow(more):\n    more.append("x")\ngrow(SIZES)', "SIZES", 2),
            ('def grow(more):\n    more += ["x"]\ngrow(more=SIZES)', "SIZES", 2),
            ('def grow(more):\n    again = more\ngrow(SIZES)', "SIZES", 2),
            ('dict.update(MOVES, {"approved": []})', "MOVES", 1),
            ('dict.update(TEAMS, bugs="X")', "TEAMS", 1),
            ('list.append(HELD, "x")', "HELD", 1),
            ("copy = dict(MOVES)", "MOVES", 1),
            ("import more\nmore.fix(STATES)", "STATES", 2),
            ("from more import fix\nfix(FIELDS)", "FIELDS", 2),
            ('print(sorted([], key=SIZES))', "SIZES", 1),
        ]
        brought = "comes in by an import"
        imports = [("from more import SIZES", f"the table SIZES {brought}", 1),
                   ("import more as HELD", f"the table HELD {brought}", 1),
                   ("def late():\n    from more import other as ORDER", f"the table ORDER {brought}", 2),
                   ("from more import *", f"a table of every name {brought}", 1),
                   ('import more\nmore.SIZES.append("big")',
                    "the table SIZES is reached as an attribute, so another name of this module could change it", 2),
                   ('globals()["SIZES"].append("big")', "a table of every name can be changed through `globals`", 1)]
        handed = "is handed on where it could be changed unseen"
        named = {added: (f"the table {table} {handed}", at) for added, table, at in ways}
        named.update({added: (said, at) for added, said, at in imports})
        for added, line in self.each("agents/tickets/ticket.py", list(named)):
            said, at = named[added]
            done = run(self.root)
            self.assertEqual((done.returncode, done.stderr), (1, ""), done.stdout)
            self.assertEqual(done.stdout.count("\n"), 1, done.stdout)
            self.assertIn(f"agents/tickets/ticket.py: {said}, at line {line + at - 1}:", done.stdout)
            self.assertFalse((self.root / FOLDER).exists())

    def test_a_table_that_is_only_read(self) -> None:
        read = """def look(states, extra=0):
    return "x" in states or "|".join(states) + str(len(states))


def show(parser, was):
    look(STATES), look(states=CLOSED)
    parser.add_argument("state", choices=STATES)
    legal = MOVES[was] + (["x"] if was in HELD else [])
    legal += SIZES
    legal.extend(MOVES.get(was, []))
    if "x" not in MOVES.get(was, ["x"]) or not MOVES:
        print(f"{', '.join(TEAMS)} {TEAMS}", [*PRIORITIES, "x"], {**TEAMS}, sorted(MOVES), list(MOVES[was]))
    for name in FIELDS:
        print(ORDER[ORDER.index(name):], ORDER[0], TEAMS.items(), TEAMS[name], {state: 1 for state in MOVES})"""
        for _ in self.each("agents/tickets/ticket.py", [read]):
            self.written()

    def assert_table_refused(self, ways: list[tuple[str, str, int]]) -> None:
        """Each (text added to ticket.py, table, which of its lines is named) ends the run with that line."""
        named = {added: (table, at) for added, table, at in ways}
        for added, line in self.each("agents/tickets/ticket.py", list(named)):
            table, at = named[added]
            done = run(self.root)
            self.assertEqual((done.returncode, done.stderr), (1, ""), done.stdout)
            self.assertEqual(done.stdout.count("\n"), 1, done.stdout)
            self.assertIn(f"the table {table} is handed on where it could be changed unseen, at line {line + at - 1}:", done.stdout)
            self.assertFalse((self.root / FOLDER).exists())

    def test_a_built_in_that_can_give_the_table_back(self) -> None:
        self.assert_table_refused([(added, "SIZES", 1) for added in (
            'min(SIZES, ["z"]).append("n")', 'max([], SIZES).append("n")', 'sum([], SIZES).append("n")',
            'more = max(SIZES, [], key=len)', 'min([], default=SIZES).append("n")')])

    def test_the_one_argument_of_a_built_in_is_only_read(self) -> None:
        for _ in self.each("agents/tickets/ticket.py", ['print(min(SIZES), max(MOVES), sum(SIZES), min(FIELDS, default="x"))\n'
                                                        'print(f"{len(SIZES)}".join(STATES))']):
            self.written()

    def test_a_helper_handed_an_inner_list_and_then_the_whole_mapping(self) -> None:
        helper = 'def grow(more):\n    dict(more)["approved"].append("n")\n'
        inner = 'def unused():\n    grow(MOVES["approved"])\n'
        whole = "def used():\n    if True:\n        if True:\n            grow(MOVES)\n"  # deeper, so it is looked at second
        self.assert_table_refused([(helper + inner + whole, "MOVES", 2), (helper + whole + inner, "MOVES", 2)])

    def test_a_join_that_is_not_a_strings(self) -> None:
        other = 'class J:\n    def join(self, more):\n        more.append("n")\n'
        self.assert_table_refused([(other + "J().join(SIZES)", "SIZES", 4), (other + "j = J()\nj.join(SIZES)", "SIZES", 5)])

    def test_a_line_meant_as_since(self) -> None:
        register = self.root / "agents/results/audit-dec30/risks.md"
        source = register.read_text()
        at = source.split("\n").index("| Disposition | proposed |") + 2  # the line added after it
        for added in ("- Since (Dec 30): now held", "+ Since: now held", "1. Since (Dec 30) now held", "> Since then held",
                      "- [x] Since (Dec 30) held", "#### Since (Dec 30)", "- **Since** (Dec 30): held", "__Since__ (Dec 30): held",
                      "| Changed since (Dec 30) | now held |", "Changed since (Dec 30) | now held |",
                      "| What changed since | now held |", "- Changed since (Dec 30): now held", "Changed since: now held"):
            for after in ("", "| Since (Dec 30) | held |\n"):  # the line is named beside a good row too
                with self.subTest(added + after):
                    register.write_text(source.replace("| proposed |\n", f"| proposed |\n{added}\n{after}"))
                    self.assert_no_page("unsafe-paths.md", f"path 1: line {at}: its Since line is not one row")
        register.write_text(source.replace("| proposed |\n", "| proposed |\n| Gap | open since Dec 29 (since: then) |\n"
                                                             "| Sincere | yes |\n"))
        self.assertIn("| none (the register has no `Since` line) |", self.written()["unsafe-paths.md"])

    def test_a_sixteenth_heading_in_another_spelling(self) -> None:
        register = self.root / "agents/results/audit-dec30/risks.md"
        source = register.read_text()
        entry = "### {}. One more\n\n| | |\n|---|---|\n| Status | open |\n| Tickets | TLS-003 |\n| Disposition | proposed |\n\n"
        later = "## Summary\n"
        fifteen = source.replace(later, "".join(entry.format(number) for number in range(3, 16)) + later)
        for heading in ("### 16: X", "### Path 16. X", "### path 16", "### Path #16: X", "### **16.** X", "### No. 16 X",
                        "## Unsafe path 16", "### 16-X", "### (16) X", "### 2027. X", "- ### 16. X"):
            for where, added, why in (("after the register", later + f"\n{heading}\n", "is not read as a path"),
                                      ("in the register", f"{heading}\n\n" + later, "")):
                with self.subTest(f"{heading} {where}"):
                    text = fifteen.replace(later, added)
                    register.write_text(text)
                    line = text.split("\n").index(heading) + 1
                    self.assert_no_page("unsafe-paths.md", f"line {line}:", why)
        register.write_text(fifteen.replace(later, later + "\n## (2026-12-30) after\n\n## What path 3 says\n\n## Paths left\n"))
        self.assertIn("| 15 | One more |", self.written()["unsafe-paths.md"])

    def test_no_claim_about_the_how_to_guides(self) -> None:
        self.assertNotIn("how-to", self.written()["commands.md"])

    def test_the_repositorys_unsafe_paths_hold_the_registers_words(self) -> None:
        register = (REPO / "agents/results/audit-dec30/risks.md").read_text().split("\n## The register\n")[1].split("\n## ")[0]
        page = (REPO / FOLDER / "unsafe-paths.md").read_text().split("\n")
        rows = [line for line in page if line.startswith("| ") and line.split(" | ")[0][2:].isdigit()]
        entries = register.split("\n### ")[1:]
        self.assertEqual(len(rows), len(entries))
        for row, entry in zip(rows, entries):
            said = dict(line.strip("| ").split(" | ", 1) for line in entry.split("\n") if line.startswith("| ") and " | " in line[2:])
            cells = row[2:-2].split(" | ")
            since = [(name.removeprefix("Since "), value) for name, value in said.items() if name.startswith("Since (")]
            self.assertEqual(cells[2], said["Status"], row[:6])
            self.assertEqual(cells[5], " ".join(since[0]) if since else "none (the register has no `Since` line)", row[:6])

    def assert_documents_fault(self, *words: str) -> None:
        """Writing and --check each end with one line that holds these words, and no page is written."""
        for more in ([], ["--check"]):
            done = run(self.root, *more)
            self.assertEqual((done.returncode, done.stderr), (1, ""), done.stdout)
            self.assertEqual(len(done.stdout.splitlines()), 1, done.stdout)
            for word in ("ticket-states.md cannot be written", "documents_only()", "agents/orchestrator/reference.py", *words):
                self.assertIn(word, done.stdout)
        self.assertFalse((self.root / FOLDER).exists())

    def test_a_changed_name_that_documents_only_reads(self) -> None:
        file = "agents/tickets/ticket.py"
        source, real = (self.root / file).read_text(), (REPO / file).read_text()
        for name, (old, new) in READ.items():
            with self.subTest(name):
                before = top_of(real, name)
                self.assertIn(old, before)
                after = before.replace(old, new, 1)
                self.change(file, before, after)
                prints = [hashlib.sha256(text.encode()).hexdigest() for text in (before, after)]
                called = f"{name}()" if before.startswith("def ") else name
                self.assert_documents_fault(f"{called} in {file} has changed",
                                            f'set DOCUMENTS_SHA256["{name}"] there from {prints[0]} to {prints[1]}')
                (self.root / file).write_text(source)

    def test_a_name_documents_only_reads_changed_in_a_second_place(self) -> None:
        file = "agents/tickets/ticket.py"
        source = (self.root / file).read_text()
        for name, added in (("RECORDS", 'RECORDS += ("app/",)'), ("RECORDS", 'if True:\n    RECORDS = ("app/",)'),
                            ("RECORDS", "def more():\n    global RECORDS\n    RECORDS = ()"),
                            ("reach", "def reach(spec):\n    return spec, False"), ("reach", "from more import other as reach"),
                            ("reach", "try:\n    import reach\nexcept ImportError:\n    pass")):
            with self.subTest(added):
                (self.root / file).write_text(f"{source}{added}\n")
                self.assert_documents_fault(f'set DOCUMENTS_SHA256["{name}"] there from ')

    def test_documents_only_reading_a_name_more_or_less(self) -> None:
        file = "agents/tickets/ticket.py"
        source = (self.root / file).read_text()
        self.change(file, "word.endswith(DOCUMENT)", "word.endswith((DOCUMENT, OTHER))")
        with (self.root / file).open("a") as made_up:
            made_up.write('\nOTHER = ".rst"\n')
        value = hashlib.sha256(b'OTHER = ".rst"').hexdigest()
        self.assert_documents_fault(f"documents_only() in {file} now reads OTHER", f'add "OTHER": "{value}" to DOCUMENTS_SHA256')
        (self.root / file).write_text(source)
        self.change(file, "word.endswith(DOCUMENT)", 'word.endswith(".md")')
        self.assert_documents_fault("no longer reads DOCUMENT", 'take "DOCUMENT" out of DOCUMENTS_SHA256')
        (self.root / file).write_text(source)
        self.change(file, "def documents_only(", "def records_only(")
        self.assert_documents_fault(f"documents_only() is not in {file}", "DOCUMENTS_SHA256")

    def test_a_change_beside_what_documents_only_reads(self) -> None:
        self.assertIn("documents_only", loaded(SCRIPT).DOCUMENTS_SHA256)  # without it, there is nothing to be beside
        file = "agents/tickets/ticket.py"
        self.change(file, "def documents_only(", "# a comment\ndef documents_only(")
        with (self.root / file).open("a") as made_up:  # locals of the same names, and a function it does not read
            made_up.write("\ndef elsewhere(reach):\n    RECORDS = reach\n    names = [RECORDS]\n    return names\n")
        self.written()

    def test_the_names_documents_only_reads(self) -> None:
        """The script takes the names from the text; here they are read from this repository's compiled function."""
        ticket = loaded(REPO / "agents/tickets/ticket.py")
        seen, codes = set(), [ticket.documents_only.__code__]
        while codes:
            code = codes.pop()
            codes += [one for one in code.co_consts if hasattr(one, "co_names")]
            for name in set(code.co_names) & set(vars(ticket)) - seen:
                seen.add(name)
                codes += [vars(ticket)[name].__code__] if hasattr(vars(ticket)[name], "__code__") else []
        self.assertIn("plain_path", seen)
        self.assertTrue(ticket.documents_only("docs/*/.claude/a.py"))  # the page's own example of a pattern
        self.assertEqual({*seen, "documents_only", "Path"}, set(loaded(SCRIPT).DOCUMENTS_SHA256))  # Path: what HERE is made of
        self.assertEqual({*READ, "documents_only"}, set(loaded(SCRIPT).DOCUMENTS_SHA256))

    def test_a_change_beside_a_pinned_function(self) -> None:
        self.change("agents/orchestrator/locks.py", "class Locks:\n", "class Locks:\n    OTHER = 1\n")
        self.written()


if __name__ == "__main__":
    unittest.main()
