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
# The sessions' working folder: outside the repo. Inside it (playtest/agent_home until Dec 18) every session was sent
# this repo's CLAUDE.md, about 2,300 tokens at every turn.
HOME = Path.home() / ".cache" / "monotype-playtest"
SAVE = REPO / "playtest" / "saves" / "route101-bag.sav"
LEVELS = ("novice", "average", "expert")
MENU_TYPES = re.findall(r"dynmultipush Route101_Text_Type\w+, TYPE_(\w+)", (REPO / "data/maps/Route101/scripts.inc").read_text())  # the type menu's order
STALL_SECONDS = 20 * 60  # a session whose game clock has not moved for this long is stopped and started again
PLAY = ["state", "look", "go", "sweep", "catch", "steps", "interact", "battle", "answer", "keys", "heal", "buy", "use_item",
        "train", "lead", "fly", "note", "bug"]
# Never for players: these read or rewrite the game from outside, or are folded into the tools above (see play_tools.py).
HIDDEN = ["read_memory", "save_state", "load_state", "party", "status", "list_emulators", "start", "stop", "press", "wait",
          "screenshot", "walk_to", "advance", "save", "todo", "notes", "fight_trainers"]

# The same text for every run (the run's name and type come in the first message), so the sessions share one cached copy.
RULES = """You are a playtester of "Pokémon Emerald Monotype", a ROM hack of Pokémon Emerald. You play one save toward
the Hall of Fame and report what is broken or unfair. The tools play the routine (walking, ordinary battles,
healing); you choose where to go, build the team, and handle bosses and anything odd.

HOW TO PLAY
- `state`: where you are, your team and bag, and "Next": the next story step. Follow it.
- go(to=...): travel anywhere by name. On each map it passes it beats the trainers, picks up the items and
  heals when the party is worn out. Give the far place (the next town or Gym), not each map in between.
  For side routes and caves with trainers left (state lists them), go there too: a full run beats everyone.
- It hands back to you for: a boss (Gym Leader, rival, team boss, the League), a wild Pokémon of your type you
  don't have, a loss, a question, a blocked road.
- Field moves (Cut, Rock Smash, Surf, Strength, Fly, Dive, Waterfall) need only their Badge: no Pokémon has to
  learn them, no HM has to be found, and `go` uses them. A road they close opens with the Badge "Next" names.
- People in the story: go(to=their name or kind), then `interact`. `answer` picks in a Yes/No or choice box.
  `keys` presses buttons for any other screen and returns a picture; `look` draws the map around you.
- A boss: `heal` first (it also saves), `interact`, then battle(action="auto"). If you lose, change something
  before the rematch: `train`, `catch` a better Pokémon, a TM (`buy` with item="?" lists a Mart's goods,
  `use_item` teaches it), or play it turn by turn with `battle`.

TEAM
- Only Pokémon of your type can be used. `buy` Poké Balls early and `catch` every new one of your type until
  you have six; all of them gain experience from every battle.
- {persona}

REPORT
- Before a report: a match-up that surprises you is checked with `type_chart` (this game has the Fairy type and
  today's chart), and a road that is closed is checked against "Next" in `state`. Report what still stands.
- `bug`: anything wrong with the game: a freeze, wrong or garbled text, a person, door or item that doesn't
  work, a place with no way out, a fight no team could win. Then play on.
- `bug` with kind="issue": it works but felt unfair, confusing, boring, too hard or too easy. With kind="idea":
  something the game should add or change. File one whenever you really notice one. After every Badge, file one
  kind="idea": what would have made the stretch since the last Badge more fun or fairer for a player.
- One report a problem: when it is filed, don't file it again from another spot. Say what you tried.
- `note`: one line at a loss or a change of plan, for whoever takes over. Badges and catches are noted for you.

RULES
- Play with the buttons as a player would: never the debug menu (R+START), never the Options.
- Make a tool call in every reply, with at most one short sentence of text. Several calls in one reply are fine when the later ones don't depend on the earlier.
- If something fails twice the same way, do it differently: `look`, another route, another errand first.
- Sessions are cut off without warning and a new one carries on from the notes. Never wind down, never ask
  questions. Stop only when a tool says RUN OVER: then answer with three lines on how it went and what felt
  unfair, boring or confusing.
"""

PERSONAS = {
    "novice": "You are new to Pokémon: you learn type match-ups only from what the game says, and you lean on your favourite.",
    "average": "You have finished a Pokémon game or two: you know the type chart, keep a few Pokémon levelled and stock up before a Gym.",
    "expert": "You are a veteran: before each boss you plan the team, moves and items on purpose, and play the boss turn by turn.",
}

