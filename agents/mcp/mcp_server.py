# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
# (The block above is "inline script metadata". `uv run` reads it and installs
# these packages into a private environment before running the file, so there
# is no requirements.txt and nothing to install by hand.)
"""An MCP server that lets Claude play the ROM, with several agents at once.

WHAT MCP IS
  MCP (Model Context Protocol) is how Claude Code talks to outside tools. This
  file is an MCP *server*: a separate program that Claude Code starts (the
  command is in .mcp.json at the top of the repo) and talks to over its
  stdin/stdout, in JSON-RPC messages. Claude Code mostly asks two things:
    tools/list   "which tools do you have?"
    tools/call   "run this tool with these arguments"
  Each tool below is an ordinary Python function. MCPServer, from the official
  MCP SDK (version 2; it was called FastMCP in version 1), turns the function's
  name, docstring and type hints into the tool's name, description and argument
  schema. So the docstrings are written for Claude:
  they are what it reads when it decides how to call a tool. Because stdout
  carries the protocol, nothing in this file may print() to it.

HOW THE PIECES CONNECT
  Claude --MCP--> this server --TCP, one text line per command--> harness.lua inside mGBA
  Every tool takes an emulator name, so each agent can run its own copy of the game.

FILES
  agents/mcp/harness.lua    the script that runs inside each mGBA
  agents/mcp/setup.sh       one-time setup: downloads mGBA and uv
  agents/mcp/mgba/          the emulator (not in git)
  agents/runs/NAME/     one folder per emulator (not in git):
      game.gba, game.map    copies of the ROM and its symbol map, so a rebuild
                            doesn't change a game that's already running
      game.sav              the in-game save; copy it to keep a save
      shots/, states/       screenshots and save states
      mgba.log              mGBA's output, including harness.lua's messages
      ports.log             one line for each try that found its port taken (mgba.log is the last try's only)
  agents/runs/.NAME.lock    held by the job that has an emulator open on runs/NAME/
"""

import atexit
import ctypes
import fcntl
import io
import json
import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Iterator, TextIO

from mcp.server.mcpserver import Image, MCPServer
# ToolError is an error meant for Claude: its message goes back as the tool's
# result. Any other exception counts as a crash, and its message stays hidden.
from mcp.server.mcpserver.exceptions import ToolError
from PIL import Image as PILImage

REPO = Path(__file__).resolve().parents[2]
APP = REPO / "app"        # the game: its sources and the built ROM
AGENTS = REPO / "agents"  # this folder's parent
HERE = AGENTS / "mcp"
RUNS = AGENTS / "runs"    # one folder per emulator, not in git
RESULTS = AGENTS / "results"
SAVES = HERE / "saves"
HARNESS = HERE / "harness.lua"
# The emulator binary. Set the MGBA_QT environment variable to use another one.
MGBA = Path(os.environ.get("MGBA_QT", HERE / "mgba" / "usr" / "bin" / "mgba-qt"))


# ---------------------------------------------------------------------------
# What we know about the game: names and memory layout
# ---------------------------------------------------------------------------

def parse_names(path: str, pattern: str) -> dict[int, str]:
    """Map numbers to names from a C header, e.g. {13: "GRASS"}. The first name for a number wins."""
    names: dict[int, str] = {}
    for name, number in re.findall(pattern, (APP / path).read_text(), re.MULTILINE):
        names.setdefault(int(number), name)
    return names


TYPE_NAMES = parse_names("include/constants/pokemon.h", r"^\s+TYPE_(\w+) = (\d+),")
SPECIES_NAMES = parse_names("include/constants/species.h", r"^\s+SPECIES_(\w+) = (\d+),")

# The layout of the game's data, from include/pokemon.h unless noted.
POKEMON_SIZE = 100         # sizeof(struct Pokemon): an 80-byte BoxPokemon + 20 bytes of party-only stats
PARTY_SIZE = 6
SPECIES_INFO_SIZE = 0x108  # sizeof(struct SpeciesInfo), measured in the ROM (the source comment's 0xC4 is out of date)
SPECIES_INFO_TYPES = 6     # offsetof(struct SpeciesInfo, types): right after the six base stats
ROM_START = 0x08000000     # where the cartridge starts in the GBA's address space

# A Pokémon's 48 bytes of "secure" data are 4 blocks of 12 bytes, stored in one
# of 24 orders picked by personality % 24. This list (the first row of
# sSubstructOffsets in src/pokemon.c) says where block 0 sits: it holds the species.
GROWTH_BLOCK_POSITION = [0, 0, 0, 0, 0, 0, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3]


