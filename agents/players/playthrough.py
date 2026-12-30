"""Send agents to play the whole game, and pick up where they left off: uv run agents/players/playthrough.py FIRE

One run is one agent playing one save from Prof. Birch's bag to the Hall of Fame, every trainer fought.
A type has nine runs: three kinds of player (novice, average, expert) with each of the three starters.
Each agent is a headless Claude Code session that sees only the gba MCP tools (see play_tools.py); the kind of
player is its instructions and which tools it gets.

The agents play as a person would (Dec 23): they are shown a picture of every new place, boss, catch and evolution,
the story's hints come only from `hint` (every use is written down as a place where a player gets lost), each run has
one of six tempers, and each Badge ends with a review. --plain is the old way: no pictures, hints in every `state`.

AFTER A CRASH, run the same command again. Everything a run needs is in agents/runs/NAME/:
  status.json    playing, done, stuck or parked (set by hand: left for later); all but playing are skipped
  states/auto.*  snapshots about every 30 seconds of play: the game goes back to the last one
  journal.md     the agent's own notes: the next session reads them first
  battles.csv    every battle so far
  bugs.md        its reports and reviews; states/bug-N.ss and .sav are the moment and the last save of report N
  hints.md       where it was lost and asked for help
  album/         a picture of everything it saw for the first time: `album.py` makes sheets of them to look through
  ../NAME.sessions/session-N.json   each session's tool calls and what it cost

  uv run agents/players/playthrough.py FIRE --until 1 --levels average --starters 0   a trial: one run, to badge 1
  uv run agents/players/playthrough.py FIRE -j 3                                      the nine runs, three at a time
  uv run agents/players/playthrough.py FIRE --model sonnet --effort medium --tag sonnet   another model: runs named fire-average-0-sonnet
  uv run agents/players/playthrough.py --report FIRE                                  the table only
  uv run agents/players/playthrough.py ALL --levels average --draw FILE               temper and travel from a draw
                                                  (agents/orchestrator/draw.py); a game the draw does not name is refused
A game's status.json also holds its facts, under the names agents/orchestrator/aggregate.py reads: commit, rom_sha1,
model, effort, temper, slot (SLOT), session_title (SESSION_TITLE), started and, once it is done or stuck, ended.
Results: agents/results/playthrough_runs.csv and playthrough_battles.csv (the second is not in git).
"""

import argparse
import csv
import datetime
import functools
import hashlib
import json
import os
import re
import shutil
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import backup

REPO = Path(__file__).resolve().parents[2]
RUNS = REPO / "agents" / "runs"
RESULTS = REPO / "agents" / "results"
# The sessions' working folder: outside the repo. Inside it (agents/agent_home until Dec 18) every session was sent
# this repo's CLAUDE.md, about 2,300 tokens at every turn.
HOME = Path.home() / ".cache" / "monotype-playtest"
SAVE = REPO / "agents" / "mcp" / "saves" / "route101-bag.sav"
LEVELS = ("novice", "average", "expert")
MENU_TYPES = re.findall(r"dynmultipush Route101_Text_Type\w+, TYPE_(\w+)", (REPO / "app/data/maps/Route101/scripts.inc").read_text())  # the type menu's order
STOP_AT = float(os.environ.get("STOP_AT", 0))  # seconds since 1970: no session starts after this, the runs keep their saves
STALL_SECONDS = 20 * 60  # a session whose game clock has not moved for this long is stopped and started again
UNKNOWN = "unknown"  # a fact of a game that cannot be known
# What looks like a session's id: session_… or cse_…, a UUID with or without its dashes, or the long bare form 01….
SESSION_ID = r"(?i)(session|cse)[_-]\w{6}|[0-9a-f]{8}-[0-9a-f]{4}-|[0-9a-f]{32}|01[0-9a-z]{20}"
DRAWN: dict[tuple[str, str, int], tuple[str, str]] = {}  # --draw: (type, level, starter) -> (temper, way of travel)
# What a player's `claude` gets over this machine's environment. Its tool calls are waited for: a cloud container cuts
# them off after 60 seconds, and one that passes on CLAUDE_AUTO_BACKGROUND_TASKS moved a trip to the background at 120,
# with every later call stuck behind it (631 replies in 52 runs, TLS-038).
CLIENT_ENV = {"FORCE_PROMPT_CACHING_5M": "1", "MCP_TOOL_TIMEOUT": "900000", "CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS": "0"}
PLAY = ["state", "look", "go", "sweep", "catch", "steps", "interact", "battle", "answer", "keys", "heal", "buy", "use_item",
        "train", "lead", "fly", "pc", "note", "bug"]
