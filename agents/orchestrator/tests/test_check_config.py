"""check_config.py on made-up role files and on this repository's own:
python3 -m unittest discover -s agents/orchestrator/tests"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "check_config.py"
REPO = Path(__file__).resolve().parents[3]
ENTRIES = ["mcp__claude-code-remote", "CronCreate", "CronDelete", "CronList", "ScheduleWakeup", "RemoteTrigger"]
LINE = "disallowedTools: " + ", ".join(ENTRIES)


def run(*args: object) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, SCRIPT, *map(str, args)], capture_output=True, text=True)


class CheckConfig(unittest.TestCase):
    def check(self, *header: str, body: str = "You do a job.") -> subprocess.CompletedProcess:
        """Runs the check on a folder with one role file made of these header lines."""
        with tempfile.TemporaryDirectory() as folder:
            roles = Path(folder) / ".claude/agents"
            roles.mkdir(parents=True)
            (roles / "made-up.md").write_text("\n".join(["---", "name: made-up", *header, "---", body, ""]))
            return run(folder, "--only", "session_tools")

    def assert_fault(self, done: subprocess.CompletedProcess, *words: str) -> None:
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        for word in (".claude/agents/made-up.md", *words):
            self.assertIn(word, done.stdout)

    def test_the_repository(self) -> None:
        done = run()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("team-lead", done.stdout)

    def test_file_with_the_line(self) -> None:
        done = self.check(LINE, "tools: Read, Bash")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("made-up", done.stdout)

    def test_file_without_the_line(self) -> None:
        self.assert_fault(self.check("model: sonnet"), "lacks", *ENTRIES)

    def test_one_entry_missing(self) -> None:
        for entry in ENTRIES:
            with self.subTest(entry):
                line = "disallowedTools: " + ", ".join(e for e in ENTRIES if e != entry)
                self.assert_fault(self.check(line), "lacks " + entry)

    def test_line_below_the_header_does_not_count(self) -> None:
        self.assert_fault(self.check(body=LINE), "lacks")

    def test_tools_line_names_one(self) -> None:
        for tools in (["tools: Read, CronCreate"], ["tools: [Read, \"CronCreate\"]"], ["tools:", "  - Read", "  - CronCreate"]):
            with self.subTest(tools):
                self.assert_fault(self.check(LINE, *tools), "tools names CronCreate")

    def test_tools_line_names_one_tool_of_the_server(self) -> None:
        tool = "mcp__claude-code-remote__create_session"
        self.assert_fault(self.check(LINE, "tools: Read, " + tool), "tools names " + tool)

    def test_no_role_files(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            done = run(folder)
        self.assertEqual(done.returncode, 1, done.stdout + done.stderr)
        self.assertIn("no role file found", done.stdout)


class Seats(unittest.TestCase):
    """The rule `seats` on a copy of this repository's own role files, launchers, guide and settings."""
    FILES = [".claude/agents", "agents/config", "agents/players/batch.sh", "agents/players/playthrough.py",
             "agents/players/interview.py", "agents/players/fleet.sh", "agents/players/keep.sh", "agents/teams/README.md"]

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        for file in self.FILES:
            source, target = REPO / file, self.root / file
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(source, target) if source.is_dir() else shutil.copy(source, target)

    def change(self, file: str, old: str, new: str) -> None:
        path = self.root / file
        text = path.read_text()
        self.assertEqual(text.count(old), 1, f"{file}: {old!r}")
        path.write_text(text.replace(old, new))

    def faults(self) -> list[str]:
        done = run(self.root, "--only", "seats")
        lines = done.stdout.splitlines()
        self.assertEqual(done.returncode, 1 if len(lines) > 1 else 0, done.stdout + done.stderr)
        return lines[:-1]

    def test_the_copy_as_it_is(self) -> None:
        self.assertEqual(self.faults(), [])

    def test_one_thing_changed_by_hand(self) -> None:
        for file, old, new, said in (
                (".claude/agents/coder.md", "model: sonnet", "model: opus", ".claude/agents/coder.md: model is 'opus', and models.yaml says 'sonnet'"),
                (".claude/agents/team-lead.md", "effort: medium", "effort: high", ".claude/agents/team-lead.md: effort is 'high'"),
                (".claude/agents/inspector.md", "maxTurns: 30", "maxTurns: 300", ".claude/agents/inspector.md: maxTurns is '300'"),
                ("agents/players/batch.sh", "--model ${MODEL:-haiku}", "--model ${MODEL:-sonnet}", "agents/players/batch.sh: its own model is 'haiku and sonnet', and models.yaml says 'haiku'"),
                ("agents/players/batch.sh", "--effort ${EFFORT:-high}", "--effort ${EFFORT:-low}", "agents/players/batch.sh: its own effort is 'high and low'"),
                ("agents/players/interview.py", '"--model", "sonnet"', '"--model", "haiku"', "agents/players/interview.py: its own model is 'haiku'"),
                ("agents/players/playthrough.py", 'add_argument("--effort", default="low"', 'add_argument("--effort", default="high"',
                 "agents/players/playthrough.py: its own effort is 'high'"),
                ("agents/config/models.yaml", "    model: opus\n", "    model: fable\n", ".claude/agents/senior-coder.md: model is 'opus', and models.yaml says 'fable'"),
                ("agents/config/models.yaml", "in_force: true", "in_force: false", "models.yaml cannot be used"),
                ("agents/config/models.yaml", "  agents/players/interview.py:\n    seat: interviewer\n    model: sonnet\n    effort: low\n", "",
                 "the launcher agents/players/interview.py carries a model of its own and is not listed"),
                ("agents/config/models.proposed.yaml", "in_force: false", "in_force: true", "models.proposed.yaml: it must say in_force: false"),
                ("agents/teams/README.md", "`coder`: Sonnet, high effort", "`coder`: Opus, high effort", "agents/teams/README.md: for the seat coder it says Opus, high, and models.yaml says Sonnet, high"),
                ("agents/teams/README.md", "| Player | Haiku, high effort", "| Player | Sonnet, low effort", "agents/teams/README.md: for the seat player it says Sonnet, low, and models.yaml says Haiku, high")):
            with self.subTest(file=file, new=new):
                before = (self.root / file).read_text()
                self.change(file, old, new)
                faults = self.faults()
                (self.root / file).write_text(before)
                self.assertTrue(any(said in fault for fault in faults), faults)

    def test_what_got_past_the_first_version(self) -> None:
        """The reviewer's hand-made changes of Dec 29, each of which the rule then called 0 faults."""
        player = "    launcher: agents/players/batch.sh\n    model: haiku\n    effort: high\n"
        listed = "  agents/players/batch.sh:\n    seat: player\n    model: haiku\n"
        add = lambda text: (lambda before: before + text)  # noqa: E731
        swap = lambda old, new: (lambda before: self.swapped(before, old, new))  # noqa: E731
        for file, change, said in (
                ("agents/config/models.yaml", swap(player, player.replace("haiku", "sonnet").replace("high", "medium")),
                 "the seat player says sonnet, medium, and its launcher agents/players/batch.sh is listed with haiku, high"),
                ("agents/config/models.yaml", swap("    launcher: agents/players/interview.py\n    model: sonnet\n", "    launcher: agents/players/interview.py\n    model: opus\n"),
                 "the seat interviewer says opus, low, and its launcher agents/players/interview.py is listed with sonnet, low"),
                ("agents/config/models.yaml", swap(listed, listed.replace("haiku", "opus")),
                 "the seat player says haiku, high, and its launcher agents/players/batch.sh is listed with opus, high"),
                ("agents/config/models.yaml", swap("    launcher: agents/players/batch.sh\n", "    launcher: agents/players/keep.sh\n"),
                 "the seat player names the launcher agents/players/keep.sh, which is not listed for it"),
                ("agents/config/models.yaml", swap("seats:\n", "seats:\n  shadow:\n    role_file: .claude/agents/coder.md\n    model: opus\n    effort: high\n    max_turns: 150\n"),
                 "the seats shadow and coder name one role file: .claude/agents/coder.md"),
                ("agents/players/batch.sh", lambda before: before.replace("--tag ${TAG:-high}", "--tag ${TAG:-high} --model opus"),
                 "agents/players/batch.sh: its model is set in a way this check does not know"),
                ("agents/players/batch.sh", add("MODEL=opus\n"), "agents/players/batch.sh: a line sets MODEL or EFFORT itself: MODEL=opus"),
                ("agents/players/fleet.sh", add("    export EFFORT=low\n"), "agents/players/fleet.sh: a line sets MODEL or EFFORT itself: export EFFORT=low"),
                ("agents/players/interview.py", add('more = ["--model", "opus"]\n'), "agents/players/interview.py: its own model is 'opus and sonnet'"),
                ("agents/players/playthrough.py", add('command += ["--model", "opus"]\n'), "agents/players/playthrough.py: its model is set in a way this check does not know"),
                (".claude/agents/coder.md", swap("model: sonnet\n", "model: opus\nmodel: sonnet\n"), ".claude/agents/coder.md: its header says model 2 times, not once"),
                ("agents/teams/README.md", add("| Second coder | `coder`: Opus, high effort | | |\n"),
                 "agents/teams/README.md: for the seat coder it says Opus, high and Sonnet, high, and models.yaml says Sonnet, high"),
                ("agents/mcp/reads_it.py", add("open('agents/config/models.proposed.yaml')\n"), "agents/mcp/reads_it.py: it names models.proposed.yaml"),
                (".claude/settings.local.json", add('{"env": {"SEATS": "agents/config/models.proposed.yaml"}}\n'), ".claude/settings.local.json: it names models.proposed.yaml")):
            with self.subTest(file=file, said=said):
                path = self.root / file
                before = path.read_text() if path.exists() else None
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(change(before or ""))
                faults = self.faults()
                path.write_text(before) if before is not None else path.unlink()
                self.assertTrue(any(said in fault for fault in faults), faults)
        self.assertEqual(self.faults(), [])

    def test_what_got_past_the_second_version(self) -> None:
        """More of the reviewer's hand-made changes, each called 0 faults until the rule knew them."""
        add = lambda text: (lambda before: before + text)  # noqa: E731
        sets = "a line sets MODEL or EFFORT itself"
        for file, change, said in (
                ("agents/players/batch.sh", add(": ${MODEL:=opus}\n"), sets), ("agents/players/batch.sh", add('export X=1 "MODEL=opus"\n'), sets),
                ("agents/players/batch.sh", add("read MODEL < /tmp/model\n"), sets), ("agents/players/batch.sh", add("read -r EFFORT\n"), sets),
                ("agents/players/fleet.sh", add("declare -x MODEL=opus\n"), sets), ("agents/players/fleet.sh", add("export ANTHROPIC_MODEL=opus\n"), sets),
                ("agents/players/fleet.sh", add("CLAUDE_CODE_EFFORT_LEVEL=max claude -p hi\n"), sets), ("agents/players/keep.sh", add("MODEL+=x\n"), sets),
                ("agents/players/batch.sh", lambda before: before.replace("--tag ${TAG:-high}", "--tag ${TAG:-high} -m opus"), "agents/players/batch.sh: its model is set in a way this check does not know"),
                ("agents/players/playthrough.py", add('args.model = "opus"\n'), "agents/players/playthrough.py: its model is set in a way this check does not know"),
                ("agents/players/playthrough.py", add('parser.set_defaults(model="opus")\n'), "agents/players/playthrough.py: its model is set in a way this check does not know"),
                ("agents/players/playthrough.py", add('os.environ["ANTHROPIC_MODEL"] = "opus"\n'), "agents/players/playthrough.py: its model is set in a way this check does not know"),
                ("agents/players/playthrough.py", add('args.effort = "max"\n'), "agents/players/playthrough.py: its effort is set in a way this check does not know"),
                ("agents/players/playthrough.py", add('command += ["--effort=max"]\n'), "agents/players/playthrough.py: its effort is set in a way this check does not know"),
                ("agents/players/interview.py", add('command += ["-m", "opus"]\n'), "agents/players/interview.py: its model is set in a way this check does not know"),
                ("agents/players/interview.py", add('command += ["--model=opus"]\n'), "agents/players/interview.py: its model is set in a way this check does not know"),
                ("agents/teams/README.md", add("| Analyst | `analyst`: Opus, high effort | | |\n"), "agents/teams/README.md: it gives a model and an effort for analyst, which is not a seat in models.yaml"),
                ("agents/teams/README.md", add("| Coder | `coder`: opus at high effort | | |\n"), "agents/teams/README.md: 1 of its lines about the seat coder do not give its model and effort as `Model, effort effort`"),
                ("agents/teams/README.md", add("| Player | Opus at max effort | | |\n"), "agents/teams/README.md: 1 of its lines about the seat player do not give its model and effort"),
                ("agents/players/playthrough.py", add('os.environ["CLAUDE_CODE_EFFORT_LEVEL"] = "high"\n'), "agents/players/playthrough.py: its effort is set in a way this check does not know"),
                ("agents/players/playthrough.py", add('os.putenv("CLAUDE_CODE_EFFORT_LEVEL", "max")\n'), "agents/players/playthrough.py: its effort is set in a way this check does not know"),
                ("Makefile", add("SEATS := agents/config/models.proposed.yaml\n"), "Makefile: it names models.proposed.yaml"),
                ("app/Makefile", add("SEATS := agents/config/models.proposed.yaml\n"), "app/Makefile: it names models.proposed.yaml"),
                (".github/workflows/ci.yml", add("      run: cat agents/config/models.proposed.yaml\n"), ".github/workflows/ci.yml: it names models.proposed.yaml"),
                ("start.sh", add("cat agents/config/models.proposed.yaml\n"), "start.sh: it names models.proposed.yaml"),
                ("agents/config/seats.json", add('{"read": "models.proposed.yaml"}\n'), "agents/config/seats.json: it names models.proposed.yaml"),
                ("agents/config/resources.yaml", add("# see models.proposed.yaml\n"), "agents/config/resources.yaml: it names models.proposed.yaml")):
            with self.subTest(file=file, said=said):
                path = self.root / file
                before = path.read_text() if path.exists() else None
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(change(before or ""))
                faults = self.faults()
                path.write_text(before) if before is not None else path.unlink()
                self.assertTrue(any(said in fault for fault in faults), faults)
        self.assertEqual(self.faults(), [])

    def swapped(self, text: str, old: str, new: str) -> str:
        self.assertEqual(text.count(old), 1, old)
        return text.replace(old, new)

    def test_a_role_file_no_seat_names(self) -> None:
        (self.root / ".claude/agents/analyst.md").write_text("---\nname: analyst\nmodel: fable\neffort: high\n---\n")
        self.assertIn(".claude/agents/analyst.md: no seat in models.yaml names this role file", self.faults())

    def test_a_seat_whose_role_file_is_gone(self) -> None:
        (self.root / ".claude/agents/doc-keeper.md").unlink()
        self.assertTrue(any("the seat doc-keeper names a role file that is not there" in fault for fault in self.faults()))

    def test_a_script_that_reads_the_proposal(self) -> None:
        (self.root / "agents/players/new.py").write_text('SEATS = "agents/config/models.proposed.yaml"\n')
        self.assertEqual(self.faults(), ["agents/players/new.py: it names models.proposed.yaml, which nothing that runs may read"])

    def test_no_settings_file(self) -> None:
        (self.root / "agents/config/models.yaml").unlink()
        self.assertTrue(self.faults()[0].startswith("agents/config/models.yaml cannot be used"))


if __name__ == "__main__":
    unittest.main()
