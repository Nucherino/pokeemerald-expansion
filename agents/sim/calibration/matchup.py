"""Strong, neutral or weak for each boss and type: python3 agents/sim/calibration/matchup.py

The rule of targets.json, read from the owner's baseline grid (50 fights a cell): a type 10 points or more above that
boss's rate over all types is strong, 10 or more below is weak, the rest is neutral. A cell is unsure where its own
Wilson 95% interval reaches to both sides of one of the two lines: fifty other fights could class it differently. The
rate over all types (900 fights) is taken as the line it is. classify() reads any grid, so later fights can re-read it.
"""
from collections import Counter

import data
import stats
import targets


def classify(rate: float, fights: int, over_all: float, points: int) -> tuple[str, bool]:
    """(matchup, unsure)."""
    strong_from, weak_to = over_all + points, over_all - points
    low, high = stats.wilson(rate * fights / 100, fights)
    kind = "strong" if rate >= strong_from else "weak" if rate <= weak_to else "neutral"
    return kind, low < strong_from <= high or low <= weak_to < high


def from_baseline(fights: int | None = None) -> dict:
    """{(boss, type): (matchup, unsure)} of every cell of the owner's grid."""
    rules = targets.load()
    fights = fights or rules.sample_sizes["historical"]
    cells, over_types, _ = data.read_grid()
    return {(boss, t): classify(rate, fights, over_types[boss], rules.points) for (boss, t), rate in cells.items()}


def main() -> None:
    classes = from_baseline()
    print("boss                " + " ".join(f"{t[:4]:>5}" for t in data.TYPES))
    for boss in data.STORY:
        print(f"{data.label(boss):20}" + " ".join(f"{classes[boss, t][0][:1].upper() + ('?' if classes[boss, t][1] else ''):>5}"
                                                  for t in data.TYPES))
    count, unsure = Counter(k for k, _ in classes.values()), Counter(k for k, u in classes.values() if u)
    print(f"\n{len(classes)} cells (S strong, N neutral, W weak; ? unsure)")
    for kind in targets.MATCHUPS:
        print(f"{kind:8}{count[kind]:4}, of which unsure {unsure[kind]}")


if __name__ == "__main__":
    main()