# The kinds of person who play: one a run, by type and starter, so every type meets three and every temper nine types.
TEMPERS = {
    "explorer": "You like to look round: you walk into houses, talk to people and read what they say, and take the side paths.",
    "collector": "You love a full team: you catch every new Pokémon of your type, try it in battle, and swap often.",
    "hurried": "You want to see the next thing: you skip side routes and training until a loss tells you to, and long talk bores you.",
    "story": "You play for the story: you care about your mentor, your rival and the villains, whether their lines fit your type and what happened before, and whether you know where to go next.",
    "tinkerer": "You like building: movesets, TMs, evolution stones, held items; you visit every shop and try what it sells.",
    "loyal": "You have a favourite, your starter, and three or four friends you keep to the end, even when another Pokémon would be stronger.",
}
# Never for players: these read or rewrite the game from outside, or are folded into the tools above (see play_tools.py).
HIDDEN = ["read_memory", "save_state", "load_state", "party", "status", "list_emulators", "start", "stop", "press", "wait",
          "screenshot", "walk_to", "advance", "save", "todo", "notes", "fight_trainers"]

# The same text for every run (the run's name and type come in the first message), so the sessions share one cached copy.
RULES = """You are a playtester of "Pokémon Emerald Monotype", a ROM hack of Pokémon Emerald. You play one save toward
the Hall of Fame and report what is broken or unfair. The tools play the routine (walking, ordinary battles,
healing); you choose where to go, build the team, and handle bosses and anything odd.

HOW TO PLAY
- `state`: where you are, your team and bag, and "Next": {next}
- go(to=...): travel anywhere by name. On each map it passes it beats the trainers, picks up the items and
  heals when the party is worn out. Give the far place (the next town or Gym), not each map in between.
  {side}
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
- Only Pokémon of your type can be used. `buy` Poké Balls early (Oldale's Mart has them only after the Pokédex) and `catch` every new one of your type until
  you have six; all of them gain experience from every battle.
- In every Pokémon Center, beside the PC, stands the PROFESSOR's aide: for three Pokémon of other types from your PC
  he sends any Pokémon of your type you choose from a list, at a low level: one trade from the start, one more a Badge.
  So `catch` a few others now and then, and `interact` with him; `answer` picks from the list and from the PC.
  `pc` swaps team members with those of your type waiting in the PC.
- {persona}
- {temper}

REPORT
- Before a report: a match-up that surprises you is checked with `type_chart` (this game has the Fairy type and
  today's chart), and a road that is closed is checked against "Next" in `state`. Report what still stands.
- `bug`: anything wrong with the game: a freeze, wrong or garbled text, a person, door or item that doesn't
  work, a place with no way out, a fight no team could win. Then play on.
- `bug` with kind="issue": it works but felt unfair, confusing, boring, too hard or too easy. With kind="idea":
  something the game should add or change. File one whenever you really notice one.
{review}
{pictures}- One report a problem: when it is filed, don't file it again from another spot. Say what you tried.
- `note`: one line at a loss or a change of plan, for whoever takes over. Badges and catches are noted for you.

RULES
- Play with the buttons as a player would: never the debug menu (R+START), never the Options.
- Make a tool call in every reply, with at most one short sentence of text. Several calls in one reply are fine when the later ones don't depend on the earlier.
- If something fails twice the same way, do it differently: `look`, another route, another errand first.
- Sessions are cut off without warning and a new one carries on from the notes. Never wind down, never ask
  questions. Stop only when a tool says RUN OVER: then answer with three lines on how it went and what felt
  unfair, boring or confusing.
"""

HUMAN = {"side": "Side routes, caves and houses hold more trainers, Pokémon and items: whether you go is up to you.",
         "next": "the quest log's line, all the game itself tells you.\n  Lost? Talk to people and look round first; then `hint` asks a friend who has finished the game.",
         "review": "- After every Badge a note asks for your review: bug(kind=\"review\"), starting with a score out of 10 (7 is not allowed).\n"
                   "  Say what you as this player honestly think of the game: fun, dull, too long, confusing, a line or a moment you liked, and\n"
                   "  whether your team felt powerful against bosses that are strong too. It is what the makers want most.\n"
                   "- The same note names one screen to look at: bug(kind=\"ui\") says how it could be clearer or more modern. Any other time a menu\n"
                   "  makes you hunt, misread or press too much, file a \"ui\" too.",
         "pictures": "- You are shown pictures of what you see for the first time. Look at them as a player would: text running out of its box, a\n"
                     "  sprite in wrong colours or cut off, tiles that don't fit, someone standing in a wall, a screen that looks unfinished: `bug`.\n"}
