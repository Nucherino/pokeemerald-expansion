#!/usr/bin/env python3
"""Every map in one table, and a map as a picture: python3 agents/orchestrator/map_table.py [--round ROUND] [--out FILE]
and: python3 agents/orchestrator/map_table.py --draw MAP --out FILE.png [--with-events] [--scale N]

The table is CSV, one row a map of app/data/maps/map_groups.json, printed unless --out names a file:
- warps are the map's doors, stairs and holes; warps_to and connections name the maps they lead to;
- item_balls are event objects drawn as one; things are the event objects that are no living being (THINGS: statues,
  dolls, ships, boxes and so on); people are all the other event objects (people, and Pokemon that stand there) but
  the obstacles of OBSTACLES; trainers are the objects that challenge by sight, so one the player has to talk to
  (a Gym Leader) counts among the people only; objects a story flag hides are counted too, but the slots a player's
  decorations fill (FLAG_DECORATION) are neither people nor things;
- wild is each kind a list of app/src/data/wild_encounters.json names for the map, with its lowest and highest level
  (the lists as written there, before anything the hack changes in play; where a map has several, all of them together);
- games is, with --round ROUND, in how many games of the round's manifest a tool call of the player ended on the map; else it
  is empty. It is a floor: a map only walked through on the way to another is not recorded, so a low number, or 0, does
  not say that nobody went there.

--draw draws the map MAP (its name in map_groups.json) from its layout and tilesets, 16 pixels a square, without the
border, the animations of water and flowers, and people. --with-events puts a square of the colour of MARKS on each
warp, person, sign and item ball; things, obstacles and decoration slots get none. --scale N keeps every Nth pixel.

It reads only, and writes nothing but --out, which may not lie under app/. It starts nothing and costs nothing.
"""
import argparse
import csv
import io
import json
import re
import struct
import sys
import zlib
from collections import Counter
from pathlib import Path

from digest import ROUNDS, No
from team_digest import MAP_GROUPS, RUNS

REPO = Path(__file__).resolve().parents[2]
COLUMNS = ("group", "map", "name", "width", "height", "primary_tileset", "secondary_tileset", "music", "weather", "connections", "warps",
           "warps_to", "people", "things", "trainers", "item_balls", "hidden_items", "signs", "wild", "games")
KINDS = {"land_mons": "land", "water_mons": "water", "rock_smash_mons": "rock smash", "fishing_mons": "fishing"}
ITEM_BALL = "OBJ_EVENT_GFX_ITEM_BALL"
OBSTACLES = {f"OBJ_EVENT_GFX_{name}" for name in ("BERRY_TREE", "CUTTABLE_TREE", "BREAKABLE_ROCK", "PUSHABLE_BOULDER")}
# The endings of the graphics constants that draw no living being: neither a person nor a Pokemon.
THINGS = ("TRICK_HOUSE_STATUE", "SS_TIDAL", "SUBMARINE_SHADOW", "MR_BRINEYS_BOAT", "TRUCK", "MOVING_BOX", "CABLE_CAR", "FOSSIL",
          "BIRCHS_BAG", "DEOXYS_TRIANGLE", "_DOLL", "_CUSHION", "POKE_BALL", "TOWN_MAP", "POKEDEX", "RUBY", "SAPPHIRE", "OLD_AMBER",
          "SIGN", "TRAINER_TIPS", "CLIPBOARD", "METEORITE", "SEAGALLOP", "SS_ANNE", "FOSSIL_FRLG", "APRICORN_TREE", "LIGHT_SPRITE")
# The sources that declare a tileset's arrays; most are in the first, the oldest tilesets in src/graphics.c.
GRAPHICS = ("app/src/data/tilesets/graphics.h", "app/src/graphics.c", "app/src/data/tilesets/metatiles.h")
# --with-events, drawn in this order, so a later one covers an earlier one on the same square.
MARKS = {"warps": (255, 0, 0), "signs": (255, 230, 0), "people": (0, 90, 255), "item balls": (0, 220, 0)}


def load(root: Path, file: str):
    try:
        return json.loads((root / file).read_text(encoding="utf-8"))
    except (OSError, ValueError) as why:
        raise No(f"{file} cannot be read: {why}") from None


def read_maps(root: Path) -> tuple:
    """(group, name, map.json) for each map of map_groups.json, in its order, and each layout by its id."""
    groups = load(root, MAP_GROUPS)
    maps = [(group, name, load(root, f"app/data/maps/{name}/map.json")) for group in groups["group_order"] for name in groups[group]]
    layouts = {layout["id"]: layout for layout in load(root, "app/data/layouts/layouts.json")["layouts"] if "id" in layout}
    return maps, layouts


