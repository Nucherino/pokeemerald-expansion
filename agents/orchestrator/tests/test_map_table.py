"""map_table.py on a made-up game of two maps, and on the real maps: a row for each, and things apart from people
(map_check.py names them so too)."""
import contextlib
import csv
import io
import json
import re
import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import map_check  # noqa: E402
import map_table  # noqa: E402

RED, BLUE, GREEN, BLACK = (255, 0, 0), (0, 0, 255), (0, 255, 0), (0, 0, 0)


def write(root: Path, file: str, made) -> None:
    path = root / file
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(made, bytes):
        path.write_bytes(made)
    else:
        path.write_text(made if isinstance(made, str) else json.dumps(made), encoding="utf-8")


def indexed_png(rows: list, filters: tuple = (0,)) -> bytes:
    """A 4-bit indexed PNG of rows of colour numbers, its lines filtered with `filters` in turn."""
    chunk = lambda kind, body: struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))  # noqa: E731
    out, above = bytearray(), bytes(len(rows[0]) // 2)
    for y, row in enumerate(rows):
        line = bytes(row[x] << 4 | row[x + 1] for x in range(0, len(row), 2))
        kind = filters[y % len(filters)]
        out.append(kind)
        for x, value in enumerate(line):
            a, b, c = line[x - 1] if x else 0, above[x], above[x - 1] if x else 0
            paeth = min((a, b, c), key=lambda near: abs(a + b - c - near))
            out.append((value - (0, a, b, (a + b) // 2, paeth)[kind]) & 255)
        above = line
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", len(rows[0]), len(rows), 4, 3, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(out))) + chunk(b"IEND", b""))


def game(root: Path) -> None:
    write(root, "app/data/maps/map_groups.json", {"group_order": ["gMapGroup_Towns", "gMapGroup_Indoor"],
                                                  "gMapGroup_Towns": ["Town"], "gMapGroup_Indoor": ["House", "House2"]})
    person = {"graphics_id": "OBJ_EVENT_GFX_MAN_1", "trainer_type": "TRAINER_TYPE_NONE", "x": 0, "y": 0}
    town = {"id": "MAP_TOWN", "layout": "LAYOUT_TOWN", "region_map_section": "MAPSEC_TOWN", "music": "MUS_TOWN",
            "weather": "WEATHER_SUNNY", "connections": [{"direction": "up", "map": "MAP_HOUSE"}],
            "warp_events": [{"x": 1, "y": 0, "dest_map": "MAP_HOUSE"}, {"x": 9, "y": 9, "dest_map": "MAP_HOUSE"}],
            "object_events": [person, {**person, "trainer_type": "TRAINER_TYPE_NORMAL"},
                              {**person, "graphics_id": "OBJ_EVENT_GFX_ITEM_BALL"}, {**person, "graphics_id": "OBJ_EVENT_GFX_CUTTABLE_TREE"},
                              # two things, on the square of a warp: in the picture it keeps the warp's colour
                              {**person, "graphics_id": "OBJ_EVENT_GFX_TRICK_HOUSE_STATUE", "x": 1},
                              {**person, "graphics_id": "OBJ_EVENT_GFX_PIKACHU_DOLL", "x": 1}],
            "bg_events": [{"type": "sign", "x": 0, "y": 0}, {"type": "hidden_item", "x": 0, "y": 0}, {"type": "secret_base"}]}
    write(root, "app/data/maps/Town/map.json", town)
    write(root, "app/data/maps/House/map.json", {"id": "MAP_HOUSE", "layout": "LAYOUT_TOWN", "connections": 0,
                                                 "warp_events": [{"x": 0, "y": 0, "dest_map": "MAP_DYNAMIC"}]})
    write(root, "app/data/maps/House2/map.json", {"id": "MAP_HOUSE2", "layout": "LAYOUT_NONE", "shared_events_map": "House"})
    write(root, "app/data/layouts/layouts.json", {"layouts": [{}, {"id": "LAYOUT_TOWN", "width": 2, "height": 1, "primary_tileset": "gTileset_Ground",
                                                                   "secondary_tileset": "gTileset_Roof", "blockdata_filepath": "data/layouts/Town/map.bin"}]})
    write(root, "app/src/data/region_map/region_map_sections.json", {"map_sections": [{"id": "MAPSEC_TOWN", "name": "A TOWN"}]})
    mons = lambda low, high: {"mons": [{"min_level": low, "max_level": high}]}  # noqa: E731
    write(root, "app/src/data/wild_encounters.json", {"wild_encounter_groups": [
        {"for_maps": True, "encounters": [{"map": "MAP_TOWN", "land_mons": mons(3, 5), "fishing_mons": mons(10, 20)},
                                          {"map": "MAP_TOWN", "land_mons": mons(2, 4)}]},
        {"for_maps": False, "encounters": [{"land_mons": mons(50, 60)}]}]})
    write(root, "agents/results/rounds/r1/manifest.json", {"games": [{"name": "one"}, {"name": "two"}, {"name": "lost"}]})
    write(root, "agents/saved_runs/one/status.json", {"maps": ["Town", "Town", "House"]})
    write(root, "agents/saved_runs/two/status.json", {"maps": ["Town"]})
    # Two tilesets. Ground: tile 1 is colour 1 in its left half. Roof: its first tile (tile 512) is colour 2 in one corner.
    half = [[0] * 8 + ([1] * 4 + [0] * 4) for _ in range(8)]
    corner = [[2 if x < 2 and y < 2 else 0 for x in range(8)] for y in range(8)]
    write(root, "app/data/ground.png", indexed_png(half))
    write(root, "app/data/roof.png", indexed_png(corner))
    pal = "JASC-PAL\n0100\n16\n" + "\n".join(["0 0 0", "255 0 0", "0 0 255"] + ["0 255 0"] * 13) + "\n"
    write(root, "app/data/a.pal", pal)
    # Metatile 0: tile 1 at the top left, and over it tile 512 flipped both ways. Metatile 512 (Roof's first): tile 1 flipped across.
    write(root, "app/data/ground.bin", struct.pack("<8H", 1, 0, 0, 0, 512 | 0xC00, 0, 0, 0))
    write(root, "app/data/roof.bin", struct.pack("<8H", 1 | 0x400, 0, 0, 0, 0, 0, 0, 0))
    write(root, "app/data/layouts/Town/map.bin", struct.pack("<2H", 0x3000, 512 | 0x0C00))
    headers = "".join(f"const struct Tileset gTileset_{n} =\n{{\n    .tiles = tiles{n},\n    .palettes = pals{n},\n    .metatiles = meta{n},\n}};\n"
                      for n in ("Ground", "Roof"))
    write(root, "app/src/data/tilesets/headers.h", headers)
    write(root, "app/src/graphics.c", 'const u32 tilesGround[] = INCGFX_U32("data/ground.png", ".4bpp");\n')
    palettes = lambda n: f"const u16 ALIGNED(4) pals{n}[][16] =\n{{\n" + '    INCGFX_U16("data/a.pal", ".gbapal"),\n' * 13 + "};\n"  # noqa: E731
    write(root, "app/src/data/tilesets/graphics.h",
          'const u32 tilesRoof[] = INCGFX_U32("data/roof.png", ".4bpp");\n' + palettes("Ground") + palettes("Roof"))
    write(root, "app/src/data/tilesets/metatiles.h",
          'const u16 metaGround[] = INCBIN_U16("data/ground.bin");\nconst u16 metaRoof[] = INCBIN_U16("data/roof.bin");\n')


class Made(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.root = Path(self.folder.name) / "repo"
        game(self.root)

    def run_main(self, *arguments: str) -> tuple:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = map_table.main(list(arguments), self.root)
        return code, out.getvalue(), err.getvalue()

    def test_table(self):
        code, out, _ = self.run_main()
        self.assertEqual(code, 0)
        town, house, shared = csv.DictReader(io.StringIO(out))
        self.assertEqual(town, {
            "group": "Towns", "map": "Town", "name": "A TOWN", "width": "2", "height": "1", "primary_tileset": "Ground",
            "secondary_tileset": "Roof", "music": "MUS_TOWN", "weather": "SUNNY", "connections": "up: House", "warps": "2",
            "warps_to": "House", "people": "2", "things": "2", "trainers": "1", "item_balls": "1", "hidden_items": "1", "signs": "1",
            "wild": "land 2-5; fishing 10-20", "games": ""})
        self.assertEqual((house["connections"], house["warps_to"], house["wild"]), ("", "MAP_DYNAMIC", ""))
        self.assertEqual((shared["warps"], shared["width"]), ("1", ""), "a map that shares another's events has them")

    def test_games_of_a_round(self):
        code, out, err = self.run_main("--round", "r1")
        self.assertEqual(code, 0)
        self.assertEqual([row["games"] for row in csv.DictReader(io.StringIO(out))], ["2", "1", "0"])
        self.assertIn("agents/saved_runs/lost/status.json", err)
        self.assertEqual(self.run_main("--round", "r2")[0], 2)

    def test_nothing_is_written_under_app(self):
        link = self.root.parent / "link"
        link.symlink_to(self.root / "app")
        for target in (self.root / "app/t.csv", self.root / "agents/../app/data/t.csv", link / "t.csv"):
            for arguments in ((), ("--draw", "Town")):
                code, _, err = self.run_main(*arguments, "--out", str(target))
                self.assertEqual(code, 2, target)
                self.assertIn("under app/", err)
                self.assertFalse(target.exists())
        target = self.root.parent / "t.csv"
        self.assertEqual(self.run_main("--out", str(target))[0], 0)
        self.assertEqual(len(target.read_text(encoding="utf-8").splitlines()), 4)

    def test_picture(self):
        width, height, image = map_table.draw(self.root, "Town")
        self.assertEqual((width, height, len(image)), (32, 16, 32 * 16 * 3))
        at = lambda x, y: tuple(image[(y * width + x) * 3:(y * width + x) * 3 + 3])  # noqa: E731
        self.assertEqual([at(0, 0), at(3, 0), at(4, 0)], [RED, RED, BLACK])  # the lower layer, black where it shows nothing
        self.assertEqual([at(7, 7), at(6, 6), at(5, 5)], [BLUE, BLUE, BLACK])  # the upper one over it, flipped both ways
        self.assertEqual([at(16, 0), at(19, 0), at(20, 0), at(23, 0)], [BLACK, BLACK, RED, RED])  # the second tileset, flipped across

    def test_picture_with_events_and_scale(self):
        target = self.root.parent / "town.png"
        code, out, _ = self.run_main("--draw", "Town", "--out", str(target), "--with-events", "--scale", "4")
        self.assertEqual(code, 0)
        self.assertIn("8x4 pixels", out)
        self.assertEqual(struct.unpack(">II", target.read_bytes()[16:24]), (8, 4))
        _, _, plain = map_table.draw(self.root, "Town")
        width, _, marked = map_table.draw(self.root, "Town", True)
        at = lambda image, x, y: tuple(image[(y * width + x) * 3:(y * width + x) * 3 + 3])  # noqa: E731
        self.assertEqual(at(marked, 24, 8), map_table.MARKS["warps"])
        self.assertEqual(at(marked, 8, 8), map_table.MARKS["item balls"])  # drawn last of those on this square
        self.assertEqual(at(marked, 3, 8), BLACK)  # the square's edge
        self.assertEqual(at(marked, 0, 0), at(plain, 0, 0))

    def test_png_filters(self):
        rows = [[(x * 3 + y * 5) % 16 for x in range(16)] for y in range(8)]
        path = self.root.parent / "filtered.png"
        path.write_bytes(indexed_png(rows, (0, 1, 2, 3, 4)))
        left, right = map_table.png_tiles(path)
        self.assertEqual(left, [value for row in rows for value in row[:8]])
        self.assertEqual(right, [value for row in rows for value in row[8:]])

    def test_refusals(self):
        out = str(self.root.parent / "x.png")
        for arguments in (("--draw", "Nowhere", "--out", out), ("--draw", "Town"), ("--draw", "Town", "--out", out, "--scale", "0"),
                          ("--scale", "2"), ("--round", "../x")):
            code, _, err = self.run_main(*arguments)
            self.assertEqual((code, err.startswith("refused: ")), (2, True), arguments)
        self.assertFalse(Path(out).exists())


class Real(unittest.TestCase):
    def test_a_row_for_every_map_of_map_groups(self):
        groups = json.loads((map_table.REPO / map_table.MAP_GROUPS).read_text(encoding="utf-8"))
        names = [name for group in groups["group_order"] for name in groups[group]]
        self.assertEqual([row["map"] for row in map_table.rows(map_table.REPO)], names)

    def test_statues_are_no_people(self):
        gym = next(row for row in map_table.rows(map_table.REPO) if row["map"] == "MossdeepCity_Gym")
        self.assertEqual((gym["people"], gym["things"]), (15, 21))

    def test_a_slot_for_a_decoration_is_nobody(self):
        rows = {row["map"]: row for row in map_table.rows(map_table.REPO)}
        for name, counted in (("SecretBase_RedCave1", (1, 0)), ("LittlerootTown_BrendansHouse_2F", (2, 1))):
            self.assertEqual((rows[name]["people"], rows[name]["things"]), counted, name)

    def test_each_of_the_things_is_a_graphics_constant(self):
        header = (map_table.REPO / "app/include/constants/event_objects.h").read_text(encoding="utf-8")
        constants = re.findall(r"\bOBJ_EVENT_GFX_\w+", header)
        self.assertEqual([end for end in map_table.THINGS if not any(c.endswith(end) for c in constants)], [])

    def test_the_map_check_calls_a_thing_a_thing(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = map_check.main(["InsideOfTruck", "--known"])
        self.assertEqual(code, 0, out.getvalue())
        self.assertIn("InsideOfTruck: thing at (0, 0): stands on a wall [known:", out.getvalue())
        self.assertNotIn("person", out.getvalue())


if __name__ == "__main__":
    unittest.main()