PLAIN = {"side": "For side routes and caves with trainers left (state lists them), go there too: a full run beats everyone.",
         "next": "the next story step. Follow it.", "pictures": "",
         "review": "  After every Badge, file one kind=\"idea\": what would have made the stretch since the last Badge more fun or fairer."}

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


def temper(kind: str, starter: int, level: str = "average") -> str:
    if DRAWN:
        return DRAWN[kind, level, starter][0]
    return list(TEMPERS)[(3 * MENU_TYPES.index(kind) + starter) % len(TEMPERS)]


def travel(kind: str, starter: int, level: str = "average") -> str:
    """How this game's `go` travels: TRAVEL=flyer (the default: a far trip flies first), explorer (it walks, and meets
    the trainers on the way; it flies only where the walk would meet none) or mixed: half the games each way, by type and
    starter, so a fleet gives both numbers. With --draw it is the draw's, whatever TRAVEL says."""
    if DRAWN:
        return DRAWN[kind, level, starter][1]
    wanted = os.environ.get("TRAVEL", "flyer")
    return ("explorer", "flyer")[(MENU_TYPES.index(kind) + starter) % 2] if wanted == "mixed" else wanted


def read_draw(path: str, games: list[tuple[str, str, int]]) -> dict[tuple[str, str, int], tuple[str, str]]:
    """The temper and way of travel that a draw (agents/orchestrator/draw.py) names for these games (type, level,
    starter). ValueError: the file is no draw, or it does not name one of them."""
    named = {}
    try:
        for line in json.loads(Path(path).read_text())["games"]:
            game = (line["type"], line["level"], line["starter"])
            if game in named or line["temper"] not in TEMPERS or line["travel"] not in ("explorer", "flyer"):
                raise ValueError(f"{path}: the line of {game} is there twice, or its temper or way of travel is not one")
            named[game] = (line["temper"], line["travel"])
    except (OSError, KeyError, TypeError, UnicodeError, json.JSONDecodeError) as error:
        why = str(error) if isinstance(error, UnicodeError) else repr(error)  # its repr holds the whole file
        raise ValueError(f"{path} cannot be read as a draw: {why}") from None
    missing = [f"{kind}-{level}-{starter}" for kind, level, starter in games if (kind, level, starter) not in named]
    if missing:
        raise ValueError(f"{path} does not name {len(missing)} of the games: {', '.join(missing[:6])}")
    return {game: named[game] for game in games}


def utc() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def one_line(value: str) -> str:
    """The environment's word for the slot or the session's title, as a stored and public file may hold it: one line of
    letters, digits, spaces and . _ - . A value with a slash or an @ (a path, an address), or with what looks like a
    session's id, is not passed on."""
    line = (value.splitlines() or [""])[0]
    if re.search(r"[/\\@]", line):
        return UNKNOWN
    kept = " ".join(re.sub(r"[^A-Za-z0-9 ._-]", "", line).split())
    # looked for in what would be stored: a character taken out can join an id, and the cut to 80 could halve one
    return UNKNOWN if re.search(SESSION_ID, kept) else kept[:80] or UNKNOWN


@functools.cache
def checkout_commit() -> str:
    """The commit this checkout was on when the launcher first asked (a fleet's keeper commits while games run).
    Unknown when the folders a game is made of and played with hold anything that is not committed."""
    git = lambda *words: subprocess.run(["git", "-C", str(REPO), *words], capture_output=True, text=True)  # noqa: E731
    try:
        head = git("rev-parse", "HEAD")
        changed = git("status", "--porcelain", "--untracked-files=normal", "--", "app", "agents/mcp", "agents/players", "agents/sim")
    except OSError:
        return UNKNOWN
    return UNKNOWN if head.returncode or changed.returncode or changed.stdout.strip() else head.stdout.strip()


def facts_file(name: str) -> Path:
    """Beside the sessions' logs: the player's first `start` empties the run's own folder. (Not *.json: those are logs.)"""
    return RUNS / f"{name}.sessions" / "facts"


def same_fact(facts: dict, key: str, value: str) -> None:
    if facts.setdefault(key, value) != value:
        facts[key] = UNKNOWN  # the game has had two


