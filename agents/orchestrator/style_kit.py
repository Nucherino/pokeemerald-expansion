#!/usr/bin/env python3
"""Measures the game's own pictures of people and holds a new one against them:
    python3 agents/orchestrator/style_kit.py measure [--check] [--out FILE.csv]
    python3 agents/orchestrator/style_kit.py score FILE --kind battle|map [--head X,Y,W,H] [--eyes X,Y,W,H]
    python3 agents/orchestrator/style_kit.py sheet OUT.png FILE... --beside NAME...

measure writes agents/teams/art-measures.csv from the pictures of PEOPLE below: a row a picture and measure, then the
usual range of each measure, from the second lowest to the second highest. --check writes nothing and ends with 1 when
the file no longer fits the pictures or the boxes. A new Leader never joins PEOPLE: the yardstick stays the game's own.

score looks at the format first, then at the measures. Each miss is one line. It ends with 0 when nothing is missed, 1
when only measures are, 2 when the format is wrong, 3 when it could not work (a wrong option, a file that is not
there, a table cut short, a path under app/). A picture of PEOPLE is scored with itself left out of the range.

sheet draws each FILE at 1x and 4x with its map figure, then each NAME of PEOPLE, all feet on one line. A map figure named
right after a battle picture goes with it; without one, NAME-map.png beside NAME-battle.png is taken.

What the numbers cannot judge: whether a pose has life, whether this is the person the story describes, whether a prop reads
at a glance. A picture can pass every measure and be dull.

How each number is made. A map figure is measured on its first frame, standing and facing down; its lowest row is the lowest
of its standing frames (the first three). Brightness is 0.299 red + 0.587 green + 0.114 blue, from 0 to 255; nearly black is
below 40. Entry 0 of the palette is clear, every other pixel belongs to the figure, and what lies outside the frame is clear.
    colours        colours the figure uses, as the game keeps them (5 bits each of red, green and blue)
    ramps          shades of one material: from bright to dark, each colour joins the ramp whose darkest step so far has the
                   nearest hue, if it lies within 30 degrees and is at least 10 brighter; greys (their strongest and weakest
                   part differ by less than 24) make ramps of their own; nearly black joins none. A guess from the palette
                   alone: skin and a brown coat can share a ramp. The note column has the steps of each
    ramp_steps     steps of the longest ramp
    black_top, black_left, black_right, black_bottom
                   of the figure's pixels with a clear one on that side, how many in 100 are nearly black
    light          mean brightness of the upper left half less that of the lower right, the figure's box cut from its lower left
                   to its upper right corner; above 0 the light comes from the upper left
    height, width  of the figure's box, in pixels
    lowest_row     the lowest row with a pixel of the figure, counted from 0
    filled         how many in 100 of the frame's pixels belong to the figure
    head_height    the head box's height in 100 of the height from its top to the lowest row
    eyes_width, eyes_height   the eyes box (both eyes, without the brows), in pixels
The last three need a box drawn by hand: agents/teams/art-parts.csv holds the game's (kinds head and eyes), --head and --eyes
give the new picture's. Without a box the line says "not measured".

It reads the game and writes only what --out or OUT names, never under app/, and needs no Pillow.
"""
import argparse
import colorsys
import csv
import hashlib
import io
import struct
import sys
import zlib
from pathlib import Path

import map_table
from digest import No
from map_table import REPO

