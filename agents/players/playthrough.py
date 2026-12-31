"""Send agents to play the whole game, and pick up where they left off (agents/players/playthrough.py)

One run is one agent playing one save from Prof. Birch's bag to the Hall of Fame, every trainer fought.
A type has nine runs: three kinds of player (novice, average, expert) with each of the three starters.
Each agent is a headless Claude Code session that sees only the gba MCP tools (see play_tools.py); the kind of
player is its instructions and which tools it gets.

The agents play as a person would (Dec 23): they are shown a picture of every new place, boss, catch and evolution,
the story's hints come only from `hint` (every use is written down as a place where a player gets lost), each run has
one of six tempers, and each Badge ends with a review. --plain is the old way: no pictures, hints in every `state`.

It needs Linux (WSL too): it reads /proc and locks files with fcntl.

AFTER A CRASH, run the same command again. Everything a run needs is in agents/runs/NAME/:
  status.json    playing, done, stuck, spent (its sessions used the tokens one game may use) or parked (set by hand: left
                 for later); all but playing are skipped. A spent game keeps its saves and notes: it goes on when its
                 state is set to playing by hand and the next start names a bound above what the game has used, or is typed
                 by hand without one.
                 Also what its sessions have used so far (used_before()), which goes with the game to another machine. A
                 lost machine's sessions since its last push are in no total: no script can know them
  states/auto.*  snapshots about every 30 seconds of play: the game goes back to the last one
  journal.md     the agent's own notes: the next session reads them first
  battles.csv    every battle so far
  bugs.md        its reports and reviews; states/bug-N.ss and .sav are the moment and the last save of report N
  hints.md       where it was lost and asked for help
  album/         a picture of everything it saw for the first time: `album.py` makes sheets of them to look through
  badges/        a save in the game from after each Badge, and list.json, which says which Badge has one (keep_badge()). They are
                 only kept: no script starts a game from one
  ../NAME.sessions/session-N.json   each session's tool calls and what it cost
  ../NAME.sessions/lock             held by the launcher that plays the game; another one skips the game meanwhile
  ../NAME.sessions/player           the process of its last player session: while it lives no other session starts (player_lives())
  ../NAME.sessions/used             the same total again, for when status.json is cut short. Where no place holds a total for a
                 game whose status.json cannot be read, it is not started (total_unknown()). Where one does, a cut-short
                 status.json is set aside as status.json.cut-short before the session: the player's tools cannot read it
A game whose run folder another process still has, a tool server or an emulator of an ended session among them, is
skipped until that process has ended (folder_held()).

A machine that was replaced puts its games back first (`backup.py restore`): a start that names a game saved in
agents/saved_runs/ with none in agents/runs/ to go on with starts nothing (unrestored()). A new game takes a new --tag.

A start names the model and the starters; there is no default for either:
  uv run agents/players/playthrough.py FIRE --model sonnet --effort medium --starters 0 1 2 --tag sonnet   runs named fire-average-0-sonnet, ...
Added to such a line:
  --levels average --until 1   a trial: one kind of player, to badge 1
  -j 3                         three runs at a time
  --game-ktokens 9000          no further session of a game that has used 9,000 thousand weighted tokens (cost() counts them)
  --draw FILE                  temper and travel from a draw (agents/orchestrator/draw.py); a game the draw does not name is refused
The table only, which needs neither:
  uv run agents/players/playthrough.py --report FIRE
A game's status.json also holds its facts, under the names agents/orchestrator/aggregate.py reads: commit, rom_sha1,
model, effort, temper, slot (SLOT), session_title (SESSION_TITLE), started and, once it is done, stuck or spent, ended.
A game that no longer plays the ROM it began with (put back on another build, move_run.sh) has rom_sha1 unknown and
both in rom_sha1_begun and rom_sha1_playing, and the report names it.
Under a job (JOB_ROM, which `fleet.sh play` sets) a game on another ROM than the job's gets no session
(not_the_jobs_rom()).
Results: agents/results/playthrough_runs.csv and playthrough_battles.csv (the second is not in git).
"""

