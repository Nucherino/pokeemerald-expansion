#!/usr/bin/env python3
"""Which lines around a scene are still Emerald's own. It only reads.

    python3 agents/teams/base_lines.py MAP [MAP ...] [--words WORD ...] [--base DIR]

MAP is a folder of app/data/maps, such as SootopolisCity: name every map of the scene. For each it prints every text
of the map's scripts, and every text those scripts name that is written elsewhere.

--words prints the texts of the match calls and the shared scripts (app/data/text, app/data/scripts,
app/data/event_scripts.s) that hold one of the words: a colour, a name, a place. Nothing ties a phone call to a map,
so this is how a scene's calls are found. A part of a word counts, and capitals do not matter.

--base DIR is a folder with the base project at the release the hack is frozen on (app/README.md names it), so that
DIR/data/maps is there. A text whose label and words are the same there is Emerald's, every other is the hack's. Only
the words count: a text that was only wrapped anew is still Emerald's. Without --base every text is printed and none
is marked. That folder is downloaded material: it never goes into this repository.

Not listed: what the C code says (the bosses', the mentors' and the `typeline` lines), which is written in
app/dev_scripts/. A | in a printed text is a new box.
"""
import argparse
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MAPS = "data/maps/*/scripts.inc"
SHARED = ("data/text/*.inc", "data/scripts/*.inc", "data/event_scripts.s")
LABEL = re.compile(r"([A-Za-z_]\w*)::?\s*(?:@.*)?$")
STRING = re.compile(r'\.(?:string|braille)\s+"((?:[^"\\]|\\.)*)"')


def read(path: Path) -> tuple[dict[str, tuple[int, str]], str]:
    """The texts of one file, {label: (line of the label, what it says)}, and the rest of the file without comments."""
    texts, code, label, at = {}, [], None, 0
    for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        line = line.strip()
        if found := LABEL.match(line):
            label, at = found[1], number
        elif (found := STRING.match(line)) and label:
            start, said = texts.get(label, (at, ""))
            texts[label] = start, said + found[1]
        else:
            code.append(line.split("@")[0])
    return texts, "\n".join(code)


def index(game: Path, patterns: tuple[str, ...]) -> dict[str, tuple[str, int, str]]:
    """{label: (file, line, words with | between boxes)} of the files under game that match."""
    out = {}
    for pattern in patterns:
        for path in sorted(game.glob(pattern)):
            for label, (line, said) in read(path)[0].items():
                said = said.replace("\\p", " | ").replace("\\n", " ").replace("\\l", " ").replace("$", " ")
                out[label] = path.relative_to(game).as_posix(), line, " ".join(said.split())
    return out


def words_only(said: str) -> str:
    return " ".join(said.replace("|", " ").split())


def section(title: str, labels: list[str], ours: dict, base: dict | None) -> None:
    print(f"\n== {title}")
    emerald = 0
    for label in labels:
        path, line, said = ours[label]
        same = base is not None and label in base and words_only(base[label][2]) == words_only(said)
        emerald += same
        mark = "" if base is None else "Emerald's " if same else "the hack's "
        print(f"{mark:11}app/{path}:{line}  {label}\n    {said}")
    split = "" if base is None else f": {emerald} Emerald's, {len(labels) - emerald} the hack's"
    print(f"-- {len(labels)} texts{split}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("maps", nargs="*", metavar="MAP", help="a folder of app/data/maps")
    parser.add_argument("--words", nargs="+", default=[], metavar="WORD", help="search the match calls and shared scripts")
    parser.add_argument("--base", type=Path, metavar="DIR", help="the base project, with data/maps in it")
    args = parser.parse_args()
    game = REPO / "app"
    if not args.maps and not args.words:
        parser.error("name a MAP, or --words WORD")
    for name in args.maps:
        if not (game / "data/maps" / name / "scripts.inc").is_file():
            parser.error(f"no app/data/maps/{name}/scripts.inc")
    if args.base and not (args.base / "data/maps").is_dir():
        parser.error(f"no data/maps in {args.base}: every line would read as the hack's")
    ours = index(game, (MAPS, *SHARED))
    base = index(args.base, (MAPS, *SHARED)) if args.base else None
    if base is None:
        print("No --base, so Emerald's lines cannot be told from the hack's: every text is listed.")
    for name in args.maps:
        own, code = read(game / "data/maps" / name / "scripts.inc")
        section(f"{name}: the texts of its scripts", list(own), ours, base)
        if args.base and not (args.base / "data/maps" / name / "scripts.inc").is_file():
            print(f"-- the base project has no map {name}: it is a new map of the hack")
        named = [label for label in dict.fromkeys(re.findall(r"\b[A-Za-z_]\w*", code)) if label in ours and label not in own]
        if named:
            section(f"{name}: named by its scripts, written elsewhere", named, ours, base)
        if from_c := dict.fromkeys(re.findall(r"\btypeline\s+(LINE_\w+)", code)):
            print(f"-- also says the hack's {', '.join(from_c)} (app/dev_scripts/monotype_boss_text.py, STORY)")
    if args.words:
        shared = {label for pattern in SHARED for path in game.glob(pattern) for label in read(path)[0]}
        found = [label for label in ours
                 if label in shared and any(word.lower() in words_only(ours[label][2]).lower() for word in args.words)]
        section(f"match calls and shared scripts with: {', '.join(args.words)}", found, ours, base)


if __name__ == "__main__":
    main()
