"""agents/config/test-routing.yaml asks for every check that reads a changed file: the real table, the cases by name,
and one rule that keeps them from going stale. No check is run.

    python3 -m unittest agents/orchestrator/tests/test_routing.py

The rule: each file a check's script reaches by its imports asks for that check. The script is the one the command
names (for `unittest discover`, every .py file in and below the folder); each `import` and `from` statement is read
with ast, inside functions too, and followed on. A name is a tracked .py file beside the file that imports it or, when
there is none, in any folder of the repository, so a folder put on sys.path is found without reading that line.

The rule does not see: a file read at run time, a script loaded by its path (runpy, spec_from_file_location), a
program that is started (subprocess), and what a `make` command compiles. Cases by name below hold some of these, the
ones found by reading the scripts: the list is not proven complete, and a new one is added by hand.
"""
import ast
import functools
import subprocess
import sys
import unittest
from pathlib import Path, PurePosixPath
from unittest import mock

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import conf  # noqa: E402
import pre_push  # noqa: E402
import reference  # noqa: E402

TABLE = pre_push.routing()
FILES = [name for name in subprocess.run(["git", "-C", str(REPO), "ls-files", "-z"], capture_output=True, text=True, check=True).stdout.split("\0") if name]
PYTHON = {name for name in FILES if name.endswith(".py")}
FOLDERS = sorted({"" if str(up) == "." else str(up) for name in PYTHON for up in PurePosixPath(name).parents})

