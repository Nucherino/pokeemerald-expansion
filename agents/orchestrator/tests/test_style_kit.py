"""style_kit.py on small pictures drawn here: no test reads a picture of the game or of a round."""
import contextlib
import hashlib
import io
import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style_kit  # noqa: E402
from style_kit import GAP, LARGE, PAPER, Canvas, Picture, indexed  # noqa: E402

# entry 0 clear, 1 to 3 a red ramp, 4 to 6 a blue one, 14 white, 15 black; the others are greens that no test picture uses
PALETTE = [(112, 200, 160), (248, 120, 120), (200, 64, 64), (128, 24, 24), (120, 160, 248), (64, 96, 200), (24, 48, 160),
           *((8 * n, 200, 8 * n) for n in range(7)), (248, 248, 248), (0, 0, 0)]
NAMES = ("ann", "ben", "cat", "dan", "eve")
HEADER = "name,picture,x,y,width,height,kind,leave_out\n"


def person(width: int, height: int, lit: int, foot: int, size: tuple = (64, 64), black: int = 15) -> list:
    """A block of red, its right and bottom edge black, its top and left edge of the colour `lit`."""
    rows = [[0] * size[0] for _ in range(size[1])]
    left, top = (size[0] - width) // 2, foot - height + 1
    for y in range(height):
        for x in range(width):
            edge = black if x == width - 1 or y == height - 1 else lit if not x or not y else 2 if y > height // 2 else 1
            rows[top + y][left + x] = edge
    return rows


def raw(rows: list, palette: list, depth: int = 4, colour: int = 3, clear: bytes = b"", interlaced: int = 0) -> bytes:
    """A PNG as another program may write it."""
    chunk = lambda kind, body: struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))  # noqa: E731
    if colour == 2:
        lines = b"".join(b"\0" + b"".join(bytes(palette[entry]) for entry in row) for row in rows)
    elif depth == 8:
        lines = b"".join(b"\0" + bytes(row) for row in rows)
    else:
        lines = b"".join(b"\0" + bytes(a << 4 | b for a, b in zip(row[::2], row[1::2])) for row in rows)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", len(rows[0]), len(rows), depth, colour, 0, 0, interlaced))
            + chunk(b"PLTE", bytes(part for c in palette for part in c)) + (chunk(b"tRNS", clear) if clear else b"")
            + chunk(b"IDAT", zlib.compress(lines)) + chunk(b"IEND", b""))


def points(path: Path) -> list:
    """The rows of colours of an RGB picture that the scripts wrote."""
    data = path.read_bytes()
    width, height = struct.unpack(">II", data[16:24])
    at = data.index(b"IDAT")
    lines = zlib.decompress(data[at + 4:at + 4 + struct.unpack(">I", data[at - 4:at])[0]])
    starts = [[y * (width * 3 + 1) + 1 + x * 3 for x in range(width)] for y in range(height)]
    return [[tuple(lines[at:at + 3]) for at in row] for row in starts]


class Studio(unittest.TestCase):
    """A folder with a game of five people."""

    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.people = [(name, f"app/front/{name}.png", [f"app/walk/{name}.png"]) for name in NAMES]
        for n, (name, battle, (figure,)) in enumerate(self.people):
            self.draw(battle, person(24 + n, 50 + n, 2, 62))
            self.draw(figure, person(12, 20, 2, 30, (16, 32)))
        for n in range(4):  # four shared palettes that differ in entry 5
            colours = [*PALETTE[:5], (64, 96, 200 + 8 * n), *PALETTE[6:]]
            self.write(f"{style_kit.PALETTES}npc_{n + 1}.pal", ("JASC-PAL\n0100\n16\n" + "".join(f"{r} {g} {b}\n" for r, g, b in colours)).encode())
        self.write(style_kit.PARTS, (HEADER + "ann-head,app/front/ann.png,20,13,24,10,head,\n" + "ben-head,app/front/ben.png,20,13,24,12,head,\n").encode())
        people = mock.patch.object(style_kit, "PEOPLE", self.people)
        people.start()
        self.addCleanup(people.stop)
        self.assertEqual(self.run_it("measure")[0], 0)

    def same(self, made: list, wanted: list) -> None:
        """Two pictures are equal; the first pixel that differs is named (a whole picture's difference takes minutes to print)."""
        self.assertEqual([len(row) for row in made], [len(row) for row in wanted])
        wrong = next(((x, y, a, b) for y, rows in enumerate(zip(made, wanted)) for x, (a, b) in enumerate(zip(*rows)) if a != b), None)
        self.assertIsNone(wrong, "x, y, made, wanted")

    def write(self, name: str, data: bytes) -> Path:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def draw(self, name: str, rows: list, palette: list = PALETTE) -> Path:
        return self.write(name, indexed(rows, palette))

    def run_it(self, *arguments, main=None) -> tuple:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = (main or style_kit.main)([str(a) for a in arguments], self.root)
        return code, out.getvalue() + err.getvalue()