def load_symbols(map_file: Path) -> dict[str, int]:
    """Read the linker's map file: the address of every global variable and function."""
    symbols: dict[str, int] = {}
    text = map_file.read_text(errors="replace")
    for address, name in re.findall(r"^\s+0x([0-9a-f]{8})\s+(\w+)\s*$", text, re.MULTILINE):
        symbols.setdefault(name, int(address, 16))
    return symbols


def describe_pokemon(slot: bytes, types_of) -> str | None:
    """Decode one 100-byte party slot into a line like "CHARMANDER Lv5 HP 19/19 FIRE", or None if it's empty."""
    personality, ot_id = struct.unpack_from("<II", slot, 0)
    flags = slot[19]  # bit 1: hasSpecies, bit 2: isEgg
    if not flags & 0b010:
        return None
    # The secure data is encrypted: each 4-byte word is XORed with personality ^ otId.
    key = personality ^ ot_id
    words = [word ^ key for word in struct.unpack_from("<12I", slot, 32)]
    # The game keeps a checksum of the decrypted data: the sum of its 16-bit halves.
    # A mismatch means the slot is corrupt, or this decoder no longer matches include/pokemon.h.
    (checksum,) = struct.unpack_from("<H", slot, 28)
    if sum((word & 0xFFFF) + (word >> 16) for word in words) & 0xFFFF != checksum:
        return "?? checksum mismatch: corrupt, or the struct layout changed"
    growth = GROWTH_BLOCK_POSITION[personality % 24]
    species = words[growth * 3] & 0x7FF  # 3 words per block; the species is the low 11 bits
    name = SPECIES_NAMES.get(species, f"species {species}")
    if flags & 0b100:
        return f"(egg) {name}"
    level = slot[84]
    hp, max_hp = struct.unpack_from("<HH", slot, 86)
    return f"{name} Lv{level} HP {hp}/{max_hp} {'/'.join(types_of(species))}"


# ---------------------------------------------------------------------------
# One running emulator
# ---------------------------------------------------------------------------

class Emulator:
    """One running copy of the game: an mGBA process and the socket to its harness.lua."""

    def __init__(self, name: str, folder: Path, process: subprocess.Popen, connection: socket.socket):
        self.name, self.folder, self.process = name, folder, process
        self.connection = connection
        self.replies = connection.makefile("r", encoding="ascii")  # read the socket line by line
        self.lock = threading.Lock()  # one command at a time, even if two agents share this emulator
        self.shots = 0
        self.claim: TextIO | None = None  # claim_folder's lock, set by launch() and given up by close()
        self.rom = (folder / "game.gba").read_bytes()
        self.symbols = load_symbols(folder / "game.map")
        self.functions = {address: symbol for symbol, address in self.symbols.items()}

    def command(self, line: str) -> str:
        """Send one command line to harness.lua and return its reply, minus the "ok"."""
        with self.lock:
            self.connection.sendall(line.encode() + b"\n")
            reply = self.replies.readline().strip()
        if reply == "ok" or reply.startswith("ok "):
            return reply[3:]
        raise ToolError(f"{self.name}: {reply or 'mGBA stopped; see ' + str(self.folder / 'mgba.log')}")

    def read(self, address: int, length: int) -> bytes:
        return bytes.fromhex(self.command(f"read {address:x} {length}"))

    def write(self, address: int, data: bytes) -> None:
        self.command(f"write {address:x} {data.hex()}")

    def types_of(self, species: int) -> list[str]:
        """A species' types, read from the ROM's species table (gSpeciesInfo)."""
        at = self.symbols["gSpeciesInfo"] - ROM_START + species * SPECIES_INFO_SIZE + SPECIES_INFO_TYPES
        # dict.fromkeys drops the repeat: single-type species store their type twice.
        return [TYPE_NAMES.get(t, str(t)) for t in dict.fromkeys(self.rom[at:at + 2])]

    def check_layout(self) -> None:
        """Fail loudly, instead of reporting wrong types, if the species table changed shape."""
        if self.types_of(1) != ["GRASS", "POISON"]:  # species 1 is Bulbasaur
            raise ToolError("gSpeciesInfo layout changed: re-measure SPECIES_INFO_SIZE in mcp_server.py")

    def screenshot(self, scale: int) -> Image:
        self.shots += 1
        path = self.folder / "shots" / f"{self.shots:04d}.png"
        self.command(f"screenshot {path}")
        # The GBA screen is 240x160. Scaling it up (nearest-neighbour keeps the
        # pixels sharp) makes the small game font easier for Claude to read.
        with PILImage.open(path) as small:
            big = small.resize((small.width * scale, small.height * scale), PILImage.NEAREST)
        png = io.BytesIO()
        big.save(png, "PNG")
        # MCPServer turns an Image into MCP "image content", which Claude sees as a picture.
        return Image(data=png.getvalue(), format="png")

    def close(self) -> None:
        try:
            self.command("quit")
            self.process.wait(timeout=5)  # let mGBA exit on its own, so it finishes writing game.sav
        except Exception:
            pass  # it may already be gone, or stuck
        if self.process.poll() is None:
            self.process.kill()
            self.process.wait()
        if self.claim:
            self.claim.close()  # only now, with mGBA gone, is the folder free for another job


