# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Sheets of what the agents saw, to look through for faults no text shows: uv run agents/players/album.py [RUN ...]

Every playthrough keeps a picture of each thing it sees for the first time (agents/runs/NAME/album/, see Game.snap in
play_tools.py). This puts them on numbered sheets of 20, each thing once however many runs saw it, by kind: places,
battles, evolutions and Pokédex pages, menus and shops, text boxes. No names: every run.

  uv run agents/players/album.py water-average-0-sonnet3         the sheets of one run
  uv run agents/players/album.py --kinds map,boss --new         only these kinds, and only what no earlier sheet showed
Sheets go to agents/results/album/, with index.csv: sheet, number, run, picture, place, play time, label.
Keys: map: boss: front: back: evolve: dex: menu: screen: shop: text: levelup.
"""

import argparse
import csv
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw

REPO = Path(__file__).resolve().parents[2]
RUNS = REPO / "agents" / "runs"
OUT = REPO / "agents" / "results" / "album"
DONE = REPO / "agents" / "results" / "album_done.txt"  # every key a sheet has shown, for --new
KINDS = ["map", "boss", "front", "back", "evolve", "dex", "screen", "menu", "shop", "levelup", "text"]
COLUMNS, ROWS, WIDTH, HEIGHT, LABEL = 5, 4, 240, 160, 26


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("runs", nargs="*")
    parser.add_argument("--kinds", default=",".join(KINDS), help="which kinds, in this order")
    parser.add_argument("--new", action="store_true", help="leave out what an earlier sheet showed, and remember these")
    args = parser.parse_args()
    known = set(DONE.read_text().split("\n")) if args.new and DONE.exists() else set()
    found: dict[str, tuple[str, dict]] = {}
    for name in args.runs or sorted(p.parent.parent.name for p in RUNS.glob("*/album/album.csv")):
        for row in csv.DictReader(open(RUNS / name / "album" / "album.csv")):
            if row["key"] not in known:
                found.setdefault(row["key"], (name, row))
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.png"):
        old.unlink()
    index, shown = [], set()
    for kind in args.kinds.split(","):
        cells = []
        for key, (run, row) in found.items():
            if key.split(":")[0] == kind and (run, row["picture"]) not in shown:  # (a battle's picture has several keys)
                shown.add((run, row["picture"]))
                cells.append((run, row))
        for start in range(0, len(cells), COLUMNS * ROWS):
            part = cells[start:start + COLUMNS * ROWS]
            sheet = Image.new("RGB", (COLUMNS * (WIDTH + 6), -(-len(part) // COLUMNS) * (HEIGHT + LABEL + 4)), "white")
            draw, name = ImageDraw.Draw(sheet), f"{kind}-{start // (COLUMNS * ROWS) + 1:02d}.png"
            for i, (run, row) in enumerate(part):
                x, y = i % COLUMNS * (WIDTH + 6), i // COLUMNS * (HEIGHT + LABEL + 4)
                try:
                    with Image.open(RUNS / run / "album" / row["picture"]) as picture:
                        sheet.paste(picture.convert("RGB"), (x, y))
                except OSError:
                    draw.text((x + 4, y + 4), "(picture missing)", fill="red")
                label = f"{i + 1}. {row['label'] if kind != 'text' else row['map']}"
                draw.multiline_text((x + 2, y + HEIGHT + 1), "\n".join(textwrap.wrap(label.encode("latin-1", "replace").decode("latin-1"), 40)[:2]), fill="black", spacing=1)
                index.append([name, i + 1, run, row["picture"], row["map"], f"{int(row['playtime']) // 3600}:{int(row['playtime']) % 3600 // 60:02d}", row["label"]])
            sheet.save(OUT / name)
    with open(OUT / "index.csv", "w", newline="") as file:
        csv.writer(file).writerows([["sheet", "number", "run", "picture", "map", "played", "label"], *index])
    if args.new:
        with open(DONE, "a") as file:
            file.write("".join(key + "\n" for key in found if key.split(":")[0] in args.kinds.split(",")))
    print(f"{len(index)} pictures on {len(list(OUT.glob('*.png')))} sheets in {OUT.relative_to(REPO)}")


if __name__ == "__main__":
    main()
