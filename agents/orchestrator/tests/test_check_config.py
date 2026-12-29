"""check_config.py on made-up role files and on this repository's own:
python3 -m unittest discover -s agents/orchestrator/tests"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "check_config.py"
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
            return run(folder)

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


if __name__ == "__main__":
    unittest.main()
