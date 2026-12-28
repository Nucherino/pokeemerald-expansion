"""Tests of the calibration reports: python3 -m unittest discover -s agents/sim/calibration/tests

TEST_FIXTURE_made_up_controlled.csv is invented rows in the columns BAL-026's controlled runs will have. It is no
measurement; only these tests read it.
"""
import contextlib
import csv
import importlib.util
import io
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import cells as C  # noqa: E402
import check  # noqa: E402
import compare  # noqa: E402
import data  # noqa: E402
import matchup  # noqa: E402
import plan  # noqa: E402
import report  # noqa: E402
import stats  # noqa: E402
import targets  # noqa: E402

FIXTURE = HERE / "TEST_FIXTURE_made_up_controlled.csv"
RULES = targets.load()
MATCHUPS = matchup.from_baseline()


def fights(boss, type_name, advice, level, wins, total, config="aaaa", delta=0):
    return [data.Fight(boss, type_name, advice, level, n < wins, config, delta) for n in range(total)]


def find(cells, **want):
    found = [c for c in cells if c.source == C.MEASURED and all(getattr(c, k) == v for k, v in want.items())]
    assert len(found) == 1, f"{len(found)} cells for {want}"
    return found[0]


class Statistics(unittest.TestCase):
    def test_wilson_known_values(self):
        for wins, total, low, high in ((0, 10, 0.0, 27.75), (5, 10, 23.66, 76.34), (8, 10, 49.02, 94.33), (10, 10, 72.25, 100.0),
                                       (50, 50, 92.87, 100.0), (500, 1000, 46.91, 53.09)):
            got = stats.wilson(wins, total)
            self.assertAlmostEqual(got[0], low, 2, f"{wins}/{total}")
            self.assertAlmostEqual(got[1], high, 2, f"{wins}/{total}")

    def test_wilson_ends_and_faults(self):
        self.assertEqual(stats.wilson(0, 0), (0.0, 100.0))
        self.assertRaises(ValueError, stats.wilson, 11, 10)

    def test_status(self):
        band = (60, 75)
        self.assertEqual(stats.status(40, 59.9, band), stats.BELOW)
        self.assertEqual(stats.status(75.1, 90, band), stats.ABOVE)
        self.assertEqual(stats.status(60, 75, band), stats.WITHIN)
        self.assertEqual(stats.status(55, 65, band), stats.UNSURE)
        self.assertEqual(stats.status(70, 80, band), stats.UNSURE)
        self.assertEqual(stats.status(40, 60, band), stats.UNSURE)  # touches the edge from below
        self.assertEqual(stats.status(40, 90, band), stats.UNSURE)

    def test_distance_and_difference(self):
        self.assertEqual(stats.distance(50, (60, 75)), -10)
        self.assertEqual(stats.distance(80, (60, 75)), 5)
        self.assertEqual(stats.distance(70, (60, 75)), 0)
        change, low, high = stats.difference(50, 100, 70, 100)
        self.assertAlmostEqual(change, 20)
        self.assertAlmostEqual(low, 6.45, 1)  # Newcombe's interval for 70/100 against 50/100
        self.assertAlmostEqual(high, 32.53, 1)


class Rules(unittest.TestCase):
    def test_level_steps_and_bands(self):
        self.assertEqual([RULES.level_of(d) for d in (0, -1, -2, -3, -4, 1, 9, -5, -12)],
                         ["at", "below_1_2", "below_1_2", "below_3_4", "below_3_4", "over", "over", "far_below", "far_below"])
        self.assertEqual(sum(RULES.band(m, a, s) is not None for m in targets.MATCHUPS for a in targets.ADVICE for s in RULES.steps), 27)
        self.assertEqual(RULES.band("weak", "none", "below_3_4"), (0, 10))
        for nothing in (("weak", "none", "arrived"), ("weak", "none", "over"), ("weak", "as_played", "at"), ("all", "full", "at")):
            self.assertIsNone(RULES.band(*nothing))
        self.assertTrue(RULES.extreme(RULES.band("strong", "full", "at")))
        self.assertFalse(RULES.extreme(RULES.band("neutral", "full", "at")))

    def test_matchups(self):
        self.assertEqual(matchup.classify(80, 50, 70, 10), ("strong", True))  # exactly on the line
        self.assertEqual(matchup.classify(100, 50, 70, 10), ("strong", False))
        self.assertEqual(matchup.classify(60, 50, 70, 10), ("weak", True))
        self.assertEqual(matchup.classify(79, 50, 70, 10), ("neutral", True))
        self.assertEqual(matchup.classify(20, 50, 70, 10), ("weak", False))
        self.assertEqual(len(MATCHUPS), 378)
        self.assertEqual(MATCHUPS["ROXANNE_1", "FIRE"], ("weak", False))
        self.assertEqual(MATCHUPS["ROXANNE_1", "NORMAL"], ("strong", False))

    def test_the_owners_tables(self):
        self.assertEqual(check.baseline(), [])


