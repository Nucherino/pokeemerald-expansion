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
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import cells as C  # noqa: E402
import check  # noqa: E402
import compare  # noqa: E402
import data  # noqa: E402
import effects  # noqa: E402
import levers  # noqa: E402
import matchup  # noqa: E402
import pacing  # noqa: E402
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

    def test_rival_wally_and_late_bosses_have_one_band(self):
        partial = RULES.band("neutral", "partial", "at")
        for advice in ("full", "partial", "none"):  # the owner, Dec 29: the mentor advises for no such fight
            self.assertEqual(RULES.band("neutral", advice, "at", "BRENDAN_ROUTE_110_MUDKIP"), partial)
            self.assertEqual(RULES.band("neutral", advice, "at", "WALLY_VR_1"), partial)
            self.assertEqual(RULES.band("neutral", advice, "at", "FLANNERY_1"), partial)  # from Flannery on, too
            self.assertEqual(RULES.band("neutral", advice, "at", "WALLACE"), partial)
        self.assertEqual(partial, (78, 88))
        self.assertNotEqual(RULES.band("neutral", "full", "at", "WATTSON_1"), partial)  # the first three keep the three
        self.assertEqual(RULES.band("neutral", "full", "at", "WATTSON_1"), RULES.band("neutral", "full", "at"))
        self.assertEqual(RULES.band("neutral", "none", "at", "all"), RULES.band("neutral", "none", "at"))
        self.assertIsNone(RULES.band("neutral", "as_played", "at", "WALLY_VR_1"))

    def test_the_saved_matchups_are_the_default(self):
        saved = matchup.from_saved()
        self.assertEqual(set(saved), set(MATCHUPS))  # every boss and type
        self.assertTrue(all(kind in ("strong", "neutral", "weak") for kind, _ in saved.values()))
        self.assertEqual(matchup.choose("measured", [], RULES)[0], saved)
        self.assertEqual(saved["BRAWLY_1", "FLYING"][0], "strong")  # the grid's 50 fights said weak
        self.assertEqual(MATCHUPS["BRAWLY_1", "FLYING"][0], "weak")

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


# -- what-if runs: made-up fights in the columns BAL-029's runs have (no measurement) --

HEAD = "phase,type,boss,advice,advice_way,mode,delta,level_offset,level,config,pair,seed,battle_seed,shape,outcome,levers,profile"


def line(type_name, i, won, advice="none", delta=0, boss="ROXANNE_1", config="base", levers="", profile="", seed=None):
    seed = i if seed is None else seed
    outcome = won if isinstance(won, str) else "won" if won else "lost"
    return (f"controlled,{type_name},{boss},{advice},,controlled,{delta},0,0,{config},{type_name}-{boss}-{i},{seed},{seed},x,{outcome},"
            f"{levers},{profile}")


def write_csv(path, lines):
    path.write_text("\n".join([HEAD, *lines]) + "\n")
    return path


def made(wins, fights=60, boss="ROXANNE_1", types=data.TYPES, **what):
    """Every type's pairs 0 to `fights`, the first wins(type) of them won."""
    return [line(t, i, i < wins(t), boss=boss, **what) for t in types for i in range(fights)]