def facts_before(name: str, model: str, effort: str, temper_name: str) -> dict | None:
    """The game's facts as a session begins. None: the game started before facts were written, and none is made up."""
    if not (RUNS / name / "game.gba").exists():  # a new game
        facts = {"commit": checkout_commit(), "started": utc(), "slot": one_line(os.environ.get("SLOT", "")),
                 "session_title": one_line(os.environ.get("SESSION_TITLE", ""))}
    else:
        try:
            facts = json.loads(facts_file(name).read_text())
        except (OSError, ValueError):  # a game put back from saved_runs/ has them in its status.json only
            said = status(name)
            if "started" not in said:
                return None
            facts = {key: said[key] for key in ("commit", "rom_sha1", "model", "effort", "temper", "slot", "session_title", "started") if key in said}
    facts.pop("ended", None)  # it is being played
    for key, value in (("model", model), ("effort", effort), ("temper", temper_name)):
        same_fact(facts, key, value)
    return facts


def write_facts(name: str, facts: dict) -> None:
    """Into the file beside the sessions' logs and into the run's status.json. Only between sessions: during one the
    game's tools hold status.json, and they keep what they found in it."""
    rom = RUNS / name / "game.gba"
    if rom.exists():  # the game's own copy of the ROM
        same_fact(facts, "rom_sha1", hashlib.sha1(rom.read_bytes()).hexdigest())
    facts_file(name).parent.mkdir(parents=True, exist_ok=True)
    facts_file(name).write_text(json.dumps(facts))
    path = RUNS / name / "status.json"
    try:
        said = json.loads(path.read_text())
    except (OSError, ValueError):  # not there before the player's first `start`, or cut short: after a session
        return
    said.pop("ended", None)
    temporary = path.with_name("status.json.launcher")
    temporary.write_text(json.dumps({**said, **facts}))
    temporary.replace(path)


def session(name: str, kind: str, level: str, starter: int, model: str, until: int, number: int, budget: float, turns: int, effort: str = "low", plain: bool = False) -> None:
    """One headless Claude Code session. It ends when the agent stops, or here when the game clock stalls."""
    HOME.mkdir(parents=True, exist_ok=True)
    folder = RUNS / name
    fresh = not (folder / "game.gba").exists()
    system = RULES.format(persona=PERSONAS[level], temper=TEMPERS[temper(kind, starter, level)], **(PLAIN if plain else HUMAN))
    journal = (folder / "journal.md").read_text().splitlines() if (folder / "journal.md").exists() else []
    prompt = (BEGIN if fresh else RESUME).format(name=name, type=kind, notes="\n".join(line[:300] for line in journal[-12:]) or "(none yet)")
    server = {"mcpServers": {"gba": {"command": "uv", "args": ["run", "--quiet", str(REPO / "agents" / "mcp" / "mcp_server.py")],
                                      "env": {"DISPLAY": os.environ.get("DISPLAY", ":0"), "PLAY_UNTIL_BADGES": str(until), "PLAY_RUN": name,
                                              "PLAY_TYPE_INDEX": str(MENU_TYPES.index(kind)), "PLAY_STARTER": str(starter), "PLAY_TRAVEL": travel(kind, starter, level),
                                              **({} if plain else {"PLAY_PICTURES": "1", "PLAY_HINTS": "ask"}),
                                              "PLAY_STUCK_MINUTES": "120"}}}}
    allowed = PLAY + ([] if plain else ["hint"])
    command = ["claude", "-p", prompt, "--model", model, "--system-prompt", system,
               "--mcp-config", json.dumps(server), "--strict-mcp-config", "--setting-sources", "project", "--tools", "",
               "--allowedTools", ",".join(f"mcp__gba__{t}" for t in allowed + (["type_chart"] if level != "novice" else [])),
               "--disallowedTools", ",".join(f"mcp__gba__{t}" for t in HIDDEN + (["type_chart"] if level == "novice" else [])),
               "--output-format", "stream-json", "--verbose"]  # every tool call, one JSON object a line; the last line has the cost
    if budget:
        command += ["--max-budget-usd", str(budget)]
    if turns:
        command += ["--max-turns", str(turns)]
    (RUNS / f"{name}.sessions").mkdir(parents=True, exist_ok=True)  # beside the run's folder: a fresh `start` empties that one
    out = RUNS / f"{name}.sessions" / f"session-{number}.json"
    with open(out, "w") as log:
        # Little thinking: the tools do the planning a turn needs. Haiku always thinks (two thirds of what the ten runs of
        # Dec 17 wrote), and low effort is its minimum. (MAX_THINKING_TOKENS=0, sent until Dec 23, turns thinking off, which the
        # newest models refuse.)
        # The 5-minute cache: a session's turns are seconds apart, and the 1-hour cache a subscription gets by default
        # is priced at 2x a token written against 1.25x.
        process = subprocess.Popen(command, cwd=HOME, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                   env={**os.environ, "CLAUDE_CODE_EFFORT_LEVEL": effort, **CLIENT_ENV})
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


