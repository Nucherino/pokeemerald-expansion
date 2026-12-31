"""team_digest.py: what a round's players left, sorted by team, on a made-up round and on round 4's stored games.
python3 -m unittest discover -s agents/orchestrator/tests"""
import ast
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import team_digest  # noqa: E402

FIRE = {
    "interview.md": """- [0:30, 0 badges] Q: About the story: what is happening? | A: A villain wants the sea.
- [1:00, 1 badge] Q: About the pace: what dragged? | A: The routes.
- [2:00, 3 badges] Q: How did your fight with Flannery go? | A: Fair.
- [2:30, 3 badges] Q: About the weather: was it nice? | A: Yes.
a line someone added by hand
- [3:00, 3 badges] Q: About what you saw: the gym picture? | A: Unfinished.
""",
    "bugs.md": """- [1:01, 1 badges, RustboroCity_Gym (4, 2), bug-1.png] (review) 6/10. The story of the gym puzzle was too hard.
- [1:02, 1 badges, RustboroCity_Gym (4, 2), bug-2.png] (ui) The bag is crowded and the START menu is fine.
- [1:03, 1 badges, title screen, bug-3.png] (bug) The door does nothing.

- [1:04, 1 badges, Route104 (1, -1), album/0001.png] (auto) the whole screen is one colour
- [1:05, 1 badges, Route104 (1, 1)] (idea) Add more berries.
not a report
- [1:06, 1 badges, Route104 (1, 1), bug-6.png] (issue) The trainers were unfairly strong, and the sprite is clipped.
""",
    "hints.md": "- [1:07, 1 badges, Route104] Where is the boat?\nfree text\n",
    "stops.log": "noway 100 Route104 {'x': 1} to='Dewford'\nloop 200 Route104 more\nloop 300 map 1.2 more\nbroken\n",
    "status.json": json.dumps({"maps": ["Route104", "RustboroCity_Gym"]}),
}
WATER = {"status.json": json.dumps({"maps": ["Route104"]})}
MAPS = {"group_order": ["gMapGroup_Out", "gMapGroup_In"], "gMapGroup_Out": ["Route104", "Route105"], "gMapGroup_In": ["RustboroCity_Gym", "OldaleTown_House1"]}