MEASURES, PARTS = "agents/teams/art-measures.csv", "agents/teams/art-parts.csv"
FRONT, WALK, PALETTES = "app/graphics/trainers/front_pics/", "app/graphics/object_events/pics/people/", "app/graphics/object_events/palettes/"
# The yardstick: each person's name, battle picture and map figures.
PEOPLE = [
    *((name, f"{FRONT}leader_{name}.png", [f"{WALK}gym_leaders/{name}.png"]) for name in ("roxanne", "brawly", "wattson", "flannery", "norman", "winona")),
    ("tate-and-liza", f"{FRONT}leader_tate_and_liza.png", [f"{WALK}gym_leaders/tate.png", f"{WALK}gym_leaders/liza.png"]),
    ("juan", f"{FRONT}leader_juan.png", [f"{WALK}gym_leaders/juan.png"]),
    *((name, f"{FRONT}elite_four_{name}.png", [f"{WALK}elite_four/{name}.png"]) for name in ("sidney", "phoebe", "glacia", "drake")),
    ("wallace", f"{FRONT}champion_wallace.png", [f"{WALK}wallace.png"]),
]
FRAME = {"battle": (64, 64), "map": (16, 32)}
FRAMES = {"battle": (1,), "map": (1, 3, 9)}
SHARED = ("npc_1.pal", "npc_2.pal", "npc_3.pal", "npc_4.pal")
BLACK, HUES, STEP, GREY = 40, 30, 10, 24
WORDS = {
    "colours": "colours used", "ramps": "ramps (shades of one material)", "ramp_steps": "steps of the longest ramp",
    "black_top": "nearly black outline on the top, the lit side", "black_left": "nearly black outline at the left, the lit side",
    "black_right": "nearly black outline at the right", "black_bottom": "nearly black outline at the bottom",
    "light": "the upper left brighter than the lower right", "height": "height", "width": "width", "lowest_row": "lowest row",
    "filled": "filled part of the frame", "head_height": "head's height against the body's", "eyes_width": "eyes' width", "eyes_height": "eyes' height",
}
UNITS = {"height": " pixels", "width": " pixels", "eyes_width": " pixels", "eyes_height": " pixels",
         **dict.fromkeys(("black_top", "black_left", "black_right", "black_bottom", "filled", "head_height"), " in 100")}
BOXED = {"head_height": "head", "eyes_width": "eyes", "eyes_height": "eyes"}
PAPER, INK, GAP, LARGE = (128, 128, 128), (0, 0, 0), 8, 4
# 5 by 7 letters, five columns a letter, the lowest bit on top
LETTERS = {sign: bytes.fromhex(columns) for sign, columns in (pair.split(":") for pair in (
    "A:7E1111117E B:7F49494936 C:3E41414122 D:7F4141221C E:7F49494941 F:7F09090901 G:3E4149497A H:7F0808087F I:00417F4100 J:2040413F01 "
    "K:7F08142241 L:7F40404040 M:7F020C027F N:7F0408107F O:3E4141413E P:7F09090906 Q:3E4151215E R:7F09192946 S:4649494931 T:01017F0101 "
    "U:3F4040403F V:1F2040201F W:3F4038403F X:6314081463 Y:0708700807 Z:6151494543 0:3E5149453E 1:00427F4000 2:4261514946 3:2141454B31 "
    "4:1814127F10 5:2745454539 6:3C4A494930 7:0171090503 8:3649494936 9:064949291E -:0808080808 _:4040404040 .:0060600000").split())}


