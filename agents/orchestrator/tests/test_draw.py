"""draw.py: the balanced draw of a fleet's players. python3 -m unittest discover -s agents/orchestrator/tests"""
import collections
import copy
import json
import re
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import draw  # noqa: E402

SEEDS = [f"r{number}" for number in range(6, 46)]


class Draw(unittest.TestCase):
    def test_every_count_of_the_audit_for_forty_seeds(self) -> None:
        for seed in SEEDS:
            with self.subTest(seed=seed):
                games = draw.draw(seed)["games"]
                self.assertEqual(sorted((g["type"], g["starter"]) for g in games), sorted((kind, starter) for kind in draw.TYPES for starter in (0, 1, 2)))
                self.assertEqual(collections.Counter(g["temper"] for g in games), {temper: 9 for temper in draw.TEMPERS})
                self.assertEqual(collections.Counter((g["starter"], g["temper"]) for g in games), {(starter, temper): 3 for starter in (0, 1, 2) for temper in draw.TEMPERS})
                for kind in draw.TYPES:
                    self.assertEqual(len({g["temper"] for g in games if g["type"] == kind}), 3)
                self.assertEqual(collections.Counter(g["travel"] for g in games), {"explorer": 27, "flyer": 27})
                for temper in draw.TEMPERS:
                    self.assertEqual(sorted(collections.Counter(g["travel"] for g in games if g["temper"] == temper).values()), [4, 5])
                self.assertEqual({g["level"] for g in games}, {"average"})  # no other level is drawn
                self.assertEqual(draw.faults({"games": games}), [])

    def test_the_same_seed_the_same_draw_and_another_seed_another(self) -> None:
        self.assertEqual(draw.draw("r6"), draw.draw("r6"))
        self.assertEqual(draw.draw("r6", seed="again")["games"], draw.draw("r7", seed="again")["games"])
        self.assertEqual(len({json.dumps(draw.draw(seed)["games"]) for seed in SEEDS}), len(SEEDS))
        first = [(g["type"], g["starter"], g["temper"], g["travel"]) for g in draw.draw("r6")["games"][:4]]  # the numbers are SHA-256's, not Python's
        self.assertEqual(first, [("NORMAL", 0, "tinkerer", "flyer"), ("NORMAL", 1, "hurried", "flyer"), ("NORMAL", 2, "collector", "explorer"), ("FIGHTING", 0, "story", "explorer")])

    def test_no_type_keeps_a_temper_and_no_temper_a_way_of_travel(self) -> None:
        """What today's rule ties together comes apart over the rounds."""
        tempers, travel, pairs = collections.defaultdict(set), collections.defaultdict(set), set()
        for seed in SEEDS:
            for g in draw.draw(seed)["games"]:
                tempers[g["type"]].add(g["temper"])
                travel[(g["type"], g["starter"])].add(g["travel"])
                pairs.add((g["temper"], g["travel"]))
        self.assertTrue(all(len(found) == 6 for found in tempers.values()), tempers)
        self.assertTrue(all(len(found) == 2 for found in travel.values()))
        self.assertEqual(len(pairs), 12)

    def test_todays_rule_is_not_balanced(self) -> None:
        """playthrough.py's own rule, written out: the check names what the audit found (T6)."""
        today = [{"type": kind, "starter": starter, "level": "average", "temper": draw.TEMPERS[(3 * index + starter) % 6], "travel": draw.TRAVEL[(index + starter) % 2]}
                 for index, kind in enumerate(draw.TYPES) for starter in (0, 1, 2)]
        wrong = draw.faults({"games": today})
        self.assertIn("the temper explorer plays starter 0 9 times, not 3", wrong)
        self.assertIn("the temper explorer travels as 9 explorers and 0 flyers, not four and five", wrong)
        self.assertEqual(len(wrong), 24)  # every temper: one starter nine times, two never, and one way of travel only

    def test_a_draw_changed_by_hand_is_found(self) -> None:
        made = draw.draw("r6")
        def changed(change) -> list[str]:
            other = copy.deepcopy(made)
            change(other["games"])
            return draw.faults(other)
        self.assertTrue(any("not by three different tempers" in fault for fault in changed(lambda games: games[0].update(temper=games[1]["temper"]))))
        self.assertIn("26 explorers and 28 flyers, not 27 and 27", changed(lambda games: next(g for g in games if g["travel"] == "explorer").update(travel="flyer")))
        self.assertTrue(any("not every type with every starter once: 1 absent (NORMAL-0)" in fault for fault in changed(lambda games: games.pop(0))))
        self.assertTrue(any("1 absent (NORMAL-1), 1 twice" in fault for fault in changed(lambda games: games[1].update(starter=0))))
        for field, value in (("level", "expert"), ("level", "novice"), ("temper", "patient"), ("travel", "walker"), ("type", "SHADOW"), ("starter", 3), ("starter", True), ("starter", "0")):
            with self.subTest(field=field, value=value):
                self.assertIn("1 games have a type, starter, level, temper or way of travel that is not one", changed(lambda games: games[5].update({field: value})))
        for other in ({}, [], {"games": "all"}, {"games": [1, 2]}, None):
            self.assertEqual(draw.faults(other), ["it has no list of games"])
        fourth = changed(lambda games: games.append(dict(games[0])))  # one type four times, still three different tempers
        self.assertIn(f"NORMAL is played by {', '.join(g['temper'] for g in made['games'][:3])}, {made['games'][0]['temper']}, not by three different tempers", fourth)

    def test_a_draw_that_is_not_balanced_is_never_given_out(self) -> None:
        with mock.patch.object(draw, "faults", lambda made: ["one thing", "another"]), self.assertRaisesRegex(draw.No, "the draw is not balanced: one thing; another"):
            draw.draw("r6")
        with mock.patch.object(draw, "MOST_TRIES", 0), self.assertRaisesRegex(draw.No, "no balanced draw found in 0 tries"):
            draw.draw("r6")
        with self.assertRaisesRegex(draw.No, "text that can be written down"):
            draw.draw("r6", "\udcff")  # what a seed that is not UTF-8 becomes on a command line
        self.assertEqual(draw.draw("r6", "")["seed"], "")  # an empty seed is a seed, and not the round's name
        self.assertNotEqual(draw.draw("r6", "")["games"], draw.draw("r6")["games"])

    def test_the_names_are_the_launchers(self) -> None:
        source = (REPO / "agents/players/playthrough.py").read_text()
        self.assertEqual(list(draw.TEMPERS), re.findall(r'^    "(\w+)": "You ', source.split("TEMPERS = {")[1].split("}")[0], re.M))
        self.assertEqual(sorted(draw.TYPES), sorted(re.findall(r"dynmultipush Route101_Text_Type\w+, TYPE_(\w+)", (REPO / "app/data/maps/Route101/scripts.inc").read_text())))
        self.assertIn('("explorer", "flyer")', source)

    def test_the_command_line(self) -> None:
        run = lambda *words: subprocess.run([sys.executable, str(HERE.parent / "draw.py"), *words], capture_output=True, text=True)  # noqa: E731
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "draw.json"
            self.assertEqual(run("r6", "--out", str(out)).stdout.strip(), f"wrote {out}: 54 games, seed 'r6'")
            self.assertEqual(run("r6", "--seed", "", "--out", str(out)).stdout.strip(), f"wrote {out}: 54 games, seed ''")
            self.assertEqual(run("r6", "--out", str(out)).returncode, 0)
            self.assertEqual(json.loads(out.read_text()), draw.draw("r6"))
            self.assertEqual(json.loads(run("r6").stdout), draw.draw("r6"))
            self.assertEqual((run("--check", str(out)).returncode, run("--check", str(out)).stdout.strip()), (0, f"{out}: 0 faults"))
            made = json.loads(out.read_text())
            made["games"][0]["temper"] = made["games"][1]["temper"]
            out.write_text(json.dumps(made))
            done = run("--check", str(out))
            self.assertEqual(done.returncode, 1)
            self.assertIn("NORMAL is played by", done.stdout)
            out.write_text("not a draw")
            self.assertEqual((run("--check", str(out)).returncode, run().returncode, run("r6", "--check", str(out)).returncode), (2, 2, 2))


if __name__ == "__main__":
    unittest.main()
