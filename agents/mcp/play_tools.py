"""Tools for agents that play the whole game the way a player does (the playthrough runs, T4).

mcp_server.py's first tools are a gamepad and a camera: press, wait, screenshot. A full game played
with only those takes hundreds of thousands of calls. The tools here raise the level without
giving the agent anything a player doesn't have:
  - what is on screen arrives as text (state, look, the dialogue that was shown);
  - a walk is one call (walk_to finds the route, harness.lua's `path` walks it);
  - the waiting is done here (advance presses A through text and stops at every real decision).
Play goes through the buttons, but the tools also write the game's memory in a few places: the options of a
playthrough (books.py), its clock at the start (startup.py), a trainer's Pokémon left at 1 HP after five losses to them
(books.py), boulders that would need more than one push (travel.py), the last text before a talk (talking.py)
and a stuck counter in ROMs built before Dec 17 (screen.py).

It also keeps the books for each run, in agents/runs/NAME/:
  battles.csv   one row per battle: who, the party, the result, the game's own play time
  status.json   badges, play time, whether the run is done or stuck (playthrough.py reads it)
  journal.md    the agent's notes, so a new session can pick up after a crash
  bugs.md       what the agent reported, with a picture, a snapshot and the save of the moment (states/bug-N.*)
  album/        a picture of everything seen for the first time, listed in album.csv (album.py makes sheets of them)
  shown.csv     the pictures a reply showed the player (interview.py asks about looks only what is in it)

HOW IT READS THE GAME
  Addresses come from the build (game.map and game.syms, copied into the run's folder), and the
  layout of the game's structs from gMonotypeHarnessInfo (src/monotype/monotype.c), a table the compiler
  fills in. So a change to a struct can't silently shift what is read here.

WHERE WHAT IS (all in play/; each module's header says more, and what it needs from the others)
  Reading the game (no button is pressed)
    common.py     names and tables from the game's sources, the PLAY_* settings
    maps.py       the tiles, people and doors of each map; the route planner; rides; storms
    game.py       Game, one emulator's memory: player, people, bag, flags
    pokemon.py    Game on Pokémon: party, PC, the battle as it stands, how hard a move hits
    screen.py     Game on the screen: text, menus, and `advance` to the next decision
    books.py      Game on the run's books: album, journal, battles.csv, status.json, the stuck rule
    story.py      the quest log's line and the longer hints (change them with docs/STORY.md)
  Doing things with the buttons
    replies.py    what every tool that acts answers, and the news a reply must carry
    menus.py      battle boxes, START menu, bag, party screen, PC boxes
    rooms.py      the way through Fortree's gates and Mossdeep's statues, worked out before a step
    walking.py    walk_to, steps; field moves, floor switches, the rooms with a puzzle
    travel.py     go, sweep
    battles.py    battle; the automatic battler; new moves
    wild.py       train, catch
    services.py   buy, heal, save, fly
    team.py       pc, lead, use_item
    talking.py    interact, advance, answer, keys
  The other tools
    looking.py    state, look, todo, type_chart
    notes.py      bug, hint, note, notes
    startup.py    how a playthrough's run begins or goes on (open_run)
This file registers the tools on mcp_server (register) and names what other programs use of the parts.
"""

import csv
import functools
import inspect
import io
import os
import threading
import time
from pathlib import Path

from play import (battles, books, game as game_module, looking, menus, notes, pokemon, screen, services, startup, story,
                  talking, team, travel, walking, wild)
from play.replies import holdings, with_news
# What other programs use as play_tools.NAME (mcp_server.py, agents/players/lab.py, tests/play/check_play.py).
from play.books import UI_SCREENS
from play.common import ASK_HINTS, CALL_SECONDS
from play.game import Game, game, games, poll
from play.maps import Area, area, plan

__all__ = ["Area", "Game", "UI_SCREENS", "area", "game", "games", "plan", "poll", "register"]
gba = None  # mcp_server, set by register(): importing it here would load a second copy of it
PARTS = (battles, books, game_module, looking, menus, notes, pokemon, screen, services, startup, story, talking, team,
         travel, walking, wild)  # the modules with a `gba` of their own
PICTURES = os.environ.get("PLAY_PICTURES") == "1"  # the player is shown the pictures of new places, bosses, catches and evolutions
if os.environ.get("PLAY_TRACE"):  # a hung tool: `kill -USR1` the server writes every thread's stack to this file
    import faulthandler, signal
    faulthandler.register(signal.SIGUSR1, file=open(os.environ["PLAY_TRACE"], "w"), all_threads=True)