def is_slot(o: dict) -> bool:
    """A place for one of the player's decorations: nobody stands there until the game fills it."""
    return str(o.get("flag")).startswith("FLAG_DECORATION")


def is_thing(o: dict) -> bool:
    return not is_slot(o) and str(o.get("graphics_id")).endswith(THINGS)


def is_person(o: dict) -> bool:
    """A person or a Pokemon that stands there."""
    return not is_slot(o) and not is_thing(o) and o.get("graphics_id") not in OBSTACLES | {ITEM_BALL}


def events(data: dict, maps: list) -> dict:
    """The file that holds a map's events: its own, or the one of the map it shares them with."""
    if not (shared := data.get("shared_events_map")):
        return data
    return next(other for _, name, other in maps if name == shared)


def wild_lists(root: Path) -> dict:
    """For each map id, each kind of wild list and its levels: [lowest, highest]."""
    found = {}
    for group in load(root, "app/src/data/wild_encounters.json")["wild_encounter_groups"]:
        if not group.get("for_maps"):
            continue  # the Battle Pyramid's and Pike's lists are not a map's
        for entry in group["encounters"]:
            for key, kind in KINDS.items():
                if key in entry:
                    mons = entry[key]["mons"]
                    levels = found.setdefault(entry["map"], {}).setdefault(kind, [100, 1])
                    levels[0] = min(levels[0], *(mon["min_level"] for mon in mons))
                    levels[1] = max(levels[1], *(mon["max_level"] for mon in mons))
    return found


def entered(root: Path, round_id: str) -> Counter:
    """In how many games of the round a tool call ended on each map; the games and their maps are found as team_digest.py finds them."""
    try:
        games = [game["name"] for game in json.loads((root / ROUNDS / round_id / "manifest.json").read_text(encoding="utf-8"))["games"]]
    except (OSError, ValueError, KeyError, TypeError):
        raise No(f"{ROUNDS}/{round_id}/manifest.json cannot be read: run `python3 agents/orchestrator/aggregate.py {round_id}` first") from None
    count = Counter()
    for game in games:
        try:
            count.update(set(json.loads((root / RUNS / game / "status.json").read_text(encoding="utf-8"))["maps"]))
        except (OSError, ValueError, KeyError, TypeError):
            print(f"not read, so the games column is a floor: {RUNS}/{game}/status.json", file=sys.stderr)
    return count


def rows(root: Path, round_id: str | None = None) -> list[dict]:
    maps, layouts = read_maps(root)
    names = {data["id"]: name for _, name, data in maps}
    sections = {s["id"]: s.get("name", "") for s in load(root, "app/src/data/region_map/region_map_sections.json")["map_sections"]}
    wild = wild_lists(root)
    games = entered(root, round_id) if round_id else None
    made = []
    for group, name, data in maps:
        layout = layouts.get(data["layout"], {})
        there = events(data, maps)
        objects, warps, signs = (there.get(key) or [] for key in ("object_events", "warp_events", "bg_events"))
        balls = sum(o.get("graphics_id") == ITEM_BALL for o in objects)
        made.append({
            "group": group.removeprefix("gMapGroup_"), "map": name,
            "name": sections.get(data.get("region_map_section"), ""),
            "width": layout.get("width", ""), "height": layout.get("height", ""),
            "primary_tileset": layout.get("primary_tileset", "").removeprefix("gTileset_"),
            "secondary_tileset": layout.get("secondary_tileset", "").removeprefix("gTileset_"),
            "music": data.get("music", ""), "weather": data.get("weather", "").removeprefix("WEATHER_"),
            "connections": "; ".join(f"{c['direction']}: {names.get(c['map'], c['map'])}" for c in data.get("connections") or []),
            "warps": len(warps),
            "warps_to": "; ".join(dict.fromkeys(names.get(w["dest_map"], w["dest_map"]) for w in warps)),
            "people": sum(map(is_person, objects)),
            "things": sum(map(is_thing, objects)),
            "trainers": sum(o.get("trainer_type", "TRAINER_TYPE_NONE") not in ("TRAINER_TYPE_NONE", "0") for o in objects),
            "item_balls": balls,
            "hidden_items": sum(b.get("type") == "hidden_item" for b in signs),
            "signs": sum(b.get("type") == "sign" for b in signs),
            "wild": "; ".join(f"{kind} {low}-{high}" for kind, (low, high) in wild.get(data["id"], {}).items()),
            "games": "" if games is None else games[name]})
    return made


