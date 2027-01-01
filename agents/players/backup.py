# /// script
# requires-python = ">=3.10"
# ///
"""Keep agent runs in git, so a cloud machine that is thrown away takes nothing with it.

  uv run agents/players/backup.py save [RUN …]      copy the runs' saves, notes, reports and talk to saved_runs/
  uv run agents/players/backup.py restore [RUN …]   on a new machine: put them back into runs/ on the ROM built here
  uv run agents/players/backup.py prune [RUN …]     once a round has been read and its tickets filed: drop the pictures and talk
                                                    from saved_runs/ (the saves and the books stay)
  uv run agents/players/backup.py sheet ROUND FILE …  the one sheet a ticket cites: copy it into the round's folder of
                                                    agents/results/rounds/, where git keeps it, and print the path to cite
  uv run agents/players/backup.py cited             count the art tickets whose cited picture git holds, and name the rest

Without names: every agent run. Commit and push after `save`; the launcher (playthrough.py) saves by itself after every
session. What is left out: the ROM (build it), the album's pictures (look at the sheets while the machine lives) and the emulator's snapshots (they only fit the ROM they were made on), so
a restored run goes on from its last save in the game, at most a few battles back. The repository is public: the
sessions' logs are cut down to what was said, called and answered and what it cost; no ids, paths or account lines.
A saved game is not written over by another game of its name, or by less of the same one (over_saved()): `save` names
such a run, writes nothing of it and ends with 1.
`restore` removes the facts that this machine holds of a game of that name (runs/NAME.sessions/facts, as a fresh start by
mistake leaves them): the launcher takes the restored game's from its status.json. What the sessions used stays.
A game's saves from after each Badge (badges/, kept by playthrough.py, keep_badge()) are stored beside its last one; `save`
writes over none of them, `restore` brings them back and `prune` leaves them. No script starts a game from one."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent  # agents/
RUNS, SAVED = HERE / "runs", HERE / "saved_runs"
FILES = ("game.sav", "game.sav.note", "status.json", "journal.md", "bugs.md", "interview.md", "hints.md", "battles.csv", "stops.log")
BADGE_SAVE = re.compile(r"badge-([1-8])_played-(\d+)_rom-([0-9a-f]{40})\.sav")  # the Badges in it, its play time in seconds, the ROM's sha1
PICTURES = {".png": b"\x89PNG\r\n\x1a\n", ".gif": b"GIF8"}  # how each kind of picture begins
ART_TEAMS = ("ui", "animation", "sprites", "maps")  # whose tickets are judged by a picture
CITES = re.compile(r"(?i)\bsheets?\b|anim_sheet|\bpictures?\b|\bscreens\b|\balbum|\.(png|gif)\b")  # evidence that speaks of a picture
SCRATCH = re.compile(r"(smoke|story|check|cloud-demo)\b|.*\.sessions$|.*-lab$")  # the test scripts' runs are made anew each time


def slim(path: Path) -> str:
    """A session's log without the stream events, ids, model names, paths and pictures: what cost() and talk.py read."""
    rows, numbers = [], {}
    for line in path.read_text().splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if not isinstance(row, dict):  # a bare number, word or list is JSON too
            continue
        if row.get("type") == "result":
            usage = {k: v for k, v in (row.get("usage") or {}).items() if k.endswith("_tokens")}
            rows.append({"type": "result", "usage": usage, "total_cost_usd": row.get("total_cost_usd"), "num_turns": row.get("num_turns")})
        elif row.get("type") in ("assistant", "user") and isinstance(row["message"].get("content"), list):
            parts = []
            for part in row["message"]["content"]:
                if part["type"] == "text":
                    parts.append({"type": "text", "text": part["text"]})
                elif part["type"] == "tool_use":
                    parts.append({"type": "tool_use", "name": part["name"], "input": part["input"]})
                elif part["type"] == "tool_result":
                    said = part["content"] if isinstance(part["content"], str) else " ".join(p.get("text", "[picture]") for p in part["content"])
                    parts.append({"type": "tool_result", "content": re.sub(r" ?\[Image: source: [^\]]*\]", "", said)})
            message = {"content": parts}
            if row["type"] == "assistant":
                message["id"] = numbers.setdefault(row["message"].get("id"), len(numbers))
                message["usage"] = {k: v for k, v in row["message"].get("usage", {}).items() if k.endswith("_tokens")}
            rows.append({"type": row["type"], "message": message})
    return "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)


def said(folder: Path) -> dict | None:
    """A game's status.json. {}: there is none. None: it cannot be read as one."""
    if not (folder / "status.json").exists():
        return {}
    try:
        status = json.loads((folder / "status.json").read_text())
    except (OSError, ValueError):
        return None
    return status if isinstance(status, dict) else None


def saved_game(name: str) -> bool:
    """Whether saved_runs/ holds a game of this name that could be lost: its save file, unless its state says that no
    type had been chosen in it yet."""
    return (SAVED / name / "game.sav").exists() and (said(SAVED / name) or {}).get("type") != "NONE"


