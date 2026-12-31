"""map_check.py on made-up games: each kind of fault is named, a clean game is not, and nothing is written."""
import contextlib
import io
import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import map_check  # noqa: E402

BEHAVIORS = ("MB_NORMAL", "MB_ANIMATED_DOOR", "MB_NON_ANIMATED_DOOR", "MB_OCEAN_WATER", "MB_JUMP_SOUTH", "MB_SPIN_UP",
             "MB_MT_PYRE_HOLE")
# a square of a picture -> (metatile number, which is its behaviour's number above, collision, elevation)
SQUARES = {".": (0, 0, 3), "#": (0, 1, 3), "D": (1, 1, 0), "d": (2, 0, 0), "~": (3, 0, 1), "v": (4, 1, 0), "w": (5, 0, 3),
           "h": (0, 0, 4), "o": (6, 0, 3)}  # floor a step higher, and a hole in the floor


def write(root: Path, file: str, made) -> None:
    path = root / file
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(made, bytes):
        path.write_bytes(made)
    else:
        path.write_text(made if isinstance(made, str) else json.dumps(made), encoding="utf-8")


def game(root: Path, maps: dict) -> None:
    """maps: name -> {"rows": the picture, "warps": [(x, y, map, door)], and map.json's other lists as they are}."""
    write(root, "app/data/maps/map_groups.json", {"group_order": ["g"], "g": list(maps)})
    layouts = []
    for name, made in maps.items():
        rows = made["rows"]
        blocks = [number | collision << 10 | level << 12 for row in rows for number, collision, level in (SQUARES[c] for c in row)]
        write(root, f"app/data/layouts/{name}/map.bin", struct.pack(f"<{len(blocks)}H", *blocks))
        layouts.append({"id": f"LAYOUT_{name}", "width": len(rows[0]), "height": len(rows), "primary_tileset": "gTileset_A",
                        "secondary_tileset": "gTileset_A", "blockdata_filepath": f"data/layouts/{name}/map.bin"})
        warps = [{"x": x, "y": y, "dest_map": f"MAP_{to}", "dest_warp_id": str(door)} for x, y, to, door in made.get("warps", [])]
        write(root, f"app/data/maps/{name}/map.json",
              {"id": f"MAP_{name}", "layout": f"LAYOUT_{name}", "warp_events": warps,
               **{key: made[key] for key in ("connections", "object_events", "bg_events", "coord_events", "shared_events_map") if key in made}})
        if "script" in made:
            write(root, f"app/data/maps/{name}/scripts.inc", made["script"])
    write(root, "app/data/layouts/layouts.json", {"layouts": layouts})
    write(root, map_check.BEHAVIORS, "enum {\n" + "".join(f"    {name},\n" for name in BEHAVIORS) + "};\n")
    write(root, map_check.BEHAVIOR_CODE, "    [MB_OCEAN_WATER] = TILE_FLAG_SURFABLE,\n")
    write(root, "app/src/data/tilesets/graphics.h", "")
    write(root, "app/src/graphics.c", "")
    write(root, "app/src/data/tilesets/metatiles.h", 'const u16 gAttr_A[] = INCBIN_U16("data/a.bin");\n')
    write(root, "app/src/data/tilesets/headers.h", "const struct Tileset gTileset_A =\n{\n    .metatileAttributes = gAttr_A,\n};\n")
    write(root, "app/data/a.bin", struct.pack(f"<{len(BEHAVIORS)}H", *range(len(BEHAVIORS))))


def thing(x: int, y: int, graphic: str = "MAN", **more) -> dict:
    return {"x": x, "y": y, "graphics_id": f"OBJ_EVENT_GFX_{graphic}", **more}


TOWN = {"rows": ["#.....", ".D....", "......"], "warps": [(1, 1, "House", 0)],
        "connections": [{"direction": "right", "offset": 0, "map": "MAP_Road"}],
        "object_events": [thing(3, 2), thing(4, 0, "ITEM_BALL")], "bg_events": [{"x": 5, "y": 2, "type": "sign"}]}
