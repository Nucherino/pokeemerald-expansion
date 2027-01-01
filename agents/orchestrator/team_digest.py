#!/usr/bin/env python3
"""Sorts what a round's players left by team: python3 agents/orchestrator/team_digest.py ROUND [--team TEAM] [--out FOLDER]

Reads the round's manifest (agents/results/rounds/ROUND/manifest.json: run aggregate.py first) and, for each game it
lists, the reports (bugs.md), interview answers (interview.md), places where it asked a friend (hints.md), places where
the tools found no way (stops.log) and places it entered (status.json) under agents/saved_runs/GAME/. Without options it
prints the counts by team and the headlines of what no game of the round met. --team TEAM prints that team's entries,
each as game, file and line with its first words; its stops are not listed one by one but counted by place, each place with
the game, file and line of its first stop and no words. --out FOLDER also writes FOLDER/teams.json (everything sorted, each
stop too, as game, file and line); a folder under agents/saved_runs or agents/results, of this checkout or of another one, is
refused: stored evidence is never added to. So is a teams.json that is a link or has a second name: writing it would change
the other file.

The sorting, by fixed rules:
- an interview answer goes by its question's opener, in any case: "About X:" is the topic X, and TOPIC_TEAMS says who reads it. An
  answer whose question has no opener, or a topic the table does not hold, is counted as such and stands under no team;
- a report that names its team (its text begins "[story] ", or another word of NAMED_TEAMS) stands under that team only;
  how many did is said;
- any other report goes by its kind (ui to ui, bug to bugs) and, whatever its kind, by the fixed words of WORDS in its
  text to balance, story, text, maps, sprites and animation; it can stand under several teams or under none;
- a line of hints.md goes to story and to maps; a line of stops.log is counted by place for maps and tools;
- a line that cannot be read is counted as not read and named, never dropped.

What it is not: it does not understand a report or an answer. A word in a report says only that the word is there, not
what was said about it, so a count made by words can be too high (the word was used of something else) or too low (the same
thing was said in other words).
It writes nothing without --out, starts nothing and costs nothing.
"""
import argparse
import ast
import json
import os
import re
import stat
import sys
from collections import Counter
from pathlib import Path

from digest import LINE, ROUNDS, No

REPO = Path(__file__).resolve().parents[2]
RUNS = "agents/saved_runs"
STORED = (RUNS, "agents/results")  # --out refuses these folders of the repository it reads
ALBUM = "agents/results/album"
MAP_GROUPS = "app/data/maps/map_groups.json"
BOOKS = REPO / "agents/mcp/play/books.py"  # holds UI_SCREENS, the screens the Badge note names

TEAMS = ("balance", "story", "text", "maps", "sprites", "ui", "animation", "bugs", "tools")
# Which teams read the answers to a question that begins "About X:" (the openers of agents/players/interview.py).
TOPIC_TEAMS = {"the fight": ("balance",), "your team": ("balance",), "training": ("balance",), "the story": ("story",), "the words": ("text",),
               "the places": ("maps",), "the pace": ("balance", "story"), "what you saw": ("sprites", "ui", "maps")}
KIND_TEAMS = {"ui": "ui", "bug": "bugs"}
# The words a report can name its team by (agents/mcp/play/notes.py, REPORT_TEAMS, is the same list).
NAMED_TEAMS = {team for teams in TOPIC_TEAMS.values() for team in teams} | set(KIND_TEAMS.values())
# The words that send a report to a team: whole words, or stems marked *; a space stands for a space or a hyphen.
# Words about fights and training that are too hard, too easy or a chore.
BALANCE_WORDS = ("too hard", "too easy", "too strong", "too weak", "unfair*", "spike", "spikes", "grind*", "over level*", "overlevel*", "under level*",
                 "underlevel*", "steamroll*", "pushover", "overpowered", "impossible", "trivial*")