class Reading(unittest.TestCase):
    def test_fixture(self):
        found, left_out = data.read_fights([FIXTURE], RULES.level_of)
        self.assertEqual(len(found), 13)
        self.assertEqual(sum(left_out.values()), 4, left_out)
        self.assertEqual({f.level for f in found}, {"at", "below_1_2", "below_3_4", "over"})

    def test_played_files(self):
        with tempfile.TemporaryDirectory() as folder:
            one = Path(folder) / "one.csv"
            one.write_text("phase,type,boss,advice,outcome,level_offset,seed\nsample,FIRE,ROXANNE_1,on,won,0,1\n"
                           "sample,FIRE,ROXANNE_1,off,lost,0,1\nsample,FIRE,ROXANNE_1,played,won,0,1\n"
                           "sample,FIRE,SIDNEY,-,won,0,2\nsample,FIRE,ROXANNE_1,on+gymtm,won,0,3\nsample,FIRE,ROXANNE_1,on,won,-2,4\n")
            found, left_out = data.read_fights([one], RULES.level_of)
            self.assertEqual([(f.advice, f.level) for f in found],
                             [("full", "arrived"), ("none", "arrived"), ("as_played", "arrived"), ("as_played", "arrived")])
            self.assertEqual(sum(left_out.values()), 2)
            two = Path(folder) / "two.csv"
            shutil.copy(one, two)  # two runs that don't say which they are: not to be added
            self.assertRaises(ValueError, data.read_fights, [one, two], RULES.level_of)


class Cells(unittest.TestCase):
    def test_configurations_stay_apart(self):
        found, _ = data.read_fights([FIXTURE], RULES.level_of)
        cells = C.measured(found, MATCHUPS, RULES)
        a = find(cells, config="aaaa", boss="ROXANNE_1", type="FIRE", advice="full", level="at")
        b = find(cells, config="bbbb", boss="ROXANNE_1", type="FIRE", advice="full", level="at")
        self.assertEqual((a.fights, a.wins, b.fights, b.wins), (4, 3, 1, 0))
        partial = find(cells, boss="ROXANNE_1", type="FIRE", advice="partial")
        self.assertEqual((partial.level, partial.deltas, partial.ways), ("below_1_2", "-1 -2", "mons:1 one:1 tms:1"))
        over = find(cells, type="FIRE", boss="ROXANNE_1", level="over")
        self.assertEqual((over.band, over.status), (None, C.NO_BAND))

    def test_pools(self):
        weak = [t for t in data.TYPES if MATCHUPS["ROXANNE_1", t][0] == "weak"]
        some = fights("ROXANNE_1", weak[0], "none", "at", 90, 100) + fights("ROXANNE_1", weak[1], "none", "at", 2, 20)
        pool = find(C.measured(some, MATCHUPS, RULES), boss="ROXANNE_1", type=C.ALL, matchup="weak")
        self.assertEqual((pool.status, pool.types), (C.INCOMPLETE, f"2/{len(weak)}"))
        self.assertEqual((pool.fights, pool.wins, pool.left_out), (40, 22, 80))  # 20 of each: 20 won and 2 won
        every = [f for t in weak for f in fights("ROXANNE_1", t, "none", "at", 50, 100)]
        pool = find(C.measured(every, MATCHUPS, RULES), boss="ROXANNE_1", type=C.ALL, matchup="weak")
        self.assertEqual((pool.status, pool.fights, pool.band), (stats.WITHIN, 100 * len(weak), (40, 55)))

    def test_not_measured_is_said(self):
        empty = C.unmeasured([], MATCHUPS, RULES)
        self.assertEqual(len(empty), (len(data.STORY) + 1) * 27)
        self.assertTrue(all(c.rate is None and c.fights is None for c in empty))
        route103 = [c for c in empty if c.boss == "BRENDAN_ROUTE_103_MUDKIP" and c.advice != "none"]
        self.assertEqual({c.status for c in route103}, {C.NO_ADVICE})

    def test_historical_blanks(self):
        old = C.historical(MATCHUPS, RULES)
        self.assertFalse([c for c in old if c.boss == "SIDNEY" and c.advice in ("full", "none")])
        real = next(c for c in old if c.boss == "ROXANNE_1" and c.advice == "real")
        self.assertEqual((real.fights, real.wins), (54, 36))