def free_port() -> int:
    """Ask the operating system for an unused port, so every emulator gets its own."""
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


# The probe above is closed again before mGBA binds its number, so two starts at the same moment can be given one port,
# and the loser connects to the winner's harness (TLS-328). Within this process a number is handed out once until its
# start is over; another process's emulator is found out by connect_to_harness, and the start then takes a new port.
PORT_TRIES = 3
port_lock = threading.Lock()
starting_ports: set[int] = set()


def take_port() -> int:
    with port_lock:
        while (port := free_port()) in starting_ports:
            pass
        starting_ports.add(port)
        return port


NET_TCP = Path("/proc/net/tcp")  # the system's table of sockets (tests/play/check_server.py points it elsewhere)


def process_tree(pid: int) -> Iterator[int]:
    """`pid`, then every process still running below it (/proc/*/stat: "PID (name) STATE PARENT ...")."""
    yield pid  # the usual emulator: the rest is read only if the caller goes on
    children: dict[int, list[int]] = {}
    for entry in os.listdir("/proc"):
        if entry.isdigit():
            try:
                state, parent = Path(f"/proc/{entry}/stat").read_bytes().rpartition(b")")[2].split()[:2]
            except (OSError, ValueError):
                continue  # it ended while we were looking
            if state != b"Z":
                children.setdefault(int(parent), []).append(int(entry))
    below = children.pop(pid, [])
    while below:
        child = below.pop()
        yield child
        below += children.pop(child, [])


def listens(pid: int, port: int) -> bool | None:
    """Whether the emulator started as process `pid` listens on this port: that process, or one below it (a wrapper
    script that does not exec). False: somebody else listens there. None: /proc cannot tell (no table, a table that
    lists no listener on the port, open files that may not be read)."""
    unreadable = False
    try:
        rows = [row.split() for row in NET_TCP.read_text().splitlines()[1:]]
        sockets = {f"socket:[{row[9]}]" for row in rows if row[1].endswith(f":{port:04X}") and row[3] == "0A"}  # 0A: LISTEN
        if not sockets:
            return None
        for process in process_tree(pid):
            try:
                for fd in os.listdir(f"/proc/{process}/fd"):
                    try:
                        if os.readlink(f"/proc/{process}/fd/{fd}") in sockets:
                            return True
                    except FileNotFoundError:
                        pass  # closed while we were looking
            except (FileNotFoundError, ProcessLookupError):
                pass  # the process ended while we were looking
            except OSError:
                unreadable = True
    except (OSError, IndexError):
        return None
    return None if unreadable else False


def connect_to_harness(process: subprocess.Popen, port: int, log: Path) -> socket.socket | None:
    """Connect to the harness.lua of this mGBA, never to another's. None: the port is another's, start again."""
    # harness.lua opens its port a moment after mGBA starts, so retry until it answers.
    deadline = time.monotonic() + 30
    while True:
        ended = process.poll() is not None  # before the log is read: its last line is then in it
        if "address in use" in log.read_text(errors="replace"):
            return None
        if ended:
            raise ToolError(f"mGBA exited while starting; see {log}")
        ours = listens(process.pid, port)
        if ours is not False:  # None: /proc cannot tell, so connect and see, as before TLS-328
            try:
                connection = socket.create_connection(("127.0.0.1", port), timeout=1)
            except OSError:
                pass
            else:
                if ours or listens(process.pid, port) is not False:
                    return connection
                connection.close()  # another's listener appeared between the look and the connect
        if time.monotonic() > deadline:
            raise ToolError(f"harness.lua never answered; see {log}")
        time.sleep(0.2)


display_lock = threading.Lock()  # smoke.py and sim.py launch several emulators at once
hidden_display: subprocess.Popen | None = None


@atexit.register
def stop_display() -> None:
    # Exit handlers run last-registered first: this one is registered before the one that closes
    # the emulators, so they finish writing game.sav while their display is still there.
    if hidden_display:
        hidden_display.terminate()