# Words about scenes, the plot and the villains.
STORY_WORDS = ("story*", "scene", "scenes", "cutscene*", "cut scene*", "plot", "villain*", "motive*", "lore", "team aqua", "team magma")
# Words about the written lines: typos, garbled or cut text, what was said.
TEXT_WORDS = ("typo", "typos", "dialog*", "text box*", "textbox*", "message box*", "wording", "worded", "spelled", "spelling", "misspel*", "grammar",
              "garbled", "glyph*", "overflow*", "line break*", "cut off text", "cut off label", "cut off word", "text is cut off")
# Words about finding the way through a place, and its puzzles.
# "puzzle" and "layout" alone are not among them: reports also use them of a battle and of a screen. Nor are "ladder" and
# "way through": reports use them of a row of fights and of a way to win one.
MAPS_WORDS = ("maze*", "dead end*", "backtrack*", "back track*", "gym puzzle*", "gym's puzzle*", "puzzle room*", "floor puzzle*", "door puzzle*",
              "trap puzzle*", "boulder puzzle*", "strength puzzle*", "detour*", "ledge*", "warp*", "stairs", "signpost*",
              "ladders", "ladder down", "ladder up", "down the ladder", "up the ladder",
              "where to go", "way back", "way out", "way forward", "got lost", "felt lost", "no path", "blocked path", "blocked way")
# Words about a picture of a Pokemon or a person that is wrong.
SPRITES_WORDS = ("sprite*", "palette*", "clipped", "clipping", "blob", "misplaced", "silhouette*", "graphics")
# Words about motion on the screen.
ANIMATION_WORDS = ("animat*", "flicker*")
WORDS = {"balance": BALANCE_WORDS, "story": STORY_WORDS, "text": TEXT_WORDS, "maps": MAPS_WORDS, "sprites": SPRITES_WORDS, "animation": ANIMATION_WORDS}
# For each screen of UI_SCREENS, the fixed words by which a `ui` report names it.
SCREEN_WORDS = {
    "the START menu": r"start menu", "the party screen and the menu on one Pokémon": r"party (screen|menu|list|card)", "a Pokémon's summary, every page": r"summary",
    "the bag, two pockets": r"\bbag\b", "the battle screen with FIGHT open (in your next battle)": r"battle screen|battle menu|fight menu|move list",
    "a Pokédex entry, every page": r"pok[eé]dex", "the quest log (START, QUESTS)": r"\bquest(s|[ -]?log)?\b", "the DexNav": r"dexnav",
    "the PC's boxes (in a Pokémon Center)": r"\bPC\b|\bboxes\b", "a shop's list (in a Mart)": r"\bshop\b|\bmart\b",
    "the PokéNav's map": r"pok[eé]nav|town map|region map", "the trainer card and the Options (look, change nothing)": r"trainer card|options? (menu|screen)"}
# What a play round cannot show a team, printed with that team's part.
SEEN_PICTURES = "the pictures themselves, which go to an inspector (what a player wrote about a picture it was shown is evidence)"
CANNOT_SHOW = {"animation": "motion or sound: no player sees or hears them, so nothing in a round speaks for or against an animation",
               "sprites": SEEN_PICTURES, "ui": SEEN_PICTURES, "maps": SEEN_PICTURES}

REPORT = re.compile(r"- \[(\d+):(\d\d), (\d+) badges?, ([^\]]+)\] \(([\w-]+)\) (.+)")
HINT = re.compile(r"- \[(\d+):(\d\d), (\d+) badges?, ([^\]]+)\] (.+)")
NAMED = re.compile(r"\[(\w+)\] ")
STOP = re.compile(r"(\w+) (\d+) (map \d+\.\d+|\S+)(?: (.*))?")
OPENER = re.compile(r"\s*About ([^:]+):", re.I)  # the interviewer takes an opener in any case and stores it as written
FILES = {"interview.md": "answers", "bugs.md": "reports", "hints.md": "hints", "stops.log": "stops"}