ROAD = {"rows": ["....", "....", "...."], "connections": [{"direction": "left", "offset": 0, "map": "MAP_Town"}]}
HOUSE = {"rows": ["....", ".d.."], "warps": [(1, 1, "Town", 0)]}


class MapCheck(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def run_it(self, maps: dict, *arguments: str) -> tuple:
        game(self.root, maps)
        before = sorted((p, p.stat().st_mtime_ns) for p in self.root.rglob("*"))
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = map_check.main(list(arguments), self.root)
        self.assertEqual(before, sorted((p, p.stat().st_mtime_ns) for p in self.root.rglob("*")), "a run writes nothing")
        return code, out.getvalue() + err.getvalue()

    def says(self, maps: dict, *lines: str) -> str:
        """The run has exactly these faults."""
        code, out = self.run_it(maps, *maps)
        for line in lines:
            self.assertIn(line, out)
        self.assertIn(f": {len(lines)} faults,", out)
        self.assertEqual(code, 1 if lines else 0)
        return out

    def test_a_clean_game(self):
        self.says({"Town": TOWN, "Road": ROAD, "House": HOUSE})

    def test_doors(self):
        town = {"rows": ["DDD..", "....."], "warps": [(0, 0, "Nowhere", 0), (1, 0, "House", 7), (4, 1, "House", 0), (9, 9, "House", 0)]}
        house = {"rows": ["....", ".d.."], "warps": [(1, 1, "Town", 2)]}
        self.says({"Town": town, "House": house},
                  "Town: door at (0, 0): leads to MAP_Nowhere, which is no map",
                  "Town: door at (1, 0): leads to door 7 of House, which has 1",
                  "Town: door at (4, 1): stands on a square that is no door (MB_NORMAL)",
                  "Town: door at (9, 9): stands outside the map of 5 by 2")

    def test_an_arrival_spot_no_door_leads_to_is_not_a_fault(self):
        out = self.says({"Town": {"rows": ["...."], "warps": [(1, 0, "House", 0)]}, "House": HOUSE | {"warps": [(1, 1, "House", 0)]}})
        self.assertIn("Town: look: door at (1, 0)", out)

    def test_connections(self):
        town = {"rows": ["...", "..."], "connections": [{"direction": "right", "offset": 5, "map": "MAP_Road"},
                                                        {"direction": "up", "offset": 0, "map": "MAP_Road"}]}
        road = {"rows": ["...", "..."], "connections": [{"direction": "left", "offset": -5, "map": "MAP_Town"}]}
        self.says({"Town": town, "Road": road},
                  "Town: connection right: offset 5 leaves Town (2) and Road (2) no square side by side",
                  "Town: connection up: Road has no 'down' connection back with offset 0",
                  "Road: connection left: offset -5 leaves Road (2) and Town (2) no square side by side")

    def test_outside_and_on_a_wall(self):
        town = {"rows": ["..###", "..###", "..###"], "object_events": [thing(7, 0), thing(3, 1), thing(2, 0), thing(4, 1, "ITEM_BALL")],
                "bg_events": [{"x": 0, "y": 9, "type": "sign"}], "coord_events": [{"x": -1, "y": 0}]}
        out = self.says({"Town": town},
                        "Town: person at (7, 0): stands outside the map of 5 by 3",
                        "Town: person at (3, 1): stands on a wall",
                        "Town: item ball at (4, 1): stands on a wall",
                        "Town: sign at (0, 9): stands outside the map of 5 by 3",
                        "Town: trigger at (-1, 0): stands outside the map of 5 by 3")
        self.assertIn("look: person at (2, 0) stands on a wall beside free floor", out)

    def test_what_no_way_leads_to(self):
        town = {"rows": ["d.#..", "..#.d", "..#.."], "warps": [(0, 0, "Town", 1), (4, 1, "Town", 0)],
                "object_events": [thing(4, 2, "ITEM_BALL")], "bg_events": [{"x": 3, "y": 0, "type": "hidden_item"}]}
        self.says({"Town": town},
                  "Town: door at (0, 0): no way on foot joins it",
                  "Town: door at (4, 1): no way on foot joins it")

    def test_an_item_behind_a_wall(self):
        town = {"rows": ["d.#.."], "warps": [(0, 0, "Town", 0)], "object_events": [thing(4, 0, "ITEM_BALL")]}
        self.says({"Town": town}, "Town: item ball at (4, 0): no way on foot leads to it")

    def test_a_ledge_goes_one_way(self):
        rows = ["d....", "#v###", "....d"]
        self.says({"Town": {"rows": rows, "warps": [(0, 0, "Town", 1), (4, 2, "Town", 0)],
                            "object_events": [thing(3, 2, "ITEM_BALL")]}})
        self.says({"Town": {"rows": rows, "warps": [(4, 2, "Town", 0)], "object_events": [thing(3, 0, "ITEM_BALL")]}},
                  "Town: item ball at (3, 0): no way on foot leads to it")

    def test_field_moves_are_passable_and_named(self):
        town = {"rows": ["d.~~.", "#####", "d...."], "warps": [(0, 0, "Town", 1), (0, 2, "Town", 0)],
                "object_events": [thing(4, 0, "ITEM_BALL"), thing(2, 2, "CUTTABLE_TREE"), thing(4, 2, "ITEM_BALL")]}
        _, out = self.run_it({"Town": town}, "Town")
        self.assertIn("Town: the item ball at (4, 0) needs Surf", out)
        self.assertIn("Town: the item ball at (4, 2) needs Cut", out)
        self.assertNotIn("item ball at (4, 0): no way", out)

    def test_what_cannot_be_judged(self):
        walled = {"rows": ["d.#.."], "warps": [(0, 0, "Town", 0)], "object_events": [thing(4, 0, "ITEM_BALL")]}
        for more in ({"script": "\tsetmetatile 2, 0, 1, FALSE\n"}, {"rows": ["dw#.."]}):
            self.assertIn("Town: not judged: item ball at (4, 0)", self.says({"Town": walled | more}))

    def test_separate_rooms(self):
        town = {"rows": ["d#d#d"], "warps": [(0, 0, "Town", 0), (2, 0, "Town", 1), (4, 0, "Town", 2)]}
        self.assertIn("separate rooms", self.says({"Town": town}))

    def with_known(self, excused: str, entries: str) -> None:
        self.addCleanup(map_check.KNOWN.pop, (excused, "left there on purpose"))
        map_check.KNOWN[excused, "left there on purpose"] = entries

    def test_the_known_oddities(self):
        table = {(map_check.OFF, "why"): "LAYOUT_Town item ball 4,0 -1,9; Town edge right down"}
        self.assertEqual(sorted(key for key, _ in map_check.known(table)),
                         ["LAYOUT_Town item ball -1,9", "LAYOUT_Town item ball 4,0", "Town edge down", "Town edge right"])
        town = {"rows": ["d.#"], "warps": [(0, 0, "Town", 0)], "object_events": [thing(4, 0, "ITEM_BALL")]}
        self.with_known(map_check.OFF, "LAYOUT_Town item ball 4,0")
        code, out = self.run_it({"Town": town})
        self.assertEqual((code, out), (0, "1 maps looked at: 0 faults, 1 known oddities of the base game, 0 places not judged\n"))
        self.assertIn("[known: left there on purpose]", self.run_it({"Town": town}, "--known")[1])

    def test_a_listed_door_excuses_that_fault_only(self):
        self.with_known(map_check.NO_DOOR, "Town door 0,0 1,0 2,0")
        town = {"rows": ["...d"], "warps": [(0, 0, "Nowhere", 0), (1, 0, "Town", 9), (2, 0, "Town", 2)]}
        code, out = self.run_it({"Town": town}, "Town")
        self.assertIn("Town: door at (0, 0): leads to MAP_Nowhere, which is no map", out)
        self.assertIn("Town: door at (1, 0): leads to door 9 of Town, which has 3", out)
        self.assertNotIn("door at (2, 0): stands on a square", out)
        self.assertEqual(code, 1)

    def test_a_road_cut_in_two_is_told_for_a_named_map(self):
        warps = [(x, y, "Town", i) for i, (x, y) in enumerate([(0, 0), (1, 1), (3, 1), (4, 0)])]
        out = self.says({"Town": {"rows": ["d.#.d", ".d#d."], "warps": warps}})
        self.assertIn("Town: look: its ways in fall into 2 groups that no way on foot joins: "
                      "door 0,0, door 1,1 | door 3,1, door 4,0", out)

    def test_the_count_of_all_maps_says_where_the_rest_is(self):
        town = {"rows": ["d.#.."], "warps": [(0, 0, "Town", 0)], "object_events": [thing(4, 0, "ITEM_BALL")],
                "script": "\tsetmetatile 2, 0, 1, FALSE\n"}
        self.assertIn("1 places not judged (only counted here: name a changed map to see them)", self.run_it({"Town": town})[1])

    def test_a_higher_floor_is_no_step_and_no_shore(self):
        for row in ("d.h..", "dh~~."):
            town = {"rows": [row], "warps": [(0, 0, "Town", 0)], "object_events": [thing(4, 0, "ITEM_BALL")]}
            self.says({"Town": town}, "Town: item ball at (4, 0): no way on foot leads to it")

    def test_a_connection_that_is_wrong(self):
        town = {"rows": ["..."], "connections": [{"direction": "right", "offset": 0, "map": "MAP_Road"},
                                                 {"direction": "left", "offset": 0, "map": "MAP_Gone"}]}
        town["rows"] = ["...", "..."]
        road = {"rows": ["...", "..."], "connections": [{"direction": "left", "offset": 1, "map": "MAP_Town"}]}
        self.says({"Town": town, "Road": road},
                  "Town: connection right: Road has no 'left' connection back with offset 0",
                  "Town: connection left: leads to MAP_Gone, which is no map",
                  "Road: connection left: Town has no 'right' connection back with offset -1")

    def test_shared_events(self):
        first = {"rows": ["...."], "object_events": [thing(3, 0)]}
        self.says({"First": first, "Second": {"rows": [".."], "shared_events_map": "First"}},
                  "Second: person at (3, 0): stands outside the map of 2 by 1")

    def test_a_door_in_a_wall_is_entered_from_below_only(self):
        self.says({"Town": {"rows": ["#D#", "#.#", "d.#"], "warps": [(1, 0, "Town", 1), (0, 2, "Town", 0)]}})
        self.says({"Town": {"rows": ["d.D", "###"], "warps": [(0, 0, "Town", 1), (2, 0, "Town", 0)]}},
                  "Town: door at (0, 0): no way", "Town: door at (2, 0): no way")

    def test_where_a_fall_lands_no_door_is_needed(self):
        up = {"rows": [".o"], "warps": [(1, 0, "Down", 0)]}
        self.says({"Up": up, "Down": {"rows": [".."], "warps": [(0, 0, "Up", 0)]}})

    def test_doors_the_game_fills_in_when_it_runs(self):
        warps = [(0, 0, "DYNAMIC", 0), (1, 0, "Town", 127), (2, 0, "Town", 255), (3, 0, "Town", "WARP_ID_DYNAMIC")]
        self.says({"Town": {"rows": ["dddd"], "warps": warps}})

    def test_a_map_that_is_none(self):
        self.assertEqual(self.run_it({"Town": TOWN, "Road": ROAD, "House": HOUSE}, "Twon"),
                         (2, "refused: 'Twon' is not a map of app/data/maps/map_groups.json\n"))


if __name__ == "__main__":
    unittest.main()
