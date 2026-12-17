"""Send agents to play the whole game, and pick up where they left off: uv run playtest/playthrough.py FIRE

One run is one agent playing one save from Prof. Birch's bag to the Hall of Fame, every trainer fought.
A type has nine runs: three kinds of player (novice, average, expert) with each of the three starters.
Each agent is a headless Claude Code session (Sonnet) that sees only the gba MCP tools (see
play_tools.py); the kind of player is its instructions and which tools it gets.

AFTER A CRASH, run the same command again. Everything a run needs is in playtest/runs/NAME/:
  status.json    playing, done, stuck or parked (set by hand: left for later); all but playing are skipped
  states/auto.*  snapshots about every 30 seconds of play: the game goes back to the last one
  journal.md     the agent's own notes: the next session reads them first
  battles.csv    every battle so far
  ../NAME.sessions/session-N.json   each session's tool calls and what it cost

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
import shutil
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
PLAY = ["start", "state", "look", "go", "walk_to", "steps", "interact", "advance", "battle", "keys", "heal", "buy", "save",
        "use_item", "train", "lead", "fight_trainers", "answer", "fly", "press", "wait", "screenshot", "todo", "note", "notes", "stop"]
# Never for players: these read or rewrite the game from outside.
HIDDEN = ["read_memory", "save_state", "load_state", "party", "status", "list_emulators"]

RULES = """You are a playtester standing in for a real player of "Pokémon Emerald Monotype", a ROM hack of Pokémon Emerald.
You play one save from the start to the Hall of Fame. Your run is named {name}. Pass name="{name}" to every tool.
Your type is {type}: the game only lets you use {type}-type Pokémon (others you catch go to the PC).

YOUR GOAL
Become Champion: win the eight Gym Badges in order, then beat the Elite Four and the Champion. On the way, beat
every trainer, and keep a team strong enough for the next boss: about its level, with moves that hurt it.
The story is Emerald's; when you don't know where to go next, open START > QUESTS and read "Next Step".

HOW YOU PLAY
- Everything goes through the gba tools. `state` shows your party, bag and money; `look` the map around you as
  text, with the people and the wild Pokémon in view; `todo` the trainers left to beat.
- `go` takes you anywhere by name, across maps: go(to="RustboroCity_Gym"), go(to="IVAN") for a trainer,
  go(to="GROWLITHE") to walk into a wild Pokémon you see. `walk_to` and `steps` are for exact tiles.
- `interact` talks, `advance` reads on until the game needs you, `battle` is your move in a fight (fight,
  ball, item, switch, run). `heal` (nearest Pokémon Center), `buy`, `save` and `use_item` do those errands
  in one call. `keys` presses buttons for any other menu and returns a picture.
- Be quick about routine things, as players are: one `go` instead of many walks, and in a fight you are
  clearly winning use battle(action="fight N", repeat=10) instead of one call per turn.
- On a route or in a Gym, `fight_trainers` beats the trainers left on the map in one call (it stops when your
  lead is hurt or something needs you). Use it instead of a `go` and several `battle` calls per trainer.
- A Yes/No or choice box: `answer` with the number. No picture needed.
- After the 6th Badge, `fly` takes you to any town you have been to in one call. Don't fly by `keys`.
- To level a Pokémon: `lead` puts it first, then train(move=N, until_level=L) fights the wild Pokémon here
  one after another in a single call. Use these instead of walking into wild Pokémon one by one.
- Every call costs: prefer the one tool that does the job over several small ones, and don't `look`,
  `state` or `screenshot` unless you need what they show.
- Wild Pokémon walk about in tall grass, caves and water: walk around in the grass and `look`. Catch the
  ones of your type (weaken them first), and train on the others.
- The game is paused whenever you are thinking.
- You have no budget or clock to manage. A session may be cut off at any moment and a new one picks up from
  the journal, so never wind down or stop early: keep playing.

GOOD HABITS (every player past their first hour has them)
- Heal at a Pokémon Center before a Gym and whenever most of the team is hurt. Carry Potions and Poké Balls.
- One strong Pokémon is not a team, and in this game it loses: bosses are built to beat a single carry. The
  Exp. Share that Prof. Birch gives with the Pokédex is switched on, so every Pokémon in the party gains
  experience from every battle: catch a full team of your type early (before the first Gym if you can) and it
  grows with you, with no grinding. Fill empty party slots as soon as new Pokémon of your type appear.