class Made(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        games = [{"name": "fire-average-0-t"}, {"name": "water-average-1-t"}]
        self.write("agents/results/rounds/t1/manifest.json", json.dumps({"games": games}))
        self.write("app/data/maps/map_groups.json", json.dumps(MAPS))
        for name, files in (("fire-average-0-t", FIRE), ("water-average-1-t", WATER)):
            for file, text in files.items():
                self.write(f"agents/saved_runs/{name}/{file}", text)
        self.write("agents/saved_runs/fire-average-0-t/shots/bug-1.png", "")
        self.write("agents/saved_runs/fire-average-0-t/shots/bug-2.png", "")

    def write(self, path: str, text: str) -> None:
        (self.root / path).parent.mkdir(parents=True, exist_ok=True)
        (self.root / path).write_text(text, encoding="utf-8")

    def files(self) -> list[str]:
        return sorted(str(path.relative_to(self.root)) for path in self.root.rglob("*"))

    def run_main(self, *arguments: str) -> tuple[int, str, str]:
        with contextlib.redirect_stdout(io.StringIO()) as said, contextlib.redirect_stderr(io.StringIO()) as why:
            code = team_digest.main(list(arguments), self.root)
        return code, said.getvalue(), why.getvalue()

    def test_the_counts_by_team_and_the_reports_under_several_or_none(self) -> None:
        said = self.run_main("t1")[1]
        for line in ("t1: 2 games; 5 interview answers, 6 reports, 1 hints, 3 stops",
                     "  balance: 1 answers, 2 reports, 0 hints, 0 stops",
                     "  story: 2 answers, 1 reports, 1 hints, 0 stops",
                     "  text: 0 answers, 0 reports, 0 hints, 0 stops",
                     "  maps: 1 answers, 1 reports, 1 hints, 3 stops",
                     "  sprites: 1 answers, 1 reports, 0 hints, 0 stops",
                     "  ui: 1 answers, 1 reports, 0 hints, 0 stops",
                     "  animation: 0 answers, 0 reports, 0 hints, 0 stops",
                     "  bugs: 0 answers, 1 reports, 0 hints, 0 stops",
                     "  tools: 0 answers, 0 reports, 0 hints, 3 stops",
                     "reports under several teams: 2; under no team: 2"):
            self.assertIn(line + "\n", said)
        teams = {report["line"]: report["teams"] for report in team_digest.collect("t1", self.root)["entries"]["reports"]}
        self.assertEqual(teams, {1: ["balance", "story", "maps"], 2: ["ui"], 3: ["bugs"], 5: [], 6: [], 8: ["balance", "sprites"]})

    def test_a_line_that_cannot_be_read_is_counted_and_named(self) -> None:
        self.write("agents/saved_runs/water-average-1-t/status.json", "{")
        said = self.run_main("t1")[1]
        self.assertIn("lines and files not read: 5\n", said)
        for where in ("fire-average-0-t/interview.md, line 5", "fire-average-0-t/bugs.md, line 7", "fire-average-0-t/hints.md, line 2",
                      "fire-average-0-t/stops.log, line 4", "water-average-1-t/status.json"):
            self.assertIn(f"  not read: {where}\n", said)

    def test_answers_go_by_their_opener(self) -> None:
        made = team_digest.collect("t1", self.root)
        self.assertEqual([(answer["topic"], answer["teams"]) for answer in made["entries"]["answers"]],
                         [("the story", ["story"]), ("the pace", ["balance", "story"]), (None, []), ("the weather", []), ("what you saw", ["sprites", "ui", "maps"])])
        said = self.run_main("t1")[1]
        self.assertIn("answers without an opener (no team): 1; with a topic the table does not hold: 1\n", said)
        self.assertIn("  topic not in the table: fire-average-0-t/interview.md:4 (About the weather)\n", said)

    def test_the_digest_says_how_many_reports_named_their_team(self) -> None:
        self.assertIn("reports that named their team: 0\n", self.run_main("t1")[1])
        self.write("agents/saved_runs/water-average-1-t/bugs.md", "- [1:00, 1 badges, Route104 (1, 1), bug-1.png] (review) [maps] The maze of the story.\n")
        self.assertIn("reports that named their team: 1\n", self.run_main("t1")[1])
        self.assertIn("water-average-1-t/bugs.md:1  (review, Badges 1, Route104) [maps] The maze of the story.\n", self.run_main("t1", "--team", "maps")[1])
        self.assertNotIn("water-average-1-t/bugs.md", self.run_main("t1", "--team", "story")[1])

    def test_what_no_game_met(self) -> None:
        self.assertEqual(team_digest.collect("t1", self.root)["never_entered"], {"gMapGroup_Out": ["Route105"], "gMapGroup_In": ["OldaleTown_House1"]})
        said = self.run_main("t1")[1]
        self.assertIn("  places: 2 entered; 2 of 4 maps entered by no game (--team maps names them)\n    by group: Out 1, In 1\n", said)
        self.assertIn("  topics without any answer: the fight, your team, training, the words, the places\n", said)
        self.assertIn("    the story: 1 (1/0/0/0/0/0/0/0/0)\n", said)
        self.assertIn("    what you saw: 1 (0/0/0/1/0/0/0/0/0)\n", said)
        self.assertIn("the START menu 1,", said)
        self.assertIn("the bag, two pockets 1,", said)
        self.assertRegex(said, r"named by none: .*the DexNav")
        self.assertNotRegex(said, r"named by none: .*the bag")
        self.assertIn("  pictures: 2 reports keep one (3 name one that is not stored); by team: balance 1, story 1, text 0, maps 1, sprites 0, "
                      "ui 1, animation 0, bugs 0, no team 0\n", said)
        self.assertIn("agents/results/album/ is not there: no sheet\n", said)
        self.write("agents/results/album/map-01.png", "")
        self.write("agents/results/album/index.csv", "")
        self.assertIn("agents/results/album/ holds 1 sheets", self.run_main("t1")[1])

    def test_a_teams_entries(self) -> None:
        maps = self.run_main("t1", "--team", "maps")[1]
        self.assertIn("maps no game entered, by group:\n  Out: Route105\n  In: OldaleTown_House1\n", maps)
        self.assertIn("  2 games: Route104\n  1 games: RustboroCity_Gym\n", maps)
        self.assertIn("fire-average-0-t/bugs.md:1  (review, Badges 1, RustboroCity_Gym) 6/10. The story of the gym puzzle was too hard.\n", maps)
        self.assertIn("fire-average-0-t/hints.md:1  (hint, Badges 1, Route104) Where is the boat?\n", maps)
        self.assertIn("fire-average-0-t/interview.md:6  (about what you saw, Badges 3) Unfinished.\n", maps)
        self.assertIn("  fire-average-0-t/stops.log:1  Route104: 2 (loop 1, noway 1)\n  fire-average-0-t/stops.log:3  map 1.2: 1 (loop 1)\n", maps)
        animation = self.run_main("t1", "--team", "animation")[1]
        self.assertIn("a play round cannot show this: no player sees motion or hears sound, so nothing in a round speaks for or against an animation.\n", animation)
        self.assertNotIn("bugs.md:", animation)
        self.assertNotIn("cannot show", self.run_main("t1", "--team", "story")[1])

    def test_out_writes_one_file_and_without_it_nothing(self) -> None:
        before = self.files()
        self.assertEqual(self.run_main("t1")[0], 0)
        self.assertEqual(self.run_main("t1", "--team", "story")[0], 0)
        self.assertEqual(self.files(), before)
        self.assertEqual(self.run_main("t1", "--out", str(self.root / "made/here"))[0], 0)
        self.assertEqual(self.files(), sorted([*before, "made", "made/here", "made/here/teams.json"]))
        made = json.loads((self.root / "made/here/teams.json").read_text(encoding="utf-8"))
        self.assertIn({"game": "fire-average-0-t", "file": "hints.md", "line": 1, "badge": 1, "place": "Route104"}, made["teams"]["story"])
        self.assertEqual(len(made["teams"]["tools"]), 3)
        self.assertEqual([(entry["file"], entry["line"]) for entry in made["under_no_team"]],
                         [("interview.md", 3), ("interview.md", 4), ("bugs.md", 5), ("bugs.md", 6)])
        self.assertEqual(made["no_game_met"]["maps_never_entered"], {"gMapGroup_Out": ["Route105"], "gMapGroup_In": ["OldaleTown_House1"]})

    def test_out_under_stored_evidence_is_refused(self) -> None:
        (self.root / "link").symlink_to(self.root / "agents/saved_runs/fire-average-0-t")
        (self.root / "other").mkdir()
        (self.root / "linked-file").mkdir()
        (self.root / "linked-file/teams.json").symlink_to(self.root / "agents/results/teams.json")
        before = self.files()
        for folder in ("agents/results", "agents/results/rounds/t1", "agents/saved_runs/new", "other/../agents/saved_runs", "link", "link/new", "linked-file"):
            code, said, why = self.run_main("t1", "--out", str(self.root / folder))
            self.assertEqual((code, said), (2, ""), folder)
            self.assertIn("stored evidence is never added to; name another folder", why)
        self.assertEqual(self.files(), before)

    def test_no_manifest(self) -> None:
        code, _, why = self.run_main("t2")
        self.assertEqual(code, 2)
        self.assertIn("manifest.json cannot be read", why)
        self.assertIn("'../t1' is not a round", self.run_main("../t1")[2])


class Rules(unittest.TestCase):
    def test_the_docstring_says_what_it_is_not(self) -> None:
        self.assertIn("What it is not: it does not understand", team_digest.__doc__)

    def test_a_battle_puzzle_or_a_screens_layout_is_not_about_a_place(self) -> None:
        for text in ("Flannery was a real puzzle.", "A cleaner layout would help the party screen."):
            self.assertNotIn("maps", team_digest.sort_line("bugs.md", f"- [1:00, 1 badges, title screen] (ui) {text}")["teams"], text)
        for text in ("The Gym puzzle room is long.", "Victory Road's boulder puzzles dragged."):
            self.assertIn("maps", team_digest.sort_line("bugs.md", f"- [1:00, 1 badges, title screen] (ui) {text}")["teams"], text)

    def test_a_report_that_names_its_team_stands_under_that_team_only(self) -> None:
        line = "- [1:00, 1 badges, RustboroCity_Gym (4, 2), bug-1.png] ({}) {}"
        for kind, team in (("review", "story"), ("review", "text"), ("review", "maps"), ("bug", "balance"), ("ui", "sprites")):
            made = team_digest.sort_line("bugs.md", line.format(kind, f"[{team}] The story's text box was too hard in the maze."))
            self.assertEqual((made["teams"], made["named"]), ([team], team), kind)
        for text in ("The story was too hard.", "[bag] The story was too hard.", "[tools] The story was too hard.", "A [text] box about the story was too hard."):
            made = team_digest.sort_line("bugs.md", line.format("review", text))
            self.assertIsNone(made["named"], text)
            self.assertIn("balance", made["teams"], text)
            self.assertIn("story", made["teams"], text)

    def test_the_report_tool_takes_the_teams_this_script_knows(self) -> None:
        tree = ast.parse((REPO / "agents/mcp/play/notes.py").read_text(encoding="utf-8"))
        allowed = [ast.literal_eval(node.value) for node in tree.body if isinstance(node, ast.Assign)
                   and any(getattr(target, "id", None) == "REPORT_TEAMS" for target in node.targets)]
        self.assertEqual(sorted(allowed[0]), sorted(team_digest.NAMED_TEAMS))
        self.assertLessEqual(team_digest.NAMED_TEAMS, set(team_digest.TEAMS))

    def test_every_screen_of_the_badge_note_has_a_word(self) -> None:
        self.assertEqual(sorted(team_digest.SCREEN_WORDS), sorted(team_digest.screens()))

    def interviewer_openers(self) -> list[str]:
        """The openers in interview.py's TOPICS, read from its text whatever the table's shape; none: it has no such table."""
        tree = ast.parse((REPO / "agents/players/interview.py").read_text(encoding="utf-8"))
        return [node.value for assign in tree.body if isinstance(assign, (ast.Assign, ast.AnnAssign))
                and any(getattr(target, "id", None) == "TOPICS" for target in getattr(assign, "targets", [getattr(assign, "target", None)]))
                for node in ast.walk(assign) if isinstance(node, ast.Constant) and isinstance(node.value, str) and re.fullmatch(r"About [^:]+:", node.value)]

    def test_every_opener_of_the_interviewer_has_a_row(self) -> None:
        source = (REPO / "agents/players/interview.py").read_text(encoding="utf-8")
        if not re.search(r"^TOPICS\b", source, re.M):
            self.skipTest("agents/players/interview.py has no table TOPICS yet (it comes with another ticket): there are no openers to pair with")
        self.assertEqual(sorted(self.interviewer_openers()), sorted(f"About {topic}:" for topic in team_digest.TOPIC_TEAMS))


class Round4(unittest.TestCase):
    def test_the_stored_games_read_only(self) -> None:
        status = lambda: subprocess.run(["git", "status", "--porcelain", "--untracked-files=all", "agents"], cwd=REPO, capture_output=True,  # noqa: E731
                                        text=True, check=True, env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"}).stdout
        before = status()
        with contextlib.redirect_stdout(io.StringIO()) as said:
            self.assertEqual(team_digest.main(["r4"]), 0)
        self.assertIn("r4: 126 games; 959 interview answers, 2186 reports, 206 hints, 1799 stops\nlines and files not read: 0\n", said.getvalue())
        self.assertIn("answers without an opener (no team): 959;", said.getvalue())
        made = team_digest.collect("r4")
        games = [game["name"] for game in json.loads((REPO / "agents/results/rounds/r4/manifest.json").read_text())["games"]]
        lines = sum(bool(line.strip()) for game in games for line in (REPO / "agents/saved_runs" / game / "bugs.md").read_text(errors="replace").split("\n"))
        unread = sum("/bugs.md" in where for where in made["not_read"])
        self.assertEqual(len(made["entries"]["reports"]) + unread, lines)
        for team in team_digest.TEAMS:
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(team_digest.main(["r4", "--team", team]), 0)
        self.assertEqual(status(), before)

    def test_no_teams_words_take_more_than_a_third_of_the_reviews(self) -> None:
        reviews = [report for report in team_digest.collect("r4")["entries"]["reports"] if report["kind"] == "review"]
        for team in team_digest.WORDS:
            self.assertLess(sum(team in report["teams"] for report in reviews) / len(reviews), 1 / 3, team)


if __name__ == "__main__":
    unittest.main()