def ensure_display() -> None:
    """Without a screen (a cloud container), start one hidden display for all of this program's emulators."""
    global hidden_display
    with display_lock:
        display = os.environ.get("DISPLAY", "")
        # .mcp.json passes ":0" even where nothing runs there, and a display that died (a paused
        # container) leaves its socket file behind: so try to connect.
        local = re.fullmatch(r":(\d+)(\.\d+)?", display)
        if display and not local:
            return  # another machine's display, e.g. over ssh
        if local:
            with socket.socket(socket.AF_UNIX) as probe:
                if probe.connect_ex(f"/tmp/.X11-unix/X{local[1]}") == 0:
                    return
        if not shutil.which("Xvfb"):
            return  # let mGBA say what is wrong in mgba.log
        # -displayfd: Xvfb picks a free number itself and prints it once it is ready.
        hidden_display = subprocess.Popen(["Xvfb", "-displayfd", "1", "-screen", "0", "1280x1024x24", "-nolisten", "tcp"],
                                          stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
        number = hidden_display.stdout.readline().strip()
        if not number:
            raise ToolError("Xvfb (the hidden display) did not start")
        os.environ["DISPLAY"] = f":{number}"


def hide_windows() -> None:
    """Takes the emulators' windows off our own hidden display: a window that is not there is not painted, and the
    painting took as much of the processor as the game."""
    if hidden_display is None:
        return  # a real screen: leave it alone
    try:
        x11 = ctypes.CDLL("libX11.so.6")
    except OSError:
        return  # slower, nothing worse
    x11.XOpenDisplay.restype, x11.XDefaultRootWindow.restype = ctypes.c_void_p, ctypes.c_ulong
    display = ctypes.c_void_p(x11.XOpenDisplay(os.environ["DISPLAY"].encode()))
    if not display:
        return
    root, parent, children, count = ctypes.c_ulong(), ctypes.c_ulong(), ctypes.POINTER(ctypes.c_ulong)(), ctypes.c_uint()
    x11.XQueryTree(display, ctypes.c_ulong(x11.XDefaultRootWindow(display)), *(ctypes.byref(v) for v in (root, parent, children, count)))
    for i in range(count.value):
        x11.XUnmapWindow(display, ctypes.c_ulong(children[i]))
    x11.XSync(display, 0)
    x11.XCloseDisplay(display)


def emulators_on(game: Path) -> list[int]:
    """The processes whose command line names this game file: the emulators started on a run folder, by this program or
    any other. Read from /proc (Linux, WSL); without it, none are found."""
    wanted, found = os.fsencode(game), []
    for cmdline in Path("/proc").glob("[0-9]*/cmdline"):
        try:
            if wanted in cmdline.read_bytes().split(b"\0"):
                found.append(int(cmdline.parent.name))
        except OSError:
            pass  # it ended while we were looking
    return found


CLAIM_WAIT = 10  # seconds one start waits for a folder that is just being given up
CLAIM_TRIES = 3  # refused starts of one name, one after another, before the name is given up
CLAIM_SECONDS = 60  # or this long since the first of them, whichever comes first
CLAIM_FORGET = 600  # a refusal older than this is forgotten: the next one starts a new count
GIVEN_UP_EXIT = 75  # the exit code of a script that RunFolderGivenUp ends


class RunFolderGivenUp(SystemExit):
    """A run folder stayed in use past the limit: stop asking for it. A SystemExit and not a ToolError, on purpose.
    The simulator's worker starts again on every ToolError and OSError, with no limit, and its file is part of the
    experiment hash, so the limit is here. In a worker's thread this ends that worker: the simulator's other workers
    fight its share, and if every worker is refused the run ends with its fights MISSING and a failure. A script
    that calls launch() itself ends with the exit code GIVEN_UP_EXIT. The start tool turns it into a ToolError."""

    def __init__(self, message: str) -> None:
        super().__init__(GIVEN_UP_EXIT)
        self.message = message

    def __str__(self) -> str:
        return self.message


def read_json(path: Path) -> dict:
    try:
        value = json.loads(path.read_text())
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError):
        return {}


def counted(record: Path) -> dict:
    """The count of refusals as its record has it; a new count when the record is missing, damaged or forgotten."""
    state, now = read_json(record), time.time()
    whole = (type(state.get("tries")) is int and type(state.get("given_up")) is bool and isinstance(state.get("askers"), list)
             and all(type(state.get(key)) in (int, float) for key in ("first", "last")))
    return state if whole and now - state["last"] <= CLAIM_FORGET else {"tries": 0, "first": now, "last": now, "given_up": False, "askers": []}


def count_guard(folder: Path) -> TextIO:
    """Held while a folder's count is read and written, so that jobs refused at the same moment count one by one."""
    guard = open(folder.parent / f".{folder.name}.refused.lock", "a")
    fcntl.flock(guard, fcntl.LOCK_EX)
    return guard


