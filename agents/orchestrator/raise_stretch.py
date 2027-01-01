#!/usr/bin/env python3
"""Raises the trainers of one stretch of the road by a number of levels.

    python3 agents/orchestrator/raise_stretch.py BOSS --leader LEVEL --add N [--also NAME ...] [--write]

BOSS     the Leader that ends the stretch: ROXANNE_1 to JUAN_1, or SIDNEY for the road to the League. The trainers are
         those level_curve.py counts in that stretch, and BOSS.
--leader the highest level of BOSS's team now. When the file says another, nothing is done, so a second run does nothing.
--add    the levels each Pokemon of those trainers gains, a Leader's swap pairs and spares included.
--also   trainers that are left out otherwise: rematches, the grunts at the legendary spots, and the trainers in no
         stretch (the rest of the League, the Trick House from its second round on, Gabby and Ty, among others). Name
         them in the same run: afterwards --leader is no longer the old level.
--write  changes app/src/data/trainers.party, its `Level:` lines only. Without it the script only prints.

The rival's and Wally's Pokemon are built in play from app/src/monotype/data/rivals.h and are never raised here. The
level shifts by the player's type (bosses.h) are added in play and are not looked at. It starts nothing. A real use is a
balance change and needs the owner's own yes.
"""
import argparse
import re
import sys
import textwrap
from pathlib import Path

import level_curve
from digest import No

SETUP = "app/src/battle_setup.c"
SPOTS = "GRUNT_SPOT_"  # the grunts at the legendary spots, placed away from their stretch
BUILT = ("BRENDAN_", "MAY_", "WALLY_")  # their entries in trainers.party are not what is fought
LEVEL = re.compile(r"^Level: *(\d+)", re.M)
FOUGHT = re.compile(r"^\s*(?:trainerbattle(?!_rematch)\w*|multi_2_vs_\d)\s+([^@\n]*)", re.M)  # as level_curve.py reads


def rematches(root: Path) -> dict:
    """For each first fight of gRematchTable, the ids of its later parties."""
    rows = [re.findall(r"\bTRAINER_(\w+)", row)
            for row in re.findall(r"=\s*REMATCH\(([^)]*)\)", level_curve.read(root, SETUP))]
    if not rows:
        raise No(f"{SETUP} does not hold what this script reads there: = REMATCH(...)")
    return {ids[0]: [n for n in dict.fromkeys(ids[1:]) if n != ids[0]] for ids in rows}


def fought(root: Path) -> list:
    """The ids of the trainers a map's script or a common script starts a battle with."""
    files = [*sorted((root / "app/data/maps").glob("*/scripts.inc")), *sorted((root / "app/data/scripts").glob("*.inc"))]
    lines = [line for file in files for line in FOUGHT.findall(level_curve.read(root, file.relative_to(root).as_posix()))]
    return list(dict.fromkeys(name for line in lines for name in re.findall(r"\bTRAINER_(\w+)", line)))


def choose(root: Path, boss: str, also: list) -> tuple:
    """The trainers to raise, in the stretch's order with BOSS and the named ones last, and what is left out and why."""
    index = [s["boss"] for s in level_curve.STRETCHES].index(boss)
    game = level_curve.Game(root)
    stretches = level_curve.trainers_of(game)
    stretch = [name for name, _, _ in stretches[index] if " " not in name] + [boss]  # "rival 2", "wally 1" are no ids
    counted = {name for rows in stretches for name, _, _ in rows} | {s["boss"] for s in level_curve.STRETCHES}
    later = rematches(root)
    again = {name for ids in later.values() for name in ids}
    chosen = [n for n in stretch if n not in again and not n.startswith(SPOTS)]
    left = {
        "rematches": [m for n in chosen for m in later.get(n, [])] + [n for n in stretch if n in again],
        "grunts at the legendary spots": [n for n in stretch if n.startswith(SPOTS)],
        "in no stretch of level_curve.py": [n for n in fought(root) if n in game.teams and n not in counted | again
                                            and not n.startswith(BUILT)],
    }
    chosen += [n for n in dict.fromkeys(also) if n not in chosen]
    left = {why: [n for n in dict.fromkeys(names) if n not in chosen] for why, names in left.items()}
    return chosen, left


