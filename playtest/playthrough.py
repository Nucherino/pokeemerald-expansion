"""Send agents to play the whole game, and pick up where they left off: uv run playtest/playthrough.py FIRE

One run is one agent playing one save from Prof. Birch's bag to the Hall of Fame, every trainer fought.
A type has nine runs: three kinds of player (novice, average, expert) with each of the three starters.
Each agent is a headless Claude Code session (Sonnet) that sees only the gba MCP tools (see
play_tools.py); the kind of player is its instructions and which tools it gets.

AFTER A CRASH, run the same command again. Everything a run needs is in playtest/runs/NAME/:
  status.json    playing, done or stuck (finished runs are skipped)
  states/auto.*  snapshots about every 30 seconds of play: the game goes back to the last one
  journal.md     the agent's own notes: the next session reads them first
  battles.csv    every battle so far
  session-N.json what each session cost

  uv run playtest/playthrough.py FIRE --until 1 --levels average --starters 0   a trial: one run, to badge 1
  uv run playtest/playthrough.py FIRE -j 3                                      the nine runs, three at a time
  uv run playtest/playthrough.py --report FIRE                                  the table only
Results: playtest/results/playthrough_runs.csv and playthrough_battles.csv.
"""

import argparse
import csv
import json
import os
import re
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RUNS = REPO / "playtest" / "runs"
RESULTS = REPO / "playtest" / "results"
HOME = REPO / "playtest" / "agent_home"  # the sessions' working folder: empty, so they don't load this repo's CLAUDE.md
SAVE = REPO / "playtest" / "saves" / "route101-bag.sav"
LEVELS = ("novice", "average", "expert")
MENU_TYPES = re.findall(r"dynmultipush Route101_Text_Type\w+, TYPE_(\w+)", (REPO / "data/maps/Route101/scripts.inc").read_text())  # the type menu's order
STALL_SECONDS = 20 * 60  # a session whose game clock has not moved for this long is stopped and started again
PLAY = ["start", "state", "look", "walk_to", "steps", "interact", "advance", "battle", "keys", "press", "wait",
        "screenshot", "todo", "note", "notes", "stop"]
# Never for players: these read or rewrite the game from outside.
HIDDEN = ["read_memory", "save_state", "load_state", "party", "status", "list_emulators"]

RULES = """You are a playtester standing in for a real player of "Pokémon Emerald Monotype", a ROM hack of Pokémon Emerald.
You play one save from the start to the Hall of Fame. Your run is named {name}. Pass name="{name}" to every tool.
Your type is {type}: the game only lets you use {type}-type Pokémon (others you catch go to the PC).

HOW YOU PLAY
- Everything goes through the gba tools. `look` shows the map as text and `state` your party, bag and money.
  `walk_to` and `steps` move you, `interact` talks, `advance` reads on until the game needs you, `battle` picks
  your action in a fight, and `keys` presses buttons in menus and returns a picture. Use `screenshot` when the
  text tools don't explain what you see.
- The game is paused whenever you are thinking.

RULES (they are what makes your run useful)
1. Play as a person would, with the buttons. Never open the debug menu (R+START). Don't change the Options.
2. Fight every trainer. Before you leave a route, cave or Gym, call `todo` and beat whoever is left.
   Accept every optional battle the game offers (the rival, Wally, your mentor's trials, the Totem Den).
3. Build a team the way players do: catch new {type}-type Pokémon when you meet them, keep up to six, train the
   ones you use, heal at Pokémon Centers, buy and use Poké Balls, Potions and TMs, give held items, evolve.
4. Losing is allowed. After a loss, write a note on what you will change, then try again.
5. Save in the START menu each time you visit a Pokémon Center.
6. Write a `note` at every milestone: a new town, a catch, a badge, a loss, a change of plan. Your memory can be
   cut at any time; the journal is what the next session knows.
7. Nobody will answer questions, so don't ask any. Keep playing until a tool says RUN OVER. Then write a last
   note, call `stop`, and end with a short summary: how it went, where the game felt unfair, boring or confusing.

THE PLAYER YOU ARE
{persona}
"""

