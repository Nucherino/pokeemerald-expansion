# /// script
# requires-python = ">=3.10"
# ///
"""Keep agent runs in git, so a cloud machine that is thrown away takes nothing with it.

  uv run agents/players/backup.py save [RUN …]      copy the runs' saves, notes, reports and talk to saved_runs/
  uv run agents/players/backup.py restore [RUN …]   on a new machine: put them back into runs/ on the ROM built here
  uv run agents/players/backup.py prune [RUN …]     once a round has been read and its tickets filed: drop the pictures and talk
                                                    from saved_runs/ (the saves and the books stay)

Without names: every agent run. Commit and push after `save`; the launcher (playthrough.py) saves by itself after every
session. What is left out: the ROM (build it), the album's pictures (look at the sheets while the machine lives) and the emulator's snapshots (they only fit the ROM they were made on), so
a restored run goes on from its last save in the game, at most a few battles back. The repository is public: the
sessions' logs are cut down to what was said, called and answered and what it cost; no ids, paths or account lines."""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent  # agents/
RUNS, SAVED = HERE / "runs", HERE / "saved_runs"
FILES = ("game.sav", "game.sav.note", "status.json", "journal.md", "bugs.md", "interview.md", "hints.md", "battles.csv", "stops.log")
SCRATCH = re.compile(r"(smoke|story|check|cloud-demo)\b|.*\.sessions$|.*-lab$")  # the test scripts' runs are made anew each time


def slim(path: Path) -> str:
    """A session's log without the stream events, ids, model names, paths and pictures: what cost() and talk.py read."""
    rows, numbers = [], {}
    for line in path.read_text().splitlines():
        try:
            row = json.loads(line)
        except ValueError:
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


def save(name: str) -> None:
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


def restore(name: str) -> str:
    run, kept, repo = RUNS / name, SAVED / name, HERE.parent / "app"
    if run.exists():
        return "is here already: left as it is"
    if not (kept / "game.sav").exists():
        return "has no save in the game: start it anew"
    if not (repo / "pokeemerald.gba").exists():
        return "needs the ROM: run make first"
    shutil.copytree(kept, run, ignore=shutil.ignore_patterns("sessions"))
    (run / "shots").mkdir(exist_ok=True)
    (run / "states").mkdir(exist_ok=True)
    shutil.copy(repo / "pokeemerald.gba", run / "game.gba")
    shutil.copy(repo / "pokeemerald.map", run / "game.map")
    (run / "game.syms").write_text(subprocess.run(["nm", str(repo / "pokeemerald.elf")], capture_output=True, text=True, check=True).stdout)
    if (kept / "sessions").exists():
        shutil.copytree(kept / "sessions", RUNS / f"{name}.sessions", dirs_exist_ok=True)
    return "restored"


def main() -> None:
    what, names = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if what == "save":
        for name in names or sorted(p.name for p in RUNS.iterdir() if p.is_dir() and not SCRATCH.match(p.name)):
            save(name)
            print(name, "saved")
    elif what == "prune":
        for run in sorted(SAVED.iterdir()):
            if run.is_dir() and (not names or run.name in names):
                for bulky in ("shots", "sessions", "album"):
                    shutil.rmtree(run / bulky, ignore_errors=True)
    elif what == "restore":
        for name in names or sorted(p.name for p in SAVED.iterdir()):
            print(name, restore(name))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
