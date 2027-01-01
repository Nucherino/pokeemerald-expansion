"""sprite_parts.py on small pictures drawn here: no test reads a picture of the game or of a round."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sprite_parts  # noqa: E402
import style_kit  # noqa: E402
import test_style_kit  # noqa: E402
from style_kit import GAP, LARGE, PAPER, Picture, indexed  # noqa: E402
from test_style_kit import HEADER, PALETTE, person, points  # noqa: E402

OTHER = [PALETTE[0], *PALETTE[:0:-1]]  # the same colours in another order


def joined(frames: list) -> list:
    return [sum(rows, []) for rows in zip(*frames)]


def walker(count: int = 9) -> list:
    """Frames that can be told apart: each has as many white pixels on row 12 as its number; the steps stand one row lower, on
    other legs."""
    frames = []
    for n in range(count):
        rows = person(12, 20, 2, 31 if n > 2 else 30, (16, 32))
        rows[13 if n > 2 else 12][3:3 + n] = [14] * n
        if n > 2:
            for y in range(28, 32):
                rows[y] = [0] * 5 + [4 + n % 2] * 4 + [0] * 7
        frames.append(rows)
    return frames


class Parts(test_style_kit.Studio):
    def run_parts(self, *arguments) -> tuple:
        return self.run_it(*arguments, main=sprite_parts.main)


class Cut(Parts):
    def setUp(self) -> None:
        super().setUp()
        self.write(style_kit.PARTS, (HEADER + "ann-head,app/front/ann.png,20,13,24,10,head,\nann-hand,app/front/ann.png,38,40,7,5,hand,\n"
                                     "ben-pose,app/front/ben.png,10,5,40,58,pose,15 2\n").encode())

    def test_a_cut_part_is_the_pictures_pixels(self) -> None:
        code, said = self.run_parts("cut", self.root / "out")
        self.assertEqual(code, 0, said)
        self.assertEqual(sorted(path.name for path in (self.root / "out").iterdir()), ["ann-hand.png", "ann-head.png", "ben-pose.png", "parts.png"])
        whole, hand = Picture(self.root / "app/front/ann.png"), Picture(self.root / "out/ann-hand.png")
        self.assertEqual((hand.width, hand.height, hand.depth, hand.palette), (7, 5, 4, PALETTE))
        self.assertEqual(hand.rows, [row[38:45] for row in whole.rows[40:45]])
        self.assertTrue(any(map(any, hand.rows)))

    def test_colours_left_out_become_clear(self) -> None:
        self.run_parts("cut", self.root / "out", "ben-pose")
        whole, pose = Picture(self.root / "app/front/ben.png"), Picture(self.root / "out/ben-pose.png")
        self.assertEqual(pose.rows, [[0 if entry in (15, 2) else entry for entry in row[10:50]] for row in whole.rows[5:63]])
        self.assertFalse((self.root / "out/ann-head.png").exists())

    def test_the_sheet_shows_the_part_at_4x(self) -> None:
        self.run_parts("cut", self.root / "out", "ann-head")
        made, head = points(self.root / "out/parts.png"), Picture(self.root / "out/ann-head.png")
        colours = [PAPER, *PALETTE[1:]]
        self.assertEqual([row[GAP:GAP + 24 * LARGE:LARGE] for row in made[GAP:GAP + 10 * LARGE:LARGE]], [[colours[entry] for entry in row] for row in head.rows])

    def test_what_is_refused(self) -> None:
        before = sorted((self.root / "app").rglob("*"))
        self.assertIn("is under app/", self.run_parts("cut", self.root / "app/out")[1])
        self.assertEqual(sorted((self.root / "app").rglob("*")), before)
        self.assertIn("has no part 'nose'", self.run_parts("cut", self.root / "out", "nose")[1])
        for row, words in (("a,app/front/ann.png,60,0,10,10,head,", "does not lie in the picture"), ("a,app/front/ann.png,0,0,x,1,head,", "needs name"),
                           ("../a,app/front/ann.png,20,13,9,9,head,", "is no name"), ("a,app/front/ann.png,20,13,9,9,foot,", "the kind of 'a'"),
                           ("parts,app/front/ann.png,20,13,9,9,head,", "is no name"), ("a,app/front/ann.png,0,0,4,4,head,", "nothing of the picture")):
            with self.subTest(row):
                self.write(style_kit.PARTS, (HEADER + row + "\n").encode())
                code, said = self.run_parts("cut", self.root / "out")
                self.assertEqual(code, 2)
                self.assertIn(words, said)
        self.assertFalse((self.root / "out").exists())


class Walk(Parts):
    def walk(self, figure: list, pattern: list, *more, palette: list = PALETTE) -> tuple:
        code, said = self.run_parts("walk", self.draw("figure.png", figure, palette), "--like", self.draw("pattern.png", pattern), "--out", self.root / "sheet.png", *more)
        self.assertEqual(code, 0, said)
        return Picture(self.root / "sheet.png"), said

    def test_the_order_of_the_frames(self) -> None:
        pattern = walker()
        figure = person(10, 18, 3, 30, (16, 32))
        made, said = self.walk(figure, joined(pattern))
        self.assertEqual((made.width, made.height, made.depth, made.palette), (144, 32, 4, PALETTE))
        self.assertEqual(made.frame(0), figure)
        for n in (1, 2, 5, 6, 7, 8):
            self.assertEqual(made.frame(n), pattern[n], n)
        for n in (3, 4):  # the figure one row lower, as the pattern's body goes, on the pattern's legs
            self.assertEqual(made.frame(n), [[0] * 16, *figure[:27], *pattern[n][28:]], n)
        self.assertIn("still the pattern's, to be drawn: 1 up, 2 left, 5 step up, 6 step up, 7 step left, 8 step left", said)

    def test_the_pattern_takes_the_figures_palette(self) -> None:
        pattern = walker()
        made, _ = self.walk(person(10, 18, 3, 30, (16, 32)), joined(pattern), palette=OTHER)
        self.assertEqual(made.palette, OTHER)
        self.assertEqual([[OTHER[entry] for entry in row] for row in made.frame(8)], [[PALETTE[entry] for entry in row] for row in pattern[8]])
        # a colour the figure does not have becomes the nearest, never the clear one
        self.assertEqual(sprite_parts.recolour([(0, 0, 0), (250, 0, 0), (112, 200, 160)], [(112, 200, 160), (0, 0, 255), (200, 0, 0), (100, 180, 150)]), [0, 2, 3])

    def test_the_short_sheet(self) -> None:
        pattern = walker(3)
        made, said = self.walk(person(10, 18, 3, 30, (16, 32)), joined(pattern), "--frames", 3)
        self.assertEqual((made.width, made.height), (48, 32))
        self.assertEqual([made.frame(1), made.frame(2)], pattern[1:])
        self.assertIn("to be drawn: 1 up, 2 left\n", said)

    def test_one_of_the_games_people_by_name(self) -> None:
        self.draw("app/walk/ann.png", joined(walker()))
        figure = self.draw("figure.png", person(10, 18, 3, 30, (16, 32)))
        code, said = self.run_parts("walk", figure, "--like", "Ann", "--out", self.root / "sheet.png")
        self.assertEqual(code, 0, said)

    def test_what_is_refused(self) -> None:
        figure, pattern = self.draw("figure.png", walker(1)[0]), self.draw("pattern.png", joined(walker()))
        short, big = self.draw("short.png", joined(walker(3))), self.draw("big.png", person(26, 52, 2, 62))
        out = self.root / "sheet.png"
        for arguments, words in (((figure, "--like", short, "--out", out), "has 3 frames, and a sheet of 9"),
                                 ((figure, "--like", figure, "--out", out, "--frames", 3), "has 1 frames, and a sheet of 3"),
                                 ((big, "--like", pattern, "--out", out), "is no map figure"),
                                 ((figure, "--like", "nobody", "--out", out), "cannot be read"),
                                 ((figure, "--like", pattern, "--out", self.root / "app/walk/new.png"), "is under app/"),
                                 ((figure, "--like", pattern, "--out", figure), "one of the files that are read")):
            with self.subTest(words):
                code, said = self.run_parts("walk", *arguments)
                self.assertEqual(code, 2)
                self.assertIn(words, said)
        self.assertFalse(out.exists())
        self.assertFalse((self.root / "app/walk/new.png").exists())
        self.assertEqual(figure.read_bytes(), indexed(walker(1)[0], PALETTE))


if __name__ == "__main__":
    unittest.main()