class Measure(Studio):
    def test_the_table_has_a_row_a_measure_and_the_usual_range(self) -> None:
        text = (self.root / style_kit.MEASURES).read_text()
        blob = Picture(self.root / "app/front/ann.png").blob
        self.assertIn(f"battle,ann,app/front/ann.png,{blob},height,50,,,\n", text)
        self.assertIn("battle,usual range,,,height,,51,53,\n", text)
        self.assertIn("battle,ann,app/front/ann.png," + blob + ",head_height,20,,,\n", text)
        self.assertNotIn("battle,cat,app/front/cat.png,x,head_height", text)
        self.assertIn("map,usual range,,,lowest_row,,30,30,\n", text)

    def test_the_numbers_of_a_known_picture(self) -> None:
        made = style_kit.measured(Picture(self.root / "app/front/ann.png"), "battle", eyes=(25, 20, 7, 2))
        # 24 wide and 50 high: the top edge has one black pixel of 24, the left edge one of 50, the other two are all black
        self.assertEqual({key: value for key, (value, _) in made.items()}, {
            "colours": 3, "ramps": 1, "ramp_steps": 2, "black_top": 4, "black_left": 2, "black_right": 100, "black_bottom": 100, "light": made["light"][0],
            "height": 50, "width": 24, "lowest_row": 62, "filled": 29, "eyes_width": 7, "eyes_height": 2})
        self.assertGreater(made["light"][0], 0)

    def test_a_blob_is_named_as_git_names_it(self) -> None:
        self.assertEqual(Picture(self.write("x.png", (self.root / "app/front/ann.png").read_bytes())).blob, Picture(self.root / "app/front/ann.png").blob)
        data = (self.root / "app/front/ann.png").read_bytes()
        self.assertEqual(Picture(self.root / "app/front/ann.png").blob, hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest())

    def test_ramps_part_two_materials_and_greys(self) -> None:
        found = style_kit.ramps([PALETTE[n] for n in (1, 2, 3, 4, 5, 6, 14, 15)] + [(128, 128, 128)])
        self.assertEqual(found, [PALETTE[1:4], PALETTE[4:7], [(248, 248, 248), (128, 128, 128)]])

    def test_check_sees_one_changed_pixel(self) -> None:
        self.assertEqual(self.run_it("measure", "--check")[0], 0)
        rows = person(25, 51, 2, 62)
        rows[40][30] = 1 if rows[40][30] == 2 else 2
        self.draw("app/front/ben.png", rows)
        before = (self.root / style_kit.MEASURES).read_bytes()
        code, said = self.run_it("measure", "--check")
        self.assertEqual(code, 1)
        self.assertIn("changed since it was measured: app/front/ben.png", said)
        self.assertEqual((self.root / style_kit.MEASURES).read_bytes(), before)

    def test_check_sees_a_changed_box(self) -> None:
        self.write(style_kit.PARTS, (HEADER + "ann-head,app/front/ann.png,20,13,24,25,head,\n").encode())
        code, said = self.run_it("measure", "--check")
        self.assertEqual(code, 1)
        self.assertIn("battle ann head_height: the file says 20, the pictures 50", said)


