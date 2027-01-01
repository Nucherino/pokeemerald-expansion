#!/usr/bin/env python3
"""Counts a round's interview answers: python3 agents/orchestrator/digest.py ROUND [--check]

Reads the answers stored with each game of the round (agents/saved_runs/GAME/interview.md, the games the round's
manifest lists: run aggregate.py first) and writes agents/results/rounds/ROUND/interviews.json: how many answers
there are by Badge, by type and by theme, and how many of each theme at each Badge. It prints the same in a few
lines. A lead reads this to know where the answers are, then reads those answers; it does not read them for anyone.

What it is not: it does not understand an answer. A theme is given by the words of the QUESTION (five themes, of
the questions as they were asked up to round 4; the interviewer's eight topics of today are sorted by team_digest.py),
a question can carry several themes or none, and both numbers are printed. An
answer counts as second-hand when it says, in a few known phrases, that the player did not see the fight itself;
that count is a floor. A line of interview.md that is not a question and an answer is counted as not read, never
dropped. The answers' number is compared with the manifest's.

It also writes first_hand.json beside it: for each theme, the answers those phrases do not mark as second-hand, each
as run and line, with their count, and the round's share of second-hand answers. The marking is a floor, so a listed
answer can still be second-hand. A round stored before that file existed (BEFORE_FIRST_HAND) gets none.

--check writes nothing and ends with 1 when a file the round should have is not what the stored answers give, or when
their number is not the manifest's.
It starts nothing and costs nothing.
"""
import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ROUNDS = "agents/results/rounds"
LINE = re.compile(r"- \[(\d+):(\d\d), (\d+) badges?\] Q: (.*?) \| A: (.+)")
# Five themes of the interviewer's questions as they were asked up to round 4, by words a question of that kind uses. From
# the eight topics on (agents/players/interview.py, TOPICS) an answer is sorted by its question's opener: team_digest.py.
THEMES = {
    "boss fight": r"too hard|too easy|\bfair(ness)?\b|unfair|difficult|\bspike|challeng|how hard|as hard|pressure|in doubt|one-sided|\bloss(es)?\b|\blost\b"
                  r"|\blosing\b|how did .{0,100}\bgo\b|play(ed)? out|compare with what you expected|strength compare",
    "look and feel": r"vs screen|\baura\b|animation|look(ed|s)?\b|sound|mega evol|excit|\blines?\b|music|visual|dramatic|on (the )?screen|stood out"
                     r"|what (they|he|she|the leader) said|\bmood\b|notice",
    "choice of Pokemon": r"variety|range of|choice|choose|chose|same wild|\bpool\b|powerful|on offer|options|selection|available|line-?up|wild pok[eé]mon"
                         r"|looking for|find along|could find|catch|caught|how strong|\bparty (now )?(has|includes)",
    "training": r"\btrain|grind|levell?ing|level[- ]up|\bchore\b|team ready|get ready|raise levels|levels come from|ready for another|prepar|raising your team"
                r"|between (your|the) .{0,80}(attempts?|tries|loss(es)?|win)|before trying again|in between|what did you (have to |need to )?do\b",
    "pace and reward": r"\bpace\b|pacing|\bdrag|\bfun\b|dull|\bslow|bor(ed|ing)|enjoy|reward|would you change|you would change|change about|tedious|stretch"
                       r"|what did you get|what you got|in return|effort|lose track|where to go",
}
SECOND_HAND = r"did(n't| not) (watch|see|play|fight)|have(n't| not) (fought|played|seen)|no (direct )?(record|memory)|only (record|have|know)|earlier session|previous (player|session)"
NO_THEME = "none of them"
BEFORE_FIRST_HAND = ("r4",)  # rounds stored before first_hand.json: no file is added to them, and --check asks for none


class No(Exception):
    pass