PERSONAS = {
    "novice": """A first-time player. You do not know type matchups: you learn them only from what the game says
("It's super effective!"). You tend to pick the move with the most power, lean on your starter, and think about
items and a balanced team only after a loss teaches you to. You know nothing about this region, its bosses or
this hack. Use only what the game shows and tells you; set aside anything you know about Pokémon from elsewhere.""",
    "average": """Someone who has finished a Pokémon game or two. You know the type chart (the `type_chart` tool
is your memory of it), you keep a few Pokémon levelled, you stock up before a Gym and you read what people in
the game say. You don't look anything up outside the game, and you don't plan exact counters to a boss.""",
    "expert": """A veteran who plays ROM hacks with the documentation open. Before each boss you plan: you may read
this hack's files with Read, Grep and Glob under {repo} (IDEAS.md for the design; src/data/ for Pokémon, moves
and wild encounters; src/data/trainers.party and src/monotype*.c for the bosses) and use `type_chart`.
You build the best team your type allows and choose moves, items and levels on purpose.""",
}

BEGIN = """Begin the run. Call start(name="{name}", save="{save}"), then press START and A until you are on the
map (CONTINUE loads the save): you stand at Prof. Birch's bag on Route 101. `interact` with the bag. A list of
types opens with the cursor on the first one: {type} is {down} below it, so send keys "DOWN*{down} A" and check
the picture says {type}. Then take starter number {starter} counted from the left (the cursor starts on the
middle one; LEFT and RIGHT move, A picks, A confirms). The choice can't be undone. Then play on."""

RESUME = """Continue the run. Call start(name="{name}", resume=True), then `notes` and `state`, and play on from
there. (If the game is at the title screen, CONTINUE loads your last save.)"""


def status(name: str) -> dict:
    path = RUNS / name / "status.json"
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):  # no run yet, or a file a crash cut short: the run's own tools write a new one
        return {"state": "new", "playtime": 0, "badges": 0, "trainers": 0, "battles": 0, "losses": {}}