SERVER = ["play-tools", "server", "tools", "smoke", "harness", "double-ko", "story"]
SETTINGS = ["config", "orchestrator-tests"]
# Each path asks for at least these checks.
CASES = {
    "agents/mcp/mcp_server.py": SERVER,
    "agents/mcp/harness.lua": SERVER,
    "agents/mcp/play/story.py": SERVER,
    "tests/play/story_check.py": ["story", "double-ko", "harness"],  # check_double_ko.py and check_harness.py import it
    # read by the settings check or by the orchestrator's tests
    "agents/players/bosses.py": SETTINGS,
    "agents/players/fleet.sh": SETTINGS,
    "app/Makefile": SETTINGS,
    "agents/saved_runs/bug-average-0-r4e/journal.md": SETTINGS,
    "agents/results/rounds/r4/manifest.json": SETTINGS,
    "agents/results/playthrough_runs.csv": SETTINGS,
    ".github/workflows/ci.yml": SETTINGS,  # test_ci.py holds it against the table
    "app/src/monotype/trials.c": ["orchestrator-tests", "story"],  # the story check's parts are its types (test_pre_push.py)
    "app/data/maps/Route101/scripts.inc": ["orchestrator-tests", "story"],  # test_draw.py reads the types offered there
    "app/src/new_game.c": ["story"],  # New Game+: a base file that a scene of the story check plays
    # what test_reference.py holds the reference pages against
    **{name: ["orchestrator-tests"] for name in [*reference.OTHER_SCRIPTS, reference.RISKS]},
}
# What tests/tools_check.py loads, copies, starts or reads by path, outside the folders whose rules ask for `tools`.
TOOLS_READS = [
    "agents/config/resources.yaml",  # the recorded spending approval, read as it is
    "agents/orchestrator/authorized_jobs.json",  # the real list authorizes nothing
    "agents/orchestrator/job_auth.py", "agents/orchestrator/conf.py",  # copied beside fleet.sh, which runs them
    "agents/orchestrator/draw.py",  # started, to make a draw
    "agents/orchestrator/aggregate.py",  # loaded, to read a game's facts
    "app/data/maps/Route101/scripts.inc",  # the types offered there
    "app/include/constants/pokemon.h", "app/include/constants/species.h",  # mcp_server.py reads them when it is loaded
    "app/src/monotype/trials.c",  # the story check's trials, taken out of its source
]
# What decides whether a job that costs money may start: the guard `approvals` holds these seven, no file beside them.
APPROVALS = [
    "agents/orchestrator/job_auth.py",  # reads the owner's dated yes
    "agents/orchestrator/scheduler.py", "agents/orchestrator/run_job.py",  # the queue and the job runner
    "agents/config/resources.yaml",  # the recorded spending approval
    "agents/orchestrator/authorized_jobs.json",  # the authorized play jobs
    ".claude/settings.json",  # the line that lets a command run unasked
    "agents/players/fleet.sh",  # the play line
]
BESIDE_APPROVALS = ["agents/orchestrator/aggregate.py", "agents/players/fleet_machine.md", "agents/config/models.yaml"]
# The rules as they were at d30a5046 (TLS-120), kept here because a shallow checkout does not hold that commit: no
# tracked file asks for fewer checks than under these, the documents under agents/mcp/ excepted. A change that means
# to ask for fewer changes this copy too and says why.
# Changed by TLS-138: a ticket's file, BOARD.md and CLOSED.md ask for no config and no orchestrator-tests: `ticket.py
# check`, run for every change, now holds what only the orchestrator's tests compared them with, and check_config.py
# reads nothing under agents/tickets/.
FLOOR = r'''
rules:
  - paths: ["app/**", Makefile]
    except: ["app/**/*.md"]
    checks: [unit-tests, smoke]
    why: "what the game is built from"
  - paths: ["app/data/**", "app/src/monotype/**", "app/include/monotype*", "app/dev_scripts/**"]
    checks: [story]
    why: "dialogue, scenes and map scripts, and the scripts that write them"
  - paths: ["app/src/battle*", "app/src/monotype/**", "app/data/battle_*", "app/include/battle*"]
    checks: [double-ko]
    why: "the battle's turns, its menus and the knock-out animations"
  - paths: ["app/src/data/**", "app/src/monotype/data/**", "app/include/constants/**", "app/include/config/**"]
    checks: [sets]
    why: "teams, moves, stats and levels"
  - paths: ["app/graphics/**", "app/dev_scripts/monotype_rich_palettes.py", "app/src/data/graphics/**", "app/src/data/pokemon_graphics/**"]
    checks: [palettes]
    why: "the Pokémon's colours, pictures and palettes"
  - paths: ["agents/mcp/**"]
    checks: [play-tools, server, tools, smoke]
    why: "the emulator server and the players' tools"
  - paths: [agents/mcp/harness.lua]
    checks: [harness]
    why: "the script inside the emulator"
  - paths:
      - "agents/players/**"
      - "agents/teams/**"
      - agents/sim/check_sets.py
      - tests/tools_check.py
      - tests/docs_check.py
      - tests/evidence_check.py
      - tests/play/screens.py
      - tests/play/lag_survey.py
      - tests/play/anim_sheet.py
      - tests/play/story_check.py
    checks: [tools]
    why: "tools that have their tests in tests/tools_check.py"
  - paths:
      - ".claude/**"
      - "agents/config/**"
      - "agents/orchestrator/**"
      - "agents/tickets/**"
      - agents/teams/README.md
      - agents/players/batch.sh
      - agents/players/playthrough.py
      - agents/players/interview.py
      - ".githooks/**"
    except: [agents/tickets/BOARD.md, agents/tickets/CLOSED.md, "agents/tickets/open/*.md", "agents/tickets/archive/*.md"]
    checks: [config, orchestrator-tests]
    why: "roles, seats, settings, tickets and the orchestrator's scripts"
  - paths: ["agents/sim/**"]
    checks: [sim-tests, sets, tools, calibration-tests, calibration-check]
    why: "the simulator and the scripts that read its results"
  - paths: ["agents/results/calibration*/**", "agents/results/sim_*"]
    checks: [calibration-check]
    why: "the committed calibration reports and the fights they are made from"
  - paths: ["tests/unit/**"]
    checks: [unit-tests]
    why: "the tests inside the game"
  - paths: [tests/play/smoke.py]
    checks: [smoke]
    why: "the check itself"
  - paths: [tests/play/story_check.py]
    checks: [story]
    why: "the check itself"
  - paths: [tests/play/check_play.py]
    checks: [play-tools]
    why: "the check itself"
  - paths: [tests/play/check_server.py]
    checks: [server]
    why: "the check itself"
  - paths: [tests/play/check_harness.py]
    checks: [harness]
    why: "the check itself"
  - paths: [tests/play/check_double_ko.py]
    checks: [double-ko]
    why: "the check itself"
  - paths: ["docs/**", "**/*.md", "*.md", "agents/results/**", "agents/saved_runs/**", ".gitignore", ".gitattributes"]
    checks: []
    why: "documents and stored results: the checks run for every change read them"
  - paths: [".github/**"]
    checks: []
    why: "the workflow runs on GitHub's machines; no check here can run it, so a change to it is proven only by a run there"
  - paths: ["showcase/**"]
    checks: []
    why: "the showcase's page has no check of its own; it is looked at before it is updated"
'''