BEGIN = """Run {name}, type {type}. The game has just begun: you picked your starter and stand in Prof. Birch's lab.
Call `state`, then play on."""

RESUME = """Run {name}, type {type}. You are taking the run over. The last notes:
{notes}
Call `state`, then play on."""


def status(name: str) -> dict:
    path = RUNS / name / "status.json"
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):  # no run yet, or a file a crash cut short: the run's own tools write a new one
        return {"state": "new", "playtime": 0, "badges": 0, "trainers": 0, "battles": 0, "losses": {}}


def session(name: str, kind: str, level: str, starter: int, model: str, until: int, number: int, budget: float, turns: int, think: bool = False) -> None:
    """One headless Claude Code session. It ends when the agent stops, or here when the game clock stalls."""
    HOME.mkdir(parents=True, exist_ok=True)
    folder = RUNS / name
    fresh = not (folder / "game.gba").exists()
    system = RULES.format(persona=PERSONAS[level])
    journal = (folder / "journal.md").read_text().splitlines() if (folder / "journal.md").exists() else []
    prompt = (BEGIN if fresh else RESUME).format(name=name, type=kind, notes="\n".join(line[:300] for line in journal[-12:]) or "(none yet)")
    server = {"mcpServers": {"gba": {"command": "uv", "args": ["run", "--quiet", str(REPO / "playtest" / "mcp_server.py")],
                                      "env": {"DISPLAY": os.environ.get("DISPLAY", ":0"), "PLAY_UNTIL_BADGES": str(until), "PLAY_RUN": name,
                                              "PLAY_TYPE_INDEX": str(MENU_TYPES.index(kind)), "PLAY_STARTER": str(starter),
                                              "PLAY_STUCK_MINUTES": "120"}}}}
    command = ["claude", "-p", prompt, "--model", model, "--system-prompt", system,
               "--mcp-config", json.dumps(server), "--strict-mcp-config", "--setting-sources", "project", "--tools", "",
               "--allowedTools", ",".join(f"mcp__gba__{t}" for t in PLAY + (["type_chart"] if level != "novice" else [])),
               "--disallowedTools", ",".join(f"mcp__gba__{t}" for t in HIDDEN + (["type_chart"] if level == "novice" else [])),
               "--output-format", "stream-json", "--verbose"]  # every tool call, one JSON object a line; the last line has the cost
    if budget:
        command += ["--max-budget-usd", str(budget)]
    if turns:
        command += ["--max-turns", str(turns)]
    (RUNS / f"{name}.sessions").mkdir(parents=True, exist_ok=True)  # beside the run's folder: a fresh `start` empties that one
    out = RUNS / f"{name}.sessions" / f"session-{number}.json"
    with open(out, "w") as log:
        # Least thinking: the tools do the planning a turn needs. MAX_THINKING_TOKENS=0 turns it off on older models only;
        # Haiku 5.5 always thinks (two thirds of what the ten runs of Dec 17 wrote), and low effort is its minimum.
        # The 5-minute cache: a session's turns are seconds apart, and the 1-hour cache a subscription gets by default
        # is priced at 2x a token written against 1.25x.
        process = subprocess.Popen(command, cwd=HOME, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                   env={**os.environ, "MAX_THINKING_TOKENS": "0", "CLAUDE_CODE_EFFORT_LEVEL": "low", "FORCE_PROMPT_CACHING_5M": "1"} if not think else
                                       {**os.environ, "MAX_THINKING_TOKENS": os.environ.get("MAX_THINKING_TOKENS", "4000")})
        clock, moved = status(name)["playtime"], time.monotonic()
        while process.poll() is None:
            time.sleep(30)
            now = status(name)
            if now["playtime"] != clock:
                clock, moved = now["playtime"], time.monotonic()
            if now["state"] in ("done", "stuck", "parked") and time.monotonic() - moved > 300 or time.monotonic() - moved > STALL_SECONDS:
                if now["state"] == "playing":  # the game clock stood still for 20 minutes: a hang is a finding
                    with open(folder / "bugs.md", "a") as file:
                        file.write(f"- [(auto) session {number}, {now['badges']} badges] the game clock stood still for {STALL_SECONDS // 60} minutes: a hang or a tool that never came back.\n")
                process.terminate()  # finished but still talking, or going nowhere
                try:
                    process.wait(60)
                except subprocess.TimeoutExpired:
                    process.kill()