def session(name: str, kind: str, level: str, starter: int, model: str, until: int, number: int, budget: float) -> None:
    """One headless Claude Code session. It ends when the agent stops, or here when the game clock stalls."""
    HOME.mkdir(exist_ok=True)
    folder = RUNS / name
    fresh = not (folder / "game.gba").exists()
    system = RULES.format(name=name, type=kind, persona=PERSONAS[level].format(repo=REPO))
    prompt = (BEGIN if fresh else RESUME).format(name=name, save=SAVE, type=kind, starter=starter + 1, down=MENU_TYPES.index(kind))
    tools = PLAY + ([] if level == "novice" else ["type_chart"])
    server = {"mcpServers": {"gba": {"command": "uv", "args": ["run", "--quiet", str(REPO / "playtest" / "mcp_server.py")],
                                      "env": {"DISPLAY": os.environ.get("DISPLAY", ":0"), "PLAY_UNTIL_BADGES": str(until)}}}}
    command = ["claude", "-p", prompt, "--model", model, "--system-prompt", system,
               "--mcp-config", json.dumps(server), "--strict-mcp-config", "--setting-sources", "project",
               "--tools", "Read,Grep,Glob" if level == "expert" else "",
               "--allowedTools", ",".join(f"mcp__gba__{t}" for t in tools) + (",Read,Grep,Glob" if level == "expert" else ""),
               "--disallowedTools", ",".join(f"mcp__gba__{t}" for t in HIDDEN + ([] if level != "novice" else ["type_chart"])),
               "--output-format", "json"]
    if level == "expert":
        command += ["--add-dir", str(REPO)]
    if budget:
        command += ["--max-budget-usd", str(budget)]
    (RUNS / f"{name}.sessions").mkdir(parents=True, exist_ok=True)  # beside the run's folder: a fresh `start` empties that one
    out = RUNS / f"{name}.sessions" / f"session-{number}.json"
    with open(out, "w") as log:
        process = subprocess.Popen(command, cwd=HOME, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        clock, moved = status(name)["playtime"], time.monotonic()
        while process.poll() is None:
            time.sleep(30)
            now = status(name)
            if now["playtime"] != clock:
                clock, moved = now["playtime"], time.monotonic()
            if now["state"] in ("done", "stuck") and time.monotonic() - moved > 300 or time.monotonic() - moved > STALL_SECONDS:
                process.terminate()  # finished but still talking, or going nowhere
                try:
                    process.wait(60)
                except subprocess.TimeoutExpired:
                    process.kill()


def play(name: str, kind: str, level: str, starter: int, model: str, until: int, sessions: int, budget: float) -> None:
    """Sessions one after the other until the run is done or stuck. Three in a row without play time: give up."""
    folder = RUNS / f"{name}.sessions"
    number, fruitless = len(list(folder.glob("session-*.json"))) if folder.exists() else 0, 0
    while status(name)["state"] not in ("done", "stuck") and number < sessions and fruitless < 3:
        before = status(name)["playtime"]
        number += 1
        print(f"{time.strftime('%H:%M')} {name}: session {number} starts at {before // 3600}:{before % 3600 // 60:02d} of play, {status(name)['badges']} badges", flush=True)
        session(name, kind, level, starter, model, until, number, budget)
        fruitless = fruitless + 1 if status(name)["playtime"] == before else 0
    now = status(name)
    print(f"{time.strftime('%H:%M')} {name}: {now['state']}" + (f" ({now.get('why')})" if now.get("why") else "") +
          ("" if now["state"] in ("done", "stuck") else ", stopped by the launcher: run the command again to go on"), flush=True)


def cost(name: str) -> float:
    total = 0.0
    for path in (RUNS / f"{name}.sessions").glob("session-*.json"):
        try:
            total += json.loads(path.read_text()).get("total_cost_usd") or 0
        except ValueError:
            pass  # a session that was stopped wrote no summary
    return total


def report(kinds: list[str]) -> None:
    RESULTS.mkdir(exist_ok=True)
    runs, battles = [], []
    for folder in sorted(RUNS.glob("*-*-[0-2]")):
        kind, level, starter = folder.name.split("-")
        if level not in LEVELS or (kinds and kind.upper() not in kinds):
            continue
        s = status(folder.name)
        rows = list(csv.DictReader(open(folder / "battles.csv"))) if (folder / "battles.csv").exists() else []
        trainer = [r for r in rows if r["kind"] == "trainer"]
        runs.append({"run": folder.name, "type": kind.upper(), "level": level, "starter": starter, "state": s["state"], "why": s.get("why", ""),
                     "badges": s["badges"], "play_hours": round(s["playtime"] / 3600, 2), "trainers_beaten": s["trainers"],
                     "battles": len(rows), "wild_battles": sum(r["kind"] == "wild" for r in rows), "caught": sum(r["outcome"] == "caught" and r["kind"] == "wild" for r in rows),
                     "trainer_losses": sum(r["outcome"] == "lost" for r in trainer),
                     "battle_hours": round(sum(int(r["end"]) - int(r["start"]) for r in rows) / 3600, 2),
                     "sessions": len(list((RUNS / f"{folder.name}.sessions").glob("session-*.json"))), "cost_usd": round(cost(folder.name), 2)})
        battles += [{"run": folder.name, "type": kind.upper(), "level": level, **r} for r in rows]
    for name, rows in (("playthrough_runs.csv", runs), ("playthrough_battles.csv", battles)):
        if rows:
            with open(RESULTS / name, "w", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
    print(f"{'run':<22}{'state':<9}{'badges':>6}{'hours':>7}{'battles':>8}{'losses':>7}{'caught':>7}{'cost $':>8}")
    for r in runs:
        print(f"{r['run']:<22}{r['state']:<9}{r['badges']:>6}{r['play_hours']:>7}{r['battles']:>8}{r['trainer_losses']:>7}{r['caught']:>7}{r['cost_usd']:>8}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("types", nargs="*", help="types to play, one after the other: FIRE WATER")
    parser.add_argument("-j", type=int, default=3, help="runs at the same time (default 3)")
    parser.add_argument("--levels", nargs="+", default=list(LEVELS), choices=LEVELS)
    parser.add_argument("--starters", nargs="+", type=int, default=[0, 1, 2], choices=[0, 1, 2])
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--until", type=int, default=9, help="end a run at this many badges (a trial); default: the Hall of Fame")
    parser.add_argument("--sessions", type=int, default=400, help="most sessions for one run")
    parser.add_argument("--budget", type=float, default=0, help="most dollars one session may spend (default: no limit)")
    parser.add_argument("--report", action="store_true", help="only print the table and write the CSVs")
    args = parser.parse_args()
    kinds = [t.upper() for t in args.types]
    if not args.report:
        if not kinds:
            parser.error("name a type")
        for kind in kinds:  # a whole type before the next, so its numbers can be read and the type tuned
            jobs = [(f"{kind.lower()}-{level}-{starter}", kind, level, starter, args.model, args.until, args.sessions, args.budget)
                    for level in args.levels for starter in args.starters]
            with ThreadPoolExecutor(args.j) as pool:
                list(pool.map(lambda job: play(*job), jobs))
            report([kind])
    else:
        report(kinds)


if __name__ == "__main__":
    main()
