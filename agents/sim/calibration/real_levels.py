"""How often real players meet each cell: python3 agents/sim/calibration/real_levels.py [--tag r5b] [--out DIR]

From a round's first tries (agents/results/real_teams_TAG.csv, with the boss's highest level from bosses_TAG.csv):
- the level step: the median level of the Pokémon that could fight, against the boss's highest; a half rounds up;
- the advice, at the eight Gyms: "none" holds none of the mentor's Pokémon; "full" holds all there is room for, each
  with its advised TM; "partial" is between. (An advised TM taught to another Pokémon is not measured, and away from
  the Gyms the advice carried from the last Gym is not either.)

Writes REAL_LEVELS.md and real_levels.csv in --out (default agents/results/calibration_r5t).
"""
import argparse
import csv
import re
import statistics
import sys
from collections import Counter
from math import floor
from pathlib import Path

import data
import matchup
import targets
import writing

sys.path.insert(0, str(data.HERE.parent))
from levels_from_games import sim_name  # noqa: E402


def read(tag: str, rules: targets.Targets, matchups: dict) -> list[dict]:
    """A dict for each game and boss of the owner's tables."""
    aces = {}
    with open(data.RESULTS / f"bosses_{tag}.csv", newline="") as file:
        for row in csv.DictReader(file):
            if row["try"] == "1":
                aces[row["run"], sim_name(row["boss"])] = int(row["boss_ace"])
    out = []
    with open(data.RESULTS / f"real_teams_{tag}.csv", newline="") as file:
        for row in csv.DictReader(file):
            ace = aces.get((row["run"], row["boss"]))
            if row["boss"] not in data.STORY or ace is None:
                continue
            levels = [int(re.search(r" L(\d+)", mon)[1]) for mon, slot in zip(row["team"].split("; "), row["slots"].split())
                      if int(slot.split("/")[6]) > 0]  # percent of HP: a fainted one could not fight
            delta = floor(statistics.median(levels) - ace + 0.5)
            held, listed, tms = int(row["advised"]), int(row["advised_of"]), int(row["advised_tm"])
            advice = ""
            if row["boss"] in data.GYMS and listed:
                advice = "none" if not held else "full" if held >= min(listed, int(row["size"])) and tms >= held else "partial"
            out.append({"boss": row["boss"], "type": row["type"], "matchup": matchups[row["boss"], row["type"]][0],
                        "level": rules.level_of(delta), "delta": delta, "advice": advice, "size": int(row["size"]), "advised": held, "advised_of": listed,
                        "advised_tm": tms, "won": int(row["won"])})
    return out


def share(count: int, total: int) -> str:
    return f"{100 * count / total:.0f}%" if total else "–"


def words(games: list, tag: str, rules: targets.Targets) -> str:
    steps = [*rules.steps, "over", "far_below"]
    titles = [rules.labels[s] for s in steps]
    out = [f"# How often real players meet each cell: round {tag}", "",
           f"{len(games):,} first tries. Level: the median of the Pokémon that could fight against the boss's highest (a half rounds "
           "up). Only the first three steps have bands.", "", "## Level step, by boss", ""]
    rows = []
    for boss in (*data.STORY, ""):
        own = [g for g in games if g["boss"] == boss or not boss]
        count = Counter(g["level"] for g in own)
        rows.append([data.label(boss) if boss else "All bosses", len(own), *(share(count[s], len(own)) for s in steps),
                     f"{statistics.median(g['delta'] for g in own):+g}" if own else "–"])
    out += writing.table(["boss", "games", *titles, "median"], rows)

    out += ["", "## Mentor's Pokémon held, at the Gyms", "",
            "\"of\" is how many the mentor names for that type and Gym, on average; the columns count how many of them the team had.", ""]
    rows = []
    for boss in (*data.GYMS, ""):
        own = [g for g in games if g["boss"] in ((boss,) if boss else data.GYMS) and g["advised_of"]]
        if not own:
            continue
        count = Counter(min(g["advised"], 3) for g in own)
        rows.append([data.label(boss) if boss else "All Gyms", len(own), f"{statistics.mean(g['advised_of'] for g in own):.1f}",
                     *(share(count[n], len(own)) for n in range(4)), share(sum(g["advised_tm"] > 0 for g in own), len(own))])
    out += writing.table(["Gym", "games", "of", "0", "1", "2", "3 or more", "with an advised TM"], rows)

    advised = [g for g in games if g["advice"]]
    every = [g for g in advised if g["advised"] >= min(g["advised_of"], g["size"])]
    out += ["", f"By Pokémon alone, {share(len(every), len(advised))} of those teams held every one there was room for; with each "
            f"one's TM, {share(sum(g['advice'] == 'full' for g in advised), len(advised))} did. The rest of those with any are \"partial\" below."]
    out += ["", "## The 27 cells, at the Gyms", "",
            f"Share of the {len(advised):,} first tries at a Gym that stood in each cell (all 27 and the steps without a band add to 100%), "
            "with the tries won there.", ""]
    rows = []
    for group in targets.MATCHUPS:
        for advice in targets.ADVICE:
            row = [f"{group} · {advice}"]
            for step in steps:
                own = [g for g in advised if (g["matchup"], g["advice"], g["level"]) == (group, advice, step)]
                row.append(f"{share(len(own), len(advised))} ({sum(g['won'] for g in own)}/{len(own)})" if own else "0%")
            rows.append(row)
    out += writing.table(["matchup · advice", *titles], rows)
    return "\n".join(out) + "\n"


def main(argv: list | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag", default="r5b")
    parser.add_argument("--out", default=str(data.RESULTS / "calibration_r5t"))
    args = parser.parse_args(argv)
    rules = targets.load()
    games = read(args.tag, rules, matchup.from_baseline())
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "REAL_LEVELS.md").write_text(words(games, args.tag, rules))
    with open(out / "real_levels.csv", "w", newline="") as file:
        columns = ("boss", "type", "matchup", "advice", "level", "delta", "advised", "advised_of", "advised_tm")
        tally = Counter(tuple(g[c] for c in columns) for g in games)
        won = Counter(tuple(g[c] for c in columns) for g in games if g["won"])
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow((*columns, "games", "won"))
        writer.writerows((*key, n, won[key]) for key, n in sorted(tally.items()))
    print(f"{len(games):,} first tries -> {out}")


if __name__ == "__main__":
    main()