def refuse(folder: Path, running: list[int]) -> None:
    """Count one refused start of this name, in runs/.NAME.refused.json, so a job that is started again goes on
    counting. Past the limit the name is given up: one line in runs/refused.jsonl, the reason on stderr, and
    RunFolderGivenUp, now and for every later start while the folder is in use and the count is not forgotten.
    A count that cannot be written is given up at once: no error here may send a caller round its loop again."""
    record, now = folder.parent / f".{folder.name}.refused.json", time.time()
    holder = read_json(folder.parent / f".{folder.name}.lock")
    pids = ", ".join(map(str, running))
    who = (f"process {pids} is still playing in {folder}" if running else
           f"another job has {folder} open" + (f" (process {holder['pid']}, since {holder['since']})" if "pid" in holder and "since" in holder else ""))
    kill = f" If no job owns it any more: kill {pids}" if running else ""
    unkept = ""
    try:
        with count_guard(folder):
            state, now = counted(record), time.time()  # in this order: a new count starts before `now`
            first_time = not state["given_up"]
            state.update(tries=state["tries"] + 1, last=now, held_by=who, holder_pid=None if running else holder.get("pid"),
                         askers=sorted({*state["askers"][-50:], os.getpid()}, key=str))
            state["given_up"] = state["given_up"] or state["tries"] >= CLAIM_TRIES or now - state["first"] >= CLAIM_SECONDS
            scratch = record.parent / f"{record.name}.{os.getpid()}.tmp"
            scratch.write_text(json.dumps(state))
            os.replace(scratch, record)  # whole or not at all: another job never reads half a count
    except OSError as error:
        state, first_time = {"tries": 1, "first": now, "given_up": True}, True
        unkept = f" The count of refusals could not be written ({type(error).__name__}), so this is the only try."
    waited = round(now - state["first"])
    in_use = f"The run {folder.name!r} is in use: {who}, so nothing there was changed."
    if not state["given_up"]:
        raise ToolError(f"{in_use} Stop it in the job that started it, wait for that job to end, or use another name.{kill}")
    message = (f"{in_use} Given up after {state['tries']} refused starts in {waited} s (the limit is {CLAIM_TRIES} starts or "
               f"{CLAIM_SECONDS} s): do not ask for it again.{unkept} End the job that holds it, or use another name where the job "
               f"may; a session that plays only this run stops here and reports.{kill}")
    if first_time:  # one line for the failure, not one for every start asked after it
        stamp = lambda seconds: time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(seconds))  # noqa: E731
        try:
            with open(folder.parent / "refused.jsonl", "a") as log:
                log.write(json.dumps({"run": folder.name, "state": "given up", "tries": state["tries"], "seconds": waited,
                                      "first_refused": stamp(state["first"]), "given_up": stamp(now), "held_by": who,
                                      "held_since": holder.get("since") if not running else None, "asked_by": os.getpid()}) + "\n")
        except OSError:
            pass  # the reason still goes to stderr and to the caller
    print(message, file=sys.stderr, flush=True)
    raise RunFolderGivenUp(message)


def claim_folder(folder: Path) -> TextIO:
    """Run folders have fixed names, so a second job of one kind would empty the folder under the first one's game.
    A job holds a lock on runs/.NAME.lock from before its mGBA starts until close(), or until the start fails, and
    writes its process and the time into that file. Between a close() and the job's next start (the simulator every
    150 fights, the story check's second try) the folder is nobody's. /proc also shows an emulator that outlived its
    job. A folder that is just being given up gets CLAIM_WAIT seconds; then the start is refused (a ToolError). After
    CLAIM_TRIES refusals in a row, or CLAIM_SECONDS, the name is given up (refuse() says how): every later start of
    it, by any process, is refused at once while the folder is in use. The count ends when a job gets the folder
    (but not when the holder that other jobs were refused by starts its own next game), or CLAIM_FORGET seconds
    after the last refusal. Returns the lock: closing it frees the folder."""
    folder.parent.mkdir(parents=True, exist_ok=True)
    lock = open(folder.parent / f".{folder.name}.lock", "a")  # beside the folder: a fresh start empties that one
    record = folder.parent / f".{folder.name}.refused.json"
    deadline = time.monotonic() + (0 if counted(record)["given_up"] else CLAIM_WAIT)
    while True:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            locked = True
        except BlockingIOError:
            locked = False
        running = emulators_on(folder / "game.gba")
        if locked and not running:
            try:
                with count_guard(folder):
                    state = counted(record)
                    others = [pid for pid in state["askers"] if pid != os.getpid()]
                    if not (state.get("holder_pid") == os.getpid() and others):  # see the docstring's "but not when"
                        record.unlink(missing_ok=True)
            except OSError:
                pass
            lock.truncate(0)
            lock.write(json.dumps({"pid": os.getpid(), "since": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}))
            lock.flush()
            return lock
        if time.monotonic() >= deadline:
            lock.close()
            refuse(folder, running)
        time.sleep(0.2)


