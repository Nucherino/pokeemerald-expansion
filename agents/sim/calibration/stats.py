"""Win rates and how sure they are. Everything is in percent."""
from math import sqrt

Z = 1.959963984540054  # 95%

BELOW, WITHIN, ABOVE, UNSURE, UNMEASURED = "below", "within", "above", "too few fights to say", "not measured"
# what a change did to a cell (levers.py says when each is given)
INTO, TOWARD, AWAY, PAST, INSIDE = "into the band", "toward it", "away from it", "past it", "moved inside the band"
UP, DOWN, UNTOLD = "up", "down", "no change that can be told"
FEW, ONE_SIDE, INCOMPLETE = "too few fights", "not fought on both sides", "incomplete"
JUDGED = (INTO, TOWARD, AWAY, PAST, INSIDE, UP, DOWN, UNTOLD)  # the change was looked at


def rate(wins: int, fights: int) -> float | None:
    return 100 * wins / fights if fights else None


def wilson(wins: float, fights: int) -> tuple[float, float]:
    """The Wilson 95% score interval of a win rate. No fights: anything."""
    if not fights:
        return 0.0, 100.0
    if not 0 <= wins <= fights:
        raise ValueError(f"{wins} wins of {fights} fights")
    p, zz = wins / fights, Z * Z / fights
    middle = (p + zz / 2) / (1 + zz)
    half = Z * sqrt(p * (1 - p) / fights + zz / (4 * fights)) / (1 + zz)
    # At 0 and at all wins the edge is exact; the arithmetic is not.
    return (0.0 if wins == 0 else 100 * (middle - half)), (100.0 if wins == fights else 100 * (middle + half))


def status(low: float, high: float, band) -> str:
    """An interval against a band [from, to], both ends inside the band."""
    if high < band[0]:
        return BELOW
    if low > band[1]:
        return ABOVE
    if band[0] <= low and high <= band[1]:
        return WITHIN
    return UNSURE


def distance(value: float, band) -> float:
    """Points from the band to a rate: negative below it, positive above, 0 inside."""
    return value - band[0] if value < band[0] else value - band[1] if value > band[1] else 0.0


def paired(only_old: int, only_new: int, pairs: int) -> tuple[float, float, float]:
    """(new - old in points, and its 95% interval) where the same teams and dice were fought both times. Only the pairs
    that differ move it: won only before, won only after. The interval is Tango's score interval for a difference of
    paired proportions (1998): the differences whose score test does not reject at 95%. No pairs: anything."""
    if not pairs:
        return 0.0, -100.0, 100.0
    if min(only_old, only_new) < 0 or only_old + only_new > pairs:
        raise ValueError(f"{only_old} and {only_new} of {pairs} pairs differ")
    found = (only_new - only_old) / pairs

    def score(d: float) -> float:  # how far the pairs are from a true difference of d, in standard errors
        a, b, c = 2 * pairs, -only_new - only_old + (2 * pairs - only_new + only_old) * d, -only_old * d * (1 - d)
        share = (sqrt(max(b * b - 4 * a * c, 0.0)) - b) / (2 * a)  # the likeliest share of "won only before" under d
        variance = pairs * (2 * share + d * (1 - d))
        over = only_new - only_old - pairs * d
        return over / sqrt(variance) if variance > 1e-12 else 0.0 if abs(over) < 1e-9 else over * 1e12

    def edge(far: float) -> float:  # the difference between `found` and `far` where the score reaches the line
        near = found
        for _ in range(60):
            middle = (near + far) / 2
            near, far = (middle, far) if abs(score(middle)) <= Z else (near, middle)
        return near

    return 100 * found, 100 * (-1.0 if only_old == pairs else edge(-1.0)), 100 * (1.0 if only_new == pairs else edge(1.0))


def difference(wins: int, fights: int, new_wins: int, new_fights: int) -> tuple[float, float, float]:
    """(new - old in points, and its 95% interval: Newcombe's, from the two Wilson intervals)."""
    old, new = rate(wins, fights), rate(new_wins, new_fights)
    (l1, u1), (l2, u2) = wilson(wins, fights), wilson(new_wins, new_fights)
    change = new - old
    return change, change - sqrt((new - l2) ** 2 + (u1 - old) ** 2), change + sqrt((u2 - new) ** 2 + (old - l1) ** 2)