import argparse
import csv
import datetime
import fcntl
import functools
import hashlib
import json
import os
import re
import shutil
import struct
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
OVER = ("done", "stuck", "spent", "parked")  # the states in which no session starts
MOST_KTOKENS = 20000  # the largest --game-ktokens, about twice the dearest game of rounds 1 to 4 (job_auth.py has the same)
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
            facts = {key: said[key] for key in ("commit", "rom_sha1", "rom_sha1_begun", "model", "effort", "temper", "slot", "session_title", "started") if key in said}
            facts.setdefault("rom_sha1", UNKNOWN)  # it has been played, and on which ROM it began is not written: none is made up
    facts.pop("ended", None)  # it is being played
    for key, value in (("model", model), ("effort", effort), ("temper", temper_name)):
        same_fact(facts, key, value)
    return facts


def write_facts(name: str, facts: dict | None) -> None:
    """Into the file beside the sessions' logs and into the run's status.json. Only between sessions: during one the
    game's tools hold status.json, and they keep what they found in it. facts None (the game has none): only the ROM it
    plays goes into status.json, and the one it began with is unknown."""
    rom = RUNS / name / "game.gba"  # the game's own copy of the ROM: the one it really plays
    playing = hashlib.sha1(rom.read_bytes()).hexdigest() if rom.exists() else None
    if facts is None:
        more = {"rom_sha1_begun": UNKNOWN, "rom_sha1_playing": playing} if playing else {}
    else:
        if playing:
            begun = facts.get("rom_sha1_begun") or facts.setdefault("rom_sha1", playing)
            if "rom_sha1_begun" in facts or begun != playing:  # the game has had two
                facts.update(rom_sha1=UNKNOWN, rom_sha1_begun=begun, rom_sha1_playing=playing)
        facts_file(name).parent.mkdir(parents=True, exist_ok=True)
        facts_file(name).write_text(json.dumps(facts))
        more = facts
    path = RUNS / name / "status.json"
    try:
        said = json.loads(path.read_text())
    except (OSError, ValueError):  # not there before the player's first `start`, or cut short: after a session
        return
    said.pop("ended", None)
    replace_with(path, {**said, **more})


def player_file(name: str) -> Path:
    return RUNS / f"{name}.sessions" / "player"


# What a player session is started through: the process writes down which one it is (its own line in /proc and this boot
# of the machine) and then becomes `claude`. So no session runs that is not written down, whenever its launcher dies.
WRITTEN_DOWN = 'cat "/proc/$$/stat" /proc/sys/kernel/random/boot_id > "$0" && exec "$@"'


def which_process(stat: str, boot: str) -> tuple[str, str, str]:
    """(process id, when it started, this boot): the id alone comes round again. The name, in brackets, may hold spaces."""
    return stat.split()[0], stat.rpartition(")")[2].split()[19], boot.strip()


def player_lives(name: str) -> bool:
    """Whether the last player session that a launcher started for this game still runs, its launcher dead or not. Only
    the session itself counts here; what it left behind has the run folder (folder_held())."""
    try:
        written = which_process(*player_file(name).read_text().splitlines())
        stat = Path("/proc", written[0], "stat").read_text()
        boot = Path("/proc/sys/kernel/random/boot_id").read_text()
        return which_process(stat, boot) == written and stat.rpartition(")")[2].split()[0] not in ("Z", "X")  # ended, not yet collected
    except (OSError, ValueError, IndexError, TypeError):  # none was started, it is gone, or it died before it was `claude`
        return False


def emulators_on(game: Path) -> list[int]:
    """The processes whose command line names this game file (Linux's /proc). The same look as in mcp_server.py, which is
    not imported for it: that would load the tool server."""
    wanted, found = os.fsencode(game), []
    for cmdline in Path("/proc").glob("[0-9]*/cmdline"):
        try:
            if wanted in cmdline.read_bytes().split(b"\0"):
                found.append(int(cmdline.parent.name))
        except OSError:  # it ended while we were looking
            pass
    return found


def folder_held(name: str) -> str:
    """Which other process has the game's run folder ("": none). A session would be paid for and then refused the folder
    (claim_folder() in mcp_server.py, whose lock file names its holder)."""
    path = RUNS / f".{name}.lock"
    if path.exists():
        with open(path, "a+") as lock:  # closed at once, so what it takes is given back
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                lock.seek(0)
                try:
                    holder = json.loads(lock.read())
                    who = f"process {holder['pid']}, since {holder['since']}"
                except (ValueError, KeyError, TypeError):
                    who = "it has not written which"
                return f"another process holds its run folder ({who})"
    if running := emulators_on(RUNS / name / "game.gba"):
        return f"an emulator still runs on its run folder (process {', '.join(map(str, running))})"
    return ""