class Score(Studio):
    def score(self, rows: list, *more, kind: str = "battle", palette: list = PALETTE) -> tuple:
        return self.run_it("score", self.draw("new.png", rows, palette), "--kind", kind, *more)

    def faulty(self, data: bytes, words: str, kind: str = "battle") -> str:
        code, said = self.run_it("score", self.write("new.png", data), "--kind", kind)
        self.assertEqual(code, 2, said)
        self.assertRegex(said, "wrong format: .*" + words)
        return said

    def test_a_black_ring_is_missed_and_a_coloured_lit_edge_is_not(self) -> None:
        code, said = self.score(person(26, 52, 15, 62))
        self.assertEqual(code, 1)
        self.assertRegex(said, r"missed: nearly black outline on the top, the lit side: 100 in 100; the game's range is 4 to 4; nearest \w+ \(4\) and \w+ \(4\)")
        self.assertIn("missed: nearly black outline at the left", said)
        code, said = self.score(person(26, 52, 3, 62))
        self.assertNotIn("missed: nearly black", said)
        self.assertNotIn("wrong format", said)

    def test_nothing_missed_ends_with_0(self) -> None:
        code, said = self.score(person(26, 52, 2, 62))
        self.assertEqual(code, 0, said)
        self.assertIn("0 faults of the format, 0 measures missed", said)

    def test_a_picture_of_the_list_is_left_out_of_its_range(self) -> None:
        # heights 50 to 54: without ben (51) the second lowest is 52, so ben is missed, and is not his own neighbour
        for file in ("app/front/ben.png", "copy.png"):
            with self.subTest(file):
                self.write("copy.png", (self.root / "app/front/ben.png").read_bytes())
                said = self.run_it("score", self.root / file, "--kind", "battle")[1]
                self.assertIn("one of the game's own (app/front/ben.png): left out of the range", said)
                self.assertIn("missed: height: 51 pixels; the game's range is 52 to 53; nearest ann (50) and cat (52)", said)

    def test_no_box_is_not_measured(self) -> None:
        said = self.score(person(26, 52, 2, 62))[1]
        for words in ("head's height against the body's", "eyes' width", "eyes' height"):
            self.assertIn(f"{words}: not measured", said)
            self.assertNotIn(words, said.split("in the game's range:")[1])
        said = self.score(person(26, 52, 2, 62), "--head", "19,11,26,26", "--eyes", "25,20,7,2")[1]
        self.assertIn("missed: head's height against the body's: 50 in 100; the game's range is 20 to 24", said)
        self.assertIn("eyes' width: 7 pixels, not compared", said)

    def test_a_box_outside_the_picture_is_refused(self) -> None:
        code, said = self.score(person(26, 52, 2, 62), "--head", "50,0,20,10")
        self.assertEqual(code, 3)
        self.assertIn("refused: the head", said)

    def test_the_lowest_row_of_a_map_figure(self) -> None:
        self.assertEqual(self.score(person(12, 20, 2, 30, (16, 32)), kind="map")[0], 0)
        code, said = self.score(person(12, 20, 2, 31, (16, 32)), kind="map")
        self.assertEqual(code, 1)
        self.assertIn("missed: lowest row: 31; the game's range is 30 to 30", said)
        # a step frame reaches row 31 in the game too: only the standing frames count
        frames = [person(12, 20, 2, 30 if n < 3 else 31, (16, 32)) for n in range(9)]
        code, said = self.score([sum(rows, []) for rows in zip(*frames)], kind="map")
        self.assertEqual(code, 0, said)

    def test_each_fault_of_the_format_is_named(self) -> None:
        good, small = person(26, 52, 2, 62), person(12, 20, 2, 30, (16, 32))
        self.faulty(raw([row[:56] for row in good], PALETTE), "the size is 56x64, and the game needs 64x64")
        self.faulty(raw([row + row for row in small], PALETTE), "the size is 32x32, .*1, 3 or 9 frames", "map")
        self.faulty(raw(good, PALETTE, colour=2, depth=8), "not indexed")
        self.faulty(raw(good, PALETTE, depth=8), "8 bits, and the game needs 4")
        self.faulty(raw(good, PALETTE, interlaced=1), "interlaced")
        self.faulty(raw(good, [*PALETTE, (1, 2, 3)], depth=8), "the palette holds 17 colours")
        self.faulty(raw(good, PALETTE[:3]), "a pixel names entry 15, and the palette holds 3")
        self.faulty(raw([[entry or 7 for entry in row] for row in good], PALETTE), "entry 0, the clear one, is not around the figure: .* entry 7")
        self.faulty(raw(good, PALETTE, clear=b"\0\xff\0"), "entry 2 is clear in the file")
        self.faulty(raw(good, [*PALETTE[:7], (202, 66, 70), *PALETTE[8:]]), "entries 2 and 7 become one colour at the 5 bits")
        self.faulty(raw([[0] * 64] * 64, PALETTE), "it is empty")
        self.faulty(raw(good, PALETTE)[:-60], "cut short or damaged")
        self.faulty(b"no picture", "not a PNG")

    def test_a_map_figure_names_its_shared_palette(self) -> None:
        rows = person(12, 20, 2, 30, (16, 32))
        self.assertIn("in the order of npc_1.pal and npc_2.pal and npc_3.pal and npc_4.pal", self.score(rows, kind="map")[1])
        rows[20][8] = 5
        self.assertIn("its colours are in the order of npc_2.pal\n", self.score(rows, kind="map", palette=[*PALETTE[:5], (64, 96, 208), *PALETTE[6:]])[1])
        said = self.faulty(indexed(rows, [*PALETTE[:5], (64, 200, 96), *PALETTE[6:]]), "no shared palette", "map")
        self.assertIn("nearest npc_1.pal, where entry 5 differs", said)

    def test_a_missing_file_is_no_fault_of_the_format(self) -> None:
        code, said = self.run_it("score", self.root / "none.png", "--kind", "battle")
        self.assertEqual(code, 3)
        self.assertIn("none.png cannot be read", said)

    def test_a_table_cut_short_lets_nothing_pass(self) -> None:
        table = self.root / style_kit.MEASURES
        whole = table.read_bytes().splitlines(keepends=True)
        for data in (b"", whole[0], b"".join(whole[:19]), b"".join(whole[:-20]), b"a,b\n1,2\n", b"\xff\xfe"):
            with self.subTest(data[:20]):
                table.write_bytes(data)
                code, said = self.score(person(26, 52, 15, 62))
                self.assertEqual(code, 3, said)
                self.assertIn("`measure` writes it", said)
                self.assertEqual(self.run_it("measure", "--check")[0], 1 if data[:5] == b"kind," else 3)

    def test_a_wrong_command_line_is_no_wrong_format(self) -> None:
        for more in (("--kind", "battle", "--head", "1,2"), ("--kind", "foot"), ()):
            with self.subTest(more), self.assertRaises(SystemExit) as end, contextlib.redirect_stderr(io.StringIO()):
                style_kit.main(["score", "new.png", *more], self.root)
            self.assertEqual(end.exception.code, 3)

    def test_a_parts_table_that_is_no_text_is_refused(self) -> None:
        self.write(style_kit.PARTS, b"\xff\xfe")
        self.assertEqual(self.run_it("measure", "--check")[0], 3)

    def test_a_stale_table_is_said(self) -> None:
        self.draw("app/front/eve.png", person(30, 50, 2, 62))
        self.assertIn("note: app/front/eve.png is not as it was measured", self.score(person(26, 52, 2, 62))[1])