def level_lines(text: str, chosen: list) -> dict:
    """For each chosen trainer the matches of its `Level: N` lines, at their places in the text. A Pokemon without such
    a line is level 100: its trainer has None in the list."""
    # comments keep their length, so that a place in this copy is the same place in the file
    bare = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\r\n]", "\0", m[0]), text, flags=re.S)
    heads = list(re.finditer(r"^=== TRAINER_(\w+) ===", bare, re.M))
    ends = [head.start() for head in heads[1:]] + [len(bare)]
    spans = {head[1]: (head.end(), end) for head, end in zip(heads, ends)}
    made = {}
    for name in chosen:
        if name not in spans:
            raise No(f"TRAINER_{name} is not in {level_curve.TRAINERS}")
        parts = [p for p in re.split(r"\n[ \t\r]*\n", bare[slice(*spans[name])]) if p.strip("\0 \t\r\n")]
        made[name] = list(LEVEL.finditer(bare, *spans[name]))
        if not all(LEVEL.search(mon) for mon in parts[1:]):  # the first part is the trainer's own lines
            made[name].append(None)
    return made


def raised(text: str, lines: dict, add: int) -> str:
    """The text with `add` on each of those numbers and every other character as it was."""
    parts, done = [], 0
    for match in sorted((m for found in lines.values() for m in found), key=lambda m: m.start()):
        parts += [text[done:match.start(1)], str(int(match[1]) + add)]
        done = match.end(1)
    return "".join(parts) + text[done:]


def fights(boss: str) -> str:
    """The rival's and Wally's fights of the stretch, numbered as level_curve.py numbers them."""
    stretch = next(s for s in level_curve.STRETCHES if s["boss"] == boss)
    found = [f"{whose} fight {fight + 1}" for who, whose in (("rival", "the rival's"), ("wally", "Wally's"))
             for fight, _ in stretch.get(who, [])]
    return ", ".join(found) or "none"


def main(arguments: list | None = None, root: Path = level_curve.REPO) -> int:
    def trainer(text: str) -> str:
        return text.upper().removeprefix("TRAINER_")

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("boss", type=trainer, metavar="BOSS", choices=[s["boss"] for s in level_curve.STRETCHES])
    parser.add_argument("--leader", type=int, required=True, metavar="LEVEL")
    parser.add_argument("--add", type=int, required=True, metavar="N")
    parser.add_argument("--also", type=trainer, nargs="+", action="extend", default=[], metavar="NAME")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(arguments)
    try:  # every refusal comes before the first line of output, and before the file is touched
        if not 1 <= args.add <= 99:
            raise No(f"--add is 1 to 99, not {args.add}")
        if built := [n for n in args.also if n.startswith(BUILT)]:
            raise No(f"{', '.join(built)}: built in play from {level_curve.RIVALS}, so not raised here")
        path = root / level_curve.TRAINERS
        try:
            text = path.read_bytes().decode("utf-8")  # as bytes: the line ends stay as they are
        except (OSError, ValueError) as why:
            raise No(f"{level_curve.TRAINERS} cannot be read: {why}") from None
        chosen, left = choose(root, args.boss, args.also)
        team = level_curve.parties(root).get(args.boss)
        if not team:
            raise No(f"TRAINER_{args.boss} has no party in {level_curve.TRAINERS}")
        top = max(level for _, level in team)
        if top != args.leader:
            raise No(f"{args.boss}'s highest level is {top} in the file, not {args.leader}: nothing is done. "
                     "Was the stretch raised already?")
        lines = level_lines(text, chosen)
        over = [f"{name} (level {max(100 if m is None else int(m[1]) for m in found)})"
                for name, found in lines.items() if any(m is None or int(m[1]) + args.add > 100 for m in found)]
        if over:
            raise No(f"{args.add} more levels put these above 100, so nothing is done: {', '.join(over)}")
    except No as why:
        print(why, file=sys.stderr)
        return 1
    print(f"The stretch to {args.boss}: {len(chosen)} trainers, each Pokemon {args.add} levels up "
          f"(the Leader's highest {top} -> {top + args.add}).")
    for name, found in lines.items():
        old = [int(m[1]) for m in found]
        print(f"  {name:28}{' '.join(map(str, old))}  ->  {' '.join(str(level + args.add) for level in old)}")
    if any(left.values()):
        print("\nLeft out, so not raised (--also NAME raises one):")
        for why, names in left.items():
            if names:
                print(textwrap.fill(f"{why}: {', '.join(names)}", 118, initial_indent="  ", subsequent_indent="    ",
                                    break_long_words=False, break_on_hyphens=False))
    print(f"\nNot raised: the rival and Wally, whose Pokemon are built from {level_curve.RIVALS} "
          f"(in this stretch: {fights(args.boss)}).")
    if not args.write:
        print(f"Nothing is written: --write changes {level_curve.TRAINERS}.")
        return 0
    path.write_bytes(raised(text, lines, args.add).encode("utf-8"))
    print(f"Written: {sum(map(len, lines.values()))} lines of {level_curve.TRAINERS}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