def shown(folder: Path, playtime: int, badges: int, new: list) -> None:
    """Add to the run's shown.csv one row for each picture a reply shows the player (`new`: (label, path) pairs), so that
    agents/players/interview.py asks about looks only what was seen. A file that can't be written stops no game."""
    try:
        path = folder / "shown.csv"
        header = not path.exists() or not path.stat().st_size  # empty: cut short by a crash
        with open(path, "a", newline="") as file:
            writer = csv.writer(file)
            if header:
                writer.writerow(["playtime", "badges", "label", "picture"])
            for label, picture in new:
                writer.writerow([playtime, badges, " ".join(label.split()), picture.name])
    except OSError:
        pass


def register(server) -> None:
    """Add the tools to mcp_server's MCP server. Called once by mcp_server.py."""
    global gba
    gba = server
    for part in PARTS:  # each part gets mcp_server this way: importing it there would load a second copy of it
        part.gba = server
    mcp = server.mcp
    def with_pictures(result):
        """The reply with what the player saw for the first time, two pictures at most, side by side as one (about 400 tokens):
        no turn is spent on asking for them, and a picture is paid for once a run, not at every step."""
        g = games.get(os.environ["PLAY_RUN"])
        if g is None or not g.fresh:
            return result
        new, g.fresh = g.fresh[-2:], []
        if not PICTURES or not isinstance(result, str):  # (a reply that has its own picture keeps to that one)
            return result
        sheet = gba.PILImage.new("RGB", (480 * len(new) + 8 * (len(new) - 1), 320), "white")
        for i, (_, path) in enumerate(new):
            with gba.PILImage.open(path) as picture:
                sheet.paste(picture.convert("RGB").resize((480, 320), gba.PILImage.NEAREST), (488 * i, 0))
        png = io.BytesIO()
        sheet.save(png, "PNG")
        shown(g.e.folder, g.status["playtime"], g.status["badges"], new)
        return [result + "\n(New things seen during this call, not what is up now: " + " | ".join(label for label, _ in new) + ")", gba.Image(data=png.getvalue(), format="png")]

    # One tool at a time: a call the client gave up on goes on here, and the next one then drove the same game (Dec 23: the
    # play clock was misread between two of its frames, and a run of 47 minutes was closed as "stuck for two hours").
    one_call = threading.RLock()
    if os.environ.get("PLAY_RUN"):
        # A playthrough session has one run, so its tools take no `name` (about 10 tokens less in each of a run's
        # 4,500 calls) and answer in plain text, not JSON (no `\n` for each line break, no output schema).
        class Slim:
            @staticmethod
            def tool():
                def add(fn):
                    sig = inspect.signature(fn)
                    def tool(**kw):
                        with one_call:
                            return with_pictures(fn(name=os.environ["PLAY_RUN"], **kw))
                    tool.__name__, tool.__doc__ = fn.__name__, fn.__doc__
                    tool.__signature__ = sig.replace(parameters=[v for k, v in sig.parameters.items() if k != "name"])
                    tool.__annotations__ = {k: v for k, v in fn.__annotations__.items() if k != "name"}
                    server.mcp.tool(structured_output=False)(tool)
                    return fn
                return add
        mcp = Slim

    def telling(fn):
        """fn, its reply carrying what the game told while it ran. (Only here: tools that call each other get one.)"""
        @functools.wraps(fn)
        def tool(name, *args, **kw):
            try:
                g = game(name)
            except gba.ToolError:  # no game running: the tool says what it has to
                return fn(name, *args, **kw)
            g.deadline = time.monotonic() + CALL_SECONDS
            before = holdings(g)
            reply = fn(name, *args, **kw)
            g = game(name)
            def asks(words):  # the interviewer's question, if one waits; a fault in it never costs a tool its reply
                try:  # (getattr: a running machine may take these files one at a time)
                    return getattr(g, "interview", lambda _: "")(words)
                except Exception:
                    return ""
            if isinstance(reply, list):  # words and a picture
                words = with_news(g, before, reply[0])
                return [words + asks(words)] + reply[1:]
            words = with_news(g, before, reply)
            return words + asks(words)
        return tool

    # In the order an agent's tool list shows them.
    tools = [looking.state, looking.look, walking.walk_to, travel.go, walking.steps, talking.interact, talking.advance,
             battles.battle, wild.train, travel.sweep, wild.catch, team.pc, talking.answer, team.lead, talking.keys, notes.bug,
             *([notes.hint] if ASK_HINTS else []), team.use_item, services.fly, services.buy, services.heal, services.save,
             looking.type_chart, looking.todo, notes.note, notes.notes]
    for tool in tools:
        mcp.tool()(telling(tool))
    server.open_run = startup.open_run