def play(name: str, kind: str, level: str, starter: int, model: str, until: int, sessions: int, budget: float, turns: int, effort: str = "low", plain: bool = False) -> None:
    """Sessions one after the other until the run is done or stuck. Two in a row without play time: give up."""
    folder = RUNS / f"{name}.sessions"
    number, fruitless = len(list(folder.glob("session-*.json"))) if folder.exists() else 0, 0
    idle, progress = 0, status(name).get("progress_at")
    while status(name)["state"] not in ("done", "stuck", "parked") and number < sessions and fruitless < 2 and not (STOP_AT and time.time() > STOP_AT):
        before = status(name)["playtime"]
        number += 1
        print(f"{time.strftime('%H:%M')} {name}: session {number} starts at {before // 3600}:{before % 3600 // 60:02d} of play, {status(name)['badges']} badges", flush=True)
        facts = facts_before(name, model, effort, temper(kind, starter, level))
        if facts:
            write_facts(name, facts)
        session(name, kind, level, starter, model, until, number, budget, turns, effort, plain)
        if facts:
            if status(name)["state"] in ("done", "stuck"):
                facts["ended"] = utc()
            write_facts(name, facts)
        if (RUNS / name / "status.json").exists():
            backup.save(name)  # saved_runs/ is in git: commit it now and then, a cloud machine can go at any time
        if status(name).get("type", kind) not in (kind, "?", "NONE"):  # the agent picked another type at the start (NONE: not yet): begin again
            print(f"{time.strftime('%H:%M')} {name}: picked {status(name)['type']}, not {kind}; starting over", flush=True)
            shutil.rmtree(RUNS / name, ignore_errors=True)
            shutil.rmtree(RUNS / f"{name}.sessions", ignore_errors=True)
            number, fruitless = 0, 0
            continue
        if hold(name) and status(name)["playtime"] == before:  # the plan's limit stopped it, not the game
            continue
        fruitless = fruitless + 1 if status(name)["playtime"] == before else 0
        # A frozen game still counts play time: a run burned 20 sessions at one frozen battle (Dec 17). Six sessions
        # without a new trainer, level, Badge or place end the run as stuck.
        now = status(name)
        idle = idle + 1 if now.get("progress_at") == progress else 0
        progress = now.get("progress_at")
        if idle >= 6 and now["state"] == "playing":
            (RUNS / name / "status.json").write_text(json.dumps({**now, "state": "stuck", "why": "six sessions without a new trainer, level, Badge or place"}))
            if facts:
                write_facts(name, {**facts, "ended": utc()})
                backup.save(name)
    now = status(name)
    print(f"{time.strftime('%H:%M')} {name}: {now['state']}" + (f" ({now.get('why')})" if now.get("why") else "") +
          ("" if now["state"] in ("done", "stuck", "parked") else ", stopped by the launcher: run the command again to go on"), flush=True)


def cost(name: str) -> tuple[int, int, float]:
    """(tool calls, weighted tokens in thousands, list price in dollars of the sessions that ended by themselves) over a run's sessions. Weighted as the plan counts them:
    input 1, cache writes 1.25, cache reads 0.1, output 5. A session that was stopped wrote no summary: its
    turns' own usage lines are added up instead."""
    calls, tokens, dollars = 0, 0.0, 0.0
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
                dollars += row.get("total_cost_usd") or 0
        for u in [last] if last else seen.values():
            tokens += (u.get("input_tokens", 0) + 1.25 * u.get("cache_creation_input_tokens", 0)
                       + 0.1 * u.get("cache_read_input_tokens", 0) + 5 * u.get("output_tokens", 0))
    return calls, round(tokens / 1000), round(dollars, 2)


LEADERS = re.compile(r"(ROXANNE|BRAWLY|WATTSON|FLANNERY|NORMAN|WINONA|TATE_AND_LIZA|JUAN|SIDNEY|PHOEBE|GLACIA|DRAKE|WALLACE)(_|$)")