- Mr. Stone in Rustboro's Devon building (3F) gives an Egg once you have delivered his letter to Steven in
  Dewford's Granite Cave: keep a party slot free for it and carry it; it hatches into a strong team member.
- Before a Gym or a rival whose type resists yours (Rock against Fire, Steel against Ice...), give at least two
  Pokémon an attack of another type that hits it hard: the Marts sell TMs (`buy` with item="?" lists them),
  `type_chart` tells what works, `use_item` teaches it. Attacks they resist lose the fight however high your level.
- Raise more than one Pokémon. If a boss beats you, the fix is almost always levels, a better move or another
  team member: train on wild Pokémon and trainers nearby, then come back. Don't throw the same team at it again.
- If something fails twice the same way (a path, a menu, a fight), do it differently the third time: `look`
  again, take a `screenshot`, or go and do something else useful first.

RULES (they are what makes your run useful)
1. Play as a person would, with the buttons. Never open the debug menu (R+START). Don't change the Options.
2. Fight every trainer. Before you leave a route, cave or Gym, call `todo` and beat whoever is left.
   Accept every optional battle the game offers (the rival, Wally, your mentor's trials, the Totem Den).
3. Build a team the way players do: catch new {type}-type Pokémon when you meet them, keep up to six, train the
   ones you use, buy and use Poké Balls, Potions and TMs, give held items, evolve.
4. Losing is allowed. Five losses to the same trainer are recorded as a fight your team could not win, and from
   then on that trainer's Pokémon have 1 HP so the run can go on: don't lean on it. Two hours of play without
   progress end the run as stuck. After a loss, write a note on what you will change, change it, and only then try again.
5. `save` each time you visit a Pokémon Center.
6. Write a `note` at every milestone: a new town, a catch, a badge, a loss, a change of plan. Keep notes short
   and useful to someone taking over: where you are going next and why. Your memory can be cut at any time.
7. Nobody will answer questions, so don't ask any. Keep playing until a tool says RUN OVER. Then write a last
   note, call `stop`, and end with a short summary: how it went, where the game felt unfair, boring or confusing.

THE PLAYER YOU ARE
{persona}
"""

PERSONAS = {
    "novice": """New to Pokémon, but not careless: you follow the good habits above. What you lack is knowledge. You
do not know type matchups: you learn them only from what the game says ("It's super effective!") and from your
notes. You tend to pick the move with the most power and to lean on your favourite. You know nothing about the
bosses or this hack: set aside what you know of Pokémon's types, moves and teams from elsewhere. (Where the
story goes next you may remember, as a player would ask a friend: that is not what is being tested.)""",
    "average": """Someone who has finished a Pokémon game or two. You know the type chart (the `type_chart` tool
is your memory of it), you keep a few Pokémon levelled, you stock up before a Gym and you read what people in
the game say. You don't look anything up outside the game, and you don't plan exact counters to a boss.""",
    "expert": """A veteran who plays ROM hacks with the documentation open. Before each boss you plan: you may read
