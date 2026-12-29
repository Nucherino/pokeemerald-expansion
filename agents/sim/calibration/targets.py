"""The owner's bands (targets.json): a win-rate band for a matchup, an advice and a level against the ace."""
import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
MATCHUPS = ("strong", "neutral", "weak")
ADVICE = ("full", "partial", "none")


@dataclass(frozen=True)
class Targets:
    given: str
    steps: tuple  # the level steps that have bands, at the ace first
    labels: dict  # step -> words, the exploratory ones too
    deltas: dict  # step -> (lowest, highest) level from the ace
    bands: dict
    one_band: dict  # the bosses judged by one advice's band whatever the team's advice: {boss: advice}
    points: int  # the matchup rule
    sample_sizes: dict

    def level_of(self, delta: int) -> str:
        for step, (low, high) in self.deltas.items():
            if low <= delta <= high:
                return step
        raise ValueError(f"no level step in targets.json holds delta {delta}")

    def band(self, matchup: str, advice: str, level: str, boss: str = "") -> tuple | None:
        """None where the owner gave no band: levels as arrived, above the ace, as played, all types together.
        A rival or Wally fight, and every boss from Flannery on, has one band, the partial advice's, for every advice
        (`one_band`): the advice does not move those fights as far as three bands ask. Roxanne, Brawly and Wattson keep
        the three, and so does "all bosses" together."""
        if advice in ADVICE:
            advice = self.one_band.get(boss, advice)
        band = self.bands.get(level, {}).get(matchup, {}).get(advice)
        return tuple(band) if band else None

    def extreme(self, band) -> bool:
        """The corners the owner meant to be extreme: nearly always won, or nearly never."""
        return band is not None and (band[0] >= 95 or band[1] <= 10)


@lru_cache
def load(path: Path = HERE / "targets.json") -> Targets:
    given = json.loads(Path(path).read_text())
    every = {**given["level_categories"], **given["exploratory_level_categories"]}
    return Targets(
        given=given["given"],
        steps=tuple(given["level_categories"]),
        labels={**{k: v["label"] for k, v in every.items()}, "arrived": "As players arrived"},
        deltas={k: tuple(v["delta"]) for k, v in every.items()},
        bands=given["bands"],
        one_band={boss: given["one_band"]["advice"] for group in given.get("one_band", {}).get("groups", ())
                  for boss in group["bosses"]},
        points=given["matchup_rule"]["points"],
        sample_sizes=given["sample_sizes"],
    )
