"""map_sketch.py on the real maps and tilesets, which it only reads; what it writes goes to a temporary folder."""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import map_sketch  # noqa: E402
import map_table  # noqa: E402

LAYOUTS = map_table.REPO / "app/data/layouts"


def example() -> str:
    """The plan in the script's header, as a reader would copy it."""
    return map_sketch.__doc__.split("// begin example\n")[1].split("// end example")[0]


def plan(rows: list, legend: str = ". = 1 floor", tilesets: str = "General Petalburg", head: str = "") -> str:
    return f"tilesets: {tilesets}\nsize: {len(rows[0])} {len(rows)}\n{head}legend:\n{legend}\nrows:\n" + "\n".join(rows) + "\n"


class MapSketch(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def run_it(self, *arguments) -> tuple:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = map_sketch.main([str(a) for a in arguments])
        return code, err.getvalue()

    def make(self, text: str) -> tuple:
        """(cells, border, picture) of a plan."""
        (self.folder / "plan.txt").write_text(text, encoding="utf-8")
        code, err = self.run_it("--plan", self.folder / "plan.txt", "--out", self.folder / "plan.png", "--layout", self.folder / "layout")
        self.assertEqual((code, err), (0, ""))
        made = self.folder / "layout"
        return (map_table.words(made / "map.bin"), map_table.words(made / "border.bin"), (self.folder / "plan.png").read_bytes())

    def test_a_copy_of_a_whole_map_is_that_map(self) -> None:
        for name, width, height, tilesets in (("LittlerootTown", 20, 20, "General Petalburg"), ("InsideOfTruck", 5, 5, "General InsideOfTruck")):
            with self.subTest(name):
                self.make(plan(["M" * width] * height, f"M = copy {name} 0 0 {width} {height}", tilesets))
                for file in ("map.bin", "border.bin"):
                    self.assertEqual((self.folder / "layout" / file).read_bytes(), (LAYOUTS / name / file).read_bytes(), file)
                drawn = map_table.png(*map_table.draw(map_table.REPO, name))
                self.assertEqual((self.folder / "plan.png").read_bytes(), drawn)

    def test_the_example_of_the_header_draws(self) -> None:
        cells, _, picture = self.make(example())
        self.assertEqual(len(cells), 16 * 12)
        self.assertTrue(picture.startswith(b"\x89PNG"))
        littleroot = map_table.words(LAYOUTS / "LittlerootTown/map.bin")
        self.assertEqual(cells[3 * 16 + 3:3 * 16 + 8], littleroot[4 * 20 + 2:4 * 20 + 7])  # the house's top row
        self.assertEqual(cells[0:2], (468 | 1 << 10, 469 | 1 << 10))  # the trees' block, as wall
        self.assertEqual(cells[16:18], (476 | 1 << 10, 477 | 1 << 10))

    def test_collision_and_elevation(self) -> None:
        cells, _, _ = self.make(plan(["abcd"], "a = 1\nb = 1 wall\nc = 1 floor\nd = 1 2,5"))
        self.assertEqual(cells, (1 | 3 << 12, 1 | 1 << 10, 1 | 3 << 12, 1 | 2 << 10 | 5 << 12))  # a: as the maps use it
        cells, _, _ = self.make(plan(["T.", ".."], "T = 468\n. = 1"))
        self.assertEqual(cells[0] >> 10 & 3, 1)  # a tree is a wall where it is used

    def test_a_border_said_outright(self) -> None:
        _, border, _ = self.make(plan(["."], head="border: 1 2 3 4\n"))
        self.assertEqual(border, (1, 2, 3, 4))

    def test_the_border_of_a_copied_map(self) -> None:
        tilesets, theirs = "General Rustboro", map_table.words(LAYOUTS / "SouthernIsland_Exterior/border.bin")
        _, usual, _ = self.make(plan(["."], tilesets=tilesets))
        self.assertNotEqual(usual, theirs)  # else this test would hold nothing
        copied = plan(["S"], "S = copy SouthernIsland_Exterior 0 0 1 1", tilesets)
        said = plan(["."], tilesets=tilesets, head="border: copy SouthernIsland_Exterior\n")
        for name, text in (("with the piece", copied), ("by `border: copy`", said)):
            with self.subTest(name):
                self.assertEqual(self.make(text)[1], theirs)

    def test_the_largest_size_the_game_holds(self) -> None:
        (self.folder / "plan.txt").write_text(plan(["." * 113] * 66), encoding="utf-8")  # 128 x 80 = 10240
        self.assertEqual(self.run_it("--plan", self.folder / "plan.txt", "--layout", self.folder / "layout"), (0, ""))
        (self.folder / "plan.txt").write_text(plan(["." * 113] * 67), encoding="utf-8")
        for option, place in (("--out", self.folder / "no.png"), ("--layout", self.folder / "no")):
            with self.subTest(option):
                code, err = self.run_it("--plan", self.folder / "plan.txt", option, place)
                self.assertEqual((code, err.count("\n")), (2, 1))
                self.assertIn("takes 10368 squares", err)
                self.assertIn("at most 10240", err)
                self.assertFalse(place.exists())

    def test_a_mark_before_the_first_line(self) -> None:
        cells, _, _ = self.make("\ufeff" + plan(["."]))
        self.assertEqual(len(cells), 1)

    def test_the_plan_is_not_written_over(self) -> None:
        (self.folder / "plan.txt").write_text(plan(["."]), encoding="utf-8")
        code, err = self.run_it("--plan", self.folder / "plan.txt", "--out", self.folder / "plan.txt")
        self.assertEqual((code, err.count("\n")), (2, 1))
        self.assertIn("is the plan itself", err)
        self.assertEqual((self.folder / "plan.txt").read_text(encoding="utf-8"), plan(["."]))

    def test_the_sheet_of_tiles(self) -> None:
        code, err = self.run_it("--tiles", "General", "Petalburg", "--out", self.folder / "tiles.png")
        self.assertEqual((code, err), (0, ""))
        tiles = map_sketch.Set(map_table.REPO, "General", "Petalburg")
        width, _, image = map_sketch.sheet(tiles)
        self.assertLessEqual(width, 1500)
        self.assertEqual(tiles.numbers[:513:512], [0, 512])
        frame = bytes(map_sketch.FRAME)
        self.assertNotEqual(image[34 * 3:37 * 3], frame * 3)  # metatile 1, grass, has no red frame
        self.assertEqual(tiles.usual(1)[0], 0)
        self.assertEqual(image[3 * 34 * 3:3 * 34 * 3 + 9], frame * 3)  # metatile 3 has one
        self.assertNotEqual(tiles.usual(3)[0], 0)

    def test_what_is_refused(self) -> None:
        house = "H = copy LittlerootTown 2 4 5 5\n. = 1"
        cases = {
            "a sign the legend lacks": (plan(["..x"]), "not in the legend"),
            "a row of another length": (plan(["..."]) + "..\n" , "rows, and the size says"),
            "a short row": (plan(["...", "..."]).replace("...\n...\n", "...\n..\n"), "row 2 has 2 signs"),
            "a piece that leaves its map": (plan(["."], "H = copy LittlerootTown 18 4 5 5\n. = 1"), "leaves LittlerootTown"),
            "two pieces that overlap": (plan(["HHHHH."] + [".HHHHH"] * 4, house), "needs that rectangle"),
            "a piece over another sign": (plan(["HHHHH"] * 2 + ["HH.HH"] + ["HHHHH"] * 2, house), "needs that rectangle"),
            "a border of other tilesets": (plan(["."], head="border: copy InsideOfTruck\n"), "not the plan's tilesets"),
            "an empty border line": (plan(["."], head="border:\n"), "border: four metatiles"),
            "a number too long": (plan(["."], ". = " + "1" * 5000), "too long"),
            "a piece outside the plan": (plan(["HHHHH"] * 4, house), "needs that rectangle"),
            "an unknown tileset": (plan(["."], tilesets="General Nowhere"), "not a tileset"),
            "tilesets in the wrong places": (plan(["."], tilesets="Petalburg General"), "not a primary tileset"),
            "a piece of other tilesets": (plan(["H"], "H = copy InsideOfTruck 0 0 1 1"), "not the plan's tilesets"),
            "an unknown metatile": (plan(["."], ". = 1000"), "not a metatile"),
        }
        for name, (text, said) in cases.items():
            with self.subTest(name):
                (self.folder / "plan.txt").write_text(text, encoding="utf-8")
                out, layout = self.folder / f"{name}.png", self.folder / name  # a name a case: one that draws does not fail the next
                code, err = self.run_it("--plan", self.folder / "plan.txt", "--out", out, "--layout", layout)
                self.assertEqual(code, 2)
                self.assertTrue(err.startswith("refused: ") and err.count("\n") == 1, err)
                self.assertIn(said, err)
                self.assertFalse(out.exists() or layout.exists())

    def test_nothing_is_written_under_app(self) -> None:
        (self.folder / "plan.txt").write_text(plan(["."]), encoding="utf-8")
        (self.folder / "link").symlink_to(LAYOUTS)
        for option, place in (("--layout", LAYOUTS / "Sketch"), ("--layout", self.folder / "link/Sketch"), ("--out", LAYOUTS / "sketch.png")):
            with self.subTest(str(place)):
                code, err = self.run_it("--plan", self.folder / "plan.txt", option, place)
                self.assertEqual((code, err.count("\n")), (2, 1))
                self.assertIn("is under app/", err)
                self.assertFalse(place.exists())


if __name__ == "__main__":
    unittest.main()
