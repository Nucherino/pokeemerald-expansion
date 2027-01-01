"""agents/orchestrator/pre_push.py and .githooks/pre-push: the real routing table, and a made-up repository with
made-up checks and a made-up origin. No real check is run and nothing is pushed anywhere real.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import hashlib
import itertools
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import conf  # noqa: E402
import pre_push  # noqa: E402
import scheduler  # noqa: E402

TABLE = pre_push.routing()
ALWAYS = ["docs", "evidence", "tickets"]
EVERY = list(TABLE["checks"])

MADE_UP = '''master:
  pushes_allowed: false
  why: "made up: not before the owner says so"
second_parties: [owner, qa-release]
tiers: [quick, build, play]
checks:
  lint:
    tier: quick
    kind: script-check
    command: [python3, tests/say.py, lint]
    pass: "^lint: 0 faults$"
    fail: "FAULT"
  units:
    tier: build
    kind: script-check
    command: [python3, tests/say.py, units]
    pass: "^units ok$"
  play:
    tier: play
    kind: script-check
    command: [python3, tests/say.py, play]
    pass: "[0-9]+/[0-9]+ passed"
    equal: "([0-9]+)/([0-9]+) passed"
always: [lint]
rules:
  - paths: ["src/**"]
    checks: [units, play]
    why: "the game"
  - paths: ["docs/**"]
    checks: []
    why: "documents"
  - paths: ["tests/**", "agents/**", ".githooks/**", .gitignore]
    checks: [units]
    why: "tools"
'''
SAY = '''import os, pathlib, sys
name = sys.argv[1]
says = pathlib.Path(f"src/{name}.says")
print(says.read_text() if says.exists() else {"lint": "lint: 0 faults", "units": "units ok", "play": "3/3 passed", "build": "built", "rom-play": "played the ROM",
      "long": f"{len(sys.argv[2:]) or 5}/{len(sys.argv[2:]) or 5} clean"}[name])
if name == "build":  # the made-up ROM: what src/rom.says holds
    pathlib.Path("app").mkdir(exist_ok=True)
    pathlib.Path("app/pokeemerald.gba").write_text(pathlib.Path("src/rom.says").read_text() if pathlib.Path("src/rom.says").exists() else "rom")
if os.environ.get("SAY_LEAVES") == name:  # a check that leaves a file behind in the tree
    pathlib.Path("src/left-behind.txt").write_text("x")
code = pathlib.Path(f"src/{name}.code")
sys.exit(int(os.environ.get(f"SAY_{name.upper()}_CODE") or (code.read_text() if code.exists() else 0)))
'''
WITH_ROM = MADE_UP.replace("always: [lint]", '''  build:
    tier: build
    kind: script-check
    command: [python3, tests/say.py, build]
    pass: "^built$"
  rom-play:
    tier: play
    kind: script-check
    command: [python3, tests/say.py, rom-play]
    pass: "^played the ROM$"
    needs_rom: true
always: [lint]''').replace("checks: [units, play]", "checks: [units, play, rom-play]")
# The table with a check that plays the ROM and can be run in parts; ONE_PIECE is the same table before it names them.
ONE_PIECE = WITH_ROM.replace("always: [lint]", '''  long:
    tier: play
    kind: script-check
    command: [python3, tests/say.py, long]
    pass: "[0-9]+/[0-9]+ clean"
    equal: "([0-9]+)/([0-9]+) clean"
    needs_rom: true
always: [lint]''').replace("checks: [units, play, rom-play]", "checks: [units, long]")
PARTED = ONE_PIECE.replace("tests/say.py, long]\n", "tests/say.py, long]\n    parts: [ONE, TWO, THREE, FOUR, FIVE]\n")
# The made-up table with guards, and a check of the kind QA got past on Dec 29: its script lists the changes it allows.
GUARDS = '''guards:
  - name: gate
    paths: [agents/orchestrator/pre_push.py, agents/orchestrator/conf.py, agents/orchestrator/locks.py, ".githooks/**", agents/config/test-routing.yaml]
    why: "the gate"
  - name: check-scripts
    paths: [tests/say.py, tests/evidence_check.py]
    why: "the scripts the checks run"
  - name: unit-tests
    paths: ["tests/unit/**"]
    why: "the tests inside the game"
'''
GUARDED = MADE_UP.replace("  units:\n    tier: build", '''  evidence:
    tier: quick
    kind: script-check
    command: [python3, tests/evidence_check.py]
    pass: ": 0 changed or missing"
  units:
    tier: build''').replace("always: [lint]", "always: [lint, evidence]").replace("rules:\n", GUARDS + "rules:\n")
EVIDENCE = '''ALLOWED = []
changed = [name for name in ["results/old.csv"] if open(name).read() != "1\\n" and name not in ALLOWED]
print(f"checked: {len(changed)} changed or missing")
'''
LONGER = EVIDENCE.replace("ALLOWED = []", 'ALLOWED = ["results/old.csv"]')


class Routing(unittest.TestCase):
    """agents/config/test-routing.yaml as it is in the repository."""

    def needs(self, *paths: str) -> list[str]:
        return [name for name in pre_push.needed(list(paths), TABLE)[0] if name not in ALWAYS]

    def test_twelve_changes_get_the_checks_the_table_names(self) -> None:
        for paths, expected in (
            (["app/src/pokemon.c"], ["build", "unit-tests", "smoke", "story"]),
            (["app/data/maps/Route101/scripts.inc"], ["orchestrator-tests", "game-tables", "tools", "build", "unit-tests", "smoke", "story"]),
            (["app/src/monotype/mentor.c"], ["build", "unit-tests", "smoke", "double-ko", "story"]),
            (["app/src/battle_main.c"], ["build", "unit-tests", "smoke", "double-ko", "story"]),
            (["app/src/data/trainers.party"], ["game-tables", "sets", "build", "unit-tests", "smoke", "story"]),
            (["app/graphics/pokemon/treecko/normal.pal"], ["build", "unit-tests", "palettes", "smoke", "story"]),
            (["agents/mcp/harness.lua"], ["config", "tools", "build", "smoke", "server", "play-tools", "harness", "double-ko", "story"]),
            (["agents/mcp/play_tools.py"], ["config", "orchestrator-tests", "tools", "build", "smoke", "server", "play-tools", "harness", "double-ko", "story"]),
            (["agents/players/fleet.sh"], ["config", "orchestrator-tests", "tools"]),
            ([".claude/agents/coder.md", "agents/config/models.yaml"], ["config", "orchestrator-tests"]),
            (["agents/sim/calibration/report.py"], ["config", "orchestrator-tests", "tools", "sets", "sim-tests", "calibration-tests", "calibration-check"]),
            (["docs/STORY.md", "agents/results/rounds.md", "README.md"], ["config"]),
            (["tests/unit/monotype.c"], ["config", "unit-tests"]),
            (["app/README.md"], ["config"]),
            (["app/Makefile", "agents/mcp/mcp_server.py", "tests/play/check_server.py"], ["config", "orchestrator-tests", "tools", "build", "unit-tests", "smoke", "server", "play-tools", "harness", "double-ko", "story"]),
        ):
            with self.subTest(paths=paths):
                self.assertEqual(self.needs(*paths), expected)
                self.assertEqual(pre_push.needed(paths, TABLE)[1], [])
        self.assertEqual(list(pre_push.needed(["docs/STORY.md"], TABLE)[0]), [*ALWAYS, "config"])  # the three that read the whole repository run for everything

    def test_a_path_no_rule_knows_gets_every_check(self) -> None:
        for path in ("tests/play/check_save.py", "new_folder/thing.py", "pyproject.toml", "agentsx/file", "docs.txt", ".mcp.json"):
            checks, unknown = pre_push.needed(["docs/STORY.md", path], TABLE)
            with self.subTest(path=path):
                self.assertEqual((sorted(checks), unknown), (sorted(EVERY), [path]))
                self.assertIn(f"no rule knows {path}: every check", checks["story"])
        self.assertEqual(sorted(pre_push.needed(None, TABLE)[0]), sorted(EVERY))  # a change whose start is not known
        self.assertEqual(pre_push.changed(pre_push.ZEROS, "HEAD"), None)
        self.assertEqual(pre_push.changed("1" * 40, "HEAD"), None)

    def test_the_order_is_the_tiers_and_the_build_comes_before_what_plays(self) -> None:
        order = list(pre_push.needed(None, TABLE)[0])
        tiers = [TABLE["tiers"].index(TABLE["checks"][name]["tier"]) for name in order]
        self.assertEqual(tiers, sorted(tiers))
        self.assertLess(order.index("build"), order.index("unit-tests"))
        self.assertEqual([name for name in EVERY if TABLE["checks"][name].get("needs_rom")], ["palettes", "smoke", "server", "play-tools", "harness", "double-ko", "story"])

    def test_every_check_is_a_command_its_kind_of_job_may_run(self) -> None:
        queue = scheduler.Queue({"jobs": []}, conf.load(REPO / "agents/config/resources.yaml"))
        for name, check in TABLE["checks"].items():
            with self.subTest(check=name):  # to its last word, as the queue would read it
                self.assertEqual(queue.command_fault({"kind": check["kind"], "command": check["command"]}), "")
                self.assertTrue((REPO / next(word for word in check["command"] if "/" in word)).exists() if name not in ("build", "unit-tests") else True)

    def test_the_story_checks_parts_are_the_types_it_plays(self) -> None:
        story, queue = TABLE["checks"]["story"], scheduler.Queue({"jobs": []}, conf.load(REPO / "agents/config/resources.yaml"))
        self.assertEqual(story["parts"], sorted(re.findall(r"\[TYPE_(\w+)\]\s*= TRIALS\(", (REPO / "app/src/monotype/trials.c").read_text())))
        self.assertEqual([name for name in EVERY if "parts" in TABLE["checks"][name]], ["story"])
        for k in range(1, 6):  # a part's command is one the check's kind of job may run
            self.assertEqual(queue.command_fault({"kind": story["kind"], "command": [*story["command"], *pre_push.share(story["parts"], k, 5)]}), "")

    def test_the_shares_are_disjoint_complete_and_even(self) -> None:
        words = TABLE["checks"]["story"]["parts"]
        self.assertEqual(len(words), 18)
        for n in range(1, len(words) + 1):
            shares = [pre_push.share(words, k, n) for k in range(1, n + 1)]
            with self.subTest(n=n):
                self.assertEqual(sorted(word for one in shares for word in one), sorted(words))  # every word once
                self.assertLessEqual(max(map(len, shares)) - min(map(len, shares)), 1)
                self.assertTrue(all(one == [word for word in words if word in one] for one in shares))  # in the table's order
        self.assertEqual(pre_push.share(words, 2, 5), ["DARK", "FIRE", "ICE", "STEEL"])  # the rule itself: a set is made on several machines

    def test_the_gate_the_check_scripts_and_the_test_folders_are_guarded(self) -> None:
        for name, paths in (("gate", ["agents/orchestrator/pre_push.py", "agents/orchestrator/conf.py", "agents/orchestrator/locks.py", ".githooks/pre-push", "agents/config/test-routing.yaml"]),
                            ("check-scripts", ["tests/evidence_check.py", "tests/docs_check.py", "agents/tickets/ticket.py", "tests/play/story_check.py"]),
                            ("test-folders", ["agents/orchestrator/tests/test_pre_push.py", "agents/orchestrator/tests/lost-slot.json", "agents/sim/tests/test_tuning_guard.py",
                                              "agents/sim/calibration/tests/test_calibration.py"]),
                            ("unit-tests", ["tests/unit/monotype.c", "tests/unit/battle/ability/overgrow.c"])):
            guard = next(guard for guard in TABLE["guards"] if guard["name"] == name)
            for path in paths:
                with self.subTest(guard=name, path=path):
                    self.assertTrue(any(pre_push.pattern(glob).fullmatch(path) for glob in guard["paths"]))
        scripts = next(guard for guard in TABLE["guards"] if guard["name"] == "check-scripts")["paths"]
        # These two are checks run from inside tests/tools_check.py, so no check's command names them and the table without
        # their names is still whole. They are guarded all the same (the owner's choice, Jan 1, 2027, TLS-312).
        run_from_tools_check = ["tests/gfx_check.py", "tests/play/clip.py"]
        for script in run_from_tools_check:
            self.assertIn(script, scripts)
        for script in scripts:  # each other one is needed: the table without it is not whole
            if script in run_from_tools_check:
                continue
            less = [{**guard, "paths": [glob for glob in guard["paths"] if glob != script]} for guard in TABLE["guards"]]
            with self.subTest(script=script), self.assertRaisesRegex(pre_push.No, f"no guard names {script}, which the check"):
                pre_push.guarded_in_full({**TABLE, "guards": less})

    def guarded_table(self, root: Path, command: str, *extra: str) -> str:
        """Writes the made-up guarded table with `command` as the check units, and `extra` paths guarded; returns it."""
        table = GUARDED.replace("command: [python3, tests/say.py, units]", f"command: [{command}]")
        if extra:
            table = table.replace('["tests/unit/**"]', json.dumps(["tests/unit/**", *extra]))
        (root / "agents/config").mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO / "agents/config/resources.yaml", root / "agents/config/resources.yaml")
        (root / "agents/config/test-routing.yaml").write_text(table)
        return table

    def files(self, root: Path, *paths: str) -> None:
        for path in paths:
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_text("")

    def unguarded_then_guarded(self, root: Path, command: str, path: str, *guards: str) -> None:
        self.guarded_table(root, command)
        with self.assertRaisesRegex(pre_push.No, f"no guard names {re.escape(path)}, which the check units runs"):
            pre_push.routing(root)
        self.guarded_table(root, command, *guards)
        pre_push.routing(root)

    def test_a_script_named_as_a_module_has_a_guard(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.files(root, "tools/run.py", "pkg/__main__.py")
            for command, path in (('python3, "-m", tools.run', "tools/run.py"), ('python3, "-mtools.run"', "tools/run.py"), ('python3, "-Im", tools.run', "tools/run.py"),
                                  ('python3, "-BImtools.run"', "tools/run.py"), ('uv, run, "--module", tools.run', "tools/run.py"), ('uv, run, "--module=tools.run"', "tools/run.py"),
                                  ('python3, "-m", pkg', "pkg/__main__.py")):
                with self.subTest(command=command):
                    self.unguarded_then_guarded(root, command, path, path)
            self.guarded_table(root, 'python3, "-m", unittest, discover, "-s", tests/unit')  # a module that is not of this repository needs none
            pre_push.routing(root)
            self.files(root, "unittest.py")  # and one that is, under the same name, is what python would run
            with self.assertRaisesRegex(pre_push.No, "no guard names unittest.py"):
                pre_push.routing(root)

    def test_a_path_written_into_an_option_has_a_guard(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.files(root, "other/script.py", "cases/test_a.py")
            for command, path, guard in (('python3, tests/say.py, "--with=other/script.py"', "other/script.py", "other/script.py"),
                                         ('python3, tests/say.py, "--with=./other/../other/script.py"', "other/script.py", "other/script.py"),
                                         ('python3, tests/say.py, "--in=cases"', "cases", "cases/**"),
                                         ('python3, "-m", unittest, discover, "--start-directory=cases"', "cases", "cases/**"),
                                         ('python3, "-m", unittest, discover, "-scases"', "cases", "cases/**"),
                                         ('python3, "-m", unittest, discover, "-s=cases"', "cases", "cases/**"),
                                         ('python3, "-m", unittest, discover, "-vscases"', "cases", "cases/**"),
                                         ('make, check, "DIR=cases"', "cases", "cases/**"),
                                         ('python3, tests/say.py, "-m", cases', "cases", "cases/**")):
                with self.subTest(command=command):
                    self.unguarded_then_guarded(root, command, path, guard)
            self.guarded_table(root, 'python3, tests/say.py, "--name=nothing/here.py", "-j4", "--check"')  # a value that names no file asks nothing
            pre_push.routing(root)

    def test_a_test_folder_without_a_slash_and_a_dotted_name_have_a_guard(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.files(root, "cases/test_a.py", "cases/deeper/test_b.py", "cases.v2/test_c.py", "test_top.py")
            for command, path, guards in (('python3, "-m", unittest, discover, "-s", cases', "cases", ["cases/**"]),
                                          ('python3, "-m", unittest, discover, cases', "cases", ["cases/**"]),
                                          ('python3, "-m", unittest, discover, "-s", cases.deeper', "cases/deeper", ["cases/deeper/**"]),
                                          ('python3, "-m", unittest, cases.test_a', "cases/test_a.py", ["cases/test_a.py"]),
                                          ('python3, "-m", unittest, cases.test_a.Cases.test_one', "cases/test_a.py", ["cases/test_a.py"]),
                                          ('python3, "-m", unittest, test_top', "test_top.py", ["test_top.py"]),
                                          ('python3, "-m", unittest, discover, "-s", cases.v2', "cases.v2", ["cases.v2", "cases.v2/**"])):
                with self.subTest(command=command):
                    self.unguarded_then_guarded(root, command, path, *guards)
            table = self.guarded_table(root, 'python3, "-m", unittest, discover, "-s", cases')
            kinds = conf.load(root / "agents/config/resources.yaml")["job_kinds"]
            pre_push.whole(conf.loads(table, "table"), kinds)  # a commit's table is read as before: the branch's own must not stop counting

    def test_a_guards_name_starts_with_a_letter(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            kinds = conf.load(REPO / "agents/config/resources.yaml")["job_kinds"]
            for name in ("2024", '"2024"', '"-unit"', '"2-unit"'):
                table = self.guarded_table(root, "python3, tests/say.py, units").replace("  - name: unit-tests", f"  - name: {name}")
                (root / "agents/config/test-routing.yaml").write_text(table)
                with self.subTest(name=name), self.assertRaisesRegex(pre_push.No, "every guard has a name of its own"):
                    pre_push.routing(root)
                pre_push.whole(conf.loads(table, "table"), kinds)  # a commit's table is read as before

    def test_the_gates_own_inputs_are_guarded_and_the_script_says_what_is_not(self) -> None:
        guard = next((guard for guard in TABLE["guards"] if guard["name"] == "gate-inputs"), None)
        self.assertIsNotNone(guard)
        for path in ("Makefile", "app/Makefile", "agents/config/resources.yaml"):
            with self.subTest(path=path):
                self.assertTrue(any(pre_push.pattern(glob).fullmatch(path) for glob in guard["paths"]))
        self.assertIn("Not guarded: ", pre_push.__doc__)

    def test_every_guard_of_the_table_is_named_in_the_opening_text(self) -> None:
        said = pre_push.__doc__.split("Guarded, by the table's guards: ")[1].split("Of the pushed table")[0]
        for guard in TABLE["guards"]:
            with self.subTest(guard=guard["name"]):
                self.assertIn(f"`{guard['name']}`", said)

    def test_patterns(self) -> None:
        for glob, path, hit in (("app/**", "app/src/a.c", True), ("app/**", "apps/a.c", False), ("app/**", "app", False), ("**/*.md", "a/b/c.md", True), ("**/*.md", "c.md", True),
                                ("*.md", "a/c.md", False), ("app/src/battle*", "app/src/battle_main.c", True), ("app/src/battle*", "app/src/battle/x.c", False),
                                ("agents/results/calibration*/**", "agents/results/calibration_lev/a.csv", True), ("Makefile", "app/Makefile", False), ("a.b", "aXb", False)):
            with self.subTest(glob=glob, path=path):
                self.assertEqual(bool(pre_push.pattern(glob).fullmatch(path)), hit)

    def test_a_table_that_is_not_whole_routes_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "agents/config").mkdir(parents=True)
            shutil.copy(REPO / "agents/config/resources.yaml", root / "agents/config/resources.yaml")
            for change, why in ((("    pass: \"^lint: 0 faults$\"\n", ""), "does not say which line a passing run prints"), (("checks: [units, play]", "checks: [units, plays]"), "routes to checks it does not define: plays"),
                                (("    kind: script-check\n    command: [python3, tests/say.py, lint]", "    kind: mining\n    command: [python3, tests/say.py, lint]"), "needs a tier of"),
                                (("    why: \"the game\"\n", ""), "every rule has paths, checks"), (('equal: "([0-9]+)/([0-9]+) passed"', 'equal: "[0-9]+ passed"'), "`equal` needs two numbers in brackets"),
                                (('fail: "FAULT"', 'fail: "(FAULT"'), "its `fail` is not a pattern"),
                                *((('    fail: "FAULT"\n', f"    parts: {parts}\n"), "`parts` is a list of plain words, each one once")
                                  for parts in ("[]", "ONE", "null", "[ONE, ONE]", "[ONE, 2]", '[ONE, "--scenes"]', '["ONE TWO"]', "[ONE, tests/other.py]", '[""]'))):
                (root / "agents/config/test-routing.yaml").write_text(MADE_UP.replace(*change))
                with self.subTest(why=why), self.assertRaisesRegex(pre_push.No, why):
                    pre_push.routing(root)
            folder_of_tests = GUARDED.replace("command: [python3, tests/say.py, units]", 'command: [python3, "-m", unittest, discover, "-s", tests/cases]')
            for table, why in ((GUARDED.replace("tests/say.py, tests/evidence_check.py]", "tests/say.py]"), "no guard names tests/evidence_check.py, which the check evidence runs"),
                               (folder_of_tests, "no guard names tests/cases, which the check units runs"),
                               (folder_of_tests.replace('["tests/unit/**"]', '["tests/unit/**", "tests/cases/*"]'), "no guard names tests/cases, which the check units runs"),
                               (GUARDED.replace("  - name: unit-tests", "  - name: gate"), "every guard has a name of its own"),
                               (GUARDED.replace("  - name: unit-tests", '  - name: "../unit"'), "every guard has a name of its own"),
                               (GUARDED.replace('["tests/unit/**"]', "[]"), "every guard has a name of its own"),
                               (GUARDED.replace('    why: "the tests inside the game"\n', ""), "every guard has a name of its own"),
                               (MADE_UP.replace("rules:\n", "guards: []\nrules:\n"), "no guard names tests/say.py"),
                               (MADE_UP.replace("rules:\n", "guards: none\nrules:\n"), "`guards` is not a list")):
                (root / "agents/config/test-routing.yaml").write_text(table)
                with self.subTest(why=why), self.assertRaisesRegex(pre_push.No, why):
                    pre_push.routing(root)
            for table in (MADE_UP, GUARDED, folder_of_tests.replace('["tests/unit/**"]', '["tests/unit/**", "tests/cases/**"]')):  # a table from before the guards stays whole
                (root / "agents/config/test-routing.yaml").write_text(table)
                pre_push.routing(root)


class Judged(unittest.TestCase):
    def judge(self, name: str, code: int, output: str) -> tuple[str, str]:
        return pre_push.judge(TABLE["checks"][name], code, output)

    def test_exit_code_0_is_not_enough(self) -> None:
        self.assertEqual(self.judge("docs", 0, "39 documents checked, 0 missing paths, 0 stale commands\n"), ("passed", ""))
        self.assertEqual(self.judge("docs", 0, "39 documents checked, 2 missing paths, 0 stale commands\n")[0], "failed")
        self.assertIn("does not have the line a passing run prints", self.judge("docs", 0, "")[1])
        self.assertEqual(self.judge("docs", 1, "39 documents checked, 0 missing paths, 0 stale commands\n"), ("failed", "exit code 1"))
        self.assertEqual(self.judge("evidence", 3, "not run")[0], "failed")
        self.assertEqual(self.judge("sets", 0, ""), ("passed", ""))  # what the gate's first real run found: this script prints nothing when all is well
        self.assertIn("a line no passing run prints: ROXANNE: Nosepass cannot learn Surf", self.judge("sets", 0, "ROXANNE: Nosepass cannot learn Surf\n")[1])
        self.assertEqual(self.judge("sets", 1, "")[0], "failed")
        self.assertEqual(self.judge("palettes", 0, "1218 built palettes compared\n"), ("passed", ""))
        self.assertEqual([self.judge("palettes", 0, text)[0] for text in ("0 built palettes compared\n", "1218 built palettes compared\nFAIL TREECKO: 15 colours\n")], ["failed", "failed"])
        self.assertEqual(pre_push.vouches({"command": TABLE["checks"]["sets"]["command"], "kind": "script-check", "exit_code": 0, "tree_clean": True,
                                           "judged_on": pre_push.judged_on(TABLE["checks"]["sets"], ""), "last_lines": []}, TABLE["checks"]["sets"]), "")
        self.assertEqual(self.judge("config", 0, "checked 7 role files: 2 faults\nchecked agents/config/models.yaml against the role files, the launchers and agents/teams/README.md: 0 faults\n"),
                         ("failed", "exit code 0, and its output has a line no passing run prints: checked 7 role files: 2 faults"))
        self.assertEqual(self.judge("tools", 0, "Ran 70 tests in 3s\n\nOK (skipped=2)\n")[0], "passed")
        self.assertEqual(self.judge("tools", 0, "Ran 0 tests in 0s\n\nNO TESTS RAN\n")[0], "failed")
        self.assertEqual(self.judge("tools", 0, "Ran 70 tests in 3s\n\nFAILED (failures=1)\nOK\n")[0], "failed")
        self.assertEqual(self.judge("server", 0, "all checks passed, almost\n")[0], "failed")

    def test_counts_and_colours(self) -> None:
        self.assertEqual(self.judge("smoke", 0, "FIRE      ok\n\n55/55 passed in 140s\n")[0], "passed")
        self.assertEqual(self.judge("smoke", 0, "\n54/55 passed in 140s\n"), ("failed", "exit code 0, and not everything passed: 54/55 passed"))
        self.assertIn("a line no passing run prints: WATER  1 torchic  FAIL: the starter", self.judge("smoke", 0, "WATER  1 torchic  FAIL: the starter\n\n55/55 passed in 9s\n")[1])
        self.assertEqual(self.judge("story", 0, "\n18/18 types clean in 6000s; sheets in tests/play/results/story/\n")[0], "passed")
        self.assertEqual(self.judge("story", 0, "\n17/18 types clean in 6000s\n")[0], "failed")
        self.assertEqual(self.judge("story", 0, "\n17/17 types clean in 6000s\n"), ("failed", "exit code 0, and it counted 17 where it should have run 18: 17/17 types clean"))
        four = TABLE["checks"]["story"]["parts"][:4]
        self.assertEqual([pre_push.judge(TABLE["checks"]["story"], 0, f"\n{said} types clean in 900s\n", four)[0] for said in ("4/4", "3/4", "3/3", "18/18")], ["passed", "failed", "failed", "failed"])
        coloured = "- Tests \x1b[33mKNOWN_FAILING\x1b[0m:   12\n- Tests \x1b[32mPASSED\x1b[0m:          9321\n- Tests \x1b[34mTOTAL\x1b[0m:           9333\n"
        self.assertEqual(self.judge("unit-tests", 0, coloured)[0], "passed")
        self.assertEqual(self.judge("unit-tests", 0, "- Tests \x1b[31mFAILED\x1b[0m:          1    Add TESTS='X'\n" + coloured)[0], "failed")
        self.assertEqual(self.judge("unit-tests", 0, "- Tests \x1b[34mTOTAL\x1b[0m:           0\n")[0], "failed")  # nothing ran

    def test_a_check_that_never_ran(self) -> None:
        self.assertIn("lock-timeout", self.judge("docs", 74, "")[1])
        self.assertIn("timed-out", self.judge("docs", 76, "39 documents checked, 0 missing paths, 0 stale commands\n")[1])


@unittest.skipUnless(shutil.which("git") and Path("/proc/self/stat").exists(), "needs git and /proc")
class Gate(unittest.TestCase):
    """A made-up repository with three made-up checks, the real script and the real hook, and a made-up origin."""

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        self.work, self.origin = self.root / "work", self.root / "origin.git"
        self.env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, "MONOTYPE_LOCKS": str(self.root / "locks"), "GIT_CONFIG_GLOBAL": "/dev/null",
                    "GIT_CONFIG_SYSTEM": "/dev/null"}
        subprocess.run(["git", "init", "-q", "--bare", "-b", "dev", str(self.origin)], check=True, env=self.env)
        subprocess.run(["git", "init", "-q", "-b", "work", str(self.work)], check=True, env=self.env)
        for name in ("pre_push.py", "locks.py", "conf.py"):
            self.write(f"agents/orchestrator/{name}", (HERE.parent / name).read_text())
        self.write("agents/config/resources.yaml", (REPO / "agents/config/resources.yaml").read_text())
        self.write("agents/config/test-routing.yaml", MADE_UP)
        self.write(".githooks/pre-push", (REPO / ".githooks/pre-push").read_text())
        os.chmod(self.work / ".githooks/pre-push", 0o755)
        self.write("tests/say.py", SAY)
        self.write("src/game.c", "int main(void) { return 0; }\n")
        self.write(".gitignore", "__pycache__/\napp/pokeemerald.gba\n")
        self.git("remote", "add", "origin", str(self.origin))
        self.git("config", "core.hooksPath", ".githooks")
        self.first = self.commit("the made-up game")
        self.git("push", "-q", "--no-verify", "origin", "HEAD:dev")  # the made-up dev starts here
        self.git("fetch", "-q", "origin")

    def write(self, path: str, text: str) -> None:
        (self.work / path).parent.mkdir(parents=True, exist_ok=True)
        (self.work / path).write_text(text)

    def git(self, *words: str, ok: bool = True) -> subprocess.CompletedProcess:
        done = subprocess.run(["git", "-C", str(self.work), "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *words],
                              capture_output=True, text=True, env=self.env)
        if ok:
            self.assertEqual(done.returncode, 0, done.stderr)
        return done

    def commit(self, message: str) -> str:
        self.git("add", "-A")
        self.git("commit", "-q", "-m", message)
        return self.git("rev-parse", "HEAD").stdout.strip()

    def tool(self, *words: str, **env: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(self.work / "agents/orchestrator/pre_push.py"), *words], capture_output=True, text=True, env={**self.env, **env}, timeout=120)

    def checked(self, message: str = "the records", *words: str) -> str:
        """Runs the checks, commits their records, and returns that commit."""
        ran = self.tool(*words)
        self.assertEqual(ran.returncode, 0, ran.stdout + ran.stderr)
        return self.commit(message)

    def record(self, commit: str, name: str) -> dict:
        return json.loads((self.work / "agents/results/checks" / commit / f"{name}.json").read_text())

    def push(self, target: str = "HEAD:dev", *more: str) -> subprocess.CompletedProcess:
        return self.git("push", *more, "origin", target, ok=False)

    def on_dev(self) -> str:
        return subprocess.run(["git", "-C", str(self.origin), "rev-parse", "dev"], capture_output=True, text=True, env=self.env).stdout.strip()

    def test_a_checked_change_goes_to_dev_and_an_unchecked_one_does_not(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        refused = self.push()
        self.assertNotEqual(refused.returncode, 0)
        for name in ("lint", "units", "play"):
            self.assertIn(f"no push to refs/heads/dev: {name}: no record for {change[:10]} in the pushed commit (a check without a record has not passed)", refused.stderr)
        self.assertEqual(self.on_dev(), self.first)
        listed = self.tool("--list")
        self.assertIn("3 of 3 checks for the change from origin/dev to HEAD. The hook is installed in this checkout", listed.stdout)
        ran = self.tool()
        self.assertEqual((ran.returncode, ran.stdout.splitlines()[-1][:42]), (0, f"3 of 3 checks passed for {change[:10]}. The reco"[:42]), ran.stdout + ran.stderr)
        self.assertEqual({k: self.record(change, "play")[k] for k in ("check", "commit", "state", "exit_code", "tree_clean", "command", "last_lines", "rom_sha1")},
                         {"check": "play", "commit": change, "state": "passed", "exit_code": 0, "tree_clean": True, "command": ["python3", "tests/say.py", "play"],
                          "last_lines": ["3/3 passed"], "rom_sha1": "no ROM built"})
        self.assertNotEqual(self.push().returncode, 0)  # the records exist on disk and are not in the pushed commit
        records = self.commit("the checks' records")
        pushed = self.push()
        self.assertEqual(pushed.returncode, 0, pushed.stderr)
        self.assertEqual(self.on_dev(), records)

    def test_a_checkout_without_the_hook_says_so_in_its_last_line(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        self.commit("a change to the game")
        installed = self.tool()
        self.assertEqual(installed.returncode, 0, installed.stdout + installed.stderr)
        self.assertNotIn("NOT installed", installed.stdout + installed.stderr)
        self.assertNotIn("NOT installed", self.tool("--list").stdout)
        self.git("config", "--unset", "core.hooksPath")
        passed = self.tool()
        self.assertEqual((passed.returncode, passed.stdout.splitlines()[-1]), (0, pre_push.NO_HOOK), passed.stdout + passed.stderr)
        self.assertIn(pre_push.INSTALL, pre_push.NO_HOOK)
        listed = self.tool("--list")
        self.assertEqual(listed.returncode, 0)
        self.assertIn(f"The hook is NOT installed in this checkout ({pre_push.INSTALL}).", listed.stdout.splitlines()[-1])
        self.write("src/units.says", "FAULT\n")
        self.commit("a change that fails a check")
        failed = self.tool()
        self.assertEqual((failed.returncode, failed.stdout.splitlines()[-1]), (1, pre_push.NO_HOOK), failed.stdout + failed.stderr)
        self.write("src/game.c", "not committed\n")
        refused = subprocess.run([sys.executable, str(self.work / "agents/orchestrator/pre_push.py")], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                 text=True, env=self.env, timeout=120)
        self.assertEqual((refused.returncode, refused.stdout.splitlines()[-1]), (2, pre_push.NO_HOOK), refused.stdout)
        self.assertIn("refused: commit first", refused.stdout)

    def heard(self, *words: str, cwd: str = ".", **env: str) -> tuple[int, str]:
        """The tool run from a folder of the made-up checkout: its exit code and both streams as one."""
        done = subprocess.run([sys.executable, str(self.work / "agents/orchestrator/pre_push.py"), *words], cwd=self.work / cwd, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, env={**self.env, **env}, timeout=120)
        return done.returncode, done.stdout

    def test_without_git_no_way_out_changes_its_exit_code(self) -> None:
        (self.root / "no-git").mkdir()
        word = ["--by", "owner", "--why", "made up"]
        for words, code, said in (([], 2, "refused: "), (["--only", "units"], 2, "refused: "), (["--list"], 2, "refused: "), (["--skip", "units", *word], 2, "refused: "),
                                  (["--approve", "gate", *word], 2, "refused: "), (["--gate", self.first, self.first], 1, "no push to refs/heads/dev: ")):
            with self.subTest(words=words):
                exit_code, output = self.heard(*words, PATH=str(self.root / "no-git"))  # as before the line about the hook
                person = "--gate" not in words  # --gate is what the hook asks: it says nothing about the hook
                self.assertEqual((exit_code, output.splitlines()[-1] == pre_push.NO_HOOK, output.count("NOT installed")), (code, person, int(person)), output)
                self.assertIn(said, output)
                self.assertNotIn("Traceback", output)

    def test_every_spelling_of_this_checkouts_hooks_folder_reads_as_installed(self) -> None:
        hooks = self.work / ".githooks"
        os.symlink(hooks, self.root / "link")
        for value in (".githooks", ".githooks/", "./.githooks", str(hooks), f"{hooks}/", str(self.root / "link"), "~/work/.githooks"):
            self.git("config", "core.hooksPath", value)
            for cwd in (".", "src"):  # git reads a relative setting from the checkout's root, wherever the run starts
                with self.subTest(value=value, cwd=cwd):
                    code, output = self.heard("--list", cwd=cwd, HOME=str(self.root))
                    self.assertEqual(code, 0, output)
                    self.assertIn(f"The hook is installed in this checkout ({pre_push.INSTALL}).", output.splitlines()[-1])
                    self.assertNotIn("NOT installed", output)

    def test_any_other_hooks_folder_reads_as_not_installed(self) -> None:
        shutil.copytree(self.work / ".githooks", self.root / "elsewhere/.githooks")  # a copy of the hook
        subprocess.run(["git", "clone", "-q", str(self.origin), str(self.root / "other")], check=True, capture_output=True, env=self.env)
        self.assertTrue((self.root / "other/.githooks/pre-push").is_file())
        for value in (str(self.root / "elsewhere/.githooks"), str(self.root / "other/.githooks"), "../other/.githooks", str(self.root / "nowhere/.githooks"),
                      ".githooks-nowhere", "nowhere/../.githooks", "", "not-utf-8-\udcff"):
            self.git("config", "core.hooksPath", value)
            with self.subTest(value=value):
                code, output = self.heard("--list")
                self.assertEqual(code, 0, output)
                self.assertIn(f"The hook is NOT installed in this checkout ({pre_push.INSTALL}).", output.splitlines()[-1])
                self.assertEqual(output.count("NOT installed"), 1, output)  # --list's own line says it, and no second one

    def test_every_way_out_ends_with_the_line_about_a_missing_hook(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        self.commit("a change to the game")
        self.checked()
        word = ["--by", "owner", "--why", "made up"]
        ways = ((["--list", "--base", "nonsense"], 2), (["--base", "nonsense"], 2), (["--skip", ""], 2), (["--part", "1/2"], 2),
                (["--skip", "units", "--by", "nobody", "--why", "made up"], 2), (["--approve", "gate", *word], 2), (["--skip", "units", *word], 0))
        self.git("config", "--unset", "core.hooksPath")
        for words, code in ways:
            with self.subTest(words=words):
                exit_code, output = self.heard(*words)
                self.assertEqual((exit_code, output.splitlines()[-1]), (code, pre_push.NO_HOOK), output)
                self.assertEqual(output.count("NOT installed"), 1, output)
        self.write("agents/config/test-routing.yaml", MADE_UP.replace("checks: [units, play]", "checks: [nowhere]"))  # a table that is not whole
        exit_code, output = self.heard("--list")
        self.assertEqual((exit_code, output.splitlines()[-1]), (2, pre_push.NO_HOOK), output)
        self.assertIn("refused: agents/config/test-routing.yaml routes to checks it does not define: nowhere", output)
        self.git("config", "core.hooksPath", ".githooks")
        self.assertNotIn("NOT installed", self.heard("--list")[1])

    def test_the_gate_the_hook_asks_says_nothing_about_the_hook(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        records = self.checked()
        subprocess.run(["git", "clone", "-q", str(self.origin), str(self.root / "other")], check=True, capture_output=True, env=self.env)
        (self.root / "no-git").mkdir()
        ways = ((["--gate", self.first, records], 0, ""), (["--gate", self.first, change], 1, "no push to refs/heads/dev: "),
                (["--gate", records, self.first], 1, "no push to refs/heads/dev: "), (["--gate", self.first, records, "--part", "1/2"], 2, "refused: "),
                (["--gate", self.first], 2, "usage: "))
        said: dict[int, set] = {}
        for value in (None, ".githooks", str(self.root / "other/.githooks")):
            self.git("config", *(["--unset", "core.hooksPath"] if value is None else ["core.hooksPath", value]))
            for at, (words, code, starts) in enumerate(ways):
                with self.subTest(value=value, words=words):
                    done = self.tool(*words)
                    self.assertEqual((done.returncode, done.stdout, done.stderr[:len(starts)], bool(done.stderr)), (code, "", starts, bool(starts)), done.stderr)
                    self.assertNotIn("NOT installed", done.stderr)
                    said.setdefault(at, set()).add(done.stderr)
        self.assertEqual({len(errors) for errors in said.values()}, {1})  # the setting changes no byte of what --gate says
        done = self.tool("--gate", self.first, self.first, PATH=str(self.root / "no-git"))
        self.assertEqual((done.returncode, done.stdout, done.stderr.count("\n")), (1, "", 1), done.stderr)

    def test_a_line_about_the_hook_that_cannot_be_written_changes_no_exit_code(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        self.commit("a change to the game")
        records = self.checked()
        script = [sys.executable, str(self.work / "agents/orchestrator/pre_push.py")]

        def ended(stdout: str, unbuffered: str, *words: str) -> tuple[int, str]:
            read, write = os.pipe()
            os.close(read)  # nothing reads this pipe: a write to it fails
            full = os.open("/dev/full", os.O_WRONLY)  # a write to it fails as on a full disk
            command = ["sh", "-c", 'exec "$@" >&-', "sh", *script, *words] if stdout == "closed" else [*script, *words]
            done = subprocess.run(command, stdout={"full": full, "pipe": write, "closed": None}[stdout], stderr=subprocess.PIPE, text=True,
                                  env={**self.env, "PYTHONUNBUFFERED": unbuffered}, timeout=120)
            os.close(write)
            os.close(full)
            return done.returncode, done.stderr

        ways = ((["--base", "nonsense"], 2), (["--list", "--base", "nonsense"], 2), ([], None), (["--skip", "units", "--by", "owner", "--why", "made up"], None),
                (["--gate", self.first, records], 0))
        for stdout, unbuffered, (words, code) in itertools.product(("full", "pipe", "closed"), ("", "1"), ways):  # "": buffered, as the hook runs it
            with self.subTest(stdout=stdout, unbuffered=unbuffered, words=words):
                self.git("config", "core.hooksPath", ".githooks")
                without = ended(stdout, unbuffered, *words)[0]  # the hook installed: no line
                self.git("config", "--unset", "core.hooksPath")
                exit_code, errors = ended(stdout, unbuffered, *words)
                self.assertEqual(exit_code, without, errors)
                self.assertNotIn("Traceback", errors)
                if code is not None:  # these ways out write nothing else to standard output
                    self.assertEqual((exit_code, "Exception ignored" in errors), (code, False), errors)

    def test_a_failed_check_stops_the_run_and_the_push(self) -> None:
        self.write("src/units.says", "units ok\nFAULT: but one thing\n")  # units still prints its pass line; lint prints its own
        self.write("src/lint.says", "lint: 0 faults\nFAULT: a line no passing run prints\n")
        change = self.commit("a change that lint faults, with exit code 0")
        ran = self.tool()
        self.assertEqual(ran.returncode, 1)
        self.assertIn("lint: failed in", ran.stdout)
        self.assertIn("exit code 0, and its output has a line no passing run prints: FAULT: a line no passing run prints", ran.stdout)
        self.assertIn("units: not run (a check of the tier quick failed); no record", ran.stdout)
        self.assertEqual(sorted(p.name for p in (self.work / "agents/results/checks" / change).iterdir()), ["lint.json"])
        self.commit("the records")
        refused = self.push()
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("lint: failed: exit code 0, and its output has a line no passing run prints", refused.stderr)
        self.assertIn(f"units: no record for {change[:10]}", refused.stderr)
        self.assertEqual(self.on_dev(), self.first)

    def test_exit_codes_counts_and_a_missing_pass_line(self) -> None:
        for says, code, why in (("3/3 passed", "4", "exit code 4"), ("2/3 passed", "0", "not everything passed: 2/3 passed"), ("played fine", "0", "its output has no line like")):
            self.write("src/play.says", says + "\n")
            self.write("src/play.code", code)
            change = self.commit(f"play says {says} with code {code}")
            with self.subTest(says=says, code=code):
                self.assertEqual(self.tool().returncode, 1)
                self.assertEqual((self.record(change, "play")["state"], self.record(change, "lint")["state"]), ("failed", "passed"))
                self.assertIn(why, self.record(change, "play")["why"])

    def test_records_are_for_one_commit(self) -> None:
        self.write("docs/a.md", "one\n")
        first = self.commit("a document")
        self.assertEqual(self.tool().returncode, 0)
        self.commit("the records")
        self.write("src/game.c", "int main(void) { return 2; }\n")
        second = self.commit("and then the game changed")
        refused = self.push()
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn(f"lint: no record for {second[:10]}", refused.stderr)  # the records of the commit before do not count for this one
        self.assertNotIn(first[:10], refused.stderr)
        self.write("src/game.c", "int main(void) { return 3; }\n")
        dirty = self.tool()
        self.assertEqual((dirty.returncode, dirty.stderr), (2, "refused: commit first: a record is for a commit, and this tree has changes (src/game.c)\n"))

    def test_a_record_by_hand_must_at_least_say_the_right_things(self) -> None:
        self.write("docs/a.md", "one\n")
        change = self.commit("a document")
        good = {"check": "lint", "commit": change, "state": "passed", "tree_clean": True, "command": ["python3", "tests/say.py", "lint"], "kind": "script-check",
                "exit_code": 0, "last_lines": ["lint: 0 faults"]}
        for record, why in (({**good, "commit": "1" * 40}, "its record is for another commit or another check"),
                            ({**good, "check": "units"}, "its record is for another commit or another check"),
                            ({**good, "tree_clean": False}, "it ran on a tree with changes that were not committed"),
                            ({k: v for k, v in good.items() if k != "tree_clean"}, "it ran on a tree with changes"),
                            ({**good, "exit_code": 1}, "its record says passed with exit code 1"),
                            ({**good, "exit_code": False}, "its record says passed with exit code False"),
                            ({k: v for k, v in good.items() if k != "exit_code"}, "its record says passed with exit code None"),
                            ({**good, "command": ["true"]}, "its record is of another command than the table defines for it"),
                            ({**good, "kind": "build"}, "its record is of another command than the table defines for it"),
                            ({**good, "last_lines": ["lint: 0 faults", "FAULT: one"]}, "the lines it holds do not: exit code 0, and its output has a line no passing run prints: FAULT: one"),
                            ({**good, "last_lines": ["all fine"]}, "the lines it holds do not: exit code 0, and its output does not have the line a passing run prints"),
                            ({**good, "last_lines": "lint: 0 faults"}, "the lines it holds do not"),
                            ({k: v for k, v in good.items() if k != "last_lines"}, "the lines it holds do not"),
                            *(({**good, key: value}, f"lint: its record says passed, and the lines it holds do not read: `{key}` is not a list\n")
                              for key in ("judged_on", "last_lines") for value in (5, True, None)),
                            ({"check": "lint", "commit": change, "state": "skipped", "by": "orchestrator", "why": "no time"}, "left out without the name of a second party (owner, qa-release)"),
                            ({"check": "lint", "commit": change, "state": "skipped", "by": "owner", "why": " "}, "left out without the name of a second party"),
                            ("[1, 2]", "its record cannot be read"), ("not json", "its record cannot be read")):
            self.write(f"agents/results/checks/{change}/lint.json", record if isinstance(record, str) else json.dumps(record))
            tip = self.commit("a record")
            gate = self.tool("--gate", self.first, tip, "--ref", "refs/heads/dev")
            with self.subTest(why=why):
                self.assertEqual(gate.returncode, 1)
                self.assertIn(why, gate.stderr)
        self.write(f"agents/results/checks/{change}/lint.json", json.dumps({**good, "judged_on": ["lint: 0 faults"], "last_lines": ["and twenty lines after it"]}))
        tip = self.commit("a record whose pass line stands above the lines kept")
        self.assertEqual(self.tool("--gate", self.first, tip, "--ref", "refs/heads/dev").returncode, 0)

    def test_a_record_that_is_not_utf_8_is_a_reason_of_the_gate_and_no_traceback(self) -> None:
        self.write("docs/a.md", "one\n")
        change = self.commit("a document")
        self.assertEqual(self.tool().returncode, 0)
        where = f"agents/results/checks/{change}/lint.json"
        (self.work / where).write_bytes(b"\x00\xff\xfe\x01")
        tip = self.commit("a record that is not text")
        gate = self.tool("--gate", self.first, tip, "--ref", "refs/heads/dev")
        self.assertEqual((gate.returncode, gate.stderr), (1, f"no push to refs/heads/dev: lint: its record cannot be read: {where} is not UTF-8 text\n"))

    def test_a_push_is_not_judged_by_its_own_table_alone(self) -> None:
        """What got past the first version: a commit that empties the table, takes a check out, redefines one, or names its own second party."""
        easier = MADE_UP.replace("always: [lint]", "always: []").replace("checks: [units, play]", "checks: []").replace("    checks: [units]\n", "    checks: []\n")
        self.write("agents/config/test-routing.yaml", easier)
        self.write("src/game.c", "int broken(void) {\n")
        change = self.commit("a broken game, and a table that asks for nothing")
        refused = self.push()
        self.assertNotEqual(refused.returncode, 0)
        for name in ("lint", "units", "play"):
            self.assertIn(f"{name}: no record for {change[:10]}", refused.stderr)
        listed = self.tool("--list")
        self.assertIn("3 of 3 checks", listed.stdout)
        self.assertIn("the push changes the table of checks: every check, each as the branch's table has it", listed.stdout)
        self.assertEqual(self.push().returncode, 1)
        self.checked()  # with the three checks run as the branch's table defines them, the easier table may go in
        self.assertEqual(self.push().returncode, 0, "the checks ran and passed")
        self.git("fetch", "-q", "origin")
        self.write("src/game.c", "int main(void) { return 5; }\n")
        after = self.commit("the next change is judged by the easier table: it is the branch's own now")
        self.assertEqual(self.tool("--gate", self.on_dev(), after, "--ref", "refs/heads/dev").returncode, 0)

    def test_a_check_taken_out_or_redefined_needs_a_second_partys_word(self) -> None:
        without = MADE_UP.replace("""  play:
    tier: play
    kind: script-check
    command: [python3, tests/say.py, play]
    pass: "[0-9]+/[0-9]+ passed"
    equal: "([0-9]+)/([0-9]+) passed"