def gym_tries(name: str, rows: list[dict]) -> list[dict]:
    """Every try at a Gym Leader or the League: both teams with levels, the result, and how much training came before it
    (wild battles and minutes since the last Leader was beaten, or since the last try at this one)."""
    out, tries, lost, since, wild, fought = [], {}, {}, 0, 0, 0
    levels = lambda team: [int(m.rpartition(":")[2]) for m in (team or "").split() if m.rpartition(":")[2].isdigit()]
    for r in rows:
        if r["kind"] == "wild":
            wild += 1
        elif r["kind"] == "trainer" and LEADERS.match(r["opponent"] or ""):
            who = LEADERS.match(r["opponent"])[1] + (" rematch" if re.search(r"_[2-9]$", r["opponent"]) else "")  # JUAN_5: the League asks for four
            tries[who] = tries.get(who, 0) + 1
            mine, theirs = levels(r["party"]), levels(r["foe"])
            result = r["outcome"] + (" (their HP set to 1 after 5 losses)" if lost.get(r["opponent"], 0) >= 5 and r["outcome"] == "won" else "")
            lost[r["opponent"]] = lost.get(r["opponent"], 0) + (r["outcome"] == "lost")  # as the player tool counts: losses, not tries
            out.append({"run": name, "leader": who, "try": tries[who], "result": result, "party": r["party"], "leader_team": r["foe"],
                        "highest": max(mine, default=0), "average": round(sum(mine) / max(1, len(mine)), 1), "leader_ace": max(theirs, default=0),
                        "above_ace": max(mine, default=0) - max(theirs, default=0), "wild_battles_before": wild, "trainers_before": fought,
                        "minutes_before": (int(r["start"]) - since) // 60})
            since, wild, fought = int(r["end"]), 0, 0
        else:
            fought += r["kind"] == "trainer"
    # The game goes from the Champion's last Pokémon straight to the credits, so battles.csv has no result for the battle that won.
    try:
        journal = (RUNS / name / "journal.md").read_text()
    except OSError:
        journal = ""
    last = re.findall(r"\(auto\) Reached WALLACE, try \d+\. Party: (.+?)\. Theirs: (.+?)\.$", journal, re.M)
    # (Won: the Hall of Fame, or the run is done and the last fight with him was not a loss: some write their last note at home.)
    over = status(name)["state"] == "done" and journal.rfind("(auto) Lost to ") < journal.rfind("(auto) Reached WALLACE")
    if last and ("EverGrandeCity_HallOfFame]" in journal or over):
        mine, theirs = levels(last[-1][0]), levels(last[-1][1])
        if out and out[-1]["leader"] == "WALLACE" and out[-1]["result"] not in ("won", "lost"):
            out[-1]["result"] = "won"
        elif not (out and out[-1]["leader"] == "WALLACE" and out[-1]["result"] == "won"):
            out.append({**out[-1], "leader": "WALLACE", "try": tries.get("WALLACE", 0) + 1, "result": "won", "party": last[-1][0], "leader_team": last[-1][1],
                        "highest": max(mine), "average": round(sum(mine) / len(mine), 1), "leader_ace": max(theirs), "above_ace": max(mine) - max(theirs),
                        "wild_battles_before": wild, "trainers_before": fought, "minutes_before": 0})
    return out


def gym_report(tries: list[dict]) -> None:
    if not tries:
        return
    with open(RESULTS / "gym_attempts.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(tries[0]))
        writer.writeheader()
        writer.writerows(tries)
    with open(RESULTS / "gym_attempts.md", "w") as file:
        file.write("# Gym Leader and League tries\n\n"
                   "Party and levels at the start of every try, and the result. \"Before\": wild battles and minutes of play since the\n"
                   "Leader before was beaten, or since the last try. \"Above\": your highest level less the Leader's highest.\n\n## By Leader\n\n"
                   "| Leader | runs | won first try | tries to win | above at the win | wild battles in all |\n|---|---|---|---|---|---|\n")
        for who in dict.fromkeys(t["leader"] for t in tries):
            by_run = {}
            for t in tries:
                if t["leader"] == who:
                    by_run.setdefault(t["run"], []).append(t)
            won = [ts for ts in by_run.values() if ts[-1]["result"] == "won"]
            mean = lambda values: f"{sum(values) / len(values):.1f}" if values else "-"
            file.write(f"| {who} | {len(by_run)} | {sum(ts[0]['result'] == 'won' for ts in by_run.values())} | {mean([len(ts) for ts in won])} | "
                       f"{mean([ts[-1]['above_ace'] for ts in won])} | {mean([sum(t['wild_battles_before'] for t in ts) for ts in won])} |\n")
        for run in dict.fromkeys(t["run"] for t in tries):
            file.write(f"\n## {run}\n\n")
            for t in tries:
                if t["run"] == run:
                    file.write(f"- **{t['leader']}, try {t['try']}: {t['result']}** ({t['above_ace']:+d} above; before: {t['wild_battles_before']} wild, "
                               f"{t['trainers_before']} trainers, {t['minutes_before']} min)\n  - {t['party']}\n  - against {t['leader_team']}\n")


def usage(name: str) -> dict:
    """{"five_hour": (used 0 to 1, resets at), "seven_day": ...} as the newest session was told by the plan."""
    logs = sorted((RUNS / f"{name}.sessions").glob("session-*.json"), key=lambda p: p.stat().st_mtime)
    for line in reversed(logs[-1].read_text().splitlines() if logs else []):
        if '"rate_limit_event"' in line:
            info = json.loads(line)["rate_limit_info"]
            used = {k: (w.get("utilization", 0), w.get("resetsAt", 0)) for k, w in info.get("unifiedWindows", {}).items()}
            if info.get("status") == "rejected":
                used[info.get("rateLimitType", "five_hour")] = (1, info.get("resetsAt", 0))
            return used
    return {}


def hold(name: str) -> bool:
    """Wait for the plan's window to begin again when it is nearly used: the user works on the same plan. True: it waited.
    HOLD_FIVE and HOLD_WEEK (0 to 1) move the two marks. A session the plan refused counts as a window used up.
    The week has no mark of its own any more (the owner, Dec 28: the week may be used to the end), so it only waits
    there once the plan refuses; HOLD_WEEK below 1 puts a mark back for one run."""
    waited = False
    for window, most in (("five_hour", float(os.environ.get("HOLD_FIVE", 0.85))), ("seven_day", float(os.environ.get("HOLD_WEEK", 1.0)))):
        used, resets = usage(name).get(window, (0, 0))
        if used >= most and resets > time.time():
            resets = min(resets, STOP_AT or resets)
            print(f"{time.strftime('%H:%M')} {name}: {used:.0%} of the {window} window used, waiting until {time.strftime('%b %-d %H:%M', time.localtime(resets))}", flush=True)
            time.sleep(max(0, resets - time.time()) + 60)
            waited = True
    return waited


def report(kinds: list[str]) -> None:
    RESULTS.mkdir(exist_ok=True)
    runs, battles, tries = [], [], []
    for folder in sorted(RUNS.glob("*-*-[0-2]*")):
        named = re.fullmatch(r"([a-z]+)-(\w+)-([0-2])(?:-(\w+))?", folder.name)  # the last part is --tag
        if not named or named[2] not in LEVELS or (kinds and named[1].upper() not in kinds):
            continue
        kind, level, starter, _ = named.groups()
        spent = cost(folder.name)
        lines = lambda file: len((folder / file).read_text().splitlines()) if (folder / file).exists() else 0
        s = status(folder.name)
        rows = list(csv.DictReader(open(folder / "battles.csv"), restkey="rest")) if (folder / "battles.csv").exists() else []
        # a row the PC's faulty RAM garbled (Dragon, Dec 18: "1\x10309\x0cRouTe116") is left out
        rows = [r for r in rows if "rest" not in r and (r["start"] or "").isdigit() and (r["end"] or "").isdigit()]
        trainer = [r for r in rows if r["kind"] == "trainer"]
        tries += gym_tries(folder.name, rows)
        runs.append({"run": folder.name, "type": kind.upper(), "level": level, "starter": starter, "state": s["state"], "why": s.get("why", ""),
                     "badges": s["badges"], "play_hours": round(s["playtime"] / 3600, 2), "trainers_beaten": s["trainers"],
                     "battles": len(rows), "wild_battles": sum(r["kind"] == "wild" for r in rows), "caught": sum(r["outcome"] == "caught" and r["kind"] == "wild" for r in rows),
                     "trainer_losses": sum(r["outcome"] == "lost" for r in trainer),
                     "battle_hours": round(sum(int(r["end"]) - int(r["start"]) for r in rows) / 3600, 2),
                     "sessions": len(list((RUNS / f"{folder.name}.sessions").glob("session-*.json"))), "calls": spent[0], "ktokens": spent[1], "dollars": spent[2],
                     "bugs": lines("bugs.md"), "hints": lines("hints.md")})
        battles += [{"run": folder.name, "type": kind.upper(), "level": level, **r} for r in rows]
    for name, rows in (("playthrough_runs.csv", runs), ("playthrough_battles.csv", battles)):
        if rows:
            with open(RESULTS / name, "w", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
    gym_report(tries)
    # Every run's reports in one file to read, by kind: (bug), (issue), (idea); (auto) lines and older ones count as bugs.
    filed = [(r["run"], line[2:]) for r in runs if (RUNS / r["run"] / "bugs.md").exists() for line in (RUNS / r["run"] / "bugs.md").read_text().splitlines()]
    with open(RESULTS / "agent_reports.md", "w") as file:  # by kind, then by run: short lines for a phone
        file.write(f"# Agent reports, {time.strftime('%b %-d %H:%M')}\n\nUnchecked claims by the agents unless a ticket says otherwise.\n\n")
        lost = [(r["run"], line[2:]) for r in runs if (RUNS / r["run"] / "hints.md").exists() for line in (RUNS / r["run"] / "hints.md").read_text().splitlines()]
        for title, tag in (("Bugs", None), ("Issues", "] (issue) "), ("Ideas", "] (idea) "), ("Reviews", "] (review) "), ("Screens and menus", "] (ui) "), ("Lost, and asked for help", "lost")):
            rows = lost if tag == "lost" else [(run, line) for run, line in filed if (tag in line if tag else not re.search(r"\] \((issue|idea|review|ui)\) ", line))]
            file.write(f"## {title} ({len(rows)})\n")
            for r in runs:
                mine = [line for run, line in rows if run == r["run"]]
                if mine:
                    file.write(f"\n### {r['run']} ({r['badges']} badges, {r['state']})\n")
                    # "[0:18, 0 badges, Place (x, y), bug-1.png] (bug) text" -> "0:18, Place: text"
                    file.write("".join("- " + re.sub(r"^\[([^,\]]*),(?: \d+ badges,)? ?([^,(\]]*?) ?(?:[,(][^\]]*)?\] (?:\(\w+\) )?", r"**\1 \2**: ", line) + "\n" for line in mine))
            file.write("\n")
    print(f"{'run':<22}{'state':<9}{'badges':>6}{'hours':>7}{'battles':>8}{'losses':>7}{'caught':>7}{'calls':>7}{'ktok':>7}{'$':>7}{'bugs':>5}{'hints':>6}")
    for r in runs:
        print(f"{r['run']:<22}{r['state']:<9}{r['badges']:>6}{r['play_hours']:>7}{r['battles']:>8}{r['trainer_losses']:>7}{r['caught']:>7}{r['calls']:>7}{r['ktokens']:>7}{r['dollars']:>7}{r['bugs']:>5}{r['hints']:>6}")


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
    parser.add_argument("--effort", default="low", choices=["low", "medium", "high"], help="how much the model thinks a turn (default low)")
    parser.add_argument("--tag", default="", help="added to the runs' names, so the same type and starter can be played twice (letters and digits)")
    parser.add_argument("--plain", action="store_true", help="the old way: no pictures, the story's hints in every `state`, no reviews")
    parser.add_argument("--report", action="store_true", help="only print the table and write the CSVs")
    parser.add_argument("--draw", help="a draw as agents/orchestrator/draw.py writes it: each game's temper and way of travel")
    parser.add_argument("--check-draw", action="store_true", help="read the draw and end, without starting a player (batch.sh)")
    args = parser.parse_args()
    kinds = MENU_TYPES if [t.upper() for t in args.types] == ["ALL"] else [t.upper() for t in args.types]
    if not args.report:
        if not kinds:
            parser.error("name a type")
        if args.draw is not None:  # before any player starts; a refusal is one line
            if not args.draw:  # an unset variable in a line: not the same as no draw
                parser.exit(2, 'playthrough.py: --draw "" names no file\n')
            try:
                DRAWN.update(read_draw(args.draw, [(kind, level, starter) for level in args.levels for starter in args.starters for kind in kinds]))
            except ValueError as why:
                parser.exit(2, f"playthrough.py: --draw: {why}\n")
        if args.check_draw:
            return
        checkout_commit()  # asked once, before the games run
        # One pool over every type, so -j runs are always going (50 runs: 17 types x 3 starters, -j 16).
        jobs = [(f"{kind.lower()}-{level}-{starter}" + (f"-{args.tag}" if args.tag else ""), kind, level, starter, args.model, args.until, args.sessions, args.budget, args.turns, args.effort, args.plain)
                for level in args.levels for starter in args.starters for kind in kinds]
        with ThreadPoolExecutor(args.j) as pool:
            list(pool.map(lambda job: play(*job), jobs))
        report(kinds)
    else:
        report(kinds)


if __name__ == "__main__":
    main()
