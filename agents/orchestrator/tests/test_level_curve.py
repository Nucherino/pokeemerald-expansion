"""level_curve.py: the experience formula against sums by hand, a made-up party file, and the campaign of today's game."""
import contextlib
import io
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import level_curve  # noqa: E402

GAME = level_curve.Game()
TABLE = level_curve.growth_table(level_curve.REPO, "medium-fast")


def run(*arguments: str) -> tuple:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = level_curve.main(list(arguments))
    return code, out.getvalue(), err.getvalue()


def plan_file(folder: str, text: str) -> str:
    path = Path(folder) / "plan.txt"
    path.write_text(text, encoding="utf-8")
    return str(path)


class Formula(unittest.TestCase):
    """A foe of yield 100. The game's scaling factor of n is n^2.5 / 4: 50 -> 4419, 60 -> 6971, 70 -> 10249."""

    def gain(self, foe: int, member: int, sent: bool = True, boost: float = 1.0) -> int:
        return level_curve.Member(GAME, TABLE, member, boost).gain(100, foe, sent)

    def test_foe_at_the_member_level(self):
        self.assertEqual(self.gain(20, 20), 401)  # 100 * 20 / 5 = 400, times 4419 / 4419, plus 1

    def test_foe_above(self):
        self.assertEqual(self.gain(30, 20), 883)  # 600 * 10249 / 6971 = 882.1

    def test_foe_below(self):
        self.assertEqual(self.gain(20, 30), 254)  # 400 * 4419 / 6971 = 253.6

    def test_member_not_sent_out(self):
        self.assertEqual(self.gain(30, 20, sent=False), 442)  # half of 600 first: 300 * 10249 / 6971 = 441.1

    def test_boost(self):
        self.assertEqual(self.gain(20, 20, boost=1.2), 481)

    def test_growth_tables_at_100(self):
        made = {growth: level_curve.growth_table(level_curve.REPO, growth)[100] for growth in level_curve.GROWTH}
        self.assertEqual(made, {"medium-fast": 1000000, "medium-slow": 1059860, "fast": 800000, "slow": 1250000,
                                "erratic": 600000, "fluctuating": 1640000})

    def test_gives_names_both_members(self):
        code, out, _ = run("--gives", "1x1x30", "--at", "20", "--yield", "100")
        self.assertEqual(code, 0)
        self.assertRegex(out, r"sent out against each +883 experience, to level 20")
        self.assertRegex(out, r"never sent out +442 experience")


class TodaysGame(unittest.TestCase):
    def test_a_yield_a_macro_gives_is_the_newest_generations(self):
        made = level_curve.yields(level_curve.REPO)
        self.assertEqual({name: made[name] for name in ("BUTTERFREE", "VENUSAUR", "CHARIZARD", "PIKACHU", "GEODUDE")},
                         {"BUTTERFREE": 198, "VENUSAUR": 263, "CHARIZARD": 267, "PIKACHU": 112, "GEODUDE": 60})

    def test_the_mossdeep_pair_is_a_required_fight_before_juan(self):
        juan = next(n for n, stretch in enumerate(level_curve.STRETCHES) if stretch["boss"] == "JUAN_1")
        need = {name: need for name, _, need in level_curve.trainers_of(GAME)[juan]}
        self.assertEqual((need.get("MAXIE_MOSSDEEP"), need.get("TABITHA_MOSSDEEP")), (1.0, 1.0))
        # the script line that starts the fight (multi_2_vs_2) is read too, not only the stretch's own list
        unnamed = tuple({**stretch, "required": ""} for stretch in level_curve.STRETCHES)
        with mock.patch.object(level_curve, "STRETCHES", unnamed):
            found = [name for name, _, _ in level_curve.trainers_of(GAME)[juan]]
        self.assertIn("MAXIE_MOSSDEEP", found)
        self.assertIn("TABITHA_MOSSDEEP", found)

    def test_today_each_boss_is_reached_near_round_4(self):
        rows, _ = level_curve.curve(GAME, TABLE)
        for row, median in zip(rows, level_curve.ROUND4):
            self.assertLessEqual(
                abs(row["level"] - median), 5,
                f"{row['boss']} is reached at {row['level']}, ROUND4 says {median}. ROUND4 is what was played before Dec 29. "
                "If the trainers or their experience were changed on purpose, do not bend the game or the model to it: "
                "measure the levels again in a round, or change the number here and in level_curve.py and say why.")