def launch(name: str, save: str | None, keep: bool = False, unseen: bool = False) -> Emulator:
    """Copy the current build into runs/NAME/, start mGBA with harness.lua, and connect to it.
    With keep, runs/NAME/ is used as it is: its own copy of the ROM, its game.sav and its snapshots.
    unseen: draw nothing (the simulator: nobody looks, and it plays twice as fast). A screenshot shows an old frame."""
    if not MGBA.exists():
        raise ToolError(f"No emulator at {MGBA}. Run agents/mcp/setup.sh first.")
    claim = claim_folder(RUNS / name)  # before anything in it is deleted or written over, and with keep: one game a folder
    try:
        emulator = open_emulator(name, save, keep, unseen)
    except BaseException:
        claim.close()
        raise
    emulator.claim = claim
    return emulator


def open_emulator(name: str, save: str | None, keep: bool, unseen: bool) -> Emulator:
    """launch()'s work, once the run folder is this job's."""
    folder = RUNS / name
    if not (keep and (folder / "game.gba").exists()):
        if folder.exists():
            shutil.rmtree(folder)  # start fresh: an old game.sav would load otherwise
        (folder / "shots").mkdir(parents=True)
        (folder / "states").mkdir()
        shutil.copy(APP / "pokeemerald.gba", folder / "game.gba")
        shutil.copy(APP / "pokeemerald.map", folder / "game.map")
        # nm lists every function and the variables game.map leaves out (those local to one file): the player tools (play/game.py) need both.
        (folder / "game.syms").write_text(subprocess.run(["nm", str(APP / "pokeemerald.elf")], capture_output=True, text=True, check=True).stdout)
        save = save or None
    else:
        save = None
    if save:
        shutil.copy(save, folder / "game.sav")  # mGBA loads game.sav because it sits next to game.gba

    # Environment variables for mGBA: harness.lua reads HARNESS_PORT, and a
    # config folder per emulator keeps their settings files from colliding.
    # Every emulator opens a window (WSLg shows it on the PC). The AppImage's Qt has no
    # "offscreen" mode, so where there is no screen, ensure_display gives it a hidden one.
    ensure_display()
    if unseen:  # the plain way of painting the window: the usual one (OpenGL, without a graphics card) took more of the processor than the game
        (folder / "config" / "mgba").mkdir(parents=True, exist_ok=True)
        (folder / "config" / "mgba" / "qt.ini").write_text("[General]\ndisplayDriver=0\n")
    tried: list[int] = []
    while len(tried) < PORT_TRIES:
        port = take_port()
        tried.append(port)
        try:
            env = dict(os.environ, HARNESS_PORT=str(port), XDG_CONFIG_HOME=str(folder / "config"))
            with open(folder / "mgba.log", "w") as log:
                process = subprocess.Popen(
                    [str(MGBA), "--script", str(HARNESS),
                     "-C", "mute=1",                             # no sound
                     "-C", "audioSync=0", "-C", "videoSync=0",   # don't hold the game to 60 fps: waits finish sooner
                     *(("-C", "frameskip=100000") if unseen else ()),
                     str(folder / "game.gba")],
                    env=env, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
            try:
                connection = connect_to_harness(process, port, folder / "mgba.log")
                if connection is None:
                    process.kill()
                    process.wait()
                    with open(folder / "ports.log", "a") as clashes:  # kept: the next try writes mgba.log over
                        print(f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} port {port} was in use "
                              f"(try {len(tried)} of {PORT_TRIES})", file=clashes)
                    continue
                connection.settimeout(600)  # a long wait can take a while, but a hang shouldn't block forever
                emulator = Emulator(name, folder, process, connection)
                emulator.command("ping")
                emulator.check_layout()
                if unseen:
                    hide_windows()
                return emulator
            except BaseException:  # no start, no emulator: one left running would keep the folder in use
                process.kill()
                process.wait()  # gone before launch() gives the folder up
                raise
        finally:
            with port_lock:
                starting_ports.discard(port)
    raise ToolError(f"mGBA exited while starting; see {folder / 'mgba.log'} (ports tried, each in use: {', '.join(map(str, tried))})")


# ---------------------------------------------------------------------------
# The MCP server and its tools
# ---------------------------------------------------------------------------

mcp = MCPServer("gba")
emulators: dict[str, Emulator] = {}
registry_lock = threading.Lock()  # start() and stop() change `emulators` one at a time
opening = threading.RLock()        # get() starting a playthrough's emulator (open_run calls get() again)


