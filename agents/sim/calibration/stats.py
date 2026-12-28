"""Win rates and how sure they are. Everything is in percent."""
from math import sqrt

Z = 1.959963984540054  # 95%

BELOW, WITHIN, ABOVE, UNSURE, UNMEASURED = "below", "within", "above", "too few fights to say", "not measured"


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


def difference(wins: int, fights: int, new_wins: int, new_fights: int) -> tuple[float, float, float]:
    """(new - old in points, and its 95% interval: Newcombe's, from the two Wilson intervals)."""
    old, new = rate(wins, fights), rate(new_wins, new_fights)
    (l1, u1), (l2, u2) = wilson(wins, fights), wilson(new_wins, new_fights)
    change = new - old
    return change, change - sqrt((new - l2) ** 2 + (u1 - old) ** 2), change + sqrt((u2 - new) ** 2 + (old - l1) ** 2)