SECTOR, SLOT_SECTORS, SIGNATURE = 0x1000, 14, 0x08012025  # app/include/save.h
SECTOR_DATA = 0xF80  # the bytes of a save block in one sector; SaveBlock2 is sector 0, SaveBlock1 begins at sector 1


def newest_save(data: bytes) -> dict[int, bytes] | None:
    """The sectors, by their id, of the last save in a game.sav; None while the file is not whole.

    The game writes its 14 sectors one after the other, each with the save's number at its end, in turn into one of two
    slots. So a slot with all 14 under one number is whole, and one with a mixture is being written, however long the
    emulator pauses in the middle. The file's time does not tell that, nor that a save is new: mGBA also writes the
    file when it loads a snapshot, and its clock behind the last sector when it ends."""
    slots = {}
    for slot in (0, 1):
        sectors = [data[at * SECTOR:(at + 1) * SECTOR] for at in range(slot * SLOT_SECTORS, (slot + 1) * SLOT_SECTORS)]
        if any(len(sector) < SECTOR for sector in sectors):
            return None
        ends = [struct.unpack("<H2xII", sector[-12:]) for sector in sectors]  # id, (checksum), signature, number
        if all(signature != SIGNATURE for _, signature, _ in ends):  # never written
            continue
        if {(signature, number) for _, signature, number in ends} != {(SIGNATURE, ends[0][2])} or {end[0] for end in ends} != set(range(SLOT_SECTORS)):
            return None
        slots[ends[0][2]] = {end[0]: sector for end, sector in zip(ends, sectors)}
    return slots[max(slots)] if slots else None


@functools.lru_cache(64)
def save_layout(folder: Path, _written: float) -> tuple[int, int, int]:
    """(the flags' place in SaveBlock1, the first Badge's flag, the play time's place in SaveBlock2) in this game's own ROM,
    from the table the players' tools read too (agents/mcp/play/game.py). _written: a run can be put on another ROM."""
    at = re.search(r"^ +0x0*([0-9a-f]+) +gMonotypeHarnessInfo$", (folder / "game.map").read_text(), re.M)
    if not at:
        raise ValueError("its game.map does not name gMonotypeHarnessInfo")
    with open(folder / "game.gba", "rb") as rom:
        rom.seek(int(at[1], 16) - 0x08000000)
        table = struct.unpack("<36H", rom.read(72))
    return table[1], table[2], table[17]