class Parties(unittest.TestCase):
    def test_only_the_party_size_counts(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / level_curve.TRAINERS
            path.parent.mkdir(parents=True)
            path.write_text("=== TRAINER_A ===\nName: A\nParty Size: 1\n\nBob (Mr. Mime) (M) @ Potion\nLevel: 12\n\n"
                            "Geodude-Alola\nLevel: 9\n", encoding="utf-8")
            self.assertEqual(level_curve.parties(Path(folder)), {"A": [("MRMIME", 12)]})


class Campaign(unittest.TestCase):
    def test_a_row_for_each_boss_and_a_level_that_only_rises(self):
        rows, member = level_curve.curve(GAME, TABLE)
        self.assertEqual([r["boss"] for r in rows], [s["boss"] for s in level_curve.STRETCHES])
        self.assertEqual([r["level"] for r in rows], sorted(r["level"] for r in rows))
        self.assertEqual(member.level, rows[-1]["level"])
        roster, _ = level_curve.curve(GAME, TABLE, size=48)
        self.assertLess(roster[-1]["level"], rows[-1]["level"])

    def test_a_plan_changes_only_what_comes_after_it(self):
        with tempfile.TemporaryDirectory() as folder:
            plan = level_curve.read_plan(plan_file(folder, "# one more\nMirage, 4, 10, 3, 60, 1\n"))
        today, _ = level_curve.curve(GAME, TABLE)
        more, _ = level_curve.curve(GAME, TABLE, plan=plan)
        self.assertEqual(more[:4], today[:4])
        self.assertEqual((more[4]["name"], more[4]["boss"], more[4]["foes"]), ("Mirage", "NORMAN_1", 30))
        self.assertGreater(more[5]["level"], today[4]["level"])
        self.assertGreater(more[-1]["level"], today[-1]["level"])

    def test_need_is_the_fewest_trainers(self):
        _, member = level_curve.curve(GAME, TABLE)
        count = level_curve.need(member, 90, (3, None, 0), 180, 1 / 6, 1.0)
        for trainers, reached in ((count - 1, False), (count, True)):
            other = level_curve.Member(GAME, TABLE)
            other.exp, other.level = member.exp, member.level
            for _ in range(trainers):
                foe = other.level  # a trainer's three are at the level the member has when the fight starts
                for _ in range(3):
                    other.fight(180, foe, 1 / 6)
            self.assertEqual(other.level >= 90, reached)

    def test_the_command_prints_the_table_and_the_need(self):
        code, out, err = run("--need", "100", "--shape", "3x70")
        self.assertEqual((code, err), (0, ""))
        self.assertIn("A model, not a measurement. 1 of the optional trainers", out)
        self.assertRegex(out, r"to SIDNEY +\d+")
        self.assertRegex(out, r"3x70 +[\d,]+ +[\d,]+")

    def test_need_shows_both_shares_unless_one_is_asked_for(self):
        code, out, _ = run("--need", "90", "--shape", "3xpar")
        self.assertEqual((code, re.findall(r"at share ([\d.]+), from level", out)), (0, ["1", "0.75"]))
        code, out, _ = run("--need", "90", "--shape", "3xpar", "--share", "0.5")
        self.assertEqual((code, re.findall(r"at share ([\d.]+), from level", out)), (0, ["0.5"]))

    def test_the_output_says_what_it_is_not(self):
        _, out, _ = run()
        for words in ("no validation", "r4 avg", "Wild battles are not counted", "an even team of six", "take turns"):
            self.assertIn(words, out)

    def test_a_bad_value_is_one_line_and_nothing_else(self):
        for arguments in (("--boost", "inf"), ("--boost", "nan"), ("--yield", "0"), ("--yield", "-5", "--need", "90"),
                          ("--levels", "100", "67"), ("--need", "90", "--shape", "7x70")):
            with self.subTest(arguments=arguments):
                code, out, err = run(*arguments)
                self.assertEqual((code, out, len(err.splitlines())), (1, "", 1))

    def test_a_bad_plan_is_one_line(self):
        with tempfile.TemporaryDirectory() as folder:
            code, _, err = run("--plan", plan_file(folder, "Mirage, 9, 1, 3, 60, 1\n"))
        self.assertEqual((code, len(err.splitlines())), (1, 1))
        self.assertIn("line 1", err)


if __name__ == "__main__":
    unittest.main()