class Levers(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name).resolve()

    def read(self, name, lines, **more):
        return data.read_fights([write_csv(self.folder / name, lines)], RULES.level_of, **more)

    def variant(self, lines, name="variant.csv"):
        found, _ = levers.read_variants([write_csv(self.folder / name, lines)], RULES)
        return found

    def rows(self, base, lines, few=50):
        fights, blocked, _ = levers.read_base([write_csv(self.folder / "base.csv", base)], None, RULES)
        (variant,) = self.variant(lines)
        return levers.compare(fights, blocked, variant, MATCHUPS, RULES, few)

    def one(self, rows, **want):
        found = [r for r in rows if all(r[k] == v for k, v in want.items())]
        self.assertEqual(len(found), 1, want)
        return found[0]

    def test_a_variant_is_kept_apart(self):
        # the same pair, seed and configuration: only the switch tells them apart, and it is not the same fight twice
        both = [line("FIRE", 0, True), line("FIRE", 0, False, levers="catch=1"), line("FIRE", 0, True, levers="catch=-1"),
                line("FIRE", 0, True, profile="baseline", seed=9), line("FIRE", 1, True, profile="easier", levers="catch=1"),
                line("FIRE", 2, True, profile="easier", boss="BRAWLY_1"), line("FIRE", 3, True, profile="easier", levers="catch=1")]
        found, left_out = self.read("mixed.csv", both)
        self.assertEqual([f.setting for f in found], ["", "catch=1", "catch=-1", "easier", "easier", "easier"])
        # "baseline" is the game: its pair 0 is the first row's fight again, and no other row is
        self.assertEqual((left_out[data.TWICE], left_out[data.DISAGREED]), (1, 0))
        cells = C.measured(found, MATCHUPS, RULES)
        roxanne = [c for c in cells if c.boss == "ROXANNE_1" and c.type == "FIRE"]
        self.assertEqual(sorted((c.setting, c.fights, c.wins) for c in roxanne),
                         [("", 1, 1), ("catch=-1", 1, 1), ("catch=1", 1, 0), ("easier", 2, 2)])
        with self.assertRaises(ValueError):
            self.read("two.csv", [line("FIRE", 0, True, profile="p", levers="catch=1"), line("FIRE", 1, True, profile="p", levers="catch=2")])
        with self.assertRaises(ValueError):  # matchups are never read across settings
            matchup.from_controlled(found, RULES, "none")

    def test_a_report_keeps_the_settings_apart(self):
        out = self.folder / "report"
        write_csv(self.folder / "mixed.csv", made(lambda t: 30) + made(lambda t: 45, levers="catch=1", config="other"))
        with mock.patch.object(report, "ROOT", self.folder), contextlib.redirect_stdout(io.StringIO()):
            report.main([str(self.folder / "mixed.csv"), "--out", str(out), "--no-pictures"])
            self.assertEqual(check.folder(out), [])
        with open(out / "report.csv", newline="") as file:
            rows = [r for r in csv.DictReader(file) if r["source"] == "measured" and r["boss"] == "ROXANNE_1" and r["type"] == "FIRE" and r["fights"]]
        self.assertEqual(sorted((r["levers"], r["wins"]) for r in rows), [("", "30"), ("catch=1", "45")])
        self.assertIn("catch=1", (out / "REPORT.md").read_text())
        self.assertNotIn("levers", writing.columns([C.Cell(C.MEASURED, "a", "ROXANNE_1", "FIRE", "weak", False, "none", "at")]))

    def test_the_paired_interval(self):
        zz = stats.Z ** 2
        change, low, high = stats.paired(0, 0, 250)  # nothing differs: Tango's interval is then z*z / (pairs + z*z)
        self.assertEqual(change, 0)
        self.assertAlmostEqual(high, 100 * zz / (250 + zz), 6)
        self.assertAlmostEqual(low, -high, 6)
        for before, after in ((5, 30), (30, 5), (3, 12), (40, 62), (0, 4), (0, 3)):
            change, low, high = stats.paired(before, after, 200)
            self.assertAlmostEqual(change, (after - before) / 2)
            self.assertTrue(low < change < high)
            # leaves out 0 exactly where McNemar's test does
            self.assertEqual(low > 0 or high < 0, abs(after - before) / math.sqrt(after + before) > stats.Z, (before, after))
            mirrored = stats.paired(after, before, 200)
            self.assertAlmostEqual(mirrored[1], -high, 6)
        self.assertEqual(stats.paired(0, 8, 8)[2], 100)
        self.assertRaises(ValueError, stats.paired, 5, 6, 10)

    def test_matched_pairs(self):
        # base: pairs 0-29 won; variant: 0-44 won, but for pair 0, lost. Pairs 60-69 are only the variant's.
        base = made(lambda t: 30)
        with_switch = [line(t, i, 0 < i < 45, levers="catch=1", config="v") for t in data.TYPES for i in range(70)]
        rows = self.rows(base, with_switch)
        cell = self.one(rows, boss="ROXANNE_1", type="FIRE", advice="none", level="at")
        self.assertEqual((cell["read"], cell["pairs"], cell["won_both"], cell["lost_both"], cell["only_before"], cell["only_after"]),
                         ("pairs", 60, 29, 15, 1, 15))
        self.assertEqual((cell["before_fights"], cell["after_fights"], cell["left_out_after"]), (60, 60, 10))
        self.assertAlmostEqual(cell["change"], 100 * 14 / 60)
        self.assertEqual((cell["change"], cell["change_low"], cell["change_high"]), stats.paired(1, 15, 60))
        weak = [t for t in data.TYPES if MATCHUPS["ROXANNE_1", t][0] == "weak"]
        pool = self.one(rows, boss="ROXANNE_1", type=C.ALL, matchup="weak", advice="none", level="at")
        self.assertEqual((pool["pairs"], pool["only_after"], pool["types"]), (60 * len(weak), 15 * len(weak), f"{len(weak)}/{len(weak)}"))
        self.assertEqual((pool["config"], pool["base_config"], pool["levers"]), ("v", "base", "catch=1"))
        every = self.one(rows, boss=C.ALL, matchup="weak", advice="none", level="at")  # only Roxanne was fought
        self.assertEqual(every["verdict"], stats.INCOMPLETE)

    def test_other_seeds_are_two_samples(self):
        base = made(lambda t: 30, types=("FIRE",))
        other = [line("FIRE", i, i < 45, levers="catch=1", config="v", seed=1000 + i) for i in range(60)]
        cell = self.one(self.rows(base, other), type="FIRE")
        self.assertEqual((cell["read"], cell["pairs"], cell["only_after"]), ("two samples", None, None))
        self.assertEqual((cell["change"], cell["change_low"], cell["change_high"]), stats.difference(30, 60, 45, 60))
        # a few pairs in common among many that are not: still two samples
        some = [line("FIRE", i, i < 45, levers="catch=1", config="v", seed=i if i < 10 else 1000 + i) for i in range(60)]
        self.assertEqual(self.one(self.rows(base, some), type="FIRE")["read"], "two samples")

    def test_one_side_and_too_few(self):
        base = made(lambda t: 30, types=("FIRE",))
        cell = self.one(self.rows(base, [line("WATER", i, True, levers="catch=1", config="v") for i in range(60)]), type="WATER")
        self.assertEqual((cell["before_fights"], cell["before_rate"], cell["change"], cell["verdict"]), (None, None, None, stats.ONE_SIDE))
        few = [line("FIRE", i, True, levers="catch=1", config="v") for i in range(20)]
        base = made(lambda t: 0, types=("FIRE",))
        self.assertEqual(self.one(self.rows(base, few), type="FIRE")["verdict"], stats.FEW)
        self.assertEqual(self.one(self.rows(base, few, few=10), type="FIRE")["verdict"], stats.PAST)  # from below the band to above it

    def test_verdicts(self):
        def judged(before, after, fights=1000, band=(40, 55)):
            sides = levers.Sides(levers.SAMPLES, *([data.Fight("ROXANNE_1", "FIRE", "none", "at", n < wins, "c")
                                                    for n in range(fights)] for wins in (before, after)), 1)
            return levers.make_row(sides, band, True, 50)["verdict"]
        self.assertEqual(judged(100, 480), stats.INTO)
        self.assertEqual(judged(100, 300), stats.TOWARD)
        self.assertEqual(judged(300, 100), stats.AWAY)
        self.assertEqual(judged(480, 700), stats.AWAY)  # thrown out of its band
        self.assertEqual(judged(100, 900), stats.PAST)
        self.assertEqual(judged(420, 540), stats.INSIDE)
        self.assertEqual(judged(100, 110), stats.UNTOLD)
        self.assertEqual(judged(400, 390), stats.UNTOLD)  # out of the band by the rate, but no change that can be told
        self.assertEqual(judged(3, 40, fights=40), stats.FEW)
        self.assertEqual(judged(100, 300, band=None), stats.UP)
        self.assertEqual(judged(300, 100, band=None), stats.DOWN)

    def test_what_a_switch_takes_away_is_left_out_of_both_sides(self):
        weak = [t for t in data.TYPES if MATCHUPS["ROXANNE_1", t][0] == "weak"]
        gone, others = weak[0], weak[1:]
        base = made(lambda t: 30 if t != gone else 60, types=weak)
        with_switch = made(lambda t: 30, types=others, levers="boss_pair=1", config="v")
        with_switch += [line(gone, i, "impossible", levers="boss_pair=1", config="v") for i in range(60)]
        pool = self.one(self.rows(base, with_switch), boss="ROXANNE_1", type=C.ALL, matchup="weak", level="at")
        self.assertEqual((pool["types"], pool["do_not_exist"], pool["before_rate"]), (f"{len(others)}/{len(others)}", 1, 50))
        self.assertEqual(pool["verdict"], stats.UNTOLD)

    def test_the_reports_and_their_check(self):
        base = made(lambda t: 5) + made(lambda t: 5, advice="full")
        write_csv(self.folder / "base.csv", base)
        write_csv(self.folder / "catch.csv", made(lambda t: 30, levers="catch=1", config="v1")
                  + made(lambda t: 30, advice="full", levers="catch=1", config="v1"))
        write_csv(self.folder / "items.csv", made(lambda t: 2, levers="boss_items=0", config="v2"))
        out = self.folder / "levers"
        with mock.patch.object(report, "ROOT", self.folder), contextlib.redirect_stdout(io.StringIO()):
            levers.main([str(self.folder / "base.csv"), "--variant", str(self.folder / "catch.csv"), str(self.folder / "items.csv"),
                         "--out", str(out), "--no-pictures"])
            self.assertEqual(check.folder(out), [])
            with open(out / "sensitivity.csv", newline="") as file:
                sums = {(r["variant"], r["by"], r["which"]): r for r in csv.DictReader(file)}
            every = sums["catch=1", "all", ""]
            self.assertEqual((every["cells"], float(every["mean_change_calculated"])), ("6", 41.67))  # 8% to 50%: 3 classes, 2 advices
            self.assertEqual(sums["catch=1", "advice", "full"]["cells"], "3")
            self.assertEqual(every["brought_in"], "1")  # only weak types without advice have a band around 50%
            self.assertGreater(float(every["closed_calculated"]), 0)
            self.assertLess(float(sums["boss_items=0", "all", ""]["closed_calculated"]), 0)
            text = (out / "ADJUSTMENTS.md").read_text()
            roxanne = text[text.index("## Roxanne"):]
            self.assertLess(roxanne.index("| catch=1 |"), roxanne.index("| boss_items=0 |"))  # best first
            self.assertNotIn("should", text + (out / "SENSITIVITY.md").read_text())

            with open(out / "levers.csv", newline="") as file:
                rows = list(csv.DictReader(file))
            row = next(r for r in rows if r["read"] == "pairs" and r["variant"] == "catch=1")
            self.assertEqual(check.lever_faults(rows), [])
            row["change"] = "1"
            self.assertTrue(any("change 1 is not after less before" in w for w in check.lever_faults(rows)))
            (out / "SENSITIVITY.md").write_text("by hand")
            self.assertTrue(any("SENSITIVITY.md is not what" in w for w in check.folder(out)))

    def test_the_base_is_the_game_as_it_is(self):
        write_csv(self.folder / "base.csv", [line("FIRE", 0, True), line("FIRE", 0, True, levers="catch=1", config="v")])
        fights, _, left_out = levers.read_base([self.folder / "base.csv"], None, RULES)
        self.assertEqual((len(fights), sum(left_out.values())), (1, 1))
        with self.assertRaises(ValueError):  # no switch in a variant's file
            self.variant([line("FIRE", 0, True)])
        write_csv(self.folder / "two.csv", [line("FIRE", 0, True), line("FIRE", 1, True, config="new")])
        with self.assertRaises(ValueError):
            levers.read_base([self.folder / "two.csv"], None, RULES)
        names = [v.name for v in self.variant([line("FIRE", 0, True, levers="catch=1", config=c) for c in ("v1", "v2")])]
        self.assertEqual(names, ["catch=1 [v1]", "catch=1 [v2]"])

    @unittest.skipUnless(importlib.util.find_spec("PIL"), "the pictures need Pillow")
    def test_lever_pictures(self):
        write_csv(self.folder / "base.csv", made(lambda t: 5))
        write_csv(self.folder / "one.csv", made(lambda t: 30, levers="catch=1", config="v1"))
        write_csv(self.folder / "other.csv", made(lambda t: 30, levers="catch=-1", config="v2"))
        out = self.folder / "levers"
        with contextlib.redirect_stdout(io.StringIO()):
            levers.main([str(self.folder / "base.csv"), "--variant", str(self.folder / "one.csv"), "--variant",
                         str(self.folder / "other.csv"), "--out", str(out)])
        self.assertEqual({p.name for p in out.glob("lever_*")},
                         {f"lever_{n}.{e}" for n in ("catch_1", "catch_minus1") for e in ("png", "svg")})

    def test_compare_reads_a_variant_after(self):
        write_csv(self.folder / "base.csv", made(lambda t: 5))
        write_csv(self.folder / "with.csv", made(lambda t: 30, levers="catch=1", config="v1"))
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            compare.main([str(self.folder / "base.csv"), str(self.folder / "with.csv")])
        self.assertIn("`base`, the game as it is", printed.getvalue())
        self.assertIn("with `catch=1`", printed.getvalue())
        write_csv(self.folder / "mixed.csv", [line("FIRE", 0, True), line("FIRE", 0, True, levers="catch=1")])
        with self.assertRaises(SystemExit):
            compare.main([str(self.folder / "base.csv"), str(self.folder / "mixed.csv")])

    def test_plan_for_a_variant(self):
        write_csv(self.folder / "base.csv", made(lambda t: 30, types=("FIRE",)))
        write_csv(self.folder / "with.csv", [line("FIRE", i, i < 5, levers="catch=1", config="v") for i in range(1000)])

        def printed(*args):
            with contextlib.redirect_stdout(io.StringIO()) as out:
                plan.main([*args, "--bosses", "roxanne_1", "--types", "fire", "--by", "type"])
            return out.getvalue()

        lines = printed("--lever", "catch=1", "--lever", "advised_tm=0")  # by name, whatever the order they were given in
        self.assertIn("--mode controlled --lever advised_tm=0 catch=1 --bosses ROXANNE_1 --types FIRE", lines)
        self.assertIn("--out agents/results/lever_advised_tm_0_catch_1_m1.csv", lines)
        # only the run's own fights count: the base's 60 do not, and the variant's 1,000 do
        fought = [str(self.folder / "base.csv"), str(self.folder / "with.csv")]
        self.assertIn("-n 250", printed(*fought, "--lever", "catch=2"))
        self.assertNotIn("--advice none --delta 0 ", printed(*fought, "--lever", "catch=1"))
        self.assertIn("--advice full partial none --delta 0 -n 250", printed(str(self.folder / "with.csv")))
        self.assertIn("--profile easier --bosses", printed("--profile", "easier"))
        self.assertIn("lever_easier_m1.csv", printed("--profile", "easier"))
        self.assertNotIn("--profile", printed("--profile", "baseline"))
        with self.assertRaises(SystemExit):
            printed("--lever", "catch")