this hack's files with Read, Grep and Glob under {repo} (IDEAS.md for the design; src/data/ for Pokémon, moves
and wild encounters; src/data/trainers.party and src/monotype*.c for the bosses) and use `type_chart`.
You build the best team your type allows and choose moves, items and levels on purpose. Plan briefly: reading
is for decisions, not for its own sake.""",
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


def session(name: str, kind: str, level: str, starter: int, model: str, until: int, number: int, budget: float, turns: int) -> None:
    """One headless Claude Code session. It ends when the agent stops, or here when the game clock stalls."""
    HOME.mkdir(exist_ok=True)
    folder = RUNS / name
    fresh = not (folder / "game.gba").exists()
    system = RULES.format(name=name, type=kind, persona=PERSONAS[level].format(repo=REPO))
    prompt = (BEGIN if fresh else RESUME).format(name=name, save=SAVE, type=kind, starter=starter + 1, down=MENU_TYPES.index(kind))
    tools = PLAY + ([] if level == "novice" else ["type_chart"])
    server = {"mcpServers": {"gba": {"command": "uv", "args": ["run", "--quiet", str(REPO / "playtest" / "mcp_server.py")],
                                      "env": {"DISPLAY": os.environ.get("DISPLAY", ":0"), "PLAY_UNTIL_BADGES": str(until), "PLAY_RUN": name}}}}
    command = ["claude", "-p", prompt, "--model", model, "--system-prompt", system,
               "--mcp-config", json.dumps(server), "--strict-mcp-config", "--setting-sources", "project",
               "--tools", "Read,Grep,Glob" if level == "expert" else "",
               "--allowedTools", ",".join(f"mcp__gba__{t}" for t in tools) + (",Read,Grep,Glob" if level == "expert" else ""),
               "--disallowedTools", ",".join(f"mcp__gba__{t}" for t in HIDDEN + ([] if level != "novice" else ["type_chart"])),
               "--output-format", "stream-json", "--verbose"]  # every tool call, one JSON object a line; the last line has the cost
    if level == "expert":
        command += ["--add-dir", str(REPO)]
    if budget:
        command += ["--max-budget-usd", str(budget)]
    if turns:
        command += ["--max-turns", str(turns)]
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
            if now["state"] in ("done", "stuck", "parked") and time.monotonic() - moved > 300 or time.monotonic() - moved > STALL_SECONDS:
                process.terminate()  # finished but still talking, or going nowhere
                try:
                    process.wait(60)
                except subprocess.TimeoutExpired:
                    process.kill()


def play(name: str, kind: str, level: str, starter: int, model: str, until: int, sessions: int, budget: float, turns: int) -> None:
    """Sessions one after the other until the run is done or stuck. Three in a row without play time: give up."""
    folder = RUNS / f"{name}.sessions"
    number, fruitless = len(list(folder.glob("session-*.json"))) if folder.exists() else 0, 0
    while status(name)["state"] not in ("done", "stuck", "parked") and number < sessions and fruitless < 3:
        before = status(name)["playtime"]
        number += 1
        print(f"{time.strftime('%H:%M')} {name}: session {number} starts at {before // 3600}:{before % 3600 // 60:02d} of play, {status(name)['badges']} badges", flush=True)
        session(name, kind, level, starter, model, until, number, budget, turns)
        if status(name).get("type", kind) not in (kind, "?", "NONE"):  # the agent picked another type at the start (NONE: not yet): begin again
            print(f"{time.strftime('%H:%M')} {name}: picked {status(name)['type']}, not {kind}; starting over", flush=True)
            shutil.rmtree(RUNS / name, ignore_errors=True)
            shutil.rmtree(RUNS / f"{name}.sessions", ignore_errors=True)
            number, fruitless = 0, 0
            continue
        fruitless = fruitless + 1 if status(name)["playtime"] == before else 0
    now = status(name)
    print(f"{time.strftime('%H:%M')} {name}: {now['state']}" + (f" ({now.get('why')})" if now.get("why") else "") +
          ("" if now["state"] in ("done", "stuck", "parked") else ", stopped by the launcher: run the command again to go on"), flush=True)


def cost(name: str) -> float:
    total = 0.0
    for path in (RUNS / f"{name}.sessions").glob("session-*.json"):
        try:
            total += json.loads(path.read_text().splitlines()[-1]).get("total_cost_usd") or 0
        except (ValueError, IndexError):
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
    parser.add_argument("--turns", type=int, default=80, help="tool calls in one session before a fresh one takes over from the journal "
                        "(default 250: a long session re-reads its whole history at every call, so short ones cost less)")
    parser.add_argument("--report", action="store_true", help="only print the table and write the CSVs")
    args = parser.parse_args()
    kinds = [t.upper() for t in args.types]
    if not args.report:
        if not kinds:
            parser.error("name a type")
        for kind in kinds:  # a whole type before the next, so its numbers can be read and the type tuned
            jobs = [(f"{kind.lower()}-{level}-{starter}", kind, level, starter, args.model, args.until, args.sessions, args.budget, args.turns)
                    for level in args.levels for starter in args.starters]
            with ThreadPoolExecutor(args.j) as pool:
                list(pool.map(lambda job: play(*job), jobs))
            report([kind])
    else:
        report(kinds)


if __name__ == "__main__":
    main()