def collect(round_id: str, root: Path = REPO, *, each: list | None = None) -> dict:
    """The round's counts. `each`, when given, takes (run and line, themes, second-hand) of every answer, for first_hand()."""
    folder = root / ROUNDS / round_id
    try:
        manifest = json.loads((folder / "manifest.json").read_text())
        games = [(game["name"], game["type"]) for game in manifest["games"]]
    except (OSError, ValueError, KeyError, TypeError):
        raise No(f"{ROUNDS}/{round_id}/manifest.json cannot be read: run `python3 agents/orchestrator/aggregate.py {round_id}` first") from None
    count = lambda: {}  # noqa: E731
    by_badge, by_type, by_theme, theme_by_badge, second_hand = count(), count(), {theme: 0 for theme in [*THEMES, NO_THEME]}, {}, {theme: 0 for theme in THEMES}
    answers, not_read, without, several = 0, [], [], 0
    for name, kind in sorted(games):
        try:
            lines = (root / "agents/saved_runs" / name / "interview.md").read_text(errors="replace").splitlines()
        except OSError:
            lines = []
        mine = 0
        for number, line in enumerate(lines, 1):
            found = LINE.fullmatch(line)
            if not found:
                if line.strip():
                    not_read.append(f"{name}/interview.md, line {number}")
                continue
            mine += 1
            badge, question, answer = found[3], found[4], found[5]
            themes = [theme for theme, words in THEMES.items() if re.search(words, question, re.I)]
            second = re.search(SECOND_HAND, answer, re.I) is not None
            if each is not None:
                each.append((f"{name}/interview.md, line {number}", themes or [NO_THEME], second))
            several += len(themes) > 1
            by_badge[badge] = by_badge.get(badge, 0) + 1
            by_type[kind] = by_type.get(kind, 0) + 1
            for theme in themes or [NO_THEME]:
                by_theme[theme] += 1
                theme_by_badge.setdefault(theme, {})
                theme_by_badge[theme][badge] = theme_by_badge[theme].get(badge, 0) + 1
                if theme in THEMES and second:
                    second_hand[theme] += 1
        answers += mine
        if not mine:
            without.append(name)
    in_order = lambda counts: {key: counts[key] for key in sorted(counts, key=lambda k: (not k.isdigit(), int(k) if k.isdigit() else 0, k))}  # noqa: E731
    return {"round": round_id, "written_by": "agents/orchestrator/digest.py",
            "how": "a theme is given by the words of the question; a question can carry several or none. Second-hand: the answer says the player did not see it; a floor.",
            "answers": answers, "answers_in_manifest": manifest.get("counts", {}).get("answers", "unknown"), "games": len(games),
            "games_without_an_answer": without, "lines_not_read": not_read, "questions_with_several_themes": several,
            "by_badge": in_order(by_badge), "by_type": in_order(by_type), "by_theme": by_theme,
            "theme_by_badge": {theme: in_order(theme_by_badge.get(theme, {})) for theme in by_theme}, "second_hand_by_theme": second_hand}


def first_hand(round_id: str, each: list) -> dict:
    marked = sum(second for _, _, second in each)
    listed = {theme: [where for where, themes, second in each if theme in themes and not second] for theme in [*THEMES, NO_THEME]}
    return {"round": round_id, "written_by": "agents/orchestrator/digest.py",
            "how": "the answers not marked second-hand, as run (a folder of agents/saved_runs) and line; a question with several themes is listed "
                   "under each. The marking is a floor: a listed answer can still be second-hand.",
            "answers": len(each), "second_hand": marked, "second_hand_share": round(marked / len(each), 3) if each else "unknown",
            "first_hand_by_theme": {theme: {"count": len(where), "answers": where} for theme, where in listed.items()}}


def summary(made: dict) -> list[str]:
    said = lambda counts: ", ".join(f"{key} {value}" for key, value in counts.items())  # noqa: E731
    same = "" if made["answers"] == made["answers_in_manifest"] else f" (THE MANIFEST SAYS {made['answers_in_manifest']})"
    return [f"{made['round']}: {made['answers']} answers from {made['games']} games{same}; {len(made['games_without_an_answer'])} games without one; "
            f"{len(made['lines_not_read'])} lines not read",
            f"by theme, by the question's words ({made['questions_with_several_themes']} questions carry several): {said(made['by_theme'])}",
            f"of those, answers that say the player did not see it: {said(made['second_hand_by_theme'])}",
            f"by Badge: {said(made['by_badge'])}", f"by type: {said(made['by_type'])}"]


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("round")
    parser.add_argument("--check", action="store_true")
    a = parser.parse_args(arguments)
    try:
        if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,31}", a.round):
            raise No(f"'{a.round}' is not a round's name")
        each = []
        made = collect(a.round, each=each)
        files = {"interviews.json": made}
        if a.round not in BEFORE_FIRST_HAND:
            files["first_hand.json"] = first_hand(a.round, each)
        files = {REPO / ROUNDS / a.round / name: json.dumps(value, indent=1, ensure_ascii=False) + "\n" for name, value in files.items()}
        print("\n".join(summary(made)))
        if a.check:
            faults = [f"{ROUNDS}/{a.round}/{path.name} is not what the stored answers give: run digest.py {a.round} again"
                      for path, text in files.items() if not path.is_file() or path.read_text() != text]
            if made["answers"] != made["answers_in_manifest"]:
                faults.append(f"{ROUNDS}/{a.round}/manifest.json counts {made['answers_in_manifest']} answers and the stored ones are {made['answers']}")
            print("".join(f"{fault}\n" for fault in faults), end="")
            return 1 if faults else 0
        for path, text in files.items():
            path.write_text(text)
    except No as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