class Pacing(unittest.TestCase):
    def test_where_players_stand(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(report, "ROOT", Path(folder).resolve()), \
                contextlib.redirect_stdout(io.StringIO()):
            folder = Path(folder).resolve()
            (folder / "real.csv").write_text(
                "boss,type,matchup,advice,level,delta,advised,advised_of,advised_tm,games,won\n"
                "ROXANNE_1,FIRE,weak,partial,over,2,1,2,0,2,2\nROXANNE_1,FIRE,weak,partial,at,0,1,2,0,2,1\n"
                "ROXANNE_1,WATER,strong,none,below_1_2,-2,0,2,0,5,1\nROXANNE_1,BUG,weak,none,far_below,-6,0,2,0,1,0\n"
                "SIDNEY,BUG,weak,,at,0,0,0,0,4,4\n")
            write_csv(folder / "controlled.csv", made(lambda t: 30) + made(lambda t: 15, delta=-1)
                      + made(lambda t: 60, levers="catch=1", config="v"))
            (folder / "offsets.csv").write_text("phase,type,boss,advice,outcome,level,level_offset,seed\n" + "".join(
                f"sample,{t},ROXANNE_1,played,{'won' if offset else 'lost'},{14 + offset},{offset},{seed}\n"
                for t in data.TYPES for seed, offset in enumerate((0, -2))))
            out = folder / "pacing"
            pacing.main([str(folder / "controlled.csv"), str(folder / "offsets.csv"), "--real", str(folder / "real.csv"),
                         "--out", str(out)])
            self.assertEqual(check.folder(out), [])
            with open(out / "pacing.csv", newline="") as file:
                rows = list(csv.DictReader(file))
            text = (out / "PACING.md").read_text()

        def row(**want):
            found = [r for r in rows if all(r[k] == v for k, v in want.items())]
            self.assertEqual(len(found), 1, want)
            return found[0]
        real = dict(boss="ROXANNE_1", source="real")
        self.assertEqual(row(**real, step="", advice="")["median_delta"], "-2.0")  # ten games: -6, five -2, two 0, two 2
        self.assertEqual((row(**real, step="below_1_2")["share"], row(**real, step="far_below")["share"]), ("50.0", "10.0"))
        self.assertEqual((row(**real, step="", advice="partial")["share"], row(**real, step="", advice="full")["share"]), ("40.0", "0.0"))
        self.assertFalse([r for r in rows if r["boss"] == "SIDNEY" and r["advice"]])  # not known away from the Gyms
        at = row(boss="ROXANNE_1", source="controlled", step="at", advice="none")
        self.assertEqual((at["fights"], at["wins"], at["types"]), (str(18 * 60), str(18 * 30), "18/18"))  # the switch is left out
        self.assertEqual((row(source="offset", step="-2")["rate"], row(source="offset", step="+0")["rate"]), ("100.0", "0.0"))
        self.assertIn("Not fought by the controlled run, at any boss: above the ace, 3-4 below, 5 or more below.", text)
        self.assertIn("| Roxanne | above the ace | 20% | 2/2 |  |  |  |", text)
        self.assertIn("with switches", text)


if __name__ == "__main__":
    unittest.main()
