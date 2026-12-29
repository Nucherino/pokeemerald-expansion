"""The moves the players' own Pokémon used, counted from the talk of their sessions: what a player watches most.
    python3 agents/players/moves.py TAG          (the round's tag must be given; its runs, with their sessions, must be in agents/runs)
Writes agents/results/moves_TAG.md: every move with how often it was used and in how many games, most used first.
For the animation team: a move seen two thousand times is worth more work than one seen twice."""
import collections, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
USED = re.compile(r'"(?!The (?:wild|opposing) )[^"]*? used ([A-Z][A-Za-z\'\- ]+)!"')  # ours: no "The wild", no "The opposing"
ITEM = re.compile(r"(Potion|Restore|Revive|Heal|Ether|Elixir|Soda Pop|Lemonade|Fresh Water|Moomoo Milk|Berry|Antidote|Awakening|Powder|Root|Flute)$")


def main() -> None:
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    tag = sys.argv[1]  # 'r4?' reads a round with several start lines as one
    times, games = collections.Counter(), collections.defaultdict(set)
    for folder in sorted((ROOT / "agents" / "runs").glob(f"*-{tag}.sessions")):
        for log in folder.glob("session-*.json"):
            for line in log.read_text().splitlines():
                if '"tool_result"' not in line or " used " not in line:
                    continue
                for part in json.loads(line).get("message", {}).get("content", []):
                    if part.get("type") == "tool_result":
                        for move in USED.findall(part["content"]):
                            if ITEM.search(move):  # "Aaa used Full Restore!" is the trainer, not a move
                                continue
                            times[move] += 1
                            games[move].add(folder.name)
    lines = [f"# The moves the players used ({tag.rstrip('?*')})", "", f"{sum(times.values())} uses of {len(times)} moves in {len({g for s in games.values() for g in s})} games,"
             " counted from the battle text the players were shown. Made by `agents/players/moves.py`.", "", "| move | uses | games |", "|---|---|---|"]
    lines += [f"| {move} | {n} | {len(games[move])} |" for move, n in times.most_common()]
    (ROOT / "agents" / "results" / f"moves_{tag.rstrip('?*')}.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:36]))


if __name__ == "__main__":
    main()