def get(name: str) -> Emulator:
    name = os.environ.get("PLAY_RUN", name)  # a playthrough session has one run: agents put a person's name here now and then, a wasted call
    if name not in emulators and os.environ.get("PLAY_RUN") == name and "open_run" in globals():
        with opening:  # a playthrough session: the first tool call starts the emulator where the run left off
            if name not in emulators:
                open_run(name)
    if name not in emulators:
        raise ToolError(f"No emulator named {name!r}. Running: {', '.join(emulators) or 'none'}.")
    return emulators[name]


def after_frames(emulator: Emulator, frame: str, look: bool):
    """The reply for press and wait: the frame number, plus a screenshot if asked.
    A list becomes several pieces of content: here, text and then an image."""
    over = play_tools.poll(emulator)  # the run's books: battles, progress, the stuck rule
    if not look:
        return f"frame {frame}{over}"
    return [f"frame {frame}{over}", emulator.screenshot(2)]


# Each @mcp.tool() below becomes one tool. MCPServer runs plain `def` tools on
# worker threads, so while one agent's tool waits on its emulator, other agents'
# calls keep running. Locks keep shared things (the registry, each socket) safe.

@mcp.tool()
def start(name: str, save: str | None = None, resume: bool = False) -> str:
    """Start an emulator running the ROM, from the title screen. It opens in a window on the PC.

    name: a short label you choose, like "fire-run" (letters, digits, - and _). Pass it
          to every other tool. Starting replaces agents/runs/<name>/ if it exists, unless resume is True.
          It is refused, resume or not, while another job has that folder open or an emulator still runs on it.
    save: optional path to an in-game save (.sav), e.g. from a bug report, to continue from.
    resume: continue the run in agents/runs/<name>/ after a crash or a new session. The game goes
          back to its last snapshot (taken about every 30 seconds of play). If no snapshot loads, you
          are at the title screen: choose CONTINUE to go on from your last in-game save.
    """
    if not re.fullmatch(r"[\w-]+", name):
        raise ToolError("Use only letters, digits, - and _ in the name.")
    if os.environ.get("PLAY_RUN", name) != name:  # a playthrough session plays its own run, never a side copy
        raise ToolError(f"This session plays {os.environ['PLAY_RUN']!r} only. Call start(name={os.environ['PLAY_RUN']!r}, resume=True).")
    if "PLAY_UNTIL_BADGES" in os.environ and not resume and (RUNS / name / "status.json").exists():
        # A playthrough agent that forgot it was resuming: starting fresh would erase its run.
        raise ToolError(f"The run {name!r} already exists. Call start(name={name!r}, resume=True) to continue it.")
    with registry_lock:
        if name in emulators:
            raise ToolError(f"{name!r} is already running.")
        existed = resume and (RUNS / name / "game.gba").exists()
        try:
            emulators[name] = emulator = launch(name, save, keep=resume)
        except RunFolderGivenUp as given_up:  # a player gets an answer it can read; the server itself goes on
            raise ToolError(str(given_up)) from None
    states = emulator.folder / "states" / "auto.ss"
    loaded = ""
    if existed:
        # Two snapshots are written in turn, so if the PC crashed while one was being written, the other is whole.
        for snapshot in sorted(states.parent.glob("auto.ss.[01]"), key=lambda p: p.stat().st_mtime, reverse=True):
            try:
                emulator.command(f"loadstate {snapshot}")
                loaded = " Back at the last snapshot: call `notes`, then `state`."
                break
            except ToolError:
                continue
        loaded = loaded or " No snapshot loaded: you are at the title screen. Choose CONTINUE, then call `notes`."
    emulator.command(f"autostate {states} 1800")
    return f"Started {name}.{loaded} Its files are in {emulator.folder}"


@mcp.tool()
def press(name: str, buttons: str, times: int = 1, hold: int = 4, release: int = 8, look: bool = False):
    """Press buttons, then let the game run. Returns the frame number, and a screenshot if look is True.

    buttons: A, B, START, SELECT, UP, DOWN, LEFT, RIGHT, L or R. Join with + to press together: "B+UP".
    times: how many presses in a row (e.g. 5 to skip through text).
    hold: frames to hold the buttons. 60 frames = 1 second. Walking one tile takes about 16.
    release: frames to wait after letting go, before the next press or the screenshot.
    look: return a screenshot after the last press.
    """
    if not 1 <= times <= 100:
        raise ToolError("times must be 1 to 100.")
    emulator = get(name)
    for _ in range(times):
        frame = emulator.command(f"press {buttons} {hold} {release}")
    return after_frames(emulator, frame, look)