""", "").replace("checks: [units, play]", "checks: [units]")
        self.assertNotEqual(without, MADE_UP)
        for name, table, said in (("taken out", without, "play: no record for"),
                                  ("redefined", MADE_UP.replace("command: [python3, tests/say.py, units]", "command: [python3, tests/say.py, lint]").replace('pass: "^units ok$"', 'pass: "^lint: 0 faults$"'),
                                   "units: this push takes it out of the table or changes what it runs, and the branch's table asks for it"),
                                  ("judged otherwise", MADE_UP.replace('equal: "([0-9]+)/([0-9]+) passed"\n', ""), "play: this push takes it out of the table or changes what it runs"),
                                  ("judged without its fault line", MADE_UP.replace('    fail: "FAULT"\n', ""), "lint: this push takes it out of the table or changes what it runs")):
            with self.subTest(name=name):
                self.git("reset", "-q", "--hard", self.first)
                self.write("agents/config/test-routing.yaml", table)
                self.write("src/game.c", f"int main(void) {{ return 1; }} // {name}\n")
                self.commit(f"the game, and a check {name}")
                self.tool()
                self.commit("the records")
                refused = self.push()
                self.assertNotEqual(refused.returncode, 0)
                self.assertIn(said, refused.stderr)
                check = said.split(":")[0]
                self.assertEqual(self.tool("--skip", check, "--by", "orchestrator", "--why", "mine").returncode, 2)
                left_out = self.tool("--skip", check, "--by", "qa-release", "--why", f"the check is {name} on purpose; read by QA")
                self.assertEqual(left_out.returncode, 0, left_out.stderr)
                self.commit("QA's word")
                self.assertEqual(self.tool("--gate", self.first, "HEAD", "--ref", "refs/heads/dev").returncode, 0)

    def test_a_table_is_not_weakened_in_one_push_for_the_next(self) -> None:
        """What got past the third version: a push of the table alone, whose own paths need neither `play` nor the
        rule it changes, redefined the check or dropped the rule; the push after it was judged by the weaker table."""
        for name, table, refused_for in (("a check redefined", MADE_UP.replace("command: [python3, tests/say.py, play]", "command: [python3, tests/say.py, units]").replace(
                                              'pass: "[0-9]+/[0-9]+ passed"\n    equal: "([0-9]+)/([0-9]+) passed"\n', 'pass: "^units ok$"\n'), "play: this push takes it out of the table or changes what it runs"),
                                         ("a rule dropped", MADE_UP.replace("checks: [units, play]", "checks: []"), ""),
                                         ("a second party added", MADE_UP.replace("second_parties: [owner, qa-release]", "second_parties: [owner, qa-release, orchestrator]"), ""),
                                         ("master opened", MADE_UP.replace("pushes_allowed: false", "pushes_allowed: true"), "")):
            with self.subTest(name=name):
                self.git("reset", "-q", "--hard", self.first)
                self.write("agents/config/test-routing.yaml", table)
                self.commit(f"the table alone: {name}")
                listed = self.tool("--list").stdout
                self.assertIn("3 of 3 checks", listed)
                self.assertEqual(listed.count("the push changes the table of checks: every check, each as the branch's table has it"), 3)
                self.assertEqual(self.tool("--only", "lint").returncode, 0)
                self.assertEqual(self.tool("--only", "units").returncode, 0)
                self.commit("the records of the two checks the table's own path needs")
                gate = lambda: self.tool("--gate", self.first, "HEAD", "--ref", "refs/heads/dev")  # noqa: E731  (judged, not pushed: dev stays where it is)
                self.assertEqual(gate().stderr.count("no record for"), 1)  # play: asked for although no rule names it for the table's path
                self.tool()
                self.commit("the records")
                judged = gate()
                self.assertEqual((judged.returncode != 0, refused_for in judged.stderr), (bool(refused_for), True), judged.stderr)
        self.git("reset", "-q", "--hard", self.first)  # a check the push adds needs no second party: it runs and passes like the others
        self.write("agents/config/test-routing.yaml", MADE_UP.replace("  units:\n    tier: build", '  extra:\n    tier: quick\n    kind: script-check\n    command: [python3, tests/say.py, lint]\n'
                                                                      '    pass: "^lint: 0 faults$"\n  units:\n    tier: build').replace("always: [lint]", "always: [lint, extra]"))
        self.commit("the table with one check more")
        ran = self.tool()
        self.assertIn("4 of 4 checks passed", ran.stdout, ran.stderr)
        self.commit("the records")
        judged = gate()
        self.assertEqual((judged.returncode, judged.stderr), (0, ""))
        self.git("reset", "-q", "--hard", self.first)
        self.write("agents/config/test-routing.yaml", MADE_UP + "# a comment changes no check\n")
        self.commit("the table's comments alone")
        self.assertIn("2 of 3 checks", self.tool("--list").stdout)  # lint for every change, units for a file under agents/; not play

    def test_a_push_does_not_name_its_own_second_party(self) -> None:
        self.write("agents/config/test-routing.yaml", MADE_UP.replace("second_parties: [owner, qa-release]", "second_parties: [owner, qa-release, orchestrator]"))
        self.write("src/play.code", "1")
        change = self.commit("a failing check, and the builder as a second party")
        self.assertEqual(self.tool().returncode, 1)
        self.assertEqual(self.tool("--skip", "play", "--by", "orchestrator", "--why", "I say so").returncode, 2)
        self.write(f"agents/results/checks/{change}/play.json", json.dumps({"check": "play", "commit": change, "state": "skipped", "by": "orchestrator", "why": "I say so"}))
        self.commit("the records, one written by hand")
        refused = self.push()
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("play: left out without the name of a second party (owner, qa-release) and a reason", refused.stderr)

    def test_a_branch_without_a_table_gets_every_check(self) -> None:
        self.write("docs/a.md", "one\n")
        self.commit("a document")
        self.checked()  # for the made-up dev: lint alone
        gate = self.tool("--gate", "0" * 40, "HEAD", "--ref", "refs/heads/dev")  # a branch that is new on the remote
        self.assertEqual(gate.returncode, 1)
        for name in ("units", "play"):
            self.assertIn(f"{name}: no record for", gate.stderr)
        self.assertEqual(self.tool("--gate", "1" * 40, "HEAD", "--ref", "refs/heads/dev").returncode, 1)  # a start this checkout does not know
        self.git("update-ref", "-d", "refs/remotes/origin/dev")  # and no --base: the start is not known
        self.assertIn("the branch holds no table of its own yet: every check", self.tool("--list").stdout)

    def test_master_takes_only_what_dev_already_holds(self) -> None:
        self.write("agents/config/test-routing.yaml", MADE_UP.replace("pushes_allowed: false", "pushes_allowed: true"))
        self.write("src/game.c", "int main(void) { return 1; }\n")
        self.commit("a change that opens master for itself")
        self.git("update-ref", "-d", "refs/remotes/origin/dev")  # the start is not known: every check, as master has no table
        tip = self.checked("the records")
        self.git("fetch", "-q", "origin")
        refused = self.push("HEAD:master")
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("master takes only what the remote's dev already holds (as this checkout last saw it): push to dev first, in a push of its own", refused.stderr)
        both = self.git("push", "origin", "HEAD:dev", "HEAD:master", ok=False)  # in one push: dev is not there yet when master is asked
        self.assertNotEqual(both.returncode, 0)
        self.assertEqual(self.on_dev(), self.first)
        self.assertEqual(self.tool("--gate", "0" * 40, tip, "--ref", "refs/heads/master").returncode, 1)  # asked without the remote's name
        self.assertEqual(self.push().returncode, 0)
        opened = self.push("HEAD:master")
        self.assertEqual(opened.returncode, 0, opened.stderr)
        self.write("src/game.c", "int main(void) { return 2; }\n")
        self.commit("the next change")
        self.checked("its records", "--base", "origin/master")
        self.assertNotEqual(self.push("HEAD:master").returncode, 0)  # checked, and not in dev

    def test_what_plays_the_rom_counts_only_with_the_rom_that_was_built(self) -> None:
        self.write("agents/config/test-routing.yaml", WITH_ROM)
        self.commit("a table with a build and a check that plays the ROM")
        self.checked()
        self.assertEqual(self.push("HEAD:dev", "--no-verify").returncode, 0)  # the set-up: this table is the branch's from here on
        self.git("fetch", "-q", "origin")
        self.write("src/game.c", "int main(void) { return 1; }\n")
        self.write("src/play.code", "1")
        change = self.commit("a change to the game; its play check fails")
        ran = self.tool()
        self.assertEqual(ran.returncode, 1)
        self.assertEqual([line.split(":")[0] for line in ran.stdout.splitlines()[:5]], ["lint", "build", "units", "play", "rom-play"])  # the build before what plays;
        self.assertEqual(self.record(change, "rom-play")["state"], "passed")                                                         # a later check of the failed tier still runs
        rom = hashlib.sha1(b"rom").hexdigest()
        self.assertEqual((self.record(change, "build")["rom_sha1"], self.record(change, "rom-play")["rom_sha1"], self.record(change, "lint")["judged_on"]), (rom, rom, ["lint: 0 faults"]))
        (self.work / "app/pokeemerald.gba").write_text("another ROM, from somewhere")
        again = self.tool("--only", "rom-play")
        self.assertEqual((again.returncode, again.stderr.strip()), (2, "refused: rom-play plays the ROM: run the build for this commit first (--only build); its record must name the ROM that is here now"))
        self.assertEqual(self.tool("--only", "nothing").returncode, 2)
        self.assertEqual(self.tool("--only", "build").returncode, 0)  # builds it again: the ROM is the commit's
        self.assertEqual(self.tool("--only", "rom-play").returncode, 0)
        self.assertEqual(self.tool("--skip", "play", "--by", "owner", "--why", "the owner looked at it").returncode, 0)
        path = self.work / "agents/results/checks" / change / "rom-play.json"
        honest = path.read_text()
        path.write_text(honest.replace(rom, hashlib.sha1(b"another").hexdigest()))
        self.commit("the records, with a play record of another ROM")
        refused = self.push()
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn(f"rom-play: it played a ROM ({hashlib.sha1(b'another').hexdigest()[:10]}) that the build's record for this commit does not name ({rom[:10]})", refused.stderr)
        path.write_text(honest)
        self.commit("the record as it was written")
        self.assertEqual(self.push().returncode, 0)

    def parted_dev(self, table: str = PARTED) -> str:
        """The made-up dev with a check that has parts, and on top of it a change that needs the check."""
        self.write("agents/config/test-routing.yaml", table)
        self.base = self.commit("a table with a long check")
        self.git("push", "-q", "--no-verify", "origin", "HEAD:dev")
        self.git("fetch", "-q", "origin")
        self.write("src/game.c", "int main(void) { return 1; }\n")
        return self.commit("a change to the game")

    def parts(self, n: int) -> None:
        for k in range(1, n + 1):
            ran = self.tool("--only", "long", "--part", f"{k}/{n}")
            self.assertEqual(ran.returncode, 0, ran.stdout + ran.stderr)

    def refusals(self, message: str) -> list[str]:
        self.commit(message)
        judged = self.tool("--gate", self.base, "HEAD", "--ref", "refs/heads/dev")
        lines = [line.removeprefix("no push to refs/heads/dev: ") for line in judged.stderr.splitlines()]
        self.assertEqual(judged.returncode, 1 if lines else 0)
        return lines

    def test_committed_parts_are_not_written_over_and_a_full_set_is_not_run_again(self) -> None:
        change = self.parted_dev()
        self.assertEqual(self.tool("--without", "long").returncode, 0)
        self.assertEqual(self.tool("--only", "long", "--part", "1/2").returncode, 0)
        self.assertEqual(self.tool("--only", "long", "--part", "2/2", SAY_LONG_CODE="1").returncode, 1)
        self.commit("one part passed, one failed")
        folder = self.work / "agents/results/checks" / change
        kept = {file.name: file.read_bytes() for file in folder.iterdir()}
        again = self.tool("--only", "long", "--part", "1/2")
        self.assertIn(f"long part 1/2: not run: the branch holds its passing record for {change[:10]}", again.stdout, again.stderr)
        self.parts(2)
        self.assertEqual({name: (folder / name).read_bytes() for name in kept}, kept)
        self.assertEqual(self.record(change, "long.part-2-of-2.run-2")["state"], "passed")
        self.assertEqual(self.refusals("the second try of part 2"), [])
        whole = self.tool()
        self.assertIn(f"long: not run: the branch holds its passing record for {change[:10]}", whole.stdout, whole.stderr)
        self.assertFalse((folder / "long.json").exists())

    def test_a_full_set_of_parts_goes_to_dev(self) -> None:
        change = self.parted_dev()
        without = self.tool("--without", "long")
        self.assertEqual(without.returncode, 0, without.stdout + without.stderr)
        self.assertEqual([line.split(":")[0] for line in without.stdout.splitlines()[:3]], ["lint", "build", "units"])
        self.assertIn("3 of 3 checks passed", without.stdout)
        self.assertEqual(without.stdout.splitlines()[-1], f"long: not run; its parts are still to come: python3 agents/orchestrator/pre_push.py --base {self.base} --only long --part K/N, "
                         "for each K from 1 to one N (at most 5).")
        self.assertNotIn("does not name the same parts", without.stdout)
        folder = self.work / "agents/results/checks" / change
        self.assertEqual(sorted(path.name for path in folder.iterdir()), ["build.json", "lint.json", "units.json"])
        self.assertEqual(self.refusals("no part yet"), [f"long: no record for {change[:10]} in the pushed commit (a check without a record has not passed)"])
        self.parts(2)
        self.assertEqual({key: self.record(change, "long.part-2-of-2")[key] for key in ("check", "commit", "state", "command", "part", "rom_sha1", "last_lines")},
                         {"check": "long", "commit": change, "state": "passed", "command": ["python3", "tests/say.py", "long", "TWO", "FOUR"], "part": {"k": 2, "n": 2, "words": ["TWO", "FOUR"]},
                          "rom_sha1": hashlib.sha1(b"rom").hexdigest(), "last_lines": ["2/2 clean"]})
        self.assertFalse((folder / "long.json").exists())
        self.commit("the parts")
        pushed = self.push()
        self.assertEqual(pushed.returncode, 0, pushed.stderr)

    def test_a_set_of_parts_that_does_not_fit_together(self) -> None:
        change = self.parted_dev()
        self.assertEqual(self.tool("--without", "long").returncode, 0)
        self.parts(2)
        self.assertEqual(self.refusals("a full set"), [])
        folder = self.work / "agents/results/checks" / change
        path = folder / "long.part-1-of-2.json"
        honest = path.read_text()
        good = json.loads(honest)
        run, share = ["python3", "tests/say.py", "long"], ["ONE", "THREE", "FIVE"]
        self.assertEqual((good["command"], good["part"]["words"]), ([*run, *share], share))
        another = "long: part 1/2: its record is of another command than the table defines for it"
        for record, why in (({**good, "command": [*run, "--scenes", "m", *share]}, another), ({**good, "command": [*run, "ONE", "THREE"]}, another), ({**good, "command": run}, another),
                            ({**good, "command": [*run, *share, "TWO"]}, another), ({**good, "command": [*run, "THREE", "ONE", "FIVE"]}, another),
                            ({**good, "part": {"k": 1, "n": 2, "words": ["ONE", "TWO"]}}, "long: part 1/2: its record is of another part or of other words than its share (ONE THREE FIVE)"),
                            (json.loads((folder / "long.part-2-of-2.json").read_text()), "long: part 1/2: its record is of another part or of other words"),  # part 2 twice
                            ({k: v for k, v in good.items() if k != "part"}, "long: part 1/2: its record is of another part or of other words"),
                            ({**good, "commit": self.base}, "long: part 1/2: its record is for another commit or another check"),
                            ({**good, "check": "play"}, "long: part 1/2: its record is for another commit or another check"),
                            ({**good, "exit_code": 1}, "long: part 1/2: its record says passed with exit code 1"),
                            ({**good, "tree_clean": False}, "long: part 1/2: it ran on a tree with changes"),
                            ({**good, "state": "failed", "why": "exit code 1"}, "long: part 1/2: failed: exit code 1"),
                            ({**good, "state": "skipped", "by": "owner", "why": "no time"}, "long: part 1/2: a part is not left out by itself"),
                            ({**good, "judged_on": ["2/3 clean"], "last_lines": []}, "long: part 1/2: its record says passed, and the lines it holds do not: exit code 0, and not everything passed"),
                            ({**good, "judged_on": ["2/2 clean"], "last_lines": []}, "it counted 2 where it should have run 3"),
                            ({**good, "rom_sha1": "a" * 40}, "long: part 1/2: it played a ROM (aaaaaaaaaa) that the build's record for this commit does not name"),
                            *(({**good, key: 5}, f"long: part 1/2: its record says passed, and the lines it holds do not read: `{key}` is not a list") for key in ("judged_on", "last_lines")),
                            ("[1, 2]", "long: part 1/2: its record cannot be read")):
            path.write_text(record if isinstance(record, str) else json.dumps(record))
            with self.subTest(why=why):
                refused = self.refusals("a part that does not fit")
                self.assertEqual(len(refused), 1, refused)
                self.assertIn(why, refused[0])
        path.unlink()
        self.assertEqual(self.refusals("a part missing"), [f"long: part 1/2: no record for {change[:10]} in the pushed commit (a check without a record has not passed)"])
        path.write_text(honest)
        for name, why in (("long.part-1-of-3", "long: its part records are of more than one N (2, 3) and make no set: keep those of one N"),
                          ("long.part-01-of-2", "long: long.part-01-of-2: no part of its 5 words has this name"), ("long.part-3-of-2", "long: long.part-3-of-2: no part of its 5 words has this name"),
                          ("long.part-0-of-2", "long: long.part-0-of-2: no part"), ("long.part-1-of-6", "long: long.part-1-of-6: no part"), ("long.part-1", "long: long.part-1: no part")):
            (folder / f"{name}.json").write_text(honest)
            with self.subTest(name=name):
                refused = self.refusals("a file too many")
                self.assertEqual(len(refused), 1, refused)
                self.assertTrue(refused[0].startswith(why), refused)
            (folder / f"{name}.json").unlink()
        self.assertEqual(self.refusals("the full set again"), [])
        for whole, why in (({**good, "command": run, "state": "failed", "why": "exit code 1"}, ["long: failed: exit code 1"]), ("not json", ["long: its record cannot be read"]),
                           (good, ["long: its record is of another command than the table defines for it"]),  # a part's record under the whole check's name
                           ({**good, "command": run, "judged_on": ["4/4 clean"], "last_lines": []},
                            ["long: its record says passed, and the lines it holds do not: exit code 0, and it counted 4 where it should have run 5: 4/4 clean"])):
            (folder / "long.json").write_text(whole if isinstance(whole, str) else json.dumps(whole))
            with self.subTest(whole=why):  # the whole record alone is judged, beside a full set
                self.assertEqual(self.refusals("a whole record beside the set"), why)
        path.unlink()
        self.assertEqual(self.tool("--only", "long").returncode, 0)  # and a whole one that passed needs no set
        self.assertEqual(self.record(change, "long")["command"], run)
        self.assertEqual(self.refusals("the whole check, beside half a set"), [])

    def test_the_last_part_of_a_set_is_asked_for(self) -> None:
        change = self.parted_dev()
        self.assertEqual(self.tool("--without", "long").returncode, 0)
        folder = self.work / "agents/results/checks" / change
        for n in (2, 3, 5):
            with self.subTest(n=n):
                for old in folder.glob("long.part-*.json"):
                    old.unlink()
                self.parts(n)
                self.assertEqual(self.refusals(f"a full set of {n}"), [])
                (folder / f"long.part-{n}-of-{n}.json").unlink()
                self.assertEqual(self.refusals(f"a set of {n} without its last part"),
                                 [f"long: part {n}/{n}: no record for {change[:10]} in the pushed commit (a check without a record has not passed)"])

    def test_the_push_that_names_the_parts_needs_the_whole_check(self) -> None:
        self.parted_dev(ONE_PIECE)
        for name, table in (("added", PARTED), ("in another order", PARTED.replace("ONE, TWO", "TWO, ONE")), ("another word", PARTED.replace("FIVE", "SIX"))):
            with self.subTest(parts=name):
                self.git("reset", "-q", "--hard", self.base)
                self.write("agents/config/test-routing.yaml", table)
                change = self.commit(f"the table's parts: {name}")
                without = self.tool("--without", "long")
                self.assertEqual(without.returncode, 0, without.stderr)
                self.assertIn("long: the branch's own table does not name the same parts yet, so part records do not count for this push: it needs the whole check once (--only long).", without.stdout)
                self.parts(2)
                self.assertEqual(self.refusals("a full set of parts"), [f"long: no record for {change[:10]} in the pushed commit (a check without a record has not passed); its part records do not count: "
                                                                       "the branch's own table does not name the same parts for it, so this push needs the whole check"])
                self.assertEqual(self.tool("--only", "long").returncode, 0)
                self.assertEqual(self.refusals("the whole check"), [])  # one whole record, and no second party's word
                self.assertEqual(self.push("HEAD:dev").returncode, 0)
                self.git("fetch", "-q", "origin")
                self.base = self.on_dev()
                self.write("src/game.c", f"int main(void) {{ return 2; }} // {name}\n")
                self.commit("the next change")
                self.assertEqual(self.tool("--without", "long").returncode, 0)
                self.parts(3)
                self.assertEqual(self.refusals("a full set for the next push"), [])
        unknown = self.tool("--gate", "0" * 40, "HEAD", "--ref", "refs/heads/dev")  # a branch without a table names no parts
        self.assertIn("long: no record for", unknown.stderr)
        self.write("agents/config/test-routing.yaml", ONE_PIECE)
        change = self.commit("a table that names no parts any more")
        self.assertEqual(self.tool().returncode, 0)
        folder = self.work / "agents/results/checks" / change
        (folder / "long.json").rename(folder / "long.part-1-of-1.json")
        self.assertEqual(len(refused := self.refusals("a part record for a check without parts")), 1, refused)
        self.assertIn("its part records do not count: the table names no parts for it", refused[0])

    def test_a_part_that_cannot_be_is_refused_before_anything_runs(self) -> None:
        change = self.parted_dev()
        only = ("--only", "long")
        for words, why in ((("--part", "1/2"), "name it with --only"), (("--only", "units", "--part", "1/2"), "units has no `parts`"), (("--only", "nothing", "--part", "1/2"), "nothing is not a check"),
                           *(((*only, "--part", text), "K/N, with N from 1 to 5 (the words of long) and K from 1 to N") for text in ("0/2", "3/2", "1/6", "1/0", "1", "", "a/b", "01/2", "1/2/3")),
                           ((*only, "--part", "1/2"), "refused: long plays the ROM: run the build for this commit first (--only build)"),
                           (("--without", "units"), "units has no `parts`"), (("--without", "nothing"), "nothing is not a check"), (("--without", ""), "--without names the one check"),
                           (("--without", "long", *only), "does not go with --only"), (("--without", "long", "--part", "1/2"), "name it with --only"),
                           (("--without", "long", "--list"), "are for a run of the checks"), ((*only, "--part", "1/2", "--skip", "long"), "are for a run of the checks")):
            with self.subTest(words=words):
                refused = self.tool(*words)
                self.assertEqual((refused.returncode, refused.stdout), (2, ""))
                self.assertIn(why, refused.stderr)
        self.assertFalse((self.work / "agents/results/checks" / change).exists())
        self.assertEqual(self.tool("--only", "build").returncode, 0)
        self.assertEqual(self.tool(*only, "--part", "1/2").returncode, 0)
        (self.work / "app/pokeemerald.gba").write_text("another ROM, from somewhere")
        self.assertEqual(self.tool(*only, "--part", "2/2").returncode, 2)  # the ROM here is not the build record's
        self.assertFalse((self.work / "agents/results/checks" / change / "long.part-2-of-2.json").exists())

    def test_a_failed_part_and_a_run_without_a_check_that_fails(self) -> None:
        self.parted_dev()
        self.write("src/lint.code", "1")
        change = self.commit("a change that lint fails")
        without = self.tool("--without", "long")
        self.assertEqual(without.returncode, 1)
        self.assertIn("build: not run (a check of the tier quick failed); no record", without.stdout)
        self.assertIn("long: not run; its parts are still to come", without.stdout.splitlines()[-1])
        self.assertEqual(self.tool("--only", "build").returncode, 0)
        failed = self.tool("--only", "long", "--part", "2/5", SAY_LONG_CODE="1")
        self.assertEqual(failed.returncode, 1)
        self.assertIn("long part 2/5: failed in", failed.stdout)
        self.assertEqual((self.record(change, "long.part-2-of-5")["state"], self.record(change, "long.part-2-of-5")["part"]["words"]), ("failed", ["TWO"]))

    def test_a_later_run_and_a_later_skip_are_for_the_same_commit(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.assertEqual(self.tool(SAY_PLAY_CODE="1").returncode, 1)  # the emulator was not there, say
        records = self.commit("the records, one failed")
        self.assertIn("play: failed: exit code 1", self.push().stderr)
        again = self.tool("--only", "play")  # HEAD is the records' commit now; the record is still the change's
        self.assertEqual(again.returncode, 0, again.stdout + again.stderr)
        self.assertEqual((self.record(change, "play")["state"], self.record(change, "play.run-2")["state"]), ("failed", "passed"))  # beside, not over it
        self.assertFalse((self.work / "agents/results/checks" / records).exists())
        self.commit("the record of the second run")
        self.assertEqual(self.push().returncode, 0)
        self.git("fetch", "-q", "origin")
        self.write("src/game.c", "int main(void) { return 2; }\n")
        second = self.commit("another change")
        self.tool(SAY_PLAY_CODE="1")
        self.commit("its records")
        self.assertEqual(self.tool("--skip", "play", "--by", "owner", "--why", "seen by the owner on another machine").returncode, 0)
        self.assertEqual((self.record(second, "play")["state"], self.record(second, "play.run-2")["state"]), ("failed", "skipped"))
        self.commit("the owner's word")
        self.assertEqual(self.push().returncode, 0)

    def test_a_merge_and_an_empty_commit_are_commits_of_their_own(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        checked = self.checked()
        self.git("commit", "-q", "--allow-empty", "-m", "nothing")
        empty = self.git("rev-parse", "HEAD").stdout.strip()
        self.assertIn(f"lint: no record for {empty[:10]}", self.push().stderr)
        self.git("reset", "-q", "--hard", checked)
        self.git("checkout", "-q", "-b", "merged", self.first)
        self.git("merge", "-q", "--no-ff", "-m", "merge the checked work", checked)
        merge = self.git("rev-parse", "HEAD").stdout.strip()
        refused = self.push()
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn(f"lint: no record for {merge[:10]}", refused.stderr)  # the merge commit has no run of its own
        self.git("merge", "-q", "--ff-only", checked, ok=False)
        self.git("reset", "-q", "--hard", checked)
        self.assertEqual(self.push().returncode, 0)  # by fast-forward the checked commit goes as it is
        self.git("checkout", "-q", "-b", "side", checked)
        self.write(f"agents/results/checks/{change}/more.json", "{}")
        side = self.commit("on a branch of its own: nothing but a record")
        self.git("checkout", "-q", "-b", "again", checked)
        self.git("merge", "-q", "--no-ff", "-m", "merge the record", side)
        merge = self.git("rev-parse", "HEAD").stdout.strip()
        self.assertIn(f"lint: no record for {merge[:10]}", self.push().stderr)  # also a merge that brings only records

    def test_a_file_moved_out_of_the_game_still_counts_as_the_game(self) -> None:
        (self.work / "docs").mkdir()
        self.git("mv", "src/game.c", "docs/game.md")  # git would call it a rename and name only the document
        self.commit("the game, renamed to a document")
        self.assertIn("3 of 3 checks", self.tool("--list").stdout)
        self.assertIn("units: no record", self.push().stderr)

    def test_a_check_that_leaves_a_file_in_the_tree(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.assertEqual(self.tool(SAY_LEAVES="units").returncode, 0)
        self.assertEqual((self.record(change, "lint")["tree_clean"], self.record(change, "units")["tree_clean"]), (True, False))
        (self.work / "src/left-behind.txt").unlink()
        self.commit("the records")
        self.assertIn("units: it ran on a tree with changes that were not committed", self.push().stderr)

    def test_a_second_party_leaves_a_check_out(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        self.write("src/play.code", "1")
        change = self.commit("a change whose play check cannot pass here")
        self.assertEqual(self.tool().returncode, 1)
        for words in (("--skip", "play", "--by", "orchestrator", "--why", "it takes long"), ("--skip", "play", "--by", "owner"), ("--skip", "nothing", "--by", "owner", "--why", "x")):
            self.assertEqual(self.tool(*words).returncode, 2)
        self.assertEqual(self.record(change, "play")["state"], "failed")  # a refused skip wrote nothing
        left_out = self.tool("--skip", "play", "--by", "qa-release", "--why", "the emulator is not on this machine; played on the other one")
        self.assertEqual(left_out.returncode, 0, left_out.stderr)
        self.assertEqual((self.record(change, "play")["state"], self.record(change, "play")["by"]), ("skipped", "qa-release"))
        self.commit("the records")
        self.assertEqual(self.push().returncode, 0)

    def test_the_hook_refuses_what_is_not_a_fast_forward_master_and_a_deletion(self) -> None:
        self.write("docs/a.md", "one\n")
        self.commit("a document")
        self.assertEqual(self.tool().returncode, 0)
        ahead = self.commit("the records")
        self.assertEqual(self.push().returncode, 0)
        self.git("reset", "-q", "--hard", self.first)
        self.write("docs/b.md", "another history\n")
        self.commit("a document on another history")
        self.assertEqual(self.tool("--base", self.first).returncode, 0)
        self.commit("its records")
        for force in ((), ("--force",)):
            refused = self.push("HEAD:dev", *force)
            with self.subTest(force=force):
                self.assertNotEqual(refused.returncode, 0)
                self.assertEqual(self.on_dev(), ahead)
        self.assertIn("no push to refs/heads/dev: not a fast-forward: refs/heads/dev has commits this push would drop", self.push("HEAD:dev", "--force").stderr)
        self.git("reset", "-q", "--hard", ahead)
        master = self.push("HEAD:master")
        self.assertNotEqual(master.returncode, 0)
        self.assertIn("no push to master: made up: not before the owner says so", master.stderr)
        self.assertNotIn("master takes only what the remote's dev already holds", master.stderr)  # it is in dev; the table says no
        deleted = self.push(":dev")
        self.assertNotEqual(deleted.returncode, 0)
        self.assertIn("refs/heads/dev is not deleted from here", deleted.stderr)
        self.assertEqual(self.on_dev(), ahead)
        self.write("src/game.c", "int main(void) { return 9; }\n")
        self.commit("unchecked work on a branch of its own")
        self.assertEqual(self.push("HEAD:refs/heads/claude/some-branch").returncode, 0)  # only dev and master are gated

    def guarded_dev(self) -> str:
        """The made-up dev with the guarded table as its own, and the script that lists the changes it allows."""
        self.write("agents/config/test-routing.yaml", GUARDED)
        self.write("tests/evidence_check.py", EVIDENCE)
        self.write("results/old.csv", "1\n")
        base = self.commit("a table with guards")
        self.git("push", "-q", "--no-verify", "origin", "HEAD:dev")
        self.git("fetch", "-q", "origin")
        return base

    def judged(self, base: str) -> subprocess.CompletedProcess:
        return self.tool("--gate", base, "HEAD", "--ref", "refs/heads/dev")

    def word(self, name: str) -> None:
        said = self.tool("--approve", name, "--by", "qa-release", "--why", "read by QA")
        self.assertEqual(said.returncode, 0, said.stdout + said.stderr)

    def test_a_changed_guarded_script_needs_a_second_partys_word(self) -> None:
        """QA's case of Dec 29: the list of allowed changes grows together with the change it was to catch."""
        base = self.guarded_dev()
        self.write("results/old.csv", "2\n")
        self.write("tests/evidence_check.py", LONGER)
        change = self.commit("an old result rewritten, and the check told to allow it")
        self.checked()  # every check passes: the script's own pass says nothing about the script
        refused = self.push()
        self.assertNotEqual(refused.returncode, 0)
        self.assertEqual([line for line in refused.stderr.splitlines() if line.startswith("no push")],
                         [f"no push to refs/heads/dev: guard check-scripts: the push changes tests/evidence_check.py and the pushed commit holds no second party's word for {change[:10]} "
                          '(pre_push.py --approve check-scripts --by WHO --why "...", one of owner, qa-release)'])
        listed = self.tool("--list").stdout
        self.assertIn("guard check-scripts: a second party's word (--approve check-scripts): the scripts the checks run\n    tests/evidence_check.py\n", listed)
        self.assertNotIn("guard gate", listed)
        for words, said in ((("check-scripts", "--by", "orchestrator", "--why", "mine"), "--by one of owner, qa-release"), (("check-scripts", "--by", "owner"), "--why with the reason"),
                            (("check-scripts", "--by", "owner", "--why", " "), "--why with the reason"), (("gate", "--by", "owner", "--why", "x"), "touches no path of a guard named gate"),
                            (("nothing", "--by", "owner", "--why", "x"), "(it asks for: check-scripts)")):
            answer = self.tool("--approve", *words)
            with self.subTest(words=words):
                self.assertEqual(answer.returncode, 2)
                self.assertIn(said, answer.stderr)
        self.assertFalse(list((self.work / "agents/results/checks" / change).glob("guard-*")))  # a refused word writes nothing
        self.word("check-scripts")  # HEAD is the records' commit: the word is for the change
        record = self.record(change, "guard-check-scripts")
        self.assertEqual({k: record[k] for k in ("guard", "commit", "state", "by", "why", "paths")},
                         {"guard": "check-scripts", "commit": change, "state": "approved", "by": "qa-release", "why": "read by QA", "paths": ["tests/evidence_check.py"]})
        self.assertRegex(record["recorded"], r"^\d{4}-\d\d-\d\dT")
        self.assertNotEqual(self.push().returncode, 0)  # on disk, and not in the pushed commit
        records = self.commit("QA's word")
        pushed = self.push()
        self.assertEqual(pushed.returncode, 0, pushed.stderr)
        self.assertEqual(self.on_dev(), records)

    def test_a_word_by_anyone_else_for_other_paths_or_for_another_commit_does_not_count(self) -> None:
        base = self.guarded_dev()
        self.write("tests/say.py", SAY + "# changed\n")
        change = self.commit("a check's script changed")
        self.checked()
        good = {"guard": "check-scripts", "commit": change, "state": "approved", "by": "owner", "why": "read", "paths": ["tests/say.py"]}
        where = f"agents/results/checks/{change}/guard-check-scripts.json"
        for record, why in (({**good, "by": "orchestrator"}, "lacks the name of a second party (owner, qa-release) or a reason"),
                            ({k: v for k, v in good.items() if k != "by"}, "lacks the name of a second party"),
                            ({**good, "why": " "}, "or a reason"), ({**good, "why": None}, "or a reason"),
                            ({**good, "paths": ["tests/evidence_check.py"]}, "its word is for other paths than the push changes: it names ['tests/evidence_check.py'], the push changes tests/say.py"),
                            ({**good, "paths": ["tests/evidence_check.py", "tests/say.py"]}, "its word is for other paths"),
                            ({**good, "paths": []}, "its word is for other paths"),
                            ({**good, "paths": "tests/say.py"}, "its word is for other paths"),
                            ({**good, "commit": base}, f"its record is not a word for this guard and for {change[:10]}"),
                            ({**good, "guard": "gate"}, "its record is not a word for this guard"),
                            ({**good, "state": "skipped"}, "its record is not a word for this guard"),
                            ("[1, 2]", "its record cannot be read"), ("not json", "its record cannot be read")):
            self.write(where, record if isinstance(record, str) else json.dumps(record))
            self.commit("a word")
            judged = self.judged(base)
            with self.subTest(why=why):
                self.assertEqual(judged.returncode, 1)
                self.assertIn(f"guard check-scripts: ", judged.stderr)
                self.assertIn(why, judged.stderr)
        self.write(where, json.dumps(good))
        self.commit("the word as it should be")
        judged = self.judged(base)
        self.assertEqual((judged.returncode, judged.stderr), (0, ""))
        self.write("tests/evidence_check.py", LONGER)  # another guarded file changes after the word was given
        second = self.commit("and then another guarded file")
        self.checked()
        self.assertIn(f"guard check-scripts: the push changes tests/evidence_check.py, tests/say.py and the pushed commit holds no second party's word for {second[:10]}", self.judged(base).stderr)
        for record, why in ((good, f"is not a word for this guard and for {second[:10]}"), ({**good, "commit": second}, "its word is for other paths than the push changes")):
            self.write(f"agents/results/checks/{second}/guard-check-scripts.json", json.dumps(record))  # the old word, carried over
            self.commit("the old word")
            with self.subTest(carried=why):
                self.assertIn(why, self.judged(base).stderr)
        self.word("check-scripts")  # written again, it names both
        self.commit("the new word")
        self.assertEqual(self.push().returncode, 0)

    def test_a_push_cannot_drop_a_guard_for_itself(self) -> None:
        base = self.guarded_dev()
        without_gate = GUARDED.replace(GUARDS, "guards:\n" + GUARDS[GUARDS.index("  - name: check-scripts"):])
        for name, table, path, text, guard, paths in (
                ("every guard", GUARDED.replace(GUARDS, ""), "tests/evidence_check.py", LONGER, "check-scripts", "tests/evidence_check.py"),
                ("the gate's guard", without_gate, "agents/orchestrator/locks.py", (HERE.parent / "locks.py").read_text() + "# changed\n", "gate",
                 "agents/config/test-routing.yaml, agents/orchestrator/locks.py"),
                ("one pattern of a guard", GUARDED.replace('".githooks/**", ', ""), ".githooks/pre-push", (REPO / ".githooks/pre-push").read_text() + "# changed\n", "gate",
                 ".githooks/pre-push, agents/config/test-routing.yaml")):
            with self.subTest(name=name):
                self.assertNotEqual(table, GUARDED)
                self.git("reset", "-q", "--hard", base)
                self.write("agents/config/test-routing.yaml", table)
                self.write(path, text)
                change = self.commit(f"without {name}")
                self.checked()
                refused = self.push()
                self.assertNotEqual(refused.returncode, 0)
                self.assertIn(f"guard {guard}: the push changes {paths} and the pushed commit holds no second party's word for {change[:10]}", refused.stderr)
                self.assertIn("guard gate: the push changes", refused.stderr)  # the table itself is guarded
        self.git("reset", "-q", "--hard", base)  # a table that keeps the list and leaves a check's script out routes nothing
        self.write("agents/config/test-routing.yaml", GUARDED.replace("tests/say.py, tests/evidence_check.py]", "tests/say.py]"))
        self.commit("a check's script without a guard")
        refused = self.push()
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("no push to refs/heads/dev: agents/config/test-routing.yaml: no guard names tests/evidence_check.py, which the check evidence runs", refused.stderr)
        self.assertEqual(self.on_dev(), base)

    def test_the_push_that_brings_the_guards_is_asked_by_them(self) -> None:
        """The branch's table has none yet: the pushed table's guards count, and the branch's second parties."""
        self.write("agents/config/test-routing.yaml", GUARDED.replace("second_parties: [owner, qa-release]", "second_parties: [owner, qa-release, orchestrator]"))
        self.write("tests/evidence_check.py", EVIDENCE)
        self.write("results/old.csv", "1\n")
        change = self.commit("the guards, and the builder as a second party")
        self.checked()
        refused = self.push()
        self.assertNotEqual(refused.returncode, 0)
        for name in ("gate", "check-scripts"):
            self.assertIn(f"guard {name}: the push changes", refused.stderr)
        self.assertEqual(self.tool("--approve", "gate", "--by", "orchestrator", "--why", "mine").returncode, 2)
        for name in ("gate", "check-scripts"):
            self.word(name)
        self.assertEqual(self.record(change, "guard-gate")["paths"], ["agents/config/test-routing.yaml"])
        self.commit("the words")
        pushed = self.push()
        self.assertEqual(pushed.returncode, 0, pushed.stderr)

    def test_a_push_that_touches_no_guarded_path_is_judged_as_before(self) -> None:
        self.guarded_dev()
        self.write("src/game.c", "int main(void) { return 1; }\n")
        self.commit("a change to the game")
        self.assertNotIn("guard", self.tool("--list").stdout)
        answer = self.tool("--approve", "gate", "--by", "owner", "--why", "x")
        self.assertEqual(answer.returncode, 2)
        self.assertIn("(it touches no guarded path)", answer.stderr)
        self.checked()
        pushed = self.push()
        self.assertEqual(pushed.returncode, 0, pushed.stderr)

    def test_an_unknown_start_asks_every_guard_and_no_name_hides(self) -> None:
        base = self.guarded_dev()
        self.write("tests/unit/pr\u00fcfung.c", "// a test whose name git would quote\n")
        self.commit("a new test")
        self.checked()
        self.assertIn("guard unit-tests: the push changes tests/unit/pr\u00fcfung.c and", self.judged(base).stderr)
        judged = self.judged("0" * 40).stderr
        for said in ("guard gate: the push changes .githooks/pre-push, agents/config/test-routing.yaml, agents/orchestrator/conf.py, agents/orchestrator/locks.py, agents/orchestrator/pre_push.py and",
                     "guard check-scripts: the push changes tests/evidence_check.py, tests/say.py and", "guard unit-tests: the push changes tests/unit/"):
            self.assertIn(said, judged)

    def refused(self, *words: str) -> str:
        """The one line with which the tool refuses these words, having run and written nothing."""
        had = self.stored()
        answer = self.tool(*words)
        self.assertEqual(answer.returncode, 2, answer.stdout + answer.stderr)
        self.assertEqual(self.stored(), had)
        self.assertEqual(answer.stdout, "")
        self.assertEqual(len(answer.stderr.splitlines()), 1, answer.stderr)
        self.assertTrue(answer.stderr.startswith("refused: "), answer.stderr)
        return answer.stderr

    def changed_guarded_script(self) -> str:
        base = self.guarded_dev()
        self.write("tests/evidence_check.py", LONGER)
        self.commit("a guarded script changed")
        return base

    def test_a_guards_word_that_is_not_utf_8_refuses_the_push_beside_a_good_one_too(self) -> None:
        base = self.changed_guarded_script()
        change = self.git("rev-parse", "HEAD").stdout.strip()
        self.checked()
        self.word("check-scripts")
        self.commit("the word")
        self.assertEqual(self.judged(base).returncode, 0)
        folder = f"agents/results/checks/{change}"
        for file in ("guard-check-scripts.run-2.json", "guard-check-scripts.json"):  # beside the good word, then in its place
            (self.work / folder / file).write_bytes(b"\x00\xff\xfe\x01")
            self.commit("a word that is not text")
            judged = self.judged(base)
            with self.subTest(file=file):
                self.assertEqual((judged.returncode, judged.stderr), (1, f"no push to refs/heads/dev: guard check-scripts: its record cannot be read: {folder}/{file} is not UTF-8 text\n"))
            (self.work / folder / file).unlink()

    def test_an_empty_name_for_approve_or_skip_is_refused(self) -> None:
        self.changed_guarded_script()
        for words in (("--approve", ""), ("--skip", ""), ("--approve", "", "--by", "owner", "--why", "x"), ("--skip", "", "--by", "owner", "--why", "x"), ("--approve=",)):
            with self.subTest(words=words):
                self.assertIn("this one is empty", self.refused(*words))

    def test_a_base_git_does_not_know_is_refused(self) -> None:
        base = self.changed_guarded_script()
        word = ("--approve", "check-scripts", "--by", "owner", "--why", "x")
        for ref in ("no-such-ref", "", "1" * 40):
            for words in (word, ("--skip", "units", "--by", "owner", "--why", "x"), ("--list",), ()):
                with self.subTest(ref=ref, words=words):
                    self.assertIn(f"--base {ref!r}: git knows no commit of this name", self.refused(*words, "--base", ref))
        self.assertEqual(self.tool(*word, "--base", base).returncode, 0)
        self.git("update-ref", "-d", "refs/remotes/origin/dev")  # the default may be missing: the start is not known then
        listed = self.tool("--list")
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertIn("for the change from an unknown start to HEAD", listed.stdout)

    def test_a_guard_named_by_digits_is_refused_in_one_line(self) -> None:
        self.guarded_dev()
        self.write("agents/config/test-routing.yaml", GUARDED.replace("  - name: unit-tests", "  - name: 2024"))
        self.write("tests/unit/one.c", "// one\n")
        self.commit("a guard whose name is digits")
        self.assertIn("every guard has a name of its own", self.refused("--approve", "2024", "--by", "owner", "--why", "x"))

    def test_a_name_that_is_not_utf_8_is_refused_in_one_line(self) -> None:
        base = self.guarded_dev()
        os.makedirs(self.work / "tests/unit", exist_ok=True)
        with open(os.path.join(os.fsencode(self.work), b"tests/unit/pr\xfcfung.c"), "wb") as file:
            file.write(b"// a name in Latin-1\n")
        change = self.commit("a test whose name is not UTF-8")
        said = "a file's name is not UTF-8, so nothing can be held against it: 'tests/unit/pr\\xfcfung.c'"
        for quote in ("true", "false"):
            self.git("config", "core.quotePath", quote)
            for words in (("--list",), ("--approve", "unit-tests", "--by", "owner", "--why", "x"), ()):
                with self.subTest(quote=quote, words=words):
                    self.assertIn(said, self.refused(*words))
            with self.subTest(quote=quote, words="gate"):
                for start in (base, "0" * 40):
                    self.assertIn(said, self.refused("--gate", start, change, "--ref", "refs/heads/dev"))
        refused = self.push()
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn(said, refused.stderr)
        self.assertNotIn("Traceback", refused.stderr)

    def test_the_table_that_is_pushed_is_the_table_that_is_used(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.write("agents/config/test-routing.yaml", MADE_UP.replace("checks: [units, play]", "checks: []"))  # an easier table, not committed
        gate = self.tool("--gate", self.first, change, "--ref", "refs/heads/dev")
        self.assertEqual(gate.returncode, 1)
        self.assertIn("agents/config/test-routing.yaml here is not the one in the pushed commit", gate.stderr)


    def stored(self) -> dict:
        """Every record in the folder, with its bytes."""
        return {str(file.relative_to(self.work)): file.read_bytes() for file in (self.work / "agents/results/checks").rglob("*.json")}

    def unchanged_evidence(self) -> None:
        """The real evidence check, on a made-up repository whose own first commit stands for the audit's."""
        script = (REPO / "tests/evidence_check.py").read_text()
        audit = re.search(r'^BASE = "([0-9a-f]{40})"', script, re.M)[1]
        script = script.replace(audit, self.first)
        script = re.sub(r"^PINNED = \{\n.*?^\}", "PINNED = {}", script, flags=re.M | re.S)
        copy = self.root / "evidence" / "tests" / "evidence_check.py"  # outside the tree: the checkout stays clean
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_text(script.replace("ROOT = Path(__file__).resolve().parent.parent", f"ROOT = Path({str(self.work)!r})"))
        done = subprocess.run([sys.executable, str(copy)], capture_output=True, text=True, env=self.env)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn(": 0 changed or missing", done.stdout)
        self.assertRegex(done.stdout, r"[1-9][0-9]* stored files and 0 closed tickets against origin/dev")  # it did watch records

    def dev_holds_the_records(self) -> None:
        pushed = self.push()
        self.assertEqual(pushed.returncode, 0, pushed.stderr)
        self.git("fetch", "-q", "origin")

    def only_dev_holds(self, change: str) -> str:
        """Pushes this checkout's records to the made-up dev and takes the branch back to `change`: what a checkout
        that was not brought up to date holds. Returns the records' folder, from the root."""
        self.assertEqual(self.push("HEAD:dev", "--no-verify").returncode, 0)
        self.git("fetch", "-q", "origin")
        self.git("reset", "-q", "--hard", change)
        return f"agents/results/checks/{change}"

    def advice(self, *paths: str) -> str:
        """The script's words for records that only dev holds."""
        return (f"bring it from dev, which holds {' '.join(paths)}: commit your own records, then git rebase origin/dev "
                "(no merge: no record counts for a merge commit)")

    def bring(self) -> None:
        """What those words say to do, once this checkout's own records are committed."""
        self.git("rebase", "-q", "origin/dev")

    def test_a_pass_only_on_dev_is_not_run_again_and_says_where_it_is(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.checked()
        ended = {name: self.record(change, name)["ended"] for name in ("lint", "units", "play")}
        folder = self.only_dev_holds(change)
        for words in ((), ("--only", "play")):
            ran = self.tool("--base", self.first, *words)
            with self.subTest(words=words):
                self.assertEqual(ran.returncode, 0, ran.stdout + ran.stderr)
                for name in words[1:] or ("lint", "units", "play"):
                    self.assertIn(f"{name}: not run: origin/dev holds its passing record for {change[:10]}, of {ended[name]}; no record is written. This branch does not "
                                  f"hold it: before the push, {self.advice(f'{folder}/{name}.json')}", ran.stdout)
                self.assertNotIn(" passed in ", ran.stdout)
                self.assertEqual(self.stored(), {})
        self.bring()
        again = self.tool("--base", self.first)
        self.assertIn(f"play: not run: the branch holds its passing record for {change[:10]}, of {ended['play']}; no record is written\n", again.stdout, again.stderr)
        self.assertEqual(self.tool("--gate", self.first, "HEAD", "--ref", "refs/heads/dev").returncode, 0)

    def test_a_failed_record_only_on_dev_keeps_its_name(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.assertEqual(self.tool(SAY_PLAY_CODE="1").returncode, 1)
        self.commit("the records, play failed")
        folder = self.only_dev_holds(change)
        theirs = self.git("show", f"origin/dev:{folder}/play.json").stdout
        said = (f"play: origin/dev holds {folder}/play.json, which this branch does not; this record is play.run-2.json, beside it. "
                f"To have dev's too, {self.advice(f'{folder}/play.json')}")
        ran = self.tool("--base", self.first, "--only", "play")
        self.assertEqual(ran.returncode, 0, ran.stdout + ran.stderr)
        self.assertIn(said, ran.stdout)
        self.assertEqual(sorted(path.name for path in (self.work / folder).iterdir()), ["play.run-2.json"])
        self.git("checkout", "-q", "origin/dev", "--", f"{folder}/play.json")  # copied by hand and not committed: not written over either
        self.assertEqual(self.tool("--base", self.first, "--only", "play", SAY_PLAY_CODE="2").returncode, 1)
        self.assertEqual((self.work / folder / "play.json").read_text(), theirs)
        self.assertEqual(self.record(change, "play.run-2")["why"], "exit code 2")
        shutil.rmtree(self.work / folder)
        self.git("reset", "-q")
        skipped = self.tool("--skip", "play", "--by", "owner", "--why", "not on this machine")
        self.assertIn(said, skipped.stdout, skipped.stderr)
        self.assertIn(f"the record is {folder}/play.run-2.json", skipped.stdout)

    def test_the_advice_followed_ends_in_a_push_that_dev_takes(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.assertEqual(self.tool(SAY_PLAY_CODE="1").returncode, 1)
        self.commit("the records, play failed")
        folder = self.only_dev_holds(change)
        self.checked("play, run again", "--base", self.first)  # only play runs: the passes are dev's
        self.assertEqual(sorted(path.name for path in (self.work / folder).iterdir()), ["play.run-2.json"])
        self.bring()
        pushed = self.push()  # the real hook judges it
        self.assertEqual(pushed.returncode, 0, pushed.stderr)
        self.assertEqual(self.on_dev(), self.git("rev-parse", "HEAD").stdout.strip())

    def test_a_build_record_only_on_dev_is_brought_before_anything_plays(self) -> None:
        self.write("agents/config/test-routing.yaml", WITH_ROM)
        self.commit("a table with a build and a check that plays the ROM")
        self.checked()
        self.assertEqual(self.push("HEAD:dev", "--no-verify").returncode, 0)  # the set-up: this table is the branch's from here on
        self.git("fetch", "-q", "origin")
        start = self.git("rev-parse", "HEAD").stdout.strip()
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.assertEqual(self.tool("--skip", "rom-play", "--by", "owner", "--why", "later").returncode, 0)
        self.assertEqual(self.tool("--only", "build").returncode, 0)
        self.commit("the build, and rom-play left out")
        ended = self.record(change, "build")["ended"]
        folder = self.only_dev_holds(change)
        rom, build = self.work / "app/pokeemerald.gba", f"{folder}/build.json"
        for there in (True, False):  # the ROM the record names is here, or no ROM at all
            if not there:
                rom.unlink()
            refused = self.tool("--base", start, "--only", "rom-play")
            with self.subTest(rom_here=there):
                self.assertEqual(refused.returncode, 2, refused.stdout + refused.stderr)
                self.assertIn(f"refused: rom-play plays the ROM: origin/dev holds the passing build record for {change[:10]}, and this branch does not: "
                              f"{self.advice(build)}, then run this again", refused.stderr)
                self.assertNotIn("run the build for this commit first", refused.stderr)
        kept = self.stored()  # the records of the set-up, which the branch does hold
        made = self.tool("--base", start, "--only", "build")  # the ROM is made here, and no record is written
        self.assertEqual((made.returncode, rom.read_bytes(), self.stored()), (0, b"rom", kept), made.stdout + made.stderr)
        self.assertIn(f"; origin/dev holds its passing record of {ended}, so none is written. To have it in this branch, {self.advice(build)}", made.stdout)
        self.write("src/rom.says", "not the same")  # and on a machine whose build gives another ROM
        (self.work / ".git/info/exclude").write_text("src/rom.says\n")
        rom.unlink()
        other = self.tool("--base", start, "--only", "build")
        self.assertEqual(other.returncode, 2, other.stdout + other.stderr)
        self.assertIn(f"than the one the build record origin/dev holds for {change[:10]} names ({hashlib.sha1(b'rom').hexdigest()[:10]})", other.stderr)
        self.assertEqual(self.stored(), kept)
        (self.work / "src/rom.says").unlink()
        rom.write_text("rom")
        self.bring()
        played = self.tool("--base", start, "--only", "rom-play")
        self.assertEqual(played.returncode, 0, played.stdout + played.stderr)
        self.assertEqual(self.record(change, "rom-play.run-2")["state"], "passed")  # dev holds the skip under rom-play.json

    def test_parts_of_the_branch_and_of_dev_make_one_set(self) -> None:
        change = self.parted_dev()
        self.assertEqual(self.tool("--without", "long").returncode, 0)
        self.assertEqual(self.tool("--only", "long", "--part", "1/2").returncode, 0)
        self.commit("the others, and part 1")
        mine = self.git("rev-parse", "HEAD").stdout.strip()
        self.assertEqual(self.tool("--only", "long", "--part", "2/2").returncode, 0)
        self.commit("part 2")
        self.only_dev_holds(mine)
        folder = f"agents/results/checks/{change}"
        one = self.tool("--base", self.base, "--only", "long", "--part", "2/2")
        self.assertIn(f"long part 2/2: not run: origin/dev holds its passing record for {change[:10]}", one.stdout, one.stderr)
        whole = self.tool("--base", self.base)
        self.assertIn(f"long: not run: origin/dev holds its passing record for {change[:10]}", whole.stdout, whole.stderr)
        self.assertIn(self.advice(f"{folder}/long.part-2-of-2.json"), whole.stdout)
        self.assertFalse((self.work / folder / "long.json").exists())
        self.bring()
        judged = self.tool("--gate", self.base, "HEAD", "--ref", "refs/heads/dev")
        self.assertEqual((judged.returncode, judged.stderr), (0, ""))

    def test_a_second_run_at_a_committed_pass_changes_no_file(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.checked()
        self.dev_holds_the_records()
        before, tip = self.stored(), self.git("rev-parse", "HEAD").stdout
        self.git("update-ref", "-d", "refs/remotes/origin/dev")  # so the run without --base is one from an unknown start
        for words in (("--base", self.first), (), ("--base", self.first, "--only", "play")):  # as the run before master
            again = self.tool(*words)
            with self.subTest(words=words):
                self.assertEqual(again.returncode, 0, again.stdout + again.stderr)
                for name in ("play",) if "--only" in words else ("lint", "units", "play"):
                    self.assertIn(f"{name}: not run: the branch holds its passing record for {change[:10]}, of {self.record(change, name)['ended']}; no record is written", again.stdout)
                self.assertNotIn(" passed in ", again.stdout)
                self.assertEqual((self.stored(), self.git("status", "--porcelain").stdout, self.git("rev-parse", "HEAD").stdout), (before, "", tip))
        self.git("fetch", "-q", "origin")
        self.unchanged_evidence()

    def test_a_record_that_is_only_in_the_folder_is_written_again(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.assertEqual(self.tool().returncode, 0)
        self.assertEqual(self.tool("--only", "play", SAY_PLAY_CODE="1").returncode, 1)
        self.assertEqual(self.record(change, "play")["state"], "failed")
        self.assertEqual(sorted(Path(path).name for path in self.stored()), ["lint.json", "play.json", "units.json"])

    def test_a_file_left_in_the_folder_never_stays_newer_than_the_run(self) -> None:
        """A higher number that only the folder holds (a reset records commit, a copy, a hand): the run writes over it."""
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.assertEqual(self.tool(SAY_PLAY_CODE="1").returncode, 1)
        self.commit("the records, play failed")
        for held, names in ((True, ["play.json", "play.run-9.json"]), (False, ["play.run-9.json"])):  # HEAD holds a record of the name, or none
            if not held:
                self.write("src/game.c", "int main(void) { return 2; }\n")
                change = self.commit("another change")
            folder = self.work / "agents/results/checks" / change
            stored = (folder / "play.json").read_bytes() if held else None
            passing = {"check": "play", "commit": change, "state": "passed", "why": "", "command": ["python3", "tests/say.py", "play"], "kind": "script-check",
                       "exit_code": 0, "tree_clean": True, "last_lines": ["3/3 passed"]}
            self.write(f"agents/results/checks/{change}/play.run-9.json", json.dumps(passing))
            self.assertEqual(self.tool("--only", "play", SAY_PLAY_CODE="2").returncode, 1)
            with self.subTest(held=held):
                self.assertEqual(sorted(path.name for path in folder.glob("play.*")), names)
                self.assertEqual(self.record(change, "play.run-9")["why"], "exit code 2")
                if held:
                    self.assertEqual((folder / "play.json").read_bytes(), stored)
                self.commit("the folder, with what was left in it")
                self.assertIn("play: failed: exit code 2", self.tool("--gate", self.first, "HEAD", "--ref", "refs/heads/dev").stderr)

    def test_a_real_run_after_a_committed_skip_keeps_the_skip_and_counts(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.assertEqual(self.tool("--skip", "play", "--by", "owner", "--why", "not on this machine").returncode, 0)
        self.checked("the records, play left out", "--only", "lint")
        self.checked("units", "--only", "units")
        self.dev_holds_the_records()
        skip = (self.work / "agents/results/checks" / change / "play.json").read_bytes()
        self.checked("play, run for real", "--base", self.first)
        self.assertEqual((self.work / "agents/results/checks" / change / "play.json").read_bytes(), skip)
        self.assertEqual(self.record(change, "play.run-2")["state"], "passed")
        self.assertEqual(self.tool("--gate", self.first, "HEAD", "--ref", "refs/heads/dev").returncode, 0)
        self.dev_holds_the_records()
        self.assertIn(f"of {self.record(change, 'play.run-2')['ended']};", self.tool("--base", self.first, "--only", "play").stdout)  # the newest is read
        self.unchanged_evidence()
        record = self.work / "agents/results/checks" / change / "play.run-2.json"  # the push counts that record, not the skip
        record.write_text(json.dumps({**json.loads(record.read_text()), "state": "failed", "why": "made up"}))
        self.commit("the newest record says failed")
        self.assertIn("play: failed: made up", self.tool("--gate", self.first, "HEAD", "--ref", "refs/heads/dev").stderr)

    def test_a_pass_after_a_committed_failure_counts_as_passed(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        folder = self.work / "agents/results/checks" / change
        for said in ("1", "2"):  # two failures, each kept
            self.assertEqual(self.tool(SAY_PLAY_CODE=said).returncode, 1)
            self.commit(f"a failed play, {said}")
        failures = (folder / "play.json").read_bytes(), (folder / "play.run-2.json").read_bytes()
        self.assertIn("play: failed: exit code 2", self.push().stderr)
        self.checked("play passes")
        self.assertEqual(((folder / "play.json").read_bytes(), (folder / "play.run-2.json").read_bytes()), failures)
        self.assertEqual(self.record(change, "play.run-3")["state"], "passed")
        self.dev_holds_the_records()
        self.unchanged_evidence()

    def test_a_word_for_another_pushed_branch_has_a_file_of_its_own(self) -> None:
        base = self.guarded_dev()
        self.write("tests/unit/one.c", "// one\n")
        self.commit("a test")
        self.checked()
        self.word("unit-tests")
        self.commit("the word for dev")
        self.dev_holds_the_records()
        first_dev = self.on_dev()
        self.write("tests/unit/two.c", "// two\n")
        change = self.commit("another test")
        self.checked()
        self.word("unit-tests")
        self.commit("the word for this push to dev")
        self.dev_holds_the_records()
        dev_word = (self.work / "agents/results/checks" / change / "guard-unit-tests.json").read_bytes()
        refused = self.judged(base)  # the batch: everything since `base`, which `master` would hold
        self.assertIn("guard unit-tests: its word is for other paths than the push changes", refused.stderr)
        word = self.tool("--approve", "unit-tests", "--by", "qa-release", "--why", "read by QA, for the batch", "--base", base)
        self.assertEqual(word.returncode, 0, word.stdout + word.stderr)
        self.commit("the word for the batch")
        self.assertEqual((self.work / "agents/results/checks" / change / "guard-unit-tests.json").read_bytes(), dev_word)
        self.assertEqual(self.record(change, "guard-unit-tests.run-2")["paths"], ["tests/unit/one.c", "tests/unit/two.c"])
        for start in (base, first_dev):  # each of the two words still names its own push's paths
            judged = self.judged(start)
            with self.subTest(start=start):
                self.assertEqual((judged.returncode, judged.stderr), (0, ""))
        self.unchanged_evidence()

    def test_a_build_that_gives_another_rom_writes_nothing(self) -> None:
        self.write("agents/config/test-routing.yaml", WITH_ROM)
        self.commit("a table with a build and a check that plays the ROM")
        self.checked()
        self.assertEqual(self.push("HEAD:dev", "--no-verify").returncode, 0)  # the set-up: this table is the branch's from here on
        self.git("fetch", "-q", "origin")
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.assertEqual(self.tool("--skip", "rom-play", "--by", "owner", "--why", "later").returncode, 0)
        self.assertEqual(self.tool("--only", "build").returncode, 0)
        self.commit("the build, and rom-play left out")
        rom, game = self.work / "app/pokeemerald.gba", hashlib.sha1(b"rom").hexdigest()[:10]
        other = hashlib.sha1(b"not the same").hexdigest()[:10]
        rom.unlink()  # another machine: no ROM yet, and its build gives the same one
        built = self.tool("--only", "build")
        self.assertEqual((built.returncode, rom.read_bytes()), (0, b"rom"), built.stdout + built.stderr)
        self.assertIn(f"the branch holds its passing record of {self.record(change, 'build')['ended']}, so none is written", built.stdout)
        self.assertIn("build: not run: the branch holds its passing record", self.tool("--only", "build").stdout)
        self.assertEqual(self.git("status", "--porcelain").stdout, "")
        # its build gives another ROM
        self.write("src/rom.says", "not the same")
        (self.work / ".git/info/exclude").write_text("src/rom.says\n")
        rom.write_text("not the same")
        before = self.stored()
        for words, said in ((("--only", "rom-play"), f"refused: rom-play plays the ROM: the build record the branch holds for {change[:10]} names {game} and the ROM here is {other}"),
                            (("--only", "build"), f"refused: the build here gives another ROM ({other}) than the one the build record the branch holds for {change[:10]} names ({game})"),
                            ((), f"refused: the build here gives another ROM ({other}) than the one the build record the branch holds for {change[:10]} names ({game})")):
            answer = self.tool(*words)
            with self.subTest(words=words):
                self.assertEqual(answer.returncode, 2, answer.stdout + answer.stderr)
                self.assertIn(said, answer.stderr)
                self.assertNotIn("rom-play: passed", answer.stdout)
        written = {path: content for path, content in self.stored().items() if before.get(path) != content}
        self.assertEqual(sorted(Path(path).name for path in written), ["lint.json"])  # the run of every check stops at the build
        self.assertEqual({path: self.stored()[path] for path in before}, before)
        self.unchanged_evidence()


    def test_an_empty_name_for_only_is_refused_before_anything_runs(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        self.commit("a change to the game")
        for words in (("--only", ""), ("--only=",), ("--only", "", "--part", "1/2"), ("--only", "", "--without", "lint")):
            with self.subTest(words=words):
                self.assertIn("this one is empty", self.refused(*words))

    def test_the_runs_last_line_counts_what_was_not_run_apart_from_what_passed(self) -> None:
        self.write("src/units.code", "1")
        change = self.commit("a change that units fails")
        ran = self.tool()
        self.assertEqual((ran.returncode, ran.stdout.splitlines()[-1]),
                         (1, f"1 of 3 checks passed for {change[:10]}; failed: units; 1 not run. The records are in agents/results/checks/{change}/: commit them before the push."))

    def reasons(self, base: str, tip: str = "HEAD", ref: str = "refs/heads/dev") -> list[tuple]:
        """The gate's reasons as (kind, check, part), asked of the made-up checkout's own script."""
        code = ("import json, sys; sys.path.insert(0, 'agents/orchestrator'); import pre_push; "
                "print(json.dumps([[one.kind, one.check, one.part] for one in pre_push.gate(*sys.argv[1:])]))")
        done = subprocess.run([sys.executable, "-c", code, base, tip, ref], cwd=self.work, capture_output=True, text=True, env=self.env, timeout=120)
        self.assertEqual(done.returncode, 0, done.stderr)
        return [tuple(one) for one in json.loads(done.stdout)]

    def test_the_gate_says_beside_each_reason_what_it_is(self) -> None:
        self.parted_dev(PARTED.replace("rules:\n", GUARDS + "rules:\n"))
        self.write("tests/say.py", SAY + "# changed\n")
        change = self.commit("and a check's script")
        guard = ("guard", None, None)
        self.assertEqual(self.reasons(self.base), [*(("not-run", name, None) for name in ("lint", "build", "units", "long")), guard])
        self.assertEqual(self.tool("--without", "long").returncode, 0)
        self.parts(2)
        self.commit("the records")
        self.assertEqual(self.reasons(self.base), [guard])
        self.assertEqual(self.reasons(self.base, "0" * 40), [("delete", None, None)])
        self.assertEqual(self.reasons("HEAD", "HEAD~1"), [("history", None, None)])
        self.assertEqual(self.reasons(self.base, ref="refs/heads/master"), [("master", None, None), ("master", None, None), guard])

        folder = self.work / "agents/results/checks" / change
        had = {file.stem: file.read_text() for file in folder.iterdir()}
        lint, build, one = (json.loads(had[name]) for name in ("lint", "build", "long.part-1-of-2"))
        cases = [({"lint": "not json"}, [("unreadable", "lint", None)]), ({"long.part-1-of-2": "[1]"}, [("unreadable", "long", "1/2")]),
                 ({"long.part-1-of-2": None}, [("not-run", "long", "1/2")]), ({"long": "not json"}, [("unreadable", "long", None)]),
                 ({"long.part-1-of-2": {**one, "part": None}}, [("another-share", "long", "1/2")]),
                 ({"long.part-1-of-2": {**one, "rom_sha1": "a" * 40}}, [("another-rom", "long", "1/2")]),
                 ({"build": {**build, "rom_sha1": "b" * 40}}, [("another-rom", "long", "1/2"), ("another-rom", "long", "2/2")]),
                 ({"long.part-1-of-3": one}, [("part-sizes", "long", None)]), ({"long.part-3-of-2": one}, [("part-names", "long", None)])]
        for kind, more in (("another-commit", {"commit": self.base}), ("skip", {"state": "skipped", "by": "nobody"}), ("failed", {"state": "failed"}),
                           ("not-passed", {"state": "odd"}), ("not-vouched", {"tree_clean": False})):
            cases += [({"lint": {**lint, **more}}, [(kind, "lint", None)]), ({"long.part-1-of-2": {**one, **more}}, [(kind, "long", "1/2")])]
        for files, expected in cases:
            for name, record in files.items():
                if record is None:
                    (folder / f"{name}.json").unlink()
                else:
                    (folder / f"{name}.json").write_text(record if isinstance(record, str) else json.dumps(record))
            self.commit("a record that does not count")
            with self.subTest(expected=expected, files=files):
                self.assertEqual(self.reasons(self.base), [*expected, guard])
            for name in files:
                if name in had:
                    (folder / f"{name}.json").write_text(had[name])
                else:
                    (folder / f"{name}.json").unlink()
        self.commit("the records as they were")

        table = (self.work / "agents/config/test-routing.yaml").read_text()
        self.write("agents/config/test-routing.yaml", table + "# not committed\n")
        self.assertEqual(self.reasons(self.base), [("table", None, None)])
        self.write("agents/config/test-routing.yaml",
                   table.replace("command: [python3, tests/say.py, units]", "command: [python3, tests/say.py, lint]").replace('pass: "^units ok$"', 'pass: "^lint: 0 faults$"'))
        self.commit("units is redefined")
        self.assertEqual(self.tool("--without", "long").returncode, 0)
        self.parts(2)
        self.commit("its records")
        self.assertEqual(self.reasons(self.base), [("redefined", "units", None), guard, guard])


class Setup(unittest.TestCase):
    def test_a_new_machines_setup_installs_the_hook_before_the_build(self) -> None:
        script = REPO / "agents/mcp/cloud_setup.sh"
        self.assertEqual(subprocess.run(["sh", "-n", str(script)]).returncode, 0)
        lines = [line.strip() for line in script.read_text().splitlines()]
        install = lines.index(f"{pre_push.INSTALL} || true")  # `|| true`: a folder that is no checkout does not stop the setup
        self.assertLess(lines.index("cd pokeemerald-expansion"), install)
        self.assertLess(install, next(at for at, line in enumerate(lines) if line.startswith("timeout") and "make" in line))


class Hook(unittest.TestCase):
    def test_the_hook_file(self) -> None:
        hook = REPO / ".githooks/pre-push"
        self.assertTrue(os.access(hook, os.X_OK))
        self.assertIn("refs/heads/dev|refs/heads/master)", hook.read_text())
        self.assertIn("It is not GitHub's branch protection", hook.read_text())
        self.assertIs(TABLE["master"]["pushes_allowed"], True)  # the owner, Dec 30: move dev to master (Dec 29 it was: not before Actions and the branch rules are verified)


if __name__ == "__main__":
    unittest.main()