def needs(path: str, table: dict = TABLE) -> set[str]:
    return set(pre_push.needed([path], table)[0])


def guards(path: str) -> set[str]:
    """The guards a push that changes this path alone needs a word for, as the gate asks (git's listing is given)."""
    with mock.patch.object(pre_push, "file_names", return_value=[path]):
        return set(pre_push.guarded("HEAD", "HEAD", TABLE, TABLE))


def imports(file: str) -> set[str]:
    """The repository's files that this file's import statements name."""
    own, out = str(PurePosixPath(file).parent), set()

    def found(folder: str, parts: list[str]) -> set[str]:
        stems = [str(PurePosixPath(folder, *parts[:end])) for end in range(1, len(parts) + 1)]
        return {name for stem in stems for name in (f"{stem}.py", f"{stem}/__init__.py") if name in PYTHON}

    for node in ast.walk(ast.parse((REPO / file).read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            named = [(0, alias.name.split(".")) for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            named = [(node.level, [*(node.module.split(".") if node.module else []), alias.name]) for alias in node.names]
        else:
            continue
        for level, parts in named:
            if level:
                folders = [str(PurePosixPath(file).parents[level - 1])]
            else:
                folders = [own] if found(own, parts) else FOLDERS
            out = out.union(*(found(folder, parts) for folder in folders))
    return out


def reached(command: list[str]) -> set[str]:
    """The scripts a command runs and every file of the repository they import, however far."""
    words = [word.removeprefix("./").rstrip("/") for word in command]
    todo = [name for name in PYTHON if any(name == word or name.startswith(f"{word}/") for word in words)]
    seen: set[str] = set()
    while todo:
        name = todo.pop()
        if name not in seen:
            seen.add(name)
            todo += imports(name)
    return seen


class Routing(unittest.TestCase):
    def setUp(self) -> None:  # every tracked file is asked about: each pattern is made once
        patterns = mock.patch.object(pre_push, "pattern", functools.lru_cache(maxsize=None)(pre_push.pattern))
        patterns.start()
        self.addCleanup(patterns.stop)

    def test_the_cases_by_name(self) -> None:
        for path, checks in CASES.items():
            with self.subTest(path=path):
                self.assertIn(path, FILES)  # a case whose file is gone proves nothing
                self.assertEqual(sorted(set(checks) - needs(path)), [], "not asked for")

    def test_what_tools_check_reads_by_path_asks_for_tools(self) -> None:
        for path in TOOLS_READS:
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertIn("tools", needs(path))

    def test_every_file_the_rom_is_built_from_asks_for_the_story_check(self) -> None:
        built = [name for name in FILES if name == "Makefile" or (name.startswith("app/") and not name.endswith(".md"))]
        self.assertIn("app/src/new_game.c", built)
        self.assertEqual([name for name in built if "story" not in needs(name)][:10], [])

    def test_a_document_under_agents_mcp_asks_for_no_emulator_and_no_build(self) -> None:
        checks = needs("agents/mcp/README.md")
        self.assertEqual(sorted(name for name in checks if TABLE["checks"][name]["tier"] != "quick" or TABLE["checks"][name].get("needs_rom")), [])

    def test_a_ticket_the_board_and_the_closed_list_ask_for_the_always_run_checks_only(self) -> None:
        always = set(TABLE["always"])
        opened = next(name for name in FILES if name.startswith("agents/tickets/open/"))
        closed = next(name for name in FILES if name.startswith("agents/tickets/archive/"))
        pages = ["agents/tickets/BOARD.md", "agents/tickets/CLOSED.md"]
        for path in (opened, closed, *pages):
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertEqual(needs(path), always)
        self.assertEqual(set(pre_push.needed([opened, closed, *pages], TABLE)[0]), always)
        self.assertNotIn("orchestrator-tests", always)
        # the tool, its document and its table; the queue's file, which test_scheduler.py reads as it is
        for path in ("agents/tickets/ticket.py", "agents/tickets/README.md", "agents/tickets/migration.tsv", "agents/orchestrator/queue.json"):
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertLessEqual(set(SETTINGS), needs(path))
        for script in ("agents/tickets/ticket.py", "agents/orchestrator/scheduler.py"):
            with self.subTest(beside=script):
                self.assertLessEqual(set(SETTINGS), set(pre_push.needed([opened, script], TABLE)[0]))

    def test_what_approves_a_paid_job_is_guarded_and_the_files_beside_it_are_not(self) -> None:
        for path in [*APPROVALS, *BESIDE_APPROVALS]:
            with self.subTest(path=path):
                self.assertIn(path, FILES)
                self.assertEqual("approvals" in guards(path), path in APPROVALS)

    def test_the_spending_approval_needs_the_word_of_both_guards_that_name_it(self) -> None:
        self.assertEqual(guards("agents/config/resources.yaml"), {"approvals", "gate-inputs"})

    def test_every_name_gnu_make_reads_in_the_two_folders_is_a_gate_input(self) -> None:  # of the six, only the two named Makefile exist today
        for path in ("GNUmakefile", "makefile", "Makefile", "app/GNUmakefile", "app/makefile", "app/Makefile"):
            with self.subTest(path=path):
                self.assertIn("gate-inputs", guards(path))

    def test_each_file_a_checks_script_imports_asks_for_that_check(self) -> None:
        missing = []
        for check, entry in TABLE["checks"].items():
            files = reached(entry["command"])
            if entry["command"][0] != "make":  # a command whose script is not found would pass this with nothing
                self.assertTrue(files, f"no script of this repository is found in the command of {check}")
            missing += [f"{check}: {name}" for name in sorted(files) if check not in needs(name)]
        self.assertEqual(missing, [], "a change of the file does not ask for the check that imports it")

    def test_the_imports_are_followed_to_the_files_they_name(self) -> None:
        story = reached(TABLE["checks"]["story"]["command"])
        for name in ("agents/mcp/mcp_server.py", "agents/mcp/play/__init__.py", "agents/mcp/play/story.py",
                     "app/dev_scripts/monotype_boss_text.py", "tests/play/check_save.py"):
            self.assertIn(name, story)
        self.assertIn("tests/play/story_check.py", reached(TABLE["checks"]["harness"]["command"]))

    def test_no_file_asks_for_fewer_checks_than_before(self) -> None:
        before = dict(TABLE, rules=conf.loads(FLOOR, "FLOOR")["rules"])
        fewer = {}
        for name in FILES:
            if name.startswith("agents/mcp/") and name.endswith(".md"):
                continue
            if lost := needs(name, before) - needs(name):
                fewer[name] = sorted(lost)
        self.assertEqual(dict(list(fewer.items())[:10]), {}, f"{len(fewer)} files ask for fewer checks")


if __name__ == "__main__":
    unittest.main()