def badges_saved(folder: Path, data: bytes) -> tuple[int, int] | None:
    """(Badges, play time in seconds) that a game.sav itself holds; None while it is not whole."""
    sectors = newest_save(data)
    if sectors is None:
        return None
    flags_at, first, time_at = save_layout(folder, (folder / "game.gba").stat().st_mtime)
    flag = lambda number: sectors[1 + (at := flags_at + number // 8) // SECTOR_DATA][at % SECTOR_DATA] >> number % 8 & 1  # noqa: E731
    hours, minutes, seconds = struct.unpack_from("<HBB", sectors[0], time_at)
    return sum(flag(first + badge) for badge in range(8)), hours * 3600 + minutes * 60 + seconds


TOLD: set[tuple[str, str]] = set()  # what keep_badge() could not do, said once and not at every look


def keep_badge(name: str) -> None:
    """The game's save into badges/, once it holds a Badge that none kept there holds. The save itself says so, not
    status.json: that one keeps a Badge won after the last save when the game goes back to it (backup.py restore), and
    the next save would then be from before the Badge. Saved only: nothing starts a game from these files (the owner, Dec 30)."""
    folder = RUNS / name
    try:
        won, kept = status(name).get("badges", 0), max((save[0] for save in backup.badge_saves(folder)), default=0)
        if won > kept:
            data = (folder / "game.sav").read_bytes()
            held, played = badges_saved(folder, data) or (0, 0)
            if held > kept:
                rom = hashlib.sha1((folder / "game.gba").read_bytes()).hexdigest()
                backup.put(folder / "badges" / f"badge-{held}_played-{played}_rom-{rom}.sav", data)
        if won:
            backup.list_badges(folder)
    except Exception as error:  # whatever it is, the session it looks at is worth more than the copy; the next look tries again
        why = getattr(error, "strerror", None) or str(error) or type(error).__name__
        if (name, why) not in TOLD:
            TOLD.add((name, why))
            print(f"{time.strftime('%H:%M')} {name}: no save kept for its newest Badge so far: {why}", flush=True)


def drop_question(folder: Path) -> None:
    """What the interviewer (interview.py) left waiting was for a session that has ended: the next one was not asked."""
    left = False
    for file in ("ask.txt", "ask.asked.txt"):
        try:
            (folder / file).unlink()
            left = True
        except OSError:
            pass
    if left:  # the run is due again, not held up for an hour
        try:
            (folder / "ask.last.json").unlink()
        except OSError:
            pass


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
    if not shutil.which("claude"):  # the shell below would only end, and the launcher go on to the next game
        raise FileNotFoundError("claude is not installed here")
    drop_question(folder)
    with open(out, "w") as log:
        # Little thinking: the tools do the planning a turn needs. Haiku always thinks (two thirds of what the ten runs of
        # Dec 17 wrote), and low effort is its minimum. (MAX_THINKING_TOKENS=0, sent until Dec 23, turns thinking off, which the
        # newest models refuse.)
        # The 5-minute cache: a session's turns are seconds apart, and the 1-hour cache a subscription gets by default
        # is priced at 2x a token written against 1.25x.
        process = subprocess.Popen(["sh", "-c", WRITTEN_DOWN, str(player_file(name)), *command], cwd=HOME, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                   env={**os.environ, "CLAUDE_CODE_EFFORT_LEVEL": effort, **CLIENT_ENV})
        clock, moved = status(name)["playtime"], time.monotonic()
        while process.poll() is None:
            time.sleep(30)
            now = status(name)
            keep_badge(name)
            if now["playtime"] != clock:
                clock, moved = now["playtime"], time.monotonic()
            if now["state"] in OVER and time.monotonic() - moved > 300 or time.monotonic() - moved > STALL_SECONDS:
                if now["state"] == "playing":  # the game clock stood still for 20 minutes: a hang is a finding
                    with open(folder / "bugs.md", "a") as file:
                        file.write(f"- [(auto) session {number}, {now['badges']} badges] the game clock stood still for {STALL_SECONDS // 60} minutes: a hang or a tool that never came back.\n")
                process.terminate()  # finished but still talking, or going nowhere
                try:
                    process.wait(60)
                except subprocess.TimeoutExpired:
                    process.kill()
    keep_badge(name)  # a save made since the last look


def unrestored(name: str) -> bool:
    """A saved game of this name, and none in runs/ to go on with, as on a machine that was replaced: a session would
    begin a new game under the name of the saved one."""
    return backup.saved_game(name) and not all((RUNS / name / file).exists() for file in ("game.gba", "game.sav"))


def put_back(names: list[str]) -> str:
    return (f"{', '.join(names)}: saved in agents/saved_runs/ with no game in agents/runs/ to go on with; put it back with "
            f"`uv run agents/players/backup.py restore {' '.join(names)}` (first move aside any folder of that name in agents/runs/), "
            "or start a new game under a new --tag")


REFUSED: list[str] = []  # a job's games that got no session: said again when the launcher ends


def not_the_jobs_rom(name: str) -> str:
    """Why a game that has begun gets no session under a job ("": it may have one). JOB_ROM is the ROM that job_auth.py
    checked; without it, a start by hand, nothing is looked at."""
    job, copy = os.environ.get("JOB_ROM"), RUNS / name / "game.gba"
    if not job or status(name)["state"] in OVER or not copy.exists():
        return ""
    playing = hashlib.sha1(copy.read_bytes()).hexdigest()
    try:
        said = json.loads(facts_file(name).read_text())
        recorded = [said.get("rom_sha1_begun") or said.get("rom_sha1")]
    except (OSError, ValueError):  # a game put back from saved_runs/ has them in its status.json only
        said = status(name)
        # and what it was last played on: `restore` puts the built ROM beside a saved game of any ROM
        recorded = [said.get("rom_sha1_begun") or said.get("rom_sha1"), said.get("rom_sha1_playing")]
    known = [rom for rom in recorded if rom and rom != UNKNOWN]
    alone = "" if known else " (no ROM of it is recorded, so its game.gba alone is judged)"
    if others := [rom for rom in known if rom != job]:
        return (f"its record names ROM {others[0][:10]}, its game.gba is ROM {playing[:10]}, the job's ROM is {job[:10]}: move_run.sh "
                "changes the copy and not that record, so it starts again as a new game under a new --tag, or is left out of the round")
    if playing != job:
        return (f"it is on ROM {playing[:10]}, the job's ROM is {job[:10]}{alone}: move it with `sh agents/players/move_run.sh {name}` "
                "while nobody plays it, or leave it out of the round")
    if alone:
        print(f"{time.strftime('%H:%M')} {name}: on the job's ROM {job[:10]}{alone}", flush=True)
    return ""


def keep_backup(name: str) -> None:
    if why := backup.save(name):
        print(f"{time.strftime('%H:%M')} {name}: NOT backed up, the saved game stays as it is: {why}", flush=True)


def play(name: str, *job) -> bool:
    """One game, by one launcher: the lock is the kernel's, so a launcher that dies frees it, and the file it leaves
    means nothing. A player session can outlive its launcher: the game waits for that one too, or it would be paid for
    twice. False: the game was left alone, because it is played already, it has to be put back first (unrestored()),
    what it has used is not known (total_unknown()) or it is not on the job's ROM (not_the_jobs_rom())."""
    path = RUNS / f"{name}.sessions" / "lock"  # not in the run's own folder: the player's first `start` empties that one
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print(f"{time.strftime('%H:%M')} {name}: skipped, another launcher plays it", flush=True)
            return False
        if player_lives(name):  # under the lock: nobody else starts one meanwhile
            print(f"{time.strftime('%H:%M')} {name}: skipped, a player session whose launcher has ended still plays it", flush=True)
            return False
        if held := folder_held(name):
            print(f"{time.strftime('%H:%M')} {name}: skipped, {held}: a start after that process has ended plays it", flush=True)
            return False
        if unrestored(name):  # main() has looked before the first game; a folder can go while this one waits its turn
            print(f"{time.strftime('%H:%M')} skipped, {put_back([name])}", flush=True)
            return False
        if total_unknown(name):
            unread = f"agents/{'runs' if backup.said(RUNS / name) is None else 'saved_runs'}/{name}/status.json"
            print(f"{time.strftime('%H:%M')} {name}: not started: {unread} cannot be read and nothing else holds what the game's sessions "
                  f'used: write {{"used_tokens": N}}, with that number for N, into {used_file(name)}', flush=True)
            return False
        if why := not_the_jobs_rom(name):
            REFUSED.append(f"{time.strftime('%H:%M')} {name}: NOT PLAYED under this job, {why}")
            print(REFUSED[-1], flush=True)
            return False
        play_on(name, *job)
    return True


def used_file(name: str) -> Path:
    """Beside the sessions' logs: a cut-short status.json, or a run folder thrown away, leaves it."""
    return RUNS / f"{name}.sessions" / "used"


def totals(name: str) -> list[tuple[float, float | None]]:
    """(used_tokens, used_tokens_here) of each place that holds the game's total: its status.json, used_file() and the
    saved game's status.json. The saved one is passed over only where the game's own status.json holds a total."""
    def read(path: Path) -> tuple[float, float | None] | None:
        try:
            said = json.loads(path.read_text())
            kept, logs_then = said.get("used_tokens"), said.get("used_tokens_here")
        except (OSError, ValueError, AttributeError):
            return None
        return (kept, logs_then if isinstance(logs_then, (int, float)) else None) if isinstance(kept, (int, float)) else None

    own, beside, saved = map(read, (RUNS / name / "status.json", used_file(name), backup.SAVED / name / "status.json"))
    return [total for total in (own, beside, None if own else saved) if total]


def total_unknown(name: str) -> bool:
    """A game whose state file cannot be read, with its total nowhere else: any number would be a guess."""
    said = backup.said(RUNS / name)
    cut_short = said is None or not said and backup.said(backup.SAVED / name) is None
    return cut_short and not totals(name)


def used_before(name: str) -> tuple[int, int]:
    """(weighted tokens this game's sessions have used, those of them whose logs are in this machine's folder). The logs
    can be pruned or left on another machine, so totals() keeps the first number, and the second as it was then: what the
    logs hold beyond that is of a session nobody added up (its launcher was killed). The largest of these counts."""
    here = used = round(weighted(name)[1])
    for kept, logs_then in totals(name):
        used = max(used, kept + max(0, here - (here if logs_then is None else logs_then)))
    return used, here


def replace_with(path: Path, value: dict) -> None:
    """Whole or not at all: a write that is cut off leaves the file as it was."""
    temporary = path.with_name(path.name + ".launcher")
    temporary.write_text(json.dumps(value))
    temporary.replace(path)


def note_used(name: str, used: int, here: int) -> None:
    """Into used_file() and into status.json, which backup.py keeps and restores. Only between sessions, as write_facts()."""
    total = {"used_tokens": used, "used_tokens_here": here}
    used_file(name).parent.mkdir(parents=True, exist_ok=True)
    replace_with(used_file(name), total)
    path = RUNS / name / "status.json"
    try:
        said = json.loads(path.read_text())
    except (OSError, ValueError):  # not there before the player's first `start`, or cut short
        return
    replace_with(path, {**said, **total})


def spend_out(name: str, used: int, bound: int) -> None:
    """The run's state says that its bound ended it; its saves and notes stay."""
    path, said = RUNS / name / "status.json", status(name)
    if not path.exists():  # its sessions never began a game: a status.json here would keep a later one from beginning it
        return
    said.update(state="spent", why=f"its sessions used {used} thousand weighted tokens, and one game may use {bound}")
    ended = {"ended": utc()} if "started" in said else {}  # a game without facts gets none
    replace_with(path, {**said, **ended})
    keep_backup(name)


def play_on(name: str, kind: str, level: str, starter: int, model: str, until: int, sessions: int, budget: float, turns: int, effort: str = "low", plain: bool = False, bound: int = 0) -> None:
    """Sessions one after the other until the run is done or stuck, or has used `bound` thousand weighted tokens (0: no
    bound). Two in a row without play time: give up."""
    folder = RUNS / f"{name}.sessions"
    number, fruitless = len(list(folder.glob("session-*.json"))) if folder.exists() else 0, 0
    idle, progress = 0, status(name).get("progress_at")
    used, here = used_before(name)
    at_bound = lambda: bool(bound) and round(used / 1000) >= bound  # noqa: E731
    while status(name)["state"] not in OVER and number < sessions and fruitless < 2 and not (STOP_AT and time.time() > STOP_AT) and not at_bound():
        before = status(name)["playtime"]
        number += 1
        if backup.said(RUNS / name) is None:  # cut short: the player's tools fail on it, and write a new one where there is none
            (RUNS / name / "status.json").replace(RUNS / name / "status.json.cut-short")
        print(f"{time.strftime('%H:%M')} {name}: session {number} starts at {before // 3600}:{before % 3600 // 60:02d} of play, {status(name)['badges']} badges", flush=True)
        facts = facts_before(name, model, effort, temper(kind, starter, level))
        write_facts(name, facts)
        note_used(name, used, here)
        session(name, kind, level, starter, model, until, number, budget, turns, effort, plain)
        paid = round(weighted(name, f"session-{number}.json")[1])
        used, here = used + paid, here + paid
        note_used(name, used, here)
        if facts and status(name)["state"] in ("done", "stuck"):
            facts["ended"] = utc()
        write_facts(name, facts)
        other = status(name).get("type", kind) not in (kind, "?", "NONE")  # the agent picked another type at the start (NONE: not yet)
        if (RUNS / name / "status.json").exists() and not other:  # one that is thrown away is not saved: the next could not take its place
            keep_backup(name)  # saved_runs/ is in git: commit it now and then, a cloud machine can go at any time
        if other:  # begin again
            print(f"{time.strftime('%H:%M')} {name}: picked {status(name)['type']}, not {kind}; starting over", flush=True)
            shutil.rmtree(RUNS / name, ignore_errors=True)  # its sessions' logs stay: they were paid for and count toward the bound
            fruitless = 0
            continue
        if at_bound():  # before hold(): no waiting for a plan's window that no session will use
            break
        if hold(name) and status(name)["playtime"] == before:  # the plan's limit stopped it, not the game
            continue
        fruitless = fruitless + 1 if status(name)["playtime"] == before else 0
        # A frozen game still counts play time: a run burned 20 sessions at one frozen battle (Dec 17). Six sessions
        # without a new trainer, level, Badge or place end the run as stuck.
        now = status(name)
        idle = idle + 1 if now.get("progress_at") == progress else 0
        progress = now.get("progress_at")
        if idle >= 6 and now["state"] == "playing":
            replace_with(RUNS / name / "status.json", {**now, "state": "stuck", "why": "six sessions without a new trainer, level, Badge or place"})
            if facts:
                write_facts(name, {**facts, "ended": utc()})
                keep_backup(name)
    again = "stopped by the launcher: run the command again to go on"
    if at_bound() and status(name)["state"] not in OVER:
        print(f"{time.strftime('%H:%M')} {name}: no further session, {round(used / 1000)} of its {bound} thousand weighted tokens are used", flush=True)
        spend_out(name, round(used / 1000), bound)
        again = "at its bound, no game begun: this command starts nothing more, it goes on only when a person names a bound above what the game has used, or none"
    now = status(name)
    print(f"{time.strftime('%H:%M')} {name}: {now['state']}" + (f" ({now.get('why')})" if now.get("why") else "") +
          ("" if now["state"] in OVER else f", {again}"), flush=True)


def cost(name: str) -> tuple[int, int, float]:
    """(tool calls, weighted tokens in thousands, list price in dollars of the sessions that ended by themselves) over a run's sessions. Weighted as the plan counts them:
    input 1, cache writes 1.25, cache reads 0.1, output 5. A session that was stopped wrote no summary: its
    turns' own usage lines are added up instead."""
    calls, tokens, dollars = weighted(name)
    return calls, round(tokens / 1000), round(dollars, 2)


def weighted(name: str, logs: str = "session-*.json") -> tuple[int, float, float]:
    """cost() before it is rounded, over the session logs of that name."""
    calls, tokens, dollars = 0, 0.0, 0.0
    for path in (RUNS / f"{name}.sessions").glob(logs):
        seen, last = {}, None
        for line in path.read_text().splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if not isinstance(row, dict):  # a bare number or word is JSON too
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
    return calls, tokens, dollars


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


def with_the_others(path: Path, runs: list[dict]) -> list[dict]:
    """runs, and the table's rows of the games this report did not look at (another launcher's, another type, another
    machine's): a game keeps its row."""
    if not path.exists():
        return runs
    with open(path, newline="", errors="replace") as file:
        mine = {row["run"] for row in runs}
        return sorted(runs + [row for row in csv.DictReader(file) if row.get("run") and row["run"] not in mine], key=lambda row: row["run"])


def report(kinds: list[str], others: frozenset[str] = frozenset()) -> None:
    """The table and the CSVs. The runs in `others` are another launcher's, whose numbers are its own to report: the table
    keeps their rows as they stand, and nothing else here holds them."""
    RESULTS.mkdir(exist_ok=True)
    runs, battles, tries, moved, back = [], [], [], [], []
    for folder in sorted(RUNS.glob("*-*-[0-2]*")):
        named = re.fullmatch(r"([a-z]+)-(\w+)-([0-2])(?:-(\w+))?", folder.name)  # the last part is --tag
        if not named or named[2] not in LEVELS or (kinds and named[1].upper() not in kinds) or folder.name in others:
            continue
        kind, level, starter, _ = named.groups()
        spent = cost(folder.name)
        lines = lambda file: len((folder / file).read_text().splitlines()) if (folder / file).exists() else 0
        s = status(folder.name)
        begun, playing = s.get("rom_sha1_begun", UNKNOWN), s.get("rom_sha1_playing", UNKNOWN)
        if UNKNOWN not in (begun, playing):  # write_facts() writes both only for a game that has had two ROMs
            if begun != playing:
                moved.append(f"{folder.name}: began on ROM {begun[:10]}, plays ROM {playing[:10]}")
            else:
                back.append(f"{folder.name}: began on ROM {begun[:10]}, plays it again after another one")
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
    for name, rows in (("playthrough_runs.csv", with_the_others(RESULTS / "playthrough_runs.csv", runs)), ("playthrough_battles.csv", battles)):
        if rows:
            temporary = RESULTS / f".{name}.{os.getpid()}"  # whole or not at all: only the table holds other machines' rows
            with open(temporary, "w", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=list(dict.fromkeys(key for row in rows for key in row if key)), extrasaction="ignore")
                writer.writeheader()
                writer.writerows(rows)
            temporary.replace(RESULTS / name)
    gym_report(tries)
    # Every run's reports in one file to read, by kind: (bug), (issue), (idea); (auto) lines and older ones count as bugs.
    filed = [(r["run"], line[2:]) for r in runs if (RUNS / r["run"] / "bugs.md").exists() for line in (RUNS / r["run"] / "bugs.md").read_text().splitlines()]
    with open(RESULTS / "agent_reports.md", "w") as file:  # by kind, then by run: short lines for a phone
        file.write(f"# Agent reports, {time.strftime('%b %-d %H:%M')}\n\nUnchecked claims by the agents unless a ticket says otherwise.\n\n")
        for title, lines in (("On another ROM than they began with", moved), ("Back on the ROM they began with", back)):
            if lines:
                file.write(f"## {title} ({len(lines)})\n" + "".join(f"- {line}\n" for line in lines) + "\n")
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
    for line in moved + back:
        print(line)


def ktokens(text: str) -> int:
    if not re.fullmatch(r"[1-9][0-9]{0,4}", text) or int(text) > MOST_KTOKENS:
        raise argparse.ArgumentTypeError(f"{text!r} is not a whole number from 1 to {MOST_KTOKENS}")
    return int(text)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("types", nargs="*", help="types to play: FIRE WATER, or ALL")
    parser.add_argument("-j", type=int, default=3, help="runs at the same time (default 3)")
    parser.add_argument("--levels", nargs="+", default=list(LEVELS), choices=LEVELS)
    parser.add_argument("--starters", nargs="+", type=int, choices=[0, 1, 2], help="which starters: a start must say")
    # "none" is no model but the mark that none was named, and a start is refused with it. A default at all, because
    # check_config.py reads one here and compares it with agents/config/models.yaml.
    parser.add_argument("--model", default="none", help="the players' model: a start must say")
    parser.add_argument("--until", type=int, default=9, help="end a run at this many badges (a trial); default: the Hall of Fame")
    parser.add_argument("--sessions", type=int, default=400, help="most sessions for one run")
    parser.add_argument("--game-ktokens", type=ktokens, default=0, metavar="N", help="no further session of a run whose sessions "
                        f"have used this many thousand weighted tokens, 1 to {MOST_KTOKENS} (default: no bound)")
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
        missing = [f"--{name}" for name, given in (("model", args.model not in ("", "none")), ("starters", args.starters)) if not given]
        if missing and not args.check_draw:
            parser.exit(2, f"playthrough.py: a start must name {' and '.join(missing)}: there is no default\n")
        starters = args.starters or [0, 1, 2]  # only --check-draw comes here without them
        if args.draw is not None:  # before any player starts; a refusal is one line
            if not args.draw:  # an unset variable in a line: not the same as no draw
                parser.exit(2, 'playthrough.py: --draw "" names no file\n')
            try:
                DRAWN.update(read_draw(args.draw, [(kind, level, starter) for level in args.levels for starter in starters for kind in kinds]))
            except ValueError as why:
                parser.exit(2, f"playthrough.py: --draw: {why}\n")
        if args.check_draw:
            return
        checkout_commit()  # asked once, before the games run
        # One pool over every type, so -j runs are always going (50 runs: 17 types x 3 starters, -j 16).
        jobs = [(f"{kind.lower()}-{level}-{starter}" + (f"-{args.tag}" if args.tag else ""), kind, level, starter, args.model, args.until, args.sessions, args.budget, args.turns, args.effort, args.plain, args.game_ktokens)
                for level in args.levels for starter in starters for kind in kinds]
        # Before the first session, and for every game of the start: a start with some of them would hold their tag, and
        # the others could not be started beside it (batch.sh).
        if lost := [job[0] for job in jobs if unrestored(job[0])]:
            parser.exit(3, f"playthrough.py: nothing is started: {put_back(lost)}\n")
        try:
            with ThreadPoolExecutor(args.j) as pool:
                played = list(pool.map(lambda job: play(*job), jobs))
            mine = {job[0] for job, was_mine in zip(jobs, played) if was_mine}
            if mine:  # a launcher that played nothing has nothing to report
                report(kinds, frozenset(job[0] for job in jobs) - mine)
        finally:  # also when a game's session raised
            for line in REFUSED:  # again: the other games' lines have long buried it
                print(line, flush=True)
    else:
        report(kinds)


if __name__ == "__main__":
    main()