def put(path: Path, data: bytes) -> None:
    """A file of a game's badges/ that is there whole or not at all, also when the disk is full. It is written in runs/, which
    git ignores: what a killed process leaves is never beside the kept saves and never committed. Each process and game
    has a name of its own there: a launcher saves many games at once, and a person can save one meanwhile."""
    path.parent.mkdir(exist_ok=True)
    temporary = RUNS / f".being-written-{path.parent.parent.name}-{os.getpid()}"
    try:
        temporary.write_bytes(data)
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def badge_saves(folder: Path) -> list[tuple[int, int, str, str]]:
    """(Badges in it, play time, the ROM's sha1, file name) of the saves in a game's badges/, the earliest first."""
    found = [BADGE_SAVE.fullmatch(path.name) for path in (folder / "badges").glob("badge-*")]
    return sorted((int(name[1]), int(name[2]), name[3], name[0]) for name in found if name)


def list_badges(folder: Path) -> None:
    """badges/list.json: for each Badge of the game the first save that holds it, or null. Made anew from the files' names
    and status.json, so that it never says more than what is there."""
    saves, badges = badge_saves(folder), (said(folder) or {}).get("badges")
    most = max([badges if isinstance(badges, int) else 0, *(save[0] for save in saves)])
    if not most:
        return
    rows = []
    for badge in range(1, most + 1):
        held, played, rom, file = next((save for save in saves if save[0] >= badge), (None,) * 4)
        rows.append({"badge": badge, "save": file, "badges_in_save": held, "played_seconds": played, "rom_sha1": rom})
    text = ("[\n" + ",\n".join(json.dumps(row) for row in rows) + "\n]\n").encode()
    path = folder / "badges" / "list.json"
    if not path.exists() or path.read_bytes() != text:
        put(path, text)


def goes_on(run: Path, kept: Path, old: dict) -> bool:
    """Whether the run is the saved game played on, where the saved state has no `started`: it was saved by hand during the
    game's first session, before the launcher wrote that down. A game's notes, reports and battles are only ever added
    to, so the run's begin with the saved ones. With none saved yet, only a game without a Badge or a beaten trainer passes:
    nothing in it could be lost."""
    lines = lambda folder, file, after: (folder / file).read_text(errors="replace").splitlines()[after:] if (folder / file).exists() else []  # noqa: E731
    books = [(lines(kept, *book), lines(run, *book)) for book in (("journal.md", 0), ("bugs.md", 0), ("hints.md", 0), ("battles.csv", 1))]  # 1: its heading
    if any(new[:len(first)] != first for first, new in books):
        return False
    return any(first for first, _ in books) or not (old.get("badges") or old.get("trainers"))


def over_saved(name: str) -> str:
    """Why nothing of runs/NAME is written over the saved game of its name ("": it may be). The same game, no less far:
    `started` is written once, and a game's badges, trainers and used tokens never go down."""
    run, kept = RUNS / name, SAVED / name
    if not saved_game(name):
        return ""
    if not (run / "game.sav").exists():
        return "agents/runs/ has no save file of it"
    if (run / "game.sav").stat().st_size < (kept / "game.sav").stat().st_size:
        return "its save file is shorter than the saved one"
    old, new = said(kept), said(run)
    if old is None or new is None:
        return f"{'the saved' if old is None else 'its own'} status.json cannot be read"
    if not old:
        return "the saved game has no state in a status.json: nothing shows that this is the same game"
    if old.get("started") != new.get("started") and ("started" in old or not goes_on(run, kept, old)):
        begun, this = (state.get("started", "not recorded") for state in (old, new))
        return f"it is not the saved game (the saved one began: {begun}, this one: {this}): the two did not begin at the same time"
    for key in ("badges", "trainers", "used_tokens"):
        if isinstance(old.get(key), int) and not (isinstance(new.get(key), int) and new[key] >= old[key]):
            return f"the saved game is further: its {key} is {old[key]}, and this one's is {new.get(key, 'not recorded')}"
    return ""


def save(name: str) -> str:
    """"" once saved, else why nothing of the run was written (over_saved())."""
    if why := over_saved(name):
        return why
    run, to = RUNS / name, SAVED / name
    to.mkdir(parents=True, exist_ok=True)
    for file in FILES:
        if (run / file).exists():
            shutil.copy(run / file, to / file)
    # Not the album's pictures: a full game has about 25 MB of them, too much for git. Only those a report points to.
    for picture in (run / "shots").glob("bug-*.png"):
        if not (to / "shots" / picture.name).exists():
            (to / "shots").mkdir(exist_ok=True)
            shutil.copy(picture, to / "shots" / picture.name)
    for kept in (run / "states").glob("bug-*.sav"):  # the save of a report's moment
        if not (to / "states" / kept.name).exists():
            (to / "states").mkdir(exist_ok=True)
            shutil.copy(kept, to / "states" / kept.name)
    for log in (RUNS / f"{name}.sessions").glob("session-*.json"):
        (to / "sessions").mkdir(exist_ok=True)
        (to / "sessions" / log.name).write_text(slim(log))
    try:
        for *_, file in badge_saves(run):
            if not (to / "badges" / file).exists():
                put(to / "badges" / file, (run / "badges" / file).read_bytes())
        list_badges(to)
    except OSError as error:  # the launcher goes on, and the next save tries again
        print(f"{name}: not every save of badges/ was copied: {error.strerror}", flush=True)
    return ""