def table(made: list[dict]) -> str:
    out = io.StringIO()
    writer = csv.DictWriter(out, COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(made)
    return out.getvalue()


def png_tiles(path: Path) -> list:
    """The 8x8 tiles of an indexed PNG, left to right and top to bottom, each a list of 64 colour numbers."""
    data = path.read_bytes()
    at, chunks = 8, {}
    while at < len(data):
        length, kind = struct.unpack(">I4s", data[at:at + 8])
        chunks[kind] = chunks.get(kind, b"") + data[at + 8:at + 8 + length]
        at += length + 12
    width, height, depth, colour, _, _, interlace = struct.unpack(">IIBBBBB", chunks[b"IHDR"])
    if colour != 3 or depth not in (4, 8) or interlace:
        raise No(f"{path.name}: only a plain indexed PNG of 4 or 8 bits is read")
    raw, stride = zlib.decompress(chunks[b"IDAT"]), (width * depth + 7) // 8
    lines, above = [], bytes(stride)
    for y in range(height):
        kind, line = raw[y * (stride + 1)], bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
        for x in range(stride):
            a, b, c = line[x - 1] if x else 0, above[x], above[x - 1] if x else 0
            paeth = min((a, b, c), key=lambda near: abs(a + b - c - near))
            line[x] = (line[x] + (0, a, b, (a + b) // 2, paeth)[kind]) & 255
        above = line
        lines.append(line if depth == 8 else [part for byte in line for part in (byte >> 4, byte & 15)])
    return [[lines[ty + y][tx + x] for y in range(8) for x in range(8)] for ty in range(0, height - 7, 8) for tx in range(0, width - 7, 8)]


def words(path: Path) -> tuple:
    data = path.read_bytes()
    return struct.unpack(f"<{len(data) // 2}H", data[:len(data) // 2 * 2])


def palette(path: Path) -> list:
    """The 16 colours of a .pal file, cut to the 5 bits a part the game keeps."""
    colours = [[int(part) >> 3 for part in line.split()] for line in path.read_text().split("\n")[3:19]]
    return [bytes(value << 3 | value >> 2 for value in colour) for colour in colours]


class Tilesets:
    def __init__(self, root: Path):
        self.app = root / "app"
        source = "\n".join((root / file).read_text(encoding="utf-8") for file in GRAPHICS)
        self.tiles = dict(re.findall(r'(\w+)\[\]\s*=\s*INCGFX_U32\("([^"]+\.png)"', source))
        self.metatiles = dict(re.findall(r'(\w+)\[\]\s*=\s*INCBIN_U16\("([^"]+)"', source))
        self.palettes = {name: re.findall(r'"([^"]+\.pal)"', body) for name, body in re.findall(r"(\w+)\[\]\[16\]\s*=\s*\{(.*?)\};", source, re.S)}
        headers = (root / "app/src/data/tilesets/headers.h").read_text(encoding="utf-8")
        self.headers = {}
        for name, body in re.findall(r"struct Tileset (\w+) =\s*\{(.*?)\};", headers, re.S):
            self.headers.setdefault(name, dict(re.findall(r"\.(\w+) = (\w+)", body)))  # the first one: Emerald's, where two are

    def read(self, name: str) -> tuple:
        try:
            header = self.headers[name]
            return (png_tiles(self.app / self.tiles[header["tiles"]]), [palette(self.app / p) for p in self.palettes[header["palettes"]]],
                    words(self.app / self.metatiles[header["metatiles"]]))
        except (KeyError, OSError) as why:
            raise No(f"the tileset {name} cannot be read: {why}") from None


def draw(root: Path, name: str, with_events: bool = False) -> tuple:
    """(width, height, RGB bytes) of the map's picture."""
    maps, layouts = read_maps(root)
    if not (data := next((data for _, other, data in maps if other == name), None)):
        raise No(f"'{name}' is not a map of {MAP_GROUPS}")
    layout = layouts[data["layout"]]
    # NUM_TILES_IN_PRIMARY, NUM_METATILES_IN_PRIMARY (one number) and NUM_PALS_IN_PRIMARY of app/include/fieldmap.h
    split, pals = (640, 7) if layout.get("layout_version") == "frlg" else (512, 6)
    tilesets = Tilesets(root)
    first, second = tilesets.read(layout["primary_tileset"]), tilesets.read(layout["secondary_tileset"])
    tiles = [*first[0][:split], *[None] * (split - len(first[0])), *second[0]]
    colours = [*first[1][:pals], *second[1][pals:13]]
    done = {}

    def metatile(number: int) -> list:
        """The 16 rows of one metatile: 4 tiles of the lower layer, then 4 over them; colour 0 lets the one below show."""
        _, _, entries = first if number < split else second
        start = (number if number < split else number - split) * 8
        pixels = [bytes(3)] * 256  # where no layer paints, the backdrop is black
        for i, entry in enumerate(entries[start:start + 8]):
            tile, pal = entry & 0x3FF, entry >> 12
            if tile >= len(tiles) or tiles[tile] is None or pal >= len(colours):
                continue
            for y in range(8):
                for x in range(8):
                    colour = tiles[tile][(7 - y if entry & 0x800 else y) * 8 + (7 - x if entry & 0x400 else x)]
                    if colour:
                        pixels[(i % 4 // 2 * 8 + y) * 16 + i % 2 * 8 + x] = colours[pal][colour]
        return [b"".join(pixels[y * 16:y * 16 + 16]) for y in range(16)]

    across, down = layout["width"], layout["height"]
    cells = words(root / "app" / layout["blockdata_filepath"])
    stride = across * 16 * 3
    image = bytearray(stride * down * 16)
    for i, cell in enumerate(cells[:across * down]):
        number = cell & 0x3FF  # MAPGRID_METATILE_ID_MASK
        if number not in done:
            done[number] = metatile(number)
        for y, row in enumerate(done[number]):
            at = (i // across * 16 + y) * stride + i % across * 48
            image[at:at + 48] = row
    if with_events:
        there = events(data, maps)
        objects = there.get("object_events") or []
        marked = {"warps": there.get("warp_events") or [],
                  "signs": [b for b in there.get("bg_events") or [] if b.get("type") == "sign"],
                  "people": [o for o in objects if is_person(o)],
                  "item balls": [o for o in objects if o.get("graphics_id") == ITEM_BALL]}
        for kind, colour in MARKS.items():
            for event in marked[kind]:
                if not (0 <= event["x"] < across and 0 <= event["y"] < down):
                    continue
                for y in range(3, 13):
                    for x in range(3, 13):
                        at = (event["y"] * 16 + y) * stride + (event["x"] * 16 + x) * 3
                        image[at:at + 3] = bytes(colour) if 3 < x < 12 and 3 < y < 12 else bytes(3)
    return across * 16, down * 16, bytes(image)


def shrink(width: int, height: int, image: bytes, scale: int) -> tuple:
    out = b"".join(image[(y * width + x) * 3:(y * width + x) * 3 + 3] for y in range(0, height, scale) for x in range(0, width, scale))
    return len(range(0, width, scale)), len(range(0, height, scale)), out


def png(width: int, height: int, image: bytes) -> bytes:
    chunk = lambda kind, body: struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))  # noqa: E731
    lines = b"".join(b"\0" + image[y * width * 3:(y + 1) * width * 3] for y in range(height))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(lines)) + chunk(b"IEND", b""))


def under_app(path: Path, root: Path) -> bool:
    """Is this path, links and `..` resolved, the game's folder or in it?"""
    real, app = path.resolve(), (root / "app").resolve()
    return any(place == app or (place.exists() and app.exists() and place.samefile(app)) for place in (real, *real.parents))


def main(arguments: list[str] | None = None, root: Path = REPO) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--round", metavar="ROUND", help="fill the games column from this round")
    parser.add_argument("--out", type=Path, metavar="FILE")
    parser.add_argument("--draw", metavar="MAP", help="draw this map instead of the table; needs --out")
    parser.add_argument("--with-events", action="store_true")
    parser.add_argument("--scale", type=int, default=1, metavar="N")
    a = parser.parse_args(arguments)
    try:
        if a.round is not None and not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,31}", a.round):
            raise No(f"'{a.round}' is not a round's name")
        if a.out is not None and under_app(a.out, root):
            raise No(f"{a.out} is under app/: the game is only read; name another file")
        if a.draw is None:
            if a.with_events or a.scale != 1:
                raise No("--with-events and --scale go with --draw")
            made = table(rows(root, a.round))
        else:
            if a.out is None:
                raise No("--draw needs --out FILE.png")
            if a.scale < 1:
                raise No("--scale is a whole number from 1")
            width, height, image = draw(root, a.draw, a.with_events)
            width, height, image = shrink(width, height, image, a.scale) if a.scale > 1 else (width, height, image)
            made = png(width, height, image)
        if a.out is None:
            sys.stdout.write(made)
        else:
            try:
                a.out.write_bytes(made if isinstance(made, bytes) else made.encode("utf-8"))
            except OSError as why:
                raise No(f"{a.out} cannot be written: {why.strerror}") from None
            if a.draw is not None:
                print(f"{a.out}: {width}x{height} pixels")
                if a.with_events:
                    print("squares: warps red, signs yellow, people blue, item balls green")
    except No as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