class Scripts(unittest.TestCase):
    def test_report_and_check(self):
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
            out = Path(folder)
            report.main([str(FIXTURE), "--out", folder, "--no-pictures"])
            self.assertEqual(check.folder(out), [])
            text = (out / "TABLES.md").read_text()
            self.assertIn("not measured", text)
            self.assertIn("2 configurations", text)  # two runs of Fire against Roxanne: not added
            with open(out / "report.csv", newline="") as file:
                rows = list(csv.DictReader(file))
            row = next(r for r in rows if r["source"] == "measured" and r["wins"] == "3")
            row["rate"] = "80"
            self.assertTrue(any("rate 80" in w for w in check.row_faults(rows)))

    @unittest.skipUnless(importlib.util.find_spec("PIL"), "the pictures need Pillow")
    def test_pictures(self):
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
            report.main([str(FIXTURE), "--out", folder])
            made = {p.name for p in Path(folder).glob("*.png")}
            self.assertIn("heatmap_full_at.png", made)
            self.assertIn("heatmap_partial_below_1_2.png", made)
            self.assertNotIn("heatmap_partial_at.png", made)  # nothing measured there

    def test_plan(self):
        band = RULES.band("weak", "none", "at")
        cell = lambda wins, total: C.judge(C.Cell(C.MEASURED, "aaaa", "ROXANNE_1", "FIRE", "weak", False, "none", "at",
                                                  fights=total, wins=wins), RULES)
        self.assertEqual(band, (40, 55))
        self.assertEqual(plan.wanted(None, 1000, 250, 1000), 250)
        self.assertEqual(plan.wanted(cell(95, 250), 1000, 250, 1000), 1000)  # 38%: the edge is inside the interval
        self.assertEqual(plan.wanted(cell(25, 250), 1000, 250, 1000), 0)  # below, for sure
        self.assertEqual(plan.wanted(cell(380, 1000), 1000, 250, 1000), 0)  # at the limit
        self.assertEqual(plan.wanted(cell(380, 1000), 5000, 250, 1000), 5000)
        units, stuck = plan.needs([], RULES, 1000, ["ROXANNE_1", "BRENDAN_ROUTE_103_MUDKIP"], ["FIRE"])
        self.assertEqual(len(units), 9 + 3)  # before Roxanne there is no advice to follow
        self.assertEqual({u[4] for u in units}, {250, 125})  # a step of two levels: half the teams at each
        self.assertEqual(sum(len(part) for part in plan.split(units, 5)), 12)
        lines = plan.commands(RULES, units, 1)
        self.assertIn("--delta -3 -4 -n 125", "\n".join(lines))

    def test_compare(self):
        weak = ("ROXANNE_1", "FIRE", "none", "at")  # band 40 to 55
        before = {c.key: c for c in C.measured(fights(*weak, 100, 1000, "old"), MATCHUPS, RULES)}
        after = {c.key: c for c in C.measured(fights(*weak, 480, 1000, "new"), MATCHUPS, RULES)}
        rows = compare.compare(before, after)
        cell = next(r for r in rows if r["old"].type == "FIRE" and r["old"].boss == "ROXANNE_1")
        self.assertEqual(cell["verdict"], "better")
        self.assertEqual(next(r for r in compare.compare(after, before) if r["old"].type == "FIRE" and r["old"].boss == "ROXANNE_1")["verdict"], "worse")
        self.assertEqual((cell["old"].fights, cell["new"].fights), (1000, 1000))


if __name__ == "__main__":
    unittest.main()
