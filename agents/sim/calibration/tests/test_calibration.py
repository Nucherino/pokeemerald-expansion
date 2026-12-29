"""Tests of the calibration reports: python3 -m unittest discover -s agents/sim/calibration/tests

TEST_FIXTURE_made_up_controlled.csv is invented rows in the columns BAL-026's controlled runs will have. It is no
measurement; only these tests read it.
"""
import contextlib
import csv
import importlib.util
import io
import math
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
import writing  # noqa: E402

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

    def test_matchups_read_again(self):
        def boss_fights(fire, fights_each):
            return [f for t in data.TYPES
                    for f in fights("ROXANNE_1", t, "as_played", "arrived", fire if t == "FIRE" else 125, fights_each, "new", None)]
        again, unread = matchup.reread(boss_fights(225, 250), RULES)
        self.assertEqual((len(again), unread), (18, 0))
        self.assertEqual(again["ROXANNE_1", "FIRE"][0]["matchup"], "strong")  # 90% against about 52%
        self.assertEqual(MATCHUPS["ROXANNE_1", "FIRE"][0], "weak")  # the preliminary class is not touched
        self.assertEqual(matchup.reread(boss_fights(125, 200), RULES), ({}, 0))  # under 250 fights
        lacking = [f for f in boss_fights(225, 250) if f.type != "ICE"]
        self.assertEqual(matchup.reread(lacking, RULES), ({}, 17))

    def test_matchups_from_controlled_fights(self):
        def fights(boss, wins_of):  # 300 fights a type without advice, 100 a level step
            return [data.Fight(boss, t, "none", level, i < wins_of(t), "c1", delta=0)
                    for t in data.TYPES for level in RULES.steps for i in range(100)]
        # Fire wins 90 of 100, Water 10, the other sixteen 50: the line is 50, so Fire is strong and Water weak
        found = fights("ROXANNE_1", lambda t: {"FIRE": 90, "WATER": 10}.get(t, 50))
        classes, kept = matchup.from_controlled(found, RULES, "none")
        self.assertEqual(classes["ROXANNE_1", "FIRE"], ("strong", False))
        self.assertEqual(classes["ROXANNE_1", "WATER"], ("weak", False))
        self.assertEqual(classes["ROXANNE_1", "GRASS"][0], "neutral")
        self.assertNotIn("ROXANNE_1", kept)
        self.assertIn("BRAWLY_1", kept)  # not fought: the grid's class stays
        self.assertEqual(classes["BRAWLY_1", "FIRE"], MATCHUPS["BRAWLY_1", "FIRE"])
        # advice is another question: fights with advice do not count for "none", and too few fights class nothing
        with_advice = [data.Fight(f.boss, f.type, "full", f.level, f.won, f.config, delta=0) for f in found]
        self.assertIn("ROXANNE_1", matchup.from_controlled(with_advice, RULES, "none")[1])
        self.assertNotIn("ROXANNE_1", matchup.from_controlled(with_advice, RULES, "all")[1])
        self.assertIn("ROXANNE_1", matchup.from_controlled(found, RULES, "none", enough=301)[1])
        self.assertEqual(matchup.choose("baseline", found, RULES)[0], MATCHUPS)
        with self.assertRaises(ValueError):  # two configurations are never added
            matchup.from_controlled(found + [data.Fight("ROXANNE_1", "FIRE", "none", RULES.steps[0], True, "c2", delta=0)], RULES, "none")

    def test_the_owners_tables(self):
        self.assertEqual(check.baseline(), [])


