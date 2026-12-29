"""agents/orchestrator/pre_push.py and .githooks/pre-push: the real routing table, and a made-up repository with
made-up checks and a made-up origin. No real check is run and nothing is pushed anywhere real.

    python3 -m unittest discover -s agents/orchestrator/tests
"""
import json
import os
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
SAY = '''import pathlib, sys
name = sys.argv[1]
says = pathlib.Path(f"src/{name}.says")
print(says.read_text() if says.exists() else {"lint": "lint: 0 faults", "units": "units ok", "play": "3/3 passed"}[name])
code = pathlib.Path(f"src/{name}.code")
sys.exit(int(code.read_text()) if code.exists() else 0)
'''


class Routing(unittest.TestCase):
    """agents/config/test-routing.yaml as it is in the repository."""

    def needs(self, *paths: str) -> list[str]:
        return [name for name in pre_push.needed(list(paths), TABLE)[0] if name not in ALWAYS]

    def test_twelve_changes_get_the_checks_the_table_names(self) -> None:
        for paths, expected in (
            (["app/src/pokemon.c"], ["build", "unit-tests", "smoke"]),
            (["app/data/maps/Route101/scripts.inc"], ["build", "unit-tests", "smoke", "story"]),
            (["app/src/monotype/mentor.c"], ["build", "unit-tests", "smoke", "double-ko", "story"]),
            (["app/src/battle_main.c"], ["build", "unit-tests", "smoke", "double-ko"]),
            (["app/src/data/trainers.party"], ["sets", "build", "unit-tests", "smoke"]),
            (["app/graphics/pokemon/treecko/normal.pal"], ["build", "unit-tests", "palettes", "smoke"]),
            (["agents/mcp/harness.lua"], ["tools", "build", "smoke", "server", "play-tools", "harness"]),
            (["agents/mcp/play_tools.py"], ["tools", "build", "smoke", "server", "play-tools"]),
            (["agents/players/fleet.sh"], ["tools"]),
            ([".claude/agents/coder.md", "agents/config/models.yaml"], ["config", "orchestrator-tests"]),
            (["agents/sim/calibration/report.py"], ["tools", "sets", "sim-tests", "calibration-tests", "calibration-check"]),
            (["docs/STORY.md", "agents/results/rounds.md", "README.md"], []),
            (["tests/unit/monotype.c"], ["unit-tests"]),
            (["app/README.md"], []),
            (["app/Makefile", "agents/mcp/mcp_server.py", "tests/play/check_server.py"], ["tools", "build", "unit-tests", "smoke", "server", "play-tools"]),
        ):
            with self.subTest(paths=paths):
                self.assertEqual(self.needs(*paths), expected)
                self.assertEqual(pre_push.needed(paths, TABLE)[1], [])
        self.assertEqual(list(pre_push.needed(["docs/STORY.md"], TABLE)[0]), ALWAYS)  # the three that read the whole repository run for everything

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
                                (('fail: "FAULT"', 'fail: "(FAULT"'), "its `fail` is not a pattern")):
                (root / "agents/config/test-routing.yaml").write_text(MADE_UP.replace(*change))
                with self.subTest(why=why), self.assertRaisesRegex(pre_push.No, why):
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
        self.write(".gitignore", "__pycache__/\n")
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

    def tool(self, *words: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, str(self.work / "agents/orchestrator/pre_push.py"), *words], capture_output=True, text=True, env=self.env, timeout=120)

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
        for record, why in (({"check": "lint", "commit": "1" * 40, "state": "passed", "tree_clean": True}, "its record is for another commit or another check"),
                            ({"check": "lint", "commit": change, "state": "passed", "tree_clean": False}, "it ran on a tree with changes that were not committed"),
                            ({"check": "lint", "commit": change, "state": "passed"}, "it ran on a tree with changes"),
                            ({"check": "lint", "commit": change, "state": "skipped", "by": "orchestrator", "why": "no time"}, "left out without the name of a second party (owner, qa-release)"),
                            ({"check": "lint", "commit": change, "state": "skipped", "by": "owner", "why": " "}, "left out without the name of a second party"),
                            ("not json", "its record cannot be read")):
            self.write(f"agents/results/checks/{change}/lint.json", record if isinstance(record, str) else json.dumps(record))
            tip = self.commit("a record")
            gate = self.tool("--gate", self.first, tip, "--ref", "refs/heads/dev")
            with self.subTest(why=why):
                self.assertEqual(gate.returncode, 1)
                self.assertIn(why, gate.stderr)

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
        deleted = self.push(":dev")
        self.assertNotEqual(deleted.returncode, 0)
        self.assertIn("refs/heads/dev is not deleted from here", deleted.stderr)
        self.assertEqual(self.on_dev(), ahead)
        self.write("src/game.c", "int main(void) { return 9; }\n")
        self.commit("unchecked work on a branch of its own")
        self.assertEqual(self.push("HEAD:refs/heads/claude/some-branch").returncode, 0)  # only dev and master are gated

    def test_the_table_that_is_pushed_is_the_table_that_is_used(self) -> None:
        self.write("src/game.c", "int main(void) { return 1; }\n")
        change = self.commit("a change to the game")
        self.write("agents/config/test-routing.yaml", MADE_UP.replace("checks: [units, play]", "checks: []"))  # an easier table, not committed
        gate = self.tool("--gate", self.first, change, "--ref", "refs/heads/dev")
        self.assertEqual(gate.returncode, 1)
        self.assertIn("agents/config/test-routing.yaml here is not the one in the pushed commit", gate.stderr)


class Hook(unittest.TestCase):
    def test_the_hook_file(self) -> None:
        hook = REPO / ".githooks/pre-push"
        self.assertTrue(os.access(hook, os.X_OK))
        self.assertIn("refs/heads/dev|refs/heads/master)", hook.read_text())
        self.assertIn("It is not GitHub's branch protection", hook.read_text())
        self.assertIs(TABLE["master"]["pushes_allowed"], False)  # the owner, Dec 29: not before Actions and the branch rules are verified


if __name__ == "__main__":
    unittest.main()
