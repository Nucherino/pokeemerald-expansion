#!/usr/bin/env python3
"""Who plays what in a fleet of 54 games: python3 agents/orchestrator/draw.py ROUND [--seed TEXT] [--out FILE]
                                         python3 agents/orchestrator/draw.py --check FILE

A fleet is every type with every starter: 18 x 3 games. Without a draw a game's temper follows from its type and its
starter (playthrough.py), so a starter only ever meets two tempers; every game travels as a flyer unless the round is
started with TRAVEL=mixed, and then travel follows from type and starter too, so a temper meets only one way of travel.
This draws them instead, balanced, from a seed:

- each of the six tempers nine times;
- each starter with each temper three times;
- each type with three different tempers;
- the two ways of travel 27 and 27 over the round, and four and five inside every temper.

The seed is the round's name unless --seed gives another: the same seed gives the same draw on any machine and any
version of Python (the numbers come from SHA-256, not from Python's own generator), another seed another draw. Nothing
makes a type's tempers differ from the round before; over many rounds no type keeps one.

It prints the draw, or writes it to FILE. --check reads a draw back and says what is not balanced in it (exit code 1).
Every game is of the `average` skill level: other levels are the owner's decision and nothing here draws them.

The launcher reads a draw with `playthrough.py --draw FILE` (`batch.sh DRAW=FILE`): each game then has the temper and
way of travel of its line, and a game the draw does not name is refused. An authorized job (`fleet.sh play`) names no
draw. This script starts nothing and costs nothing.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

TYPES = ("NORMAL FIGHTING FLYING POISON GROUND ROCK BUG GHOST STEEL FIRE WATER GRASS ELECTRIC PSYCHIC ICE DRAGON DARK FAIRY").split()
STARTERS = (0, 1, 2)
TEMPERS = ("explorer", "collector", "hurried", "story", "tinkerer", "loyal")  # playthrough.py's, in its order
TRAVEL = ("explorer", "flyer")
LEVEL = "average"
MOST_TRIES = 200_000  # shuffles of one starter's tempers; about 1,500 are needed for the third


class No(Exception):
    pass


class Dice:
    """Numbers from a seed, the same everywhere: SHA-256 of the seed and a counter."""

    def __init__(self, seed: str) -> None:
        self.seed, self.count = seed, 0

    def below(self, limit: int) -> int:
        while True:
            self.count += 1
            number = int.from_bytes(hashlib.sha256(f"{self.seed}:{self.count}".encode()).digest()[:8], "big")
            if number < (2 ** 64 // limit) * limit:  # no number is likelier than another
                return number % limit

    def shuffled(self, items) -> list:
        items = list(items)
        for last in range(len(items) - 1, 0, -1):
            other = self.below(last + 1)
            items[last], items[other] = items[other], items[last]
        return items


def draw(round_id: str, seed: str | None = None) -> dict:
    seed = round_id if seed is None else seed
    try:
        f"{round_id}{seed}".encode()
    except UnicodeError:
        raise No("the round's name and the seed are text that can be written down (UTF-8)") from None
    dice = Dice(seed)
    columns = []  # per starter: the temper of each type
    for _ in STARTERS:
        for _ in range(MOST_TRIES):
            column = dice.shuffled(TEMPERS * (len(TYPES) // len(TEMPERS)))
            if all(column[row] != earlier[row] for earlier in columns for row in range(len(TYPES))):
                break
        else:
            raise No(f"no balanced draw found in {MOST_TRIES} tries")
        columns.append(column)
    games = [{"type": kind, "starter": starter, "level": LEVEL, "temper": columns[starter][row]} for row, kind in enumerate(TYPES) for starter in STARTERS]
    more_explorers = dice.shuffled(TEMPERS)[:len(TEMPERS) // 2]  # three tempers walk five times of nine, three four times
    for temper in TEMPERS:
        mine = dice.shuffled([game for game in games if game["temper"] == temper])
        explorers = 5 if temper in more_explorers else 4
        for place, game in enumerate(mine):
            game["travel"] = TRAVEL[0] if place < explorers else TRAVEL[1]
    made = {"round": round_id, "seed": seed, "written_by": "agents/orchestrator/draw.py", "games": games}
    if wrong := faults(made):
        raise No("the draw is not balanced: " + "; ".join(wrong))  # never given out
    return made


def faults(made) -> list[str]:
    """What is not as the four rules say, in a draw this script wrote or anyone changed."""
    games = made.get("games") if isinstance(made, dict) else None
    if not isinstance(games, list) or not all(isinstance(game, dict) for game in games):
        return ["it has no list of games"]
    out = []
    known = [game for game in games if game.get("type") in TYPES and game.get("starter") in STARTERS and type(game.get("starter")) is int
             and game.get("temper") in TEMPERS and game.get("travel") in TRAVEL and game.get("level") == LEVEL]
    if len(known) != len(games):
        out.append(f"{len(games) - len(known)} games have a type, starter, level, temper or way of travel that is not one")
    pairs = [(game["type"], game["starter"]) for game in known]
    absent = [f"{kind}-{starter}" for kind in TYPES for starter in STARTERS if (kind, starter) not in pairs]
    if absent or len(pairs) != len(set(pairs)):
        out.append(f"not every type with every starter once: {len(absent)} absent ({', '.join(absent[:4])}{'...' if len(absent) > 4 else ''}), "
                   f"{len(pairs) - len(set(pairs))} twice")
    for temper in TEMPERS:
        mine = [game for game in known if game["temper"] == temper]
        if len(mine) != 9:
            out.append(f"the temper {temper} plays {len(mine)} games, not 9")
        for starter in STARTERS:
            with_starter = sum(game["starter"] == starter for game in mine)
            if with_starter != 3:
                out.append(f"the temper {temper} plays starter {starter} {with_starter} times, not 3")
        explorers = sum(game["travel"] == TRAVEL[0] for game in mine)
        if sorted((explorers, len(mine) - explorers)) != [4, 5]:
            out.append(f"the temper {temper} travels as {explorers} explorers and {len(mine) - explorers} flyers, not four and five")
    for kind in TYPES:
        tempers = [game["temper"] for game in known if game["type"] == kind]
        if len(set(tempers)) != 3 or len(tempers) != 3:
            out.append(f"{kind} is played by {', '.join(tempers) or 'nobody'}, not by three different tempers")
    explorers = sum(game["travel"] == TRAVEL[0] for game in known)
    if (explorers, len(known) - explorers) != (27, 27):
        out.append(f"{explorers} explorers and {len(known) - explorers} flyers, not 27 and 27")
    return out


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("round", nargs="?")
    parser.add_argument("--seed")
    parser.add_argument("--out")
    parser.add_argument("--check")
    a = parser.parse_args(arguments)
    try:
        if a.check:
            if a.round or a.seed or a.out:
                raise No("--check takes a file and nothing else")
            try:
                wrong = faults(json.loads(Path(a.check).read_text()))
            except (OSError, ValueError) as error:
                raise No(f"{a.check} cannot be read: {error}") from None
            for fault in wrong:
                print(fault)
            print(f"{a.check}: {len(wrong)} faults")
            return 1 if wrong else 0
        if not a.round:
            raise No("which round? (python3 agents/orchestrator/draw.py ROUND)")
        text = json.dumps(draw(a.round, a.seed), indent=1) + "\n"
        if a.out:
            Path(a.out).write_text(text)
            print(f"wrote {a.out}: 54 games, seed {(a.round if a.seed is None else a.seed)!r}")
        else:
            sys.stdout.write(text)
    except No as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