class Sheet(Studio):
    def test_the_size_and_the_pixels(self) -> None:
        rows = person(26, 52, 2, 60)
        battle = self.draw("new-battle.png", rows)
        figure = person(12, 20, 2, 31, (16, 32))
        self.draw("new-map.png", figure)
        code, said = self.run_it("sheet", self.root / "out.png", battle, "--beside", "Ann", "ben")
        self.assertEqual(code, 0, said)
        self.assertIn("new-battle, ann, ben", said)
        made = points(self.root / "out.png")
        one = 64 + 64 * LARGE + 16 + 16 * LARGE + 4 * GAP
        self.assertEqual((len(made[0]), len(made)), (GAP + 3 * (one + 2 * GAP), GAP + 64 * LARGE + GAP + 14 + GAP))
        feet = GAP + 64 * LARGE
        colours = [PAPER, *PALETTE[1:]]
        # 1x: the figure's lowest row, 60, stands right above the line of the feet, and every pixel is the picture's
        top = feet - 61
        self.same([row[GAP:GAP + 64] for row in made[top:top + 61]], [[colours[entry] for entry in row] for row in rows[:61]])
        # the map figure of the same name came along, at 1x behind the two battle pictures
        left = GAP + 64 + GAP + 64 * LARGE + GAP
        self.same([row[left:left + 16] for row in made[feet - 32:feet]], [[colours[entry] for entry in row] for row in figure])
        for x, wide in ((GAP + 64 + GAP, 64 * LARGE), (GAP + one + 2 * GAP, 64)):  # the new one at 4x, ann at 1x: feet on the line
            self.assertTrue(any(colour != PAPER for colour in made[feet - 1][x:x + wide]))
        self.assertEqual(set(made[feet]), {PAPER})

    def test_a_map_figure_may_be_named(self) -> None:
        battle, figure = self.draw("a.png", person(26, 52, 2, 60)), self.draw("b.png", person(12, 20, 2, 30, (16, 32)))
        self.assertIn("left to right: a\n", self.run_it("sheet", self.root / "out.png", battle, figure)[1])
        self.assertIn("left to right: a (no map figure)\n", self.run_it("sheet", self.root / "out.png", battle)[1])

    def test_an_unknown_name_is_refused(self) -> None:
        code, said = self.run_it("sheet", self.root / "out.png", self.draw("a.png", person(26, 52, 2, 60)), "--beside", "Zoe")
        self.assertEqual(code, 3)
        self.assertIn("'Zoe' is none of the game's people here: ann", said)

    def test_every_letter_of_a_name_can_be_drawn(self) -> None:
        for sign in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_.":
            canvas = Canvas(16, 16)
            canvas.text(sign, 0, 0)
            self.assertIn(bytes(3), bytes(canvas.image), sign)


class Refused(Studio):
    def test_nothing_is_written_under_app(self) -> None:
        new = self.draw("new.png", person(26, 52, 2, 62))
        before = sorted((self.root / "app").rglob("*"))
        for arguments in (("measure", "--out", self.root / "app/m.csv"), ("sheet", self.root / "app/new/s.png", new)):
            code, said = self.run_it(*arguments)
            self.assertEqual(code, 3)
            self.assertIn("is under app/", said)
        self.assertEqual(sorted((self.root / "app").rglob("*")), before)

    def test_a_sheet_does_not_go_over_a_picture_it_shows(self) -> None:
        new = self.draw("new.png", person(26, 52, 2, 62))
        before = new.read_bytes()
        self.assertEqual(self.run_it("sheet", new, new)[0], 3)
        self.assertEqual(new.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
