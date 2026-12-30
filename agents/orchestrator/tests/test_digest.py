"""digest.py: counts of interview answers, on made-up games and on round 4's stored ones.
python3 -m unittest discover -s agents/orchestrator/tests"""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import digest  # noqa: E402

ONE = """- [2:29, 3 badges] Q: How did your fight with Flannery go: too hard, too easy or fair? | A: Fair, but long | and close.
- [3:16, 3 badges] Q: During the Norman fight, what did you notice about the VS screen and the type aura? | A: I did not watch it myself; an earlier session played it.
- [4:00, 1 badge] Q: What is your favourite colour? | A: Blue.

a line someone added by hand
- [5:00, 5 badges] Q: How much training did you need between your two losses to Winona, and was it a chore? | A: Two hours on Route 119.
"""


class Made(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        games = [{"name": "fire-average-0-t", "type": "FIRE"}, {"name": "water-average-1-t", "type": "WATER"}, {"name": "grass-average-2-t", "type": "GRASS"}]
        (self.root / "agents/results/rounds/t1").mkdir(parents=True)
        (self.root / "agents/results/rounds/t1/manifest.json").write_text(json.dumps({"games": games, "counts": {"answers": 5}}))
        for name, text in (("fire-average-0-t", ONE), ("water-average-1-t", "- [0:40, 0 badges] Q: How did the pace of the first hour feel? | A: Quick.\n")):
            (self.root / "agents/saved_runs" / name).mkdir(parents=True)
            (self.root / "agents/saved_runs" / name / "interview.md").write_text(text)

    def test_what_it_counts(self) -> None:
        made = digest.collect("t1", self.root)
        self.assertEqual((made["answers"], made["answers_in_manifest"], made["games"]), (5, 5, 3))
        self.assertEqual(made["games_without_an_answer"], ["grass-average-2-t"])  # said, not left out
        self.assertEqual(made["lines_not_read"], ["fire-average-0-t/interview.md, line 5"])
        self.assertEqual(made["by_badge"], {"0": 1, "1": 1, "3": 2, "5": 1})
        self.assertEqual(made["by_type"], {"FIRE": 4, "WATER": 1})
        self.assertEqual(made["by_theme"], {"boss fight": 2, "look and feel": 1, "choice of Pokemon": 0, "training": 1, "pace and reward": 1, "none of them": 1})
        self.assertEqual(made["questions_with_several_themes"], 1)  # the training question also names two losses
        self.assertEqual(made["theme_by_badge"]["boss fight"], {"3": 1, "5": 1})
        self.assertEqual(made["second_hand_by_theme"]["look and feel"], 1)
        said = digest.summary(made)
        self.assertEqual(said[0], "t1: 5 answers from 3 games; 1 games without one; 1 lines not read")

    def test_a_count_that_is_not_the_manifests_is_said(self) -> None:
        path = self.root / "agents/results/rounds/t1/manifest.json"
        path.write_text(path.read_text().replace('"answers": 5', '"answers": 9'))
        self.assertIn("5 answers from 3 games (THE MANIFEST SAYS 9)", digest.summary(digest.collect("t1", self.root))[0])

    def test_the_check_fails_on_a_count_that_is_not_the_manifests(self) -> None:
        path = self.root / "agents/results/rounds/t1/manifest.json"
        stored = path.with_name("interviews.json")
        with mock.patch.object(digest, "REPO", self.root), mock.patch.object(digest.collect, "__defaults__", (self.root,)), contextlib.redirect_stdout(io.StringIO()) as said:
            self.assertEqual((digest.main(["t1"]), digest.main(["t1", "--check"])), (0, 0))
            path.write_text(path.read_text().replace('"answers": 5', '"answers": 9'))
            self.assertEqual(digest.main(["t1"]), 0)  # the stored digest is what the answers give, and still not the manifest's number
            before = stored.read_bytes()
            self.assertEqual(digest.main(["t1", "--check"]), 1)
        self.assertIn("agents/results/rounds/t1/manifest.json counts 9 answers and the stored ones are 5", said.getvalue())
        self.assertEqual(stored.read_bytes(), before)

    def run_main(self, *arguments: str) -> tuple[int, str]:
        with mock.patch.object(digest, "REPO", self.root), mock.patch.object(digest.collect, "__defaults__", (self.root,)), contextlib.redirect_stdout(io.StringIO()) as said:
            code = digest.main(list(arguments))
        return code, said.getvalue()

    def test_the_first_hand_file_of_a_new_round(self) -> None:
        path = self.root / "agents/results/rounds/t1/first_hand.json"
        self.assertEqual(self.run_main("t1", "--check")[0], 1)
        self.assertFalse(path.exists())  # --check writes nothing
        self.assertEqual(self.run_main("t1")[0], 0)
        made = json.loads(path.read_text())
        fire, water = "fire-average-0-t/interview.md, line ", "water-average-1-t/interview.md, line "
        self.assertEqual((made["round"], made["answers"], made["second_hand"], made["second_hand_share"]), ("t1", 5, 1, 0.2))
        self.assertEqual(made["first_hand_by_theme"], {  # line 2 of the fire game, the second-hand one, is in no list
            "boss fight": {"count": 2, "answers": [fire + "1", fire + "6"]},
            "look and feel": {"count": 0, "answers": []},
            "choice of Pokemon": {"count": 0, "answers": []},
            "training": {"count": 1, "answers": [fire + "6"]},
            "pace and reward": {"count": 1, "answers": [water + "1"]},
            "none of them": {"count": 1, "answers": [fire + "3"]}})
        self.assertEqual(self.run_main("t1", "--check")[0], 0)
        path.unlink()
        code, said = self.run_main("t1", "--check")
        self.assertEqual(code, 1)
        self.assertIn("agents/results/rounds/t1/first_hand.json is not what the stored answers give: run digest.py t1 again", said)
        self.assertNotIn("interviews.json is not", said)

    def test_a_round_stored_before_the_first_hand_file_gets_none(self) -> None:
        folder = self.root / "agents/results/rounds/r4"
        (self.root / "agents/results/rounds/t1").rename(folder)
        stored = folder / "interviews.json"
        stored.write_text(json.dumps(digest.collect("r4", self.root), indent=1, ensure_ascii=False) + "\n")
        before = stored.read_bytes()
        self.assertEqual(self.run_main("r4", "--check")[0], 0)
        self.assertEqual(self.run_main("r4")[0], 0)
        self.assertEqual(stored.read_bytes(), before)
        self.assertEqual(sorted(file.name for file in folder.iterdir()), ["interviews.json", "manifest.json"])

    def test_no_manifest(self) -> None:
        with self.assertRaisesRegex(digest.No, "manifest.json cannot be read: run `python3 agents/orchestrator/aggregate.py t2` first"):
            digest.collect("t2", self.root)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual((digest.main(["../r4"]), digest.main(["nothing-of-the-kind"])), (2, 2))


class Round4(unittest.TestCase):
    def test_the_stored_answers_and_the_stored_digest(self) -> None:
        made = digest.collect("r4")
        self.assertEqual((made["answers"], made["answers_in_manifest"], made["games"], made["lines_not_read"], made["games_without_an_answer"]), (959, 959, 126, [], []))
        self.assertEqual(sum(made["by_badge"].values()), 959)
        self.assertEqual((sum(made["by_type"].values()), len(made["by_type"])), (959, 18))
        self.assertEqual(sum(made["by_theme"].values()), 959 + sum(  # a question with two themes is counted under both
            len([theme for theme, words in digest.THEMES.items() if __import__("re").search(words, question, __import__("re").I)]) - 1
            for question in self.questions() if any(__import__("re").search(words, question, __import__("re").I) for words in digest.THEMES.values())))
        self.assertLess(made["by_theme"]["none of them"], 10)
        self.assertEqual(json.loads((REPO / "agents/results/rounds/r4/interviews.json").read_text()), made)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(digest.main(["r4", "--check"]), 0)

    def test_the_second_hand_answers(self) -> None:
        folder = REPO / "agents/results/rounds/r4"
        stored, each = (folder / "interviews.json").read_bytes(), []
        made = digest.collect("r4", each=each)
        listed = digest.first_hand("r4", each)
        self.assertEqual((listed["answers"], listed["second_hand"], listed["second_hand_share"]), (959, 276, 0.288))
        counts = {theme: entry["count"] for theme, entry in listed["first_hand_by_theme"].items()}
        self.assertEqual(counts["look and feel"], 194 - 139)
        for theme, marked in made["second_hand_by_theme"].items():
            self.assertEqual(counts[theme], made["by_theme"][theme] - marked, theme)
        self.assertEqual(len({where for entry in listed["first_hand_by_theme"].values() for where in entry["answers"]}), 959 - 276)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(digest.main(["r4", "--check"]), 0)
        self.assertEqual(stored, (json.dumps(made, indent=1, ensure_ascii=False) + "\n").encode())
        self.assertEqual(stored, (folder / "interviews.json").read_bytes())
        self.assertFalse((folder / "first_hand.json").exists())

    def questions(self) -> list[str]:
        return [digest.LINE.fullmatch(line)[4] for folder in sorted((REPO / "agents/saved_runs").glob("*-r4?"))
                for line in (folder / "interview.md").read_text(errors="replace").splitlines() if digest.LINE.fullmatch(line)]

    def test_nothing_asks_the_proposed_questions(self) -> None:
        """The twelve scaled questions are a proposal: no script reads them."""
        import conf
        proposal = conf.load(REPO / "agents/config/questions.proposed.yaml")
        self.assertIs(proposal["in_force"], False)
        self.assertEqual([entry["tracks"] for entry in proposal["questions"]],
                         ["enjoyment", "difficulty", "fairness", "frustration", "satisfaction", "freedom to build a team", "variety", "pacing", "grinding", "clarity",
                          "engagement", "wish to replay"])
        for entry in proposal["questions"]:
            self.assertEqual(sorted(entry), ["asks", "five", "one", "tracks"])
        for path in [*(REPO / "agents").rglob("*.py"), *(REPO / "agents").rglob("*.sh"), *(REPO / "tests").rglob("*.py")]:
            if "saved_runs" not in path.parts and "runs" not in path.parts and path.name != "test_digest.py":
                self.assertNotIn("questions.proposed", path.read_text(errors="replace"), path)


if __name__ == "__main__":
    unittest.main()