@mcp.tool()
def wait(name: str, frames: int = 60, look: bool = False):
    """Let the game run without pressing anything. 60 frames = 1 second.
    The game is paused between tool calls, so it only moves when you press or wait."""
    emulator = get(name)
    frame = emulator.command(f"wait {frames}")
    return after_frames(emulator, frame, look)


@mcp.tool()
def screenshot(name: str, scale: int = 2) -> Image:
    """See the screen, scaled up `scale` times. Also saved in agents/runs/<name>/shots/ for reports."""
    return get(name).screenshot(scale)


@mcp.tool()
def party(name: str) -> str:
    """Your party, read straight from the game's memory: species, level, HP and types of each Pokémon."""
    emulator = get(name)
    data = emulator.read(emulator.symbols["gParties"], PARTY_SIZE * POKEMON_SIZE)
    lines = []
    for i in range(PARTY_SIZE):
        line = describe_pokemon(data[i * POKEMON_SIZE:(i + 1) * POKEMON_SIZE], emulator.types_of)
        if line:
            lines.append(f"{i + 1}. {line}")
    return "\n".join(lines) or "The party is empty."


@mcp.tool()
def status(name: str) -> str:
    """Where the game is, without the cost of a screenshot: the frame number and the current screen.
    The screen is the function in gMain.callback2: CB2_Overworld means walking around the map,
    BattleMainCB2 means a battle, and menus have their own names."""
    emulator = get(name)
    frame = emulator.command("frame")
    (callback,) = struct.unpack("<I", emulator.read(emulator.symbols["gMain"] + 4, 4))
    # Function pointers to Thumb code have bit 0 set; the map file lists the even address.
    screen = emulator.functions.get(callback & ~1, hex(callback))
    return f"frame {frame}, screen {screen}"


@mcp.tool()
def read_memory(name: str, where: str, length: int = 16) -> str:
    """Read raw memory as hex. where: a variable from pokeemerald.map, optionally plus an
    offset ("gSaveBlock1Ptr", "gMain+4"), or an address ("0x02024000"). Max 4096 bytes."""
    emulator = get(name)
    match = re.fullmatch(r"(\w+)(?:\+(0x[0-9a-fA-F]+|\d+))?", where.strip())
    if not match or not 1 <= length <= 4096:
        raise ToolError("Use a symbol, symbol+offset or 0x address, and a length of 1 to 4096.")
    base, offset = match.group(1), int(match.group(2) or "0", 0)
    if base.lower().startswith("0x"):
        address = int(base, 16)
    elif base in emulator.symbols:
        address = emulator.symbols[base]
    else:
        raise ToolError(f"No symbol {base!r} in pokeemerald.map.")
    return emulator.read(address + offset, length).hex()


@mcp.tool()
def save_state(name: str, label: str) -> str:
    """Snapshot the emulator as states/<label>.ss, to return to with load_state.
    Only valid for this build: after a rebuild, old snapshots break. For bug
    reports, use the in-game save (game.sav) instead."""
    if not re.fullmatch(r"[\w-]+", label):
        raise ToolError("Use only letters, digits, - and _ in the label.")
    emulator = get(name)
    emulator.command(f"savestate {emulator.folder / 'states' / label}.ss")
    return f"Saved {label}"


@mcp.tool()
def load_state(name: str, label: str) -> str:
    """Go back to a snapshot made with save_state."""
    emulator = get(name)
    path = emulator.folder / "states" / f"{label}.ss"
    if not re.fullmatch(r"[\w-]+", label) or not path.exists():
        raise ToolError(f"No state {label!r}.")
    emulator.command(f"loadstate {path}")
    return f"Loaded {label}"


@mcp.tool()
def stop(name: str) -> str:
    """Close an emulator. Its folder stays: screenshots, game.sav and the log."""
    with registry_lock:
        if name not in emulators:
            raise ToolError(f"No emulator named {name!r}.")
        emulator = emulators.pop(name)
    emulator.close()
    return f"Stopped {name}. Its files are in {emulator.folder}"


@mcp.tool()
def list_emulators() -> str:
    """The emulators that are running."""
    return ", ".join(emulators) or "None running."


# When this server exits (for example, Claude Code closes), close every emulator.
# If the server is killed outright, harness.lua notices the dropped connection and quits too.
@atexit.register
def close_all() -> None:
    for emulator in emulators.values():
        emulator.process.kill()


import sys
import play_tools  # the tools for whole-game runs; they register themselves on `mcp`
play_tools.register(sys.modules[__name__])

if __name__ == "__main__":
    mcp.run()  # serve MCP over stdin/stdout until Claude Code closes the connection