def restore(name: str) -> str:
    run, kept, repo = RUNS / name, SAVED / name, HERE.parent / "app"
    if run.exists():
        return "is here already: left as it is"
    if not (kept / "game.sav").exists():
        return "has no save in the game: start it anew"
    if not (repo / "pokeemerald.gba").exists():
        return "needs the ROM: run make first"
    # Another start's facts would go into the restored status.json and make it another game. First: a restore that breaks
    # off leaves a run folder that no second one touches.
    (RUNS / f"{name}.sessions" / "facts").unlink(missing_ok=True)
    shutil.copytree(kept, run, ignore=shutil.ignore_patterns("sessions"))
    (run / "shots").mkdir(exist_ok=True)
    (run / "states").mkdir(exist_ok=True)
    shutil.copy(repo / "pokeemerald.gba", run / "game.gba")
    shutil.copy(repo / "pokeemerald.map", run / "game.map")
    (run / "game.syms").write_text(subprocess.run(["nm", str(repo / "pokeemerald.elf")], capture_output=True, text=True, check=True).stdout)
    if (kept / "sessions").exists():
        shutil.copytree(kept / "sessions", RUNS / f"{name}.sessions", dirs_exist_ok=True)
    return "restored"


def keep_sheet(round_id: str, file: Path, root: Path = HERE.parent) -> str:
    """Copies one sheet into agents/results/rounds/ROUND/sheets/ and returns its path from the root, for a ticket's
    evidence. A kept sheet is never written over: another picture of the same name gets its sha1 into its name."""
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,31}", round_id):
        raise ValueError("a round's name is small letters, digits, dots and dashes")
    try:
        data = file.read_bytes()
    except OSError as error:
        raise ValueError(f"{file} cannot be read: {error.strerror}") from None
    if not data.startswith(PICTURES.get(file.suffix, b"no picture")):  # the repository is public: nothing else goes in
        raise ValueError(f"{file} is not a .png or .gif picture")
    folder = root / "agents/results/rounds" / round_id / "sheets"
    stem = re.sub(r"[^A-Za-z0-9_.-]", "_", file.stem).lstrip(".")
    to = folder / f"{stem}{file.suffix}"
    if to.exists() and to.read_bytes() != data:
        to = folder / f"{stem}-{hashlib.sha1(data).hexdigest()[:8]}{file.suffix}"
    folder.mkdir(parents=True, exist_ok=True)
    to.write_bytes(data)
    return to.relative_to(root).as_posix()


def cited(root: Path = HERE.parent) -> tuple[int, list[str]]:
    """(how many art tickets name a sheet or picture as evidence, the ids of those that name none git holds). The game's
    own pictures in app/ are not what a ticket was judged on; a player's report's picture is in saved_runs/."""
    held = set(subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, text=True, check=True).stdout.split("\0"))
    count, without = 0, []
    for ticket in sorted((root / "agents/tickets").glob("*/*.md")):
        text = ticket.read_text()
        team, evidence = (re.search(rf"^{field}: (.*)$", text, re.M) for field in ("team", "evidence"))
        if not team or not evidence or team[1] not in ART_TEAMS or not CITES.search(evidence[1]):
            continue
        count += 1
        paths = (re.sub(r"^agents/runs/", "agents/saved_runs/", path) for path in re.findall(r"[A-Za-z0-9_./-]+\.(?:png|gif)\b", evidence[1]))
        if not any(path in held and not path.startswith("app/") for path in paths):
            without.append("-".join(ticket.name.split("-")[:2]))
    return count, without


def main() -> None:
    what, names = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if what == "save":
        kept_back = 0
        for name in names or sorted(p.name for p in RUNS.iterdir() if p.is_dir() and not SCRATCH.match(p.name)):
            why = save(name)
            print(name, f"NOT saved, the saved game stays as it is: {why}" if why else "saved")
            kept_back += bool(why)
        if kept_back:
            sys.exit(1)
    elif what == "prune":
        for run in sorted(SAVED.iterdir()):
            if run.is_dir() and (not names or run.name in names):
                for bulky in ("shots", "sessions", "album"):
                    shutil.rmtree(run / bulky, ignore_errors=True)
    elif what == "sheet" and len(names) > 1:
        try:
            for file in names[1:]:
                print(keep_sheet(names[0], Path(file)))
        except ValueError as why:
            sys.exit(str(why))
    elif what == "cited" and not names:
        count, without = cited()
        print(f"art tickets that cite a sheet or picture: {count}; of those, cite one that git holds: {count - len(without)}")
        if without:
            print("cite none that git holds:", " ".join(without))
    elif what == "restore":
        for name in names or sorted(p.name for p in SAVED.iterdir()):
            print(name, restore(name))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