def pattern(words: tuple) -> re.Pattern:
    one = lambda word: re.escape(word.rstrip("*")).replace(r"\ ", r"[ -]") + (r"\w*" if word.endswith("*") else "")  # noqa: E731
    return re.compile(rf"\b(?:{'|'.join(map(one, words))})\b", re.I)


PATTERNS = {team: pattern(words) for team, words in WORDS.items()}


def screens() -> tuple:
    """UI_SCREENS, read from the text of books.py: importing it would run the players' tools."""
    for node in ast.parse(BOOKS.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and any(getattr(target, "id", None) == "UI_SCREENS" for target in node.targets):
            return ast.literal_eval(node.value)
    raise No(f"UI_SCREENS is not in {BOOKS.name}")


def sort_line(file: str, line: str) -> dict | None:
    """One line of one of a game's files, sorted; None: it cannot be read."""
    if file == "interview.md":
        if not (found := LINE.fullmatch(line)):
            return None
        opener = OPENER.match(found[4])
        topic = opener[1].strip().lower() if opener else None
        return {"badge": int(found[3]), "topic": topic, "teams": list(TOPIC_TEAMS.get(topic, ())), "text": found[5]}
    if file == "bugs.md":
        if not (found := REPORT.fullmatch(line)):
            return None
        head, _, picture = found[4].rpartition(", ")
        place, picture = (head, picture) if head and picture.endswith(".png") else (found[4], None)
        kind, text = found[5], found[6]
        named = NAMED.match(text)
        named = named[1] if named and named[1] in NAMED_TEAMS else None
        if named:
            teams = {named}
        else:
            teams = {team for team, words in PATTERNS.items() if words.search(text)} | ({KIND_TEAMS[kind]} if kind in KIND_TEAMS else set())
        return {"badge": int(found[3]), "place": re.sub(r" \(-?\d+, -?\d+\)$", "", place), "kind": kind, "picture": picture, "named": named,
                "teams": [team for team in TEAMS if team in teams], "text": text}
    if file == "hints.md":
        if not (found := HINT.fullmatch(line)):
            return None
        return {"badge": int(found[3]), "place": found[4], "teams": ["story", "maps"], "text": found[5]}
    if not (found := STOP.fullmatch(line)):
        return None
    return {"place": found[3], "kind": found[1], "teams": ["maps", "tools"], "text": found[4] or ""}


def collect(round_id: str, root: Path = REPO) -> dict:
    """Everything the round's games left, sorted, and what none of them met."""
    try:
        manifest = json.loads((root / ROUNDS / round_id / "manifest.json").read_text(encoding="utf-8"))
        games = sorted(game["name"] for game in manifest["games"])
    except (OSError, ValueError, KeyError, TypeError):
        raise No(f"{ROUNDS}/{round_id}/manifest.json cannot be read: run `python3 agents/orchestrator/aggregate.py {round_id}` first") from None
    entries, not_read, entered = {kind: [] for kind in FILES.values()}, [], Counter()
    for game in games:
        folder = root / RUNS / game
        for file, kind in FILES.items():
            try:
                lines = (folder / file).read_text(encoding="utf-8", errors="replace").split("\n")
            except FileNotFoundError:
                continue  # a game that never asked, stopped or reported has no such file
            except OSError:
                not_read.append(f"{game}/{file}")
                continue
            for number, line in enumerate(lines, 1):
                line = line.rstrip("\r")
                if not line.strip():
                    continue
                if not (made := sort_line(file, line)):
                    not_read.append(f"{game}/{file}, line {number}")
                    continue
                if made.get("picture"):
                    made["stored"] = any((folder / where / made["picture"]).is_file() for where in ("shots", "."))
                entries[kind].append({"game": game, "file": file, "line": number, **made})
        try:
            maps = json.loads((folder / "status.json").read_text(encoding="utf-8"))["maps"]
            if not isinstance(maps, list) or not all(isinstance(place, str) for place in maps):
                raise ValueError("maps is not a list of names")  # a single string would be read letter by letter
            entered.update(set(maps))
        except (OSError, ValueError, KeyError, TypeError):
            not_read.append(f"{game}/status.json")
    try:
        groups = json.loads((root / MAP_GROUPS).read_text(encoding="utf-8"))
        never = {group: [name for name in groups[group] if name not in entered] for group in groups["group_order"]}
        maps_in_all = sum(len(groups[group]) for group in groups["group_order"])
    except (OSError, ValueError, KeyError, TypeError):
        never, maps_in_all = None, None
    badges = sorted(set(range(9)) | {answer["badge"] for answer in entries["answers"]})
    topics = {topic: {badge: 0 for badge in badges} for topic in TOPIC_TEAMS}
    for answer in entries["answers"]:
        if answer["topic"] in topics:
            topics[answer["topic"]][answer["badge"]] += 1
    named = {screen: None if screen not in SCREEN_WORDS else
             sum(bool(re.search(SCREEN_WORDS[screen], report["text"], re.I)) for report in entries["reports"] if report["kind"] == "ui")
             for screen in screens()}
    album = root / ALBUM
    return {"round": round_id, "games": len(games), "entries": entries, "not_read": not_read,
            "entered": {place: entered[place] for place in sorted(entered, key=lambda p: (-entered[p], p))},
            "never_entered": never and {group: names for group, names in never.items() if names}, "maps_in_all": maps_in_all,
            "topics": topics, "screens": named, "album_sheets": len(list(album.glob("*.png"))) if album.is_dir() else None}


def of_team(made: dict, team: str) -> dict:
    return {kind: [entry for entry in entries if team in entry["teams"]] for kind, entries in made["entries"].items()}


def pictures(made: dict) -> dict:
    """How many reports keep a picture, under each team they stand under."""
    kept = Counter()
    for report in made["entries"]["reports"]:
        if report.get("stored"):
            kept.update(report["teams"] or ["no team"])
    return {team: kept[team] for team in (*TEAMS, "no team") if team != "tools"}


def rules() -> list[str]:
    return ["by fixed rules: nothing here understands a report, so a count by words can be too high or too low.",
            "an answer goes by its question's opener \"About X:\";",
            "a report that names its team stands under that team only;",
            "any other report by its kind (ui to ui, bug to bugs) and, any kind, by these words (* a stem):",
            *[f"  {team}: {', '.join(words)}" for team, words in WORDS.items()],
            "a hint goes to story and maps; a stop is counted by place for maps and tools."]


def not_read_lines(made: dict) -> list[str]:
    return [f"lines and files not read: {len(made['not_read'])}", *[f"  not read: {where}" for where in made["not_read"]]]


def summary(made: dict) -> list[str]:
    answers, reports, hints, stops = (made["entries"][kind] for kind in ("answers", "reports", "hints", "stops"))
    said = lambda counts: ", ".join(f"{key} {value}" for key, value in counts.items())  # noqa: E731
    out = [f"{made['round']}: {made['games']} games; {len(answers)} interview answers, {len(reports)} reports, {len(hints)} hints, {len(stops)} stops",
           *not_read_lines(made), "by team (an entry can stand under several):"]
    for team in TEAMS:
        mine = of_team(made, team)
        out.append(f"  {team}: {len(mine['answers'])} answers, {len(mine['reports'])} reports, {len(mine['hints'])} hints, {len(mine['stops'])} stops")
    unknown = [answer for answer in answers if answer["topic"] and answer["topic"] not in TOPIC_TEAMS]
    out += [f"reports that named their team: {sum(bool(r['named']) for r in reports)}",
            f"reports under several teams: {sum(len(r['teams']) > 1 for r in reports)}; under no team: {sum(not r['teams'] for r in reports)}",
            f"answers without an opener (no team): {sum(not a['topic'] for a in answers)}; with a topic the table does not hold: {len(unknown)}",
            *[f"  topic not in the table: {a['game']}/{a['file']}:{a['line']} (About {a['topic']})" for a in unknown],
            "what no game met:"]
    never = made["never_entered"]
    if never is None:
        out.append(f"  places: {len(made['entered'])} entered; which maps none entered is unknown: {MAP_GROUPS} cannot be read")
    else:
        out.append(f"  places: {len(made['entered'])} entered; {sum(map(len, never.values()))} of {made['maps_in_all']} maps entered by no game "
                   "(--team maps names them)")
        out.append(f"    by group: {said({group.removeprefix('gMapGroup_'): len(names) for group, names in never.items()})}")
    empty = [topic for topic, counts in made["topics"].items() if not sum(counts.values())]
    out.append(f"  topics without any answer: {', '.join(empty) or 'none'}")
    out.append(f"    answers at {'/'.join(map(str, next(iter(made['topics'].values()))))} Badges:")
    out += [f"    {topic}: {sum(counts.values())} ({'/'.join(map(str, counts.values()))})" for topic, counts in made["topics"].items()]
    counted = {screen: count for screen, count in made["screens"].items() if count is not None}
    out.append(f"  screens, by the ui reports that name each: {said(counted)}")
    out.append(f"    named by none: {'; '.join(screen for screen, count in counted.items() if not count) or 'none'}")
    if unworded := [screen for screen, count in made["screens"].items() if count is None]:
        out.append(f"    not counted, this script has no word for: {'; '.join(unworded)}")
    named = [report for report in reports if report["picture"]]
    out.append(f"  pictures: {sum(r['stored'] for r in named)} reports keep one ({len(named) - sum(r['stored'] for r in named)} name one that is not stored); "
               f"by team: {said(pictures(made))}")
    sheets = made["album_sheets"]
    out.append(f"    {ALBUM}/ " + ("is not there: no sheet" if sheets is None else f"holds {sheets} sheets (of whatever rounds made them)"))
    return [*out, "how it sorted:", *rules()]


def first_words(text: str) -> str:
    words = text.split()
    return " ".join(words[:14]) + (" ..." if len(words) > 14 else "")


def team_lines(made: dict, team: str) -> list[str]:
    mine = of_team(made, team)
    out = [f"{made['round']}, team {team}: {len(mine['answers'])} answers, {len(mine['reports'])} reports, {len(mine['hints'])} hints, {len(mine['stops'])} stops",
           "by fixed rules (a question's opener; a report's named team, else its kind and words): nothing here understands an entry,",
           "so one listed here can be about something else, and one about this team's work can be missing."]
    if team in CANNOT_SHOW:
        out.append(f"a play round cannot show {CANNOT_SHOW[team]}.")
    out += not_read_lines(made)
    if team == "maps":
        if made["never_entered"] is None:
            out.append(f"maps no game entered: unknown, {MAP_GROUPS} cannot be read")
        else:
            out.append("maps no game entered, by group:")
            out += [f"  {group.removeprefix('gMapGroup_')}: {', '.join(names)}" for group, names in made["never_entered"].items()]
        out.append("places entered, by the number of games:")
        by_count = {}
        for place, count in made["entered"].items():
            by_count.setdefault(count, []).append(place)
        out += [f"  {count} games: {', '.join(places)}" for count, places in by_count.items()]
    for answer in mine["answers"]:
        out.append(f"{answer['game']}/{answer['file']}:{answer['line']}  (about {answer['topic']}, Badges {answer['badge']}) {first_words(answer['text'])}")
    for report in mine["reports"]:
        out.append(f"{report['game']}/{report['file']}:{report['line']}  ({report['kind']}, Badges {report['badge']}, {report['place']}) {first_words(report['text'])}")
    for hint in mine["hints"]:
        out.append(f"{hint['game']}/{hint['file']}:{hint['line']}  (hint, Badges {hint['badge']}, {hint['place']}) {first_words(hint['text'])}")
    if mine["stops"]:
        places = {}
        for stop in mine["stops"]:
            places.setdefault(stop["place"], []).append(stop)
        out.append("stops by place (the first of each to read):")
        for place, found in sorted(places.items(), key=lambda item: (-len(item[1]), item[0])):
            kinds = ", ".join(f"{kind} {count}" for kind, count in sorted(Counter(stop["kind"] for stop in found).items()))
            out.append(f"  {found[0]['game']}/{found[0]['file']}:{found[0]['line']}  {place}: {len(found)} ({kinds})")
    return out


def as_json(made: dict) -> dict:
    """What --out writes: everything sorted, as game, file and line."""
    where = lambda entry: {key: entry[key] for key in ("game", "file", "line", "badge", "place", "kind", "topic") if key in entry}  # noqa: E731
    listed = lambda entries: [where(entry) for kind in entries.values() for entry in kind]  # noqa: E731
    return {"round": made["round"], "written_by": "agents/orchestrator/team_digest.py",
            "how": "by fixed rules, and a count can be too high or too low: see the script's docstring. A line is a game's folder of agents/saved_runs, "
                   "a file and a line number.",
            "words": WORDS, "games": made["games"], "teams": {team: listed(of_team(made, team)) for team in TEAMS},
            "under_no_team": listed({kind: [entry for entry in entries if not entry["teams"]] for kind, entries in made["entries"].items()}),
            "not_read": made["not_read"],
            "no_game_met": {"places_entered": made["entered"], "maps_never_entered": "unknown" if made["never_entered"] is None else made["never_entered"],
                            "answers_by_topic_and_badge": made["topics"], "ui_reports_by_screen": made["screens"], "pictures_by_team": pictures(made),
                            "album_sheets": made["album_sheets"] or 0, "cannot_show": CANNOT_SHOW}}


def stored(path: Path, root: Path) -> bool:
    """Is this path, links and `..` resolved, in one of the folders of stored evidence, of this checkout or of another one?
    Another checkout's is known by its name and by the folder orchestrator beside it."""
    real = path.resolve()
    kept = [(root / folder).resolve() for folder in STORED]
    return any(any(place == folder or (place.exists() and folder.exists() and place.samefile(folder)) for folder in kept)
               or (f"{place.parent.name}/{place.name}" in STORED and (place.parent / "orchestrator").is_dir())
               for place in (real, *real.parents))


def linked(path: Path) -> bool:
    """Would writing this file change one that another name leads to: is it a symbolic link, or a file with a second name?"""
    try:
        found = path.lstat()
    except OSError:
        return False  # not there, or not to be looked at: the writing makes it, or says why it cannot
    return stat.S_ISLNK(found.st_mode) or (stat.S_ISREG(found.st_mode) and found.st_nlink > 1)


def say(lines: list[str]) -> None:
    """Prints the lines. A reader that stops reading (`| head -1`) ends the output, and that is no error."""
    try:
        print("\n".join(lines), flush=True)
    except BrokenPipeError:
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())  # or the flush at the script's end fails in its turn


def main(arguments: list[str] | None = None, root: Path = REPO) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("round")
    parser.add_argument("--team", choices=TEAMS)
    parser.add_argument("--out", type=Path, metavar="FOLDER")
    a = parser.parse_args(arguments)
    try:
        if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,31}", a.round):
            raise No(f"'{a.round}' is not a round's name")
        if a.out is not None and (stored(a.out, root) or stored(a.out / "teams.json", root)):
            raise No(f"{a.out} is under {' or '.join(STORED)}: stored evidence is never added to; name another folder")
        # Looked at and written through the resolved folder: as it is written, `new/../x` reaches nothing until `new` is made.
        folder = None if a.out is None else a.out.resolve()
        if folder is not None and linked(folder / "teams.json"):
            raise No(f"{a.out}/teams.json is a link or has a second name: writing it would change the other file; name another folder")
        made = collect(a.round, root)
        say(team_lines(made, a.team) if a.team else summary(made))
        if folder is not None:
            try:
                folder.mkdir(parents=True, exist_ok=True)
                (folder / "teams.json").write_text(json.dumps(as_json(made), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            except OSError as why:
                raise No(f"{a.out}/teams.json cannot be written: {why.strerror}") from None
    except No as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