def play(name: str, kind: str, level: str, starter: int, model: str, until: int, sessions: int, budget: float, turns: int, think: bool = False) -> None:
    """Sessions one after the other until the run is done or stuck. Two in a row without play time: give up."""
    folder = RUNS / f"{name}.sessions"
    number, fruitless = len(list(folder.glob("session-*.json"))) if folder.exists() else 0, 0
    idle, progress = 0, status(name).get("progress_at")
    while status(name)["state"] not in ("done", "stuck", "parked") and number < sessions and fruitless < 2:
        before = status(name)["playtime"]
        number += 1
        print(f"{time.strftime('%H:%M')} {name}: session {number} starts at {before // 3600}:{before % 3600 // 60:02d} of play, {status(name)['badges']} badges", flush=True)
        session(name, kind, level, starter, model, until, number, budget, turns, think)
        if status(name).get("type", kind) not in (kind, "?", "NONE"):  # the agent picked another type at the start (NONE: not yet): begin again
            print(f"{time.strftime('%H:%M')} {name}: picked {status(name)['type']}, not {kind}; starting over", flush=True)
            shutil.rmtree(RUNS / name, ignore_errors=True)
            shutil.rmtree(RUNS / f"{name}.sessions", ignore_errors=True)
            number, fruitless = 0, 0
            continue
        fruitless = fruitless + 1 if status(name)["playtime"] == before else 0
        # A frozen game still counts play time: a run burned 20 sessions at one frozen battle (Dec 17). Six sessions
        # without a new trainer, level, Badge or place end the run as stuck.
        now = status(name)
        idle = idle + 1 if now.get("progress_at") == progress else 0
        progress = now.get("progress_at")
        if idle >= 6 and now["state"] == "playing":
            (RUNS / name / "status.json").write_text(json.dumps({**now, "state": "stuck", "why": "six sessions without a new trainer, level, Badge or place"}))
    now = status(name)
    print(f"{time.strftime('%H:%M')} {name}: {now['state']}" + (f" ({now.get('why')})" if now.get("why") else "") +
          ("" if now["state"] in ("done", "stuck", "parked") else ", stopped by the launcher: run the command again to go on"), flush=True)


def cost(name: str) -> tuple[int, int]:
    """(tool calls, weighted tokens in thousands) over a run's sessions. Weighted as the plan counts them:
    input 1, cache writes 1.25, cache reads 0.1, output 5. A session that was stopped wrote no summary: its
    turns' own usage lines are added up instead."""
    calls, tokens = 0, 0.0
    for path in (RUNS / f"{name}.sessions").glob("session-*.json"):
        seen, last = {}, None
        for line in path.read_text().splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if row.get("type") == "assistant":
                message = row["message"]
                seen[message["id"]] = message.get("usage", {})
                calls += sum(part.get("type") == "tool_use" for part in message.get("content", []))
            elif row.get("type") == "result":
                last = row.get("usage")
        for u in [last] if last else seen.values():
            tokens += (u.get("input_tokens", 0) + 1.25 * u.get("cache_creation_input_tokens", 0)
                       + 0.1 * u.get("cache_read_input_tokens", 0) + 5 * u.get("output_tokens", 0))
    return calls, round(tokens / 1000)