class Reading(unittest.TestCase):
    def test_fixture(self):
        impossible = set()
        found, left_out = data.read_fights([FIXTURE], RULES.level_of, impossible)
        self.assertEqual(len(found), 13)
        self.assertEqual((sum(left_out.values()), left_out[data.TWICE]), (6, 1), left_out)
        self.assertEqual(impossible, {("ROXANNE_1", "GHOST", "none", -3), ("ROXANNE_1", "GHOST", "none", -4)})
        self.assertEqual(C.no_step(impossible, RULES), {("ROXANNE_1", "GHOST", "none", "below_3_4")})
        self.assertEqual({f.level for f in found}, {"at", "below_1_2", "below_3_4", "over"})

    def test_a_packed_file_reads_the_same(self):
        import gzip
        with tempfile.TemporaryDirectory() as folder:
            packed = Path(folder) / "sim_made_up_controlled.csv.gz"
            with gzip.open(packed, "wb") as file:
                file.write(FIXTURE.read_bytes())
            plain, _ = data.read_fights([FIXTURE], RULES.level_of)
            found, _ = data.read_fights([packed], RULES.level_of)
        self.assertEqual(len(found), len(plain))
        self.assertEqual(sorted(f.won for f in found), sorted(f.won for f in plain))
        self.assertGreater(len(found), 0)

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
            self.assertEqual({f.config for f in found}, {"one"})

    def test_files_without_a_config_are_named_by_their_tag(self):
        with tempfile.TemporaryDirectory() as folder:
            head = "phase,type,boss,advice,outcome,seed\n"
            names = ("sim_r5b_FIRE.csv", "sim_r5t_FIRE.csv", "sim_r5t_WATER.csv", "again/sim_r5t_FIRE.csv")
            (Path(folder) / "again").mkdir()
            for name in names:
                (Path(folder) / name).write_text(head + f"sample,{name.split('_')[-1][:-4]},ROXANNE_1,played,won,1\n")
            found, left_out = data.read_fights([Path(folder) / n for n in names], RULES.level_of)
            self.assertEqual(sorted((f.config, f.type) for f in found), [("r5b", "FIRE"), ("r5t", "FIRE"), ("r5t", "WATER")])
            self.assertEqual(left_out[data.TWICE], 1)

    def test_a_pair_is_one_fight(self):
        with tempfile.TemporaryDirectory() as folder:
            head = "phase,type,boss,advice,advice_way,mode,delta,config,pair,seed,battle_seed,shape,outcome\n"
            row = lambda advice, way, delta, pair, seed, outcome, config="c": (
                f"sample,FIRE,ROXANNE_1,{advice},{way},controlled,{delta},{config},{pair},{seed},{seed},x,{outcome}\n")
            one, two = Path(folder) / "machine.csv", Path(folder) / "topup.csv"
            one.write_text(head + row("full", "", 0, 1, 10, "won") + row("full", "", 0, 2, 11, "lost"))
            # pair 1 again (same outcome), pair 2 with another; then fights that are not the same: a new pair, another
            # step, another advice, another way, another configuration.
            two.write_text(head + row("full", "", 0, 1, 99, "won") + row("full", "", 0, 2, 11, "won") + row("full", "", 0, 3, 12, "won")
                           + row("full", "", -1, 1, 10, "won") + row("none", "", 0, 1, 10, "won") + row("partial", "mons", 0, 1, 10, "won")
                           + row("partial", "tms", 0, 1, 10, "won") + row("full", "", 0, 1, 10, "won", "d"))
            found, left_out = data.read_fights([one, two], RULES.level_of)
            self.assertEqual(len(found), 8)
            self.assertEqual((left_out[data.TWICE], left_out[data.DISAGREED]), (1, 1))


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
        self.assertEqual({c.status for c in route103}, {C.NO_CELL})

    def test_a_level_that_cannot_exist(self):
        cells = C.build([], RULES, MATCHUPS, {("ROXANNE_1", "GHOST", "none", -3), ("ROXANNE_1", "GHOST", "none", -4)})
        self.assertEqual(find(cells, boss="ROXANNE_1", type="GHOST", advice="none", level="below_3_4").status, C.NO_CELL)
        group = MATCHUPS["ROXANNE_1", "GHOST"][0]  # its pool does not wait for it
        others = [t for t in data.TYPES if MATCHUPS["ROXANNE_1", t][0] == group and t != "GHOST"]
        some = [f for t in others for f in fights("ROXANNE_1", t, "none", "below_3_4", 5, 10, delta=-3)]
        gone = C.no_step({("ROXANNE_1", "GHOST", "none", d) for d in (-3, -4)}, RULES)
        pool = find(C.measured(some, MATCHUPS, RULES, gone), boss="ROXANNE_1", type=C.ALL, matchup=group)
        self.assertNotEqual(pool.status, C.INCOMPLETE)
        only_three = {("ROXANNE_1", "FIRE", "none", -4)}
        units, _ = plan.by_type([], RULES, 1000, ["ROXANNE_1"], ["FIRE"], only_three)
        self.assertEqual([u[4:6] for u in units if u[2:4] == ("below_3_4", "none")], [(250, (-3,))])
        units, _ = plan.by_type([], RULES, 1000, ["ROXANNE_1"], ["FIRE"], only_three | {("ROXANNE_1", "FIRE", "none", -3)})
        self.assertFalse([u for u in units if u[2:4] == ("below_3_4", "none")])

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

    def test_plan_by_type(self):
        band = RULES.band("weak", "none", "at")
        cell = lambda wins, total: C.judge(C.Cell(C.MEASURED, "aaaa", "ROXANNE_1", "FIRE", "weak", False, "none", "at",
                                                  fights=total, wins=wins), RULES)
        self.assertEqual(band, (40, 55))
        self.assertEqual(plan.wanted(None, 1000, 250, 1000), 250)
        self.assertEqual(plan.wanted(cell(95, 250), 1000, 250, 1000), 1000)  # 38%: the edge is inside the interval
        self.assertEqual(plan.wanted(cell(25, 250), 1000, 250, 1000), 0)  # below, for sure
        self.assertEqual(plan.wanted(cell(380, 1000), 1000, 250, 1000), 0)  # at the limit
        self.assertEqual(plan.wanted(cell(380, 1000), 5000, 250, 1000), 5000)
        units, stuck = plan.by_type([], RULES, 1000, ["ROXANNE_1", "BRENDAN_ROUTE_103_MUDKIP"], ["FIRE"])
        self.assertIn("--mode controlled", "\n".join(plan.commands(RULES, units, 1)))
        self.assertEqual(len(units), 9 + 3)  # before Roxanne there is no advice to follow
        self.assertEqual({u[4] for u in units}, {250, 125})  # a step of two levels: half the teams at each
        self.assertEqual(sum(len(part) for part in plan.split(units, 5)), 12)
        lines = plan.commands(RULES, units, 1)
        self.assertIn("--delta -3 -4 -n 125", "\n".join(lines))

    def test_plan_by_pool(self):
        weak = [t for t in data.TYPES if MATCHUPS["ROXANNE_1", t][0] == "weak"]
        share = math.ceil(250 / len(weak))
        units, pools, stuck = plan.by_pool([], MATCHUPS, RULES, 1000, ["ROXANNE_1"], data.TYPES)
        self.assertEqual((pools, stuck), (27, 0))
        mine = [u for u in units if u[1:4] == ("ROXANNE_1", "at", "none") and u[0] in weak]
        self.assertEqual({(u[0], u[4], u[6]) for u in mine}, {(t, share, share) for t in weak})
        half = next(u for u in units if u[0] == weak[0] and u[2:4] == ("below_1_2", "none"))
        self.assertEqual((half[4], half[5], half[6]), (math.ceil(share / 2), (-1, -2), 2 * math.ceil(share / 2)))
        # A pool is judged as cells.py counts it: here 38% with its interval across the edge at 40, so it goes to 1,000.
        def fought(wins, each):
            return C.measured([f for t in weak for f in fights("ROXANNE_1", t, "none", "at", wins, each)], MATCHUPS, RULES)
        at = lambda found: [u for u in plan.by_pool(found, MATCHUPS, RULES, 1000, ["ROXANNE_1"], data.TYPES)[0]
                            if u[1:4] == ("ROXANNE_1", "at", "none") and u[0] in weak]
        found = fought(19, 50)
        self.assertEqual(find(found, boss="ROXANNE_1", type=C.ALL, matchup="weak").status, stats.UNSURE)
        self.assertEqual({u[6] for u in at(found)}, {math.ceil(1000 / len(weak)) - 50})
        self.assertEqual(at(fought(5, 50)), [])  # 10%: below, for sure
        # One type lacking: the pool is not measured, and only that type has fights to catch up on.
        lacking = C.measured([f for t in weak[1:] for f in fights("ROXANNE_1", t, "none", "at", 25, 250)], MATCHUPS, RULES)
        self.assertEqual([(u[0], u[6]) for u in at(lacking)], [(weak[0], share)])
        only, _, _ = plan.by_pool([], MATCHUPS, RULES, 1000, ["ROXANNE_1"], [weak[0]])
        self.assertEqual({u[0] for u in only}, {weak[0]})

    def test_first_pass(self):
        units = plan.first_pass(RULES, 40, data.STORY, data.TYPES)
        self.assertEqual(len(units), (21 * 9 - 6) * 18)  # before Roxanne there is only "no advice"
        self.assertEqual({(u[2], u[4], len(u[5])) for u in units}, {("at", 40, 1), ("below_1_2", 20, 2), ("below_3_4", 20, 2)})
        self.assertEqual(sum(u[6] for u in units), 40 * len(units))
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            plan.main(["--first", "40", "--machines", "18"])
        self.assertIn(f"{40 * len(units):,} fights", printed.getvalue())
        self.assertIn("# machine 18:", printed.getvalue())
        named = plan.commands(RULES, [u for u in units if u[0] in ("NORMAL", "FIRE")], 3, "r/c_{type}.csv")
        self.assertEqual({line.split("--out ")[1].split()[0] for line in named}, {"r/c_NORMAL.csv", "r/c_FIRE.csv"})
        for line in named:
            self.assertEqual(line.split("--types ")[1].split()[1], "--advice")  # one type a line, into its file

    def test_report_lists_pools_first(self):
        found = [f for t in data.TYPES for f in fights("ROXANNE_1", t, "none", "at", 5, 250)]
        cells = C.build(found, RULES, MATCHUPS)
        lines = "\n".join(writing.out_of_band([c for c in cells if c.source == C.MEASURED and c.fights and c.band], RULES))
        self.assertLess(lines.index("### Pooled cells"), lines.index("all weak types"))
        self.assertLess(lines.index("all weak types"), lines.index("### Boss x type cells"))
        self.assertIn("Roxanne · Normal (strong", lines[lines.index("### Boss x type cells"):])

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