class Picture:
    """An indexed PNG: rows of colour numbers and the palette they name."""

    def __init__(self, path: Path):
        self.path = path
        try:
            data = path.read_bytes()
        except OSError as why:
            raise Missing(f"{path} cannot be read: {why.strerror}") from None
        self.blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()  # as git names the file
        if data[:8] != b"\x89PNG\r\n\x1a\n":
            raise No("it is not a PNG picture")
        try:
            self.read(data)
        except (struct.error, zlib.error, KeyError, IndexError):
            raise No("the PNG is cut short or damaged") from None

    def read(self, data: bytes) -> None:
        at, chunks = 8, {}
        while at < len(data):
            length, kind = struct.unpack(">I4s", data[at:at + 8])
            chunks[kind] = chunks.get(kind, b"") + data[at + 8:at + 8 + length]
            at += length + 12
        self.width, self.height, self.depth, colour, _, _, interlaced = struct.unpack(">IIBBBBB", chunks[b"IHDR"])
        if colour != 3:
            raise No("it is not indexed: its pixels name colours of their own, and the game needs a palette of 16")
        if self.depth not in (1, 2, 4, 8) or not self.width or not self.height:
            raise No("the PNG is cut short or damaged")
        if interlaced:
            raise No("it is interlaced: save it without interlacing")
        entries, self.clear = chunks[b"PLTE"], chunks.get(b"tRNS", b"")
        self.palette = [tuple(entries[i:i + 3]) for i in range(0, len(entries) - 2, 3)]
        raw, stride, per = zlib.decompress(chunks[b"IDAT"]), (self.width * self.depth + 7) // 8, 8 // self.depth
        self.rows, above = [], bytes(stride)
        for y in range(self.height):
            kind, line = raw[y * (stride + 1)], bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
            for x in range(stride):
                a, b, c = line[x - 1] if x else 0, above[x], above[x - 1] if x else 0
                paeth = min((a, b, c), key=lambda near: abs(a + b - c - near))
                line[x] = (line[x] + (0, a, b, (a + b) // 2, paeth)[kind]) & 255
            above = line
            self.rows.append([line[x // per] >> (per - 1 - x % per) * self.depth & (1 << self.depth) - 1 for x in range(self.width)])

    def frame(self, number: int, width: int = 16) -> list:
        return [row[number * width:(number + 1) * width] for row in self.rows]


class Missing(No):
    """The file is not there: not a fault of its format."""


def opened(path: Path) -> Picture:
    """A picture, with its name in the refusal."""
    try:
        picture = Picture(path)
    except Missing:
        raise
    except No as why:
        raise No(f"{path}: {why}") from None
    if any(entry >= len(picture.palette) for row in picture.rows for entry in row):
        raise No(f"{path}: a pixel names a colour the palette does not hold")
    return picture


def indexed(rows: list, palette: list) -> bytes:
    """An indexed PNG of 4 bits with this palette, filled up to 16 entries."""
    chunk = lambda kind, body: struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))  # noqa: E731
    lines = b"".join(b"\0" + bytes(a << 4 | b for a, b in zip(row[::2], [*row[1::2], 0])) for row in rows)
    entries = bytes(part for colour in [*palette, *[(0, 0, 0)] * (16 - len(palette))] for part in colour)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", len(rows[0]), len(rows), 4, 3, 0, 0, 0))
            + chunk(b"PLTE", entries) + chunk(b"IDAT", zlib.compress(lines)) + chunk(b"IEND", b""))


def writable(path: Path, root: Path, read: list = ()) -> None:
    """Refuses a path under app/ and one of the files that are read."""
    if map_table.under_app(path, root):
        raise No(f"{path} is under app/: the game is only read; name another place")
    if path.exists() and any(source.exists() and path.samefile(source) for source in read):
        raise No(f"{path} is one of the files that are read: name another")


def write(path: Path, made: bytes) -> None:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(made)
    except OSError as why:
        raise No(f"{path} cannot be written: {why.strerror}") from None


# ---- the parts' table

KINDS = ("head", "eyes", "hand", "pose")


def parts(root: Path) -> list[dict]:
    """The rows of art-parts.csv, checked: {name, picture, box, kind, leave_out}."""
    try:
        with (root / PARTS).open(newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
    except (OSError, UnicodeDecodeError, csv.Error) as why:
        raise No(f"{PARTS} cannot be read: {why}") from None
    made = []
    for row in rows:
        name = row.get("name") or ""
        try:
            box = tuple(int(row[key]) for key in ("x", "y", "width", "height"))
            leave = {int(entry) for entry in (row["leave_out"] or "").split()}
            picture, kind = row["picture"], row["kind"]
        except (KeyError, TypeError, ValueError):
            raise No(f"{PARTS}: the row '{name}' needs name, picture, x, y, width, height, kind and leave_out") from None
        if not name or name == "parts" or name.strip("abcdefghijklmnopqrstuvwxyz0123456789-") or name in {part["name"] for part in made}:
            raise No(f"{PARTS}: '{name}' is no name of its own in small letters, digits and -")
        if kind not in KINDS:
            raise No(f"{PARTS}: the kind of '{name}' is one of {', '.join(KINDS)}")
        made.append({"name": name, "picture": picture, "box": box, "kind": kind, "leave_out": leave})
    return made


def inside(box: tuple, width: int, height: int, what: str) -> tuple:
    x, y, across, down = box
    if x < 0 or y < 0 or across < 1 or down < 1 or x + across > width or y + down > height:
        raise No(f"{what}: the box {x},{y},{across},{down} does not lie in the picture of {width}x{height}")
    return box


# ---- the measures

def bright(colour: tuple) -> float:
    return 0.299 * colour[0] + 0.587 * colour[1] + 0.114 * colour[2]


def kept(colour: tuple) -> tuple:
    """The colour as the game keeps it: gbagfx drops the three lowest bits."""
    return tuple(part >> 3 for part in colour)


def ramps(colours: list) -> list:
    """The colours as ramps, the longest first; each from bright to dark."""
    made = []
    for colour in sorted({c for c in colours if bright(c) >= BLACK}, key=lambda c: (-bright(c), c)):
        grey = max(colour) - min(colour) < GREY
        hue = colorsys.rgb_to_hsv(*colour)[0] * 360
        near = []
        for ramp in made:
            if ramp["grey"] == grey and bright(ramp["steps"][-1]) - bright(colour) >= STEP:
                apart = 0 if grey else abs((ramp["hue"] - hue + 180) % 360 - 180)
                if apart <= HUES:
                    near.append((apart, len(near), ramp))
        if near:
            ramp = min(near)[2]
            ramp["steps"].append(colour)
            ramp["hue"] = hue
        else:
            made.append({"grey": grey, "hue": hue, "steps": [colour]})
    return sorted((ramp["steps"] for ramp in made), key=len, reverse=True)


def lowest(rows: list) -> int:
    return max((y for y, row in enumerate(rows) if any(row)), default=-1)


def measured(picture: Picture, kind: str, head: tuple | None = None, eyes: tuple | None = None) -> dict:
    """{measure: (value, note)}; a measure whose box is not given is left out."""
    width, height = FRAME[kind]
    rows, palette = picture.frame(0, width), picture.palette
    for what, box in (("the head", head), ("the eyes", eyes)):
        if box:
            inside(box, width, height, what)
    points = {(x, y): palette[entry] for y, row in enumerate(rows) for x, entry in enumerate(row) if entry}
    if not points:
        raise No("the first frame is empty")
    left, right = min(x for x, _ in points), max(x for x, _ in points)
    top, bottom = min(y for _, y in points), max(y for _, y in points)
    made = {"colours": (len({kept(c) for c in points.values()}), "")}
    found = ramps(list(points.values()))
    made["ramps"] = (len(found), " ".join(str(len(steps)) for steps in found))
    made["ramp_steps"] = (max(map(len, found), default=0), "")
    for side, dx, dy in (("top", 0, -1), ("left", -1, 0), ("right", 1, 0), ("bottom", 0, 1)):
        edge = [bright(c) < BLACK for (x, y), c in points.items() if (x + dx, y + dy) not in points]
        made[f"black_{side}"] = (round(100 * sum(edge) / len(edge)), "")
    halves = ([], [])
    for (x, y), colour in points.items():
        place = (x - left + 0.5) / (right - left + 1) + (y - top + 0.5) / (bottom - top + 1)
        if place != 1:
            halves[place > 1].append(bright(colour))
    means = [sum(half) / len(half) if half else 0 for half in halves]
    made["light"] = (round(means[0] - means[1]), "")
    made["height"], made["width"] = (bottom - top + 1, ""), (right - left + 1, "")
    made["lowest_row"] = (max(lowest(picture.frame(n, width)) for n in range(min(3, picture.width // width))), "")
    made["filled"] = (round(100 * len(points) / (width * height)), "")
    if head:
        if head[1] > bottom:
            raise No("the head: the box lies below the figure")
        made["head_height"] = (round(100 * head[3] / (bottom - head[1] + 1)), "")
    if eyes:
        made["eyes_width"], made["eyes_height"] = (eyes[2], ""), (eyes[3], "")
    return made


def usual(values: list) -> tuple:
    """Second lowest to second highest, so that one odd picture does not stretch the range."""
    values = sorted(values)
    return (values[1], values[-2]) if len(values) > 2 else (values[0], values[-1])


HEAD = ("kind", "name", "picture", "blob", "measure", "value", "low", "high", "note")


def table(root: Path) -> str:
    boxes = {(part["picture"], part["kind"]): part["box"] for part in parts(root)}
    out = io.StringIO()
    rows = csv.writer(out, lineterminator="\n")
    rows.writerow(HEAD)
    for kind in FRAME:
        found = {}
        for person, battle, figures in PEOPLE:
            for path in [battle] if kind == "battle" else figures:
                name = person if kind == "battle" else Path(path).stem
                picture = opened(root / path)
                try:
                    made = measured(picture, kind, boxes.get((path, "head")), boxes.get((path, "eyes")))
                except No as why:
                    raise No(f"{path}: {why}") from None
                for measure, (value, note) in made.items():
                    rows.writerow((kind, name, path, picture.blob, measure, value, "", "", note))
                    found.setdefault(measure, []).append(value)
        for measure, values in found.items():
            rows.writerow((kind, "usual range", "", "", measure, "", *usual(values), ""))
    return out.getvalue()


def measure(root: Path, out: Path | None, check: bool) -> int:
    path = out or root / MEASURES
    made = table(root)
    if not check:
        writable(path, root, [root / PARTS])
        write(path, made.encode())
        print(f"{path}: {len(made.splitlines()) - 1} rows")
        return 0
    try:
        old = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as why:
        raise No(f"{path} cannot be read: {why}; `measure` writes it") from None
    if not old.startswith(",".join(HEAD) + "\n"):
        raise No(f"{path} is not a table of this script; `measure` writes it")
    if old == made:
        print(f"{path} fits the pictures")
        return 0
    key = lambda row: (row["kind"], row["name"], row["measure"])  # noqa: E731
    before, now = ({key(row): row for row in csv.DictReader(io.StringIO(text))} for text in (old, made))
    for picture in sorted({now[k]["picture"] for k in now if k in before and now[k]["blob"] != before[k].get("blob")}):
        print(f"changed since it was measured: {picture}")
    for k in [*now, *(k for k in before if k not in now)]:
        shown = [f"{row['value'] or ''}{row['low'] or ''}{' to ' if row['low'] else ''}{row['high'] or ''}" if row else "none" for row in (before.get(k), now.get(k))]
        if shown[0] != shown[1]:
            print(f"{' '.join(map(str, k))}: the file says {shown[0]}, the pictures {shown[1]}")
    print(f"{path} does not fit: run `measure` again when the change is meant to stay")
    return 1


# ---- the score

def shared_palettes(root: Path) -> dict:
    made = {}
    for name in SHARED:
        try:
            made[name] = [kept(c) for c in map_table.palette(root / PALETTES / name)]
        except (OSError, ValueError, IndexError):
            raise No(f"{PALETTES}{name} cannot be read") from None
    return made


def faults(picture: Picture, kind: str, root: Path) -> tuple:
    """(what is wrong with the format, notes, whether it can be measured all the same)."""
    wrong, notes, (width, height) = [], [], FRAME[kind]
    frames = [n for n in FRAMES[kind] if (picture.width, picture.height) == (n * width, height)]
    if not frames:
        need = "64x64" if kind == "battle" else "16x32, 48x32 or 144x32 (1, 3 or 9 frames of 16x32)"
        wrong.append(f"the size is {picture.width}x{picture.height}, and the game needs {need}")
    if picture.depth != 4:
        wrong.append(f"its pixels have {picture.depth} bits, and the game needs 4")
    palette, used = picture.palette, sorted({entry for row in picture.rows for entry in row})
    if len(palette) > 16:
        wrong.append(f"the palette holds {len(palette)} colours, and the game keeps 16 with the clear one")
    if used[-1] >= len(palette):
        wrong.append(f"a pixel names entry {used[-1]}, and the palette holds {len(palette)}")
        return wrong, notes, False
    for number in range(frames[0] if frames else 0):
        rows = picture.frame(number, width)
        name = f"frame {number}: " if frames[0] > 1 else ""
        if not any(map(any, rows)):
            wrong.append(f"{name}it is empty")
            continue
        border = [*rows[0], *rows[-1], *(row[x] for row in rows[1:-1] for x in (0, -1))]
        if 2 * border.count(0) < len(border):
            most = max(sorted(set(border)), key=border.count)
            wrong.append(f"{name}entry 0, the clear one, is not around the figure: {len(border) - border.count(0)} of the frame's {len(border)} border pixels "
                         f"have another colour, most of them entry {most}")
    for entry in used[1:] if used[0] == 0 else used:
        if entry and entry < len(picture.clear) and picture.clear[entry] < 255:
            wrong.append(f"entry {entry} is clear in the file; in the game only entry 0 is, and this one would show as {palette[entry]}")
    same = {}
    for entry, colour in enumerate(palette[1:16], 1):
        same.setdefault(kept(colour), []).append(entry)
    for entries in same.values():
        if len(entries) > 1 and any(entry in used for entry in entries):
            wrong.append(f"entries {' and '.join(map(str, entries))} become one colour at the 5 bits the game keeps: "
                         + ", ".join(str(palette[entry]) for entry in entries))
    if kind == "map":
        misses = {name: [e for e in used if e and (e >= len(colours) or colours[e] != kept(palette[e]))] for name, colours in shared_palettes(root).items()}
        fits = [name for name, missed in misses.items() if not missed]
        if fits:
            notes.append(f"its colours are in the order of {' and '.join(fits)}")
        else:
            near = min(misses, key=lambda name: len(misses[name]))
            wrong.append(f"its colours are in the order of no shared palette ({SHARED[0]} to {SHARED[-1]}); nearest {near}, where "
                         f"entr{'ies' if len(misses[near]) > 1 else 'y'} {', '.join(map(str, misses[near]))} differ{'' if len(misses[near]) > 1 else 's'}")
    return wrong, notes, bool(frames and any(map(any, picture.frame(0, width))))


def yardstick(root: Path) -> list[dict]:
    try:
        with (root / MEASURES).open(newline="", encoding="utf-8") as file:
            rows = [{**row, "value": int(row["value"])} for row in csv.DictReader(file) if row["picture"]]
            found = {(row["kind"], row["picture"], row["measure"]) for row in rows}
    except OSError as why:
        raise Missing(f"{MEASURES} cannot be read: {why.strerror}; `measure` writes it") from None
    except (KeyError, TypeError, ValueError, csv.Error):
        raise Missing(f"{MEASURES} is not a table of this script; `measure` writes it") from None
    for _, battle, figures in PEOPLE:  # a table that was cut short would let any picture pass
        for kind, path in [("battle", battle), *(("map", figure) for figure in figures)]:
            lost = [name for name in WORDS if name not in BOXED and (kind, path, name) not in found]
            if lost:
                raise Missing(f"{MEASURES} is not whole: {path} has no {', '.join(lost)}; `measure` writes it")
    return rows


def score(file: Path, kind: str, head: tuple | None, eyes: tuple | None, root: Path) -> int:
    rows = [row for row in yardstick(root) if row["kind"] == kind]
    try:
        picture = Picture(file)
        wrong, notes, sound = faults(picture, kind, root)
    except Missing:
        raise
    except No as why:
        wrong, notes, sound = [str(why)], [], False
    print(f"{file}, as a {'battle picture' if kind == 'battle' else 'map figure'}")
    for line in wrong:
        print(f"wrong format: {line}")
    for line in notes:
        print(line)
    if not sound:
        print("the measures were not taken: put the format right first")
        return 2
    own = {row["picture"] for row in rows if row["blob"] == picture.blob or (root / row["picture"]).resolve() == file.resolve()}
    if own:
        print(f"one of the game's own ({', '.join(sorted(own))}): left out of the range")
        boxes = {part["kind"]: part["box"] for part in parts(root) if part["picture"] in own}
        head, eyes = head or boxes.get("head"), eyes or boxes.get("eyes")
    for path, blob in sorted({(row["picture"], row["blob"]) for row in rows}):
        if path not in own and (not (root / path).exists() or Picture(root / path).blob != blob):
            print(f"note: {path} is not as it was measured; the range is that of {MEASURES}")
    values = measured(picture, kind, head, eyes)
    missed, fits, without = 0, [], []
    for name, words in WORDS.items():
        others = [row for row in rows if row["measure"] == name and row["picture"] not in own]
        if name not in values:
            without.append(f"{words}: not measured, no box given (--{BOXED[name]} X,Y,W,H)")
            continue
        value, unit = values[name][0], UNITS.get(name, "")
        if not others:
            without.append(f"{words}: {value}{unit}, not compared, the game's {'battle pictures' if kind == 'battle' else 'map figures'} have no boxes")
            continue
        low, high = usual([row["value"] for row in others])
        if low <= value <= high:
            fits.append(f"{words} {value}{unit}")
            continue
        missed += 1
        near = sorted(others, key=lambda row: abs(row["value"] - value))[:2]
        print(f"missed: {words}: {value}{unit}; the game's range is {low} to {high}; nearest {' and '.join(f'{row['name']} ({row['value']})' for row in near)}")
    for line in without:
        print(line)
    print(f"in the game's range: {', '.join(fits) or 'none'}")
    print(f"{len(wrong)} faults of the format, {missed} measures missed. Not judged: life in the pose, the person the story describes, props that read at a glance")
    return 2 if wrong else 1 if missed else 0


# ---- the sheet

class Canvas:
    """A plain grey picture to put others on."""

    def __init__(self, width: int, height: int):
        self.width, self.height, self.image = width, height, bytearray(bytes(PAPER) * (width * height))

    def dot(self, x: int, y: int, colour: tuple, size: int = 1) -> None:
        for line in range(max(y, 0), min(y + size, self.height)):
            across = min(x + size, self.width) - x
            self.image[(line * self.width + x) * 3:(line * self.width + x + across) * 3] = bytes(colour) * across

    def put(self, rows: list, palette: list, x: int, y: int, scale: int = 1) -> None:
        for dy, row in enumerate(rows):
            for dx, entry in enumerate(row):
                if entry:
                    self.dot(x + dx * scale, y + dy * scale, palette[entry], scale)

    def text(self, words: str, x: int, y: int, scale: int = 2) -> None:
        for n, sign in enumerate(words.upper()):
            for dx, column in enumerate(LETTERS.get(sign, bytes(5))):
                for dy in range(7):
                    if column >> dy & 1:
                        self.dot(x + (n * 6 + dx) * scale, y + dy * scale, INK, scale)

    def png(self) -> bytes:
        return map_table.png(self.width, self.height, bytes(self.image))


def text_width(words: str, scale: int = 2) -> int:
    return len(words) * 6 * scale


def kind_of(picture: Picture) -> str:
    for kind, (width, height) in FRAME.items():
        if picture.height == height and picture.width in [n * width for n in FRAMES[kind]]:
            return kind
    raise No(f"{picture.path}: {picture.width}x{picture.height} is the size of neither a battle picture (64x64) nor a map figure (16x32, 48x32, 144x32)")


def grouped(files: list, beside: list, root: Path) -> list:
    """[(name, battle picture or None, map figures)] in the order of the sheet."""
    made = []
    for file in files:
        picture = opened(file)
        if kind_of(picture) == "battle":
            made.append([file.stem, picture, []])
        elif made and made[-1][1] and not made[-1][2]:
            made[-1][2].append(picture)
        else:
            made.append([file.stem, None, [picture]])
    for person in made:
        if person[1] and not person[2] and person[0].endswith("-battle"):
            figure = person[1].path.with_name(person[0].removesuffix("-battle") + "-map.png")
            if figure.exists():
                person[2].append(opened(figure))
                if kind_of(person[2][0]) != "map":
                    raise No(f"{figure} is no map figure")
    known = {name: (battle, figures) for name, battle, figures in PEOPLE}
    for name in beside:
        wanted = name.lower().replace(" ", "-").replace("_", "-")
        if wanted not in known:
            raise No(f"'{name}' is none of the game's people here: {', '.join(known)}")
        battle, figures = known[wanted]
        made.append([wanted, opened(root / battle), [opened(root / figure) for figure in figures]])
    return made


def sheet(out: Path, files: list, beside: list, root: Path) -> int:
    people = grouped(files, beside, root)
    writable(out, root, [picture.path for _, battle, figures in people for picture in [battle, *figures] if picture])
    placed, x = [], GAP
    feet = GAP + FRAME["battle"][1] * LARGE  # the first row below every foot
    for name, battle, figures in people:
        start = x
        for picture, kind in [(battle, "battle")] * bool(battle) + [(figure, "map") for figure in figures]:
            rows = picture.frame(0, FRAME[kind][0])
            for scale in (1, LARGE):
                placed.append((rows, picture.palette, x, feet - (lowest(rows) + 1) * scale, scale))
                x += FRAME[kind][0] * scale + GAP
        placed.append((name, start))
        x = max(x, start + text_width(name)) + 2 * GAP
    canvas = Canvas(x, feet + GAP + 7 * 2 + GAP)
    for item in placed:
        if len(item) == 2:
            canvas.text(item[0], item[1], feet + GAP)
        else:
            canvas.put(*item)
    write(out, canvas.png())
    print(f"{out}: {canvas.width}x{canvas.height} pixels, at 1x and {LARGE}x, left to right: "
          + ", ".join(name + ("" if figures else " (no map figure)") for name, _, figures in people))
    return 0


def box(text: str) -> tuple:
    try:
        x, y, width, height = (int(part) for part in text.split(","))
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{text}' is not X,Y,W,H") from None
    return x, y, width, height


class Parser(argparse.ArgumentParser):
    """A wrong command line ends with 3: argparse's own 2 means a wrong format here."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        self.exit(3, f"{self.prog}: error: {message}\n")


def main(arguments: list[str] | None = None, root: Path = REPO) -> int:
    parser = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    does = parser.add_subparsers(dest="does", required=True)
    one = does.add_parser("measure", help="measure the game's own pictures")
    one.add_argument("--check", action="store_true", help="write nothing; end with 1 when the table no longer fits")
    one.add_argument("--out", type=Path, metavar="FILE.csv", help=f"another file than {MEASURES}")
    one = does.add_parser("score", help="hold one picture against the game's")
    one.add_argument("file", type=Path, metavar="FILE")
    one.add_argument("--kind", choices=tuple(FRAME), required=True)
    one.add_argument("--head", type=box, metavar="X,Y,W,H")
    one.add_argument("--eyes", type=box, metavar="X,Y,W,H")
    one = does.add_parser("sheet", help="draw pictures beside the game's")
    one.add_argument("out", type=Path, metavar="OUT.png")
    one.add_argument("files", type=Path, nargs="+", metavar="FILE")
    one.add_argument("--beside", nargs="+", default=[], metavar="NAME")
    a = parser.parse_args(arguments)
    try:
        if a.does == "measure":
            return measure(root, a.out, a.check)
        if a.does == "score":
            return score(a.file, a.kind, a.head, a.eyes, root)
        return sheet(a.out, a.files, a.beside, root)
    except No as why:
        print(f"refused: {why}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