def report(kinds: list[str]) -> None:
    RESULTS.mkdir(exist_ok=True)
    runs, battles = [], []
    for folder in sorted(RUNS.glob("*-*-[0-2]")):
        kind, level, starter = folder.name.split("-")
        if level not in LEVELS or (kinds and kind.upper() not in kinds):
            continue
        s = status(folder.name)
        rows = list(csv.DictReader(open(folder / "battles.csv"), restkey="rest")) if (folder / "battles.csv").exists() else []
        # a row the PC's faulty RAM garbled (Dragon, Dec 18: "1\x10309\x0cRouTe116") is left out
        rows = [r for r in rows if "rest" not in r and (r["start"] or "").isdigit() and (r["end"] or "").isdigit()]
        trainer = [r for r in rows if r["kind"] == "trainer"]
        runs.append({"run": folder.name, "type": kind.upper(), "level": level, "starter": starter, "state": s["state"], "why": s.get("why", ""),
                     "badges": s["badges"], "play_hours": round(s["playtime"] / 3600, 2), "trainers_beaten": s["trainers"],
                     "battles": len(rows), "wild_battles": sum(r["kind"] == "wild" for r in rows), "caught": sum(r["outcome"] == "caught" and r["kind"] == "wild" for r in rows),
                     "trainer_losses": sum(r["outcome"] == "lost" for r in trainer),
                     "battle_hours": round(sum(int(r["end"]) - int(r["start"]) for r in rows) / 3600, 2),
                     "sessions": len(list((RUNS / f"{folder.name}.sessions").glob("session-*.json"))), "calls": cost(folder.name)[0], "ktokens": cost(folder.name)[1],
                     "bugs": len((folder / "bugs.md").read_text().splitlines()) if (folder / "bugs.md").exists() else 0})
        battles += [{"run": folder.name, "type": kind.upper(), "level": level, **r} for r in rows]
    for name, rows in (("playthrough_runs.csv", runs), ("playthrough_battles.csv", battles)):
        if rows:
            with open(RESULTS / name, "w", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
    # Every run's reports in one file to read, by kind: (bug), (issue), (idea); (auto) lines and older ones count as bugs.
    filed = [(r["run"], line[2:]) for r in runs if (RUNS / r["run"] / "bugs.md").exists() for line in (RUNS / r["run"] / "bugs.md").read_text().splitlines()]
    with open(RESULTS / "agent_reports.md", "w") as file:  # by kind, then by run: short lines for a phone
        file.write(f"# Agent reports, {time.strftime('%b %-d %H:%M')}\n\nUnchecked claims by the agents unless FINDINGS.md says otherwise.\n\n")
        for title, tag in (("Bugs", None), ("Issues", "] (issue) "), ("Ideas", "] (idea) ")):
            rows = [(run, line) for run, line in filed if (tag in line if tag else "] (issue) " not in line and "] (idea) " not in line)]
            file.write(f"## {title} ({len(rows)})\n")
            for r in runs:
                mine = [line for run, line in rows if run == r["run"]]
                if mine:
                    file.write(f"\n### {r['type'].capitalize()} ({r['badges']} badges, {r['state']})\n")
                    # "[0:18, 0 badges, Place (x, y), bug-1.png] (bug) text" -> "0:18, Place: text"
                    file.write("".join("- " + re.sub(r"^\[([^,\]]*),(?: \d+ badges,)? ?([^,(\]]*?) ?(?:[,(][^\]]*)?\] (?:\(\w+\) )?", r"**\1 \2**: ", line) + "\n" for line in mine))
            file.write("\n")
    print(f"{'run':<22}{'state':<9}{'badges':>6}{'hours':>7}{'battles':>8}{'losses':>7}{'caught':>7}{'calls':>7}{'ktok':>7}{'bugs':>5}")
    for r in runs:
        print(f"{r['run']:<22}{r['state']:<9}{r['badges']:>6}{r['play_hours']:>7}{r['battles']:>8}{r['trainer_losses']:>7}{r['caught']:>7}{r['calls']:>7}{r['ktokens']:>7}{r['bugs']:>5}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("types", nargs="*", help="types to play: FIRE WATER, or ALL")
    parser.add_argument("-j", type=int, default=3, help="runs at the same time (default 3)")
    parser.add_argument("--levels", nargs="+", default=list(LEVELS), choices=LEVELS)
    parser.add_argument("--starters", nargs="+", type=int, default=[0, 1, 2], choices=[0, 1, 2])
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--until", type=int, default=9, help="end a run at this many badges (a trial); default: the Hall of Fame")
    parser.add_argument("--sessions", type=int, default=400, help="most sessions for one run")
    parser.add_argument("--budget", type=float, default=0, help="most dollars one session may spend (default: no limit)")
    parser.add_argument("--turns", type=int, default=40, help="turns in one session before a fresh one takes over from the notes "
                        "(a session re-reads its whole history at every turn, so short ones cost less)")
    parser.add_argument("--think", action="store_true", help="leave the model's thinking on (costs about a third more a turn)")
    parser.add_argument("--report", action="store_true", help="only print the table and write the CSVs")
    args = parser.parse_args()
    kinds = MENU_TYPES if [t.upper() for t in args.types] == ["ALL"] else [t.upper() for t in args.types]
    if not args.report:
        if not kinds:
            parser.error("name a type")
        # One pool over every type, so -j runs are always going (50 runs: 17 types x 3 starters, -j 16).
        jobs = [(f"{kind.lower()}-{level}-{starter}", kind, level, starter, args.model, args.until, args.sessions, args.budget, args.turns, args.think)
                for starter in args.starters for level in args.levels for kind in kinds]
        with ThreadPoolExecutor(args.j) as pool:
            list(pool.map(lambda job: play(*job), jobs))
        report(kinds)
    else:
        report(kinds)


if __name__ == "__main__":
    main()
