"""An answer to a team's question is filed in bugs.md as a review: interview.py and bosses.py, which want the player's
own opinion, leave it out. On made-up lines; nothing is started.
python3 -m unittest discover -s agents/orchestrator/tests"""
import ast
import importlib.util
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

REPO = Path(__file__).resolve().parents[3]
LINE = "- [1:00, {} badges, RustboroCity_Gym (4, 2), bug-1.png] (review) {}\n"


def load(name: str) -> types.ModuleType:
    """A script of agents/players as a module of its own: what a test sets on it, and what it imports, stays here."""
    spec = importlib.util.spec_from_file_location(f"{name}_bug_lines", REPO / "agents/players" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    folders = [str(REPO / "agents/players"), str(REPO / "agents/mcp")]
    with mock.patch.object(sys, "path", folders + sys.path), mock.patch.dict(sys.modules):
        spec.loader.exec_module(module)
    return module


def allowed() -> tuple:
    """The report tool's teams, read from notes.py's text: importing it would load the game's tools."""
    tree = ast.parse((REPO / "agents/mcp/play/notes.py").read_text(encoding="utf-8"))
    return next(ast.literal_eval(node.value) for node in tree.body if isinstance(node, ast.Assign)
                and any(getattr(target, "id", None) == "REPORT_TEAMS" for target in node.targets))


class Readers(unittest.TestCase):
    """Each script has its own copy of the lines that tell a team's answer: the same lines go through both."""
    OWN = "6/10. The gym was fair."

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.interview, self.bosses = load("interview"), load("bosses")
        self.interview.RUNS = Path(folder.name)
        self.interview.status = lambda name: {"state": "playing", "badges": 2, "playtime": 7300}
        (self.interview.RUNS / "one").mkdir()

    def read(self, *texts: str) -> tuple[list[str], list[str]]:
        """(the last review the interviewer is told of, the boss table's lines on the scores)"""
        filed = "".join(LINE.format(1, text) for text in texts)
        (self.interview.RUNS / "one/bugs.md").write_text(filed)
        told = self.interview.facts("one")[0]
        last = [line.partition(": ")[2] for line in told.splitlines() if line.startswith("the player's last review: ")]
        return last, self.bosses.scores({"fire-average-0-t": ([], "", {}, filed)})

    def test_both_leave_out_a_teams_answer(self) -> None:
        for team in allowed():
            last, scores = self.read(self.OWN, f"[{team}] 9/10 for the villain.")
            self.assertEqual(last, [self.OWN], team)
            self.assertIn("| 1 | 1 | 6.0 | 6 | 6 |", scores, team)
            last, scores = self.read(f"[{team}] 9/10 for the villain.")
            self.assertEqual(last, [], team)
            self.assertIn("No review with a score out of 10 yet.", scores, team)

    def test_both_read_a_players_review_as_before(self) -> None:
        for text in ("8/10. More of this.", "[bag] 8/10, it is crowded.", "8/10. The sign read [story] on it.", "8/10. I wrote ] (review) [maps] on a wall."):
            last, scores = self.read(self.OWN, text)
            self.assertEqual(last, [text])
            self.assertIn("| 1 | 2 | 7.0 | 6 | 8 |", scores, text)

    def test_the_teams_are_those_the_report_tool_takes(self) -> None:
        self.assertEqual(self.interview.REPORT_TEAMS, allowed())
        self.assertEqual(self.bosses.REPORT_TEAMS, allowed())


if __name__ == "__main__":
    unittest.main()
