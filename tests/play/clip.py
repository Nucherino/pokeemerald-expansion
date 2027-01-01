# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""A video with the game's own sound, so that a change can be heard: one mp4 of one or more battle turns.

  uv run tests/play/clip.py Slash --user FARFETCHD --item LEEK --out crit.mp4     # every Slash is a critical hit
  uv run tests/play/clip.py "Flash Cannon" --target SNORLAX --fast               # with BATTLE SPEED FAST
  uv run tests/play/clip.py "Shadow Sneak/Bite" "Icy Wind/Swift" --hp 500        # two turns; after "/": the foe's move

The battle is anim_sheet.py's (the game's first one, both Pokémon overwritten, the player moving first, a fixed seed),
filmed from the action menu until it is back there. The sound is the emulator's: SDL writes to ALSA, and ALSA's "file"
device hands every sample to a pipe that this script reads. While filming it reads at the speed of the sound, which
holds the emulator to real speed, and the emulator's script takes a picture of every frame. Before the first frame the
game stands still and the sound is silence, so the sound is cut where it begins and is as long as the pictures. Where the
emulator came late, the device put a short silence into the sound: it is taken out again (cut()).
One printed line: the file, its length, the sign of a critical hit (monotype/feel.c) with its time, the sound's
peak, how much was taken out and the silences left in it. Ends with 1 when a silence is left or the sound is shorter
than the pictures. The first battle's mark is cleared: in that battle no hit is ever critical.
Linux with libasound and ffmpeg.
"""
import argparse
import array
import fcntl
import os
import re
import shlex
import struct
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

import anim_sheet
from anim_sheet import REPO, RNG_SEED, SPEED_FIRST, SPEED_LAST, SURE_ACCURACY, plain

FPS = 16777216 / 280896  # the GBA's frames in a second
SCALE = 3
TAIL_FRAMES, TOO_LONG = 90, 2400  # filmed after the action menu is back; give up on a turn
GAP_SAMPLES, DRY_SAMPLES = 16, 44100  # pairs of exact zeros: this many are a silence; no more is the device's
LOUD = 256  # of 32768
CRITS = 7  # offsetof(struct MonotypeFeel, crits), include/monotype.h
FIRST_BATTLE = 1 << 4  # BATTLE_TYPE_FIRST_BATTLE: in it no hit is ever critical

# Runs inside mGBA before the harness: a picture of every frame while the flag file exists.
FILM_LUA = """
local folder, flag, n = os.getenv("CLIP_FRAMES"), os.getenv("CLIP_FLAG"), 0
callbacks:add("frame", function()
    local file = io.open(flag)
    if file then
        file:close()
        n = n + 1
        emu:screenshot(string.format("%s/%05d.png", folder, n))
    end
end)
dofile(os.getenv("CLIP_HARNESS"))
"""


class Sound(threading.Thread):
    """Reads the WAV that ALSA writes into a pipe. Fast until `paced`, then no faster than it would be heard."""

    def __init__(self, pipe: Path):
        super().__init__(daemon=True)
        self.pipe, self.paced, self.kept, self.rate, self.channels = pipe, False, None, 0, 0

    def run(self) -> None:
        with open(self.pipe, "rb", buffering=0) as stream:
            header = b""
            while len(header) < 44:
                header += stream.read(44 - len(header)) or sys.exit("the sound device closed at once")
            self.channels, self.rate = struct.unpack_from("<HI", header, 22)
            while True:  # a small pipe, so that the emulator cannot run far ahead
                try:
                    fcntl.fcntl(stream, fcntl.F_SETPIPE_SZ, 4096)
                    break
                except OSError:  # more than that is waiting in it: read it first, it is from before the film
                    stream.read(65536)
            due = None
            while chunk := stream.read(1024):
                if self.kept is not None:
                    self.kept.extend(chunk)
                if not self.paced:
                    due = None
                    continue
                now = time.monotonic()
                due = max(due or now, now - 0.05) + len(chunk) / (2 * self.channels * self.rate)
                time.sleep(max(0.0, due - now))


def cut(sound: bytes, channels: int, rate: int, frames: int) -> tuple[bytes, int, int]:
    """The sound of `frames` frames, from the first sample that is not silence (the game stood still until then); the
    pairs of samples taken out of it; and the silences left in it. Shorter than asked for if the recording is.

    When the emulator is late, the device runs dry and puts silence between two samples of the game's; the game's sound
    goes on after it where it stopped. Such a silence is taken out: short, and loud right before and after it. What the
    game itself fades to silence is quiet at its edges and stays."""
    size = 2 * channels
    start = (len(sound) - len(sound.lstrip(b"\0"))) // size * size
    sound = sound[start:len(sound) // size * size]
    silence = re.compile(rb"(?:\0{%d}){%d,}" % (size, GAP_SAMPLES))

    def loud(piece: bytes) -> bool:
        return max(map(abs, array.array("h", piece)), default=0) > LOUD

    kept, done, taken = [], 0, 0
    for found in silence.finditer(sound):
        # Whole pairs of samples only: a sample's own zero byte beside the silence is not part of it.
        begin, end = -(-found.start() // size) * size, found.end() // size * size
        if (end - begin) // size <= DRY_SAMPLES and loud(sound[max(begin - 8 * size, 0):begin]) and loud(sound[end:end + 8 * size]):
            kept.append(sound[done:begin])
            done, taken = end, taken + (end - begin) // size
    part = b"".join([*kept, sound[done:]])[:round(frames / FPS * rate) * size]
    return part, taken, len(silence.findall(part))


def join(frames: Path, sound: bytes, channels: int, rate: int, out: Path) -> None:
    """The pictures (00001.png ...) and the 16-bit sound as one mp4 that a phone plays."""
    raw = frames / "sound.raw"
    raw.write_bytes(sound)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", f"{FPS:.4f}", "-i", str(frames / "%05d.png"),
                    "-f", "s16le", "-ar", str(rate), "-ac", str(channels), "-i", str(raw),
                    "-vf", f"scale={240 * SCALE}:{160 * SCALE}:flags=neighbor,format=yuv420p",
                    "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                    str(out)], check=True)


def film(turns: list[tuple[str, str]], player: str, foe: str, folder: Path, out: Path) -> tuple[str, bool]:
    """Play the turns ((our move, the foe's), as constants) and write the clip. Returns the printed line and whether
    the sound is whole."""
    sys.path.insert(0, str(REPO / "agents/mcp"))
    import mcp_server as gba

    moves = anim_sheet.move_table()
    pipe, flag, frames = folder / "sound.pipe", folder / "filming", folder / "frames"
    os.mkfifo(pipe)
    frames.mkdir()
    (folder / "asound.conf").write_text(
        "</usr/share/alsa/alsa.conf>\npcm.!default { type file; slave.pcm \"null\"; format \"wav\"; "
        f"file \"{pipe}\" }}\n")
    (folder / "film.lua").write_text(FILM_LUA)
    # The server starts mGBA muted and unpaced: later options win.
    (folder / "mgba").write_text(f"#!/bin/sh\nexec {shlex.quote(str(gba.MGBA))} \"$@\" -C mute=0 -C volume=256 "
                                 f"-C audioSync=1 -C videoSync=0 -C audioBuffers=4096 -C fpsTarget={FPS:.4f}\n")
    (folder / "mgba").chmod(0o755)
    os.environ.update(SDL_AUDIODRIVER="alsa", ALSA_CONFIG_PATH=str(folder / "asound.conf"), CLIP_FRAMES=str(frames),
                      CLIP_FLAG=str(flag), CLIP_HARNESS=str(gba.HARNESS))
    gba.MGBA, gba.HARNESS = folder / "mgba", folder / "film.lua"

    sound = Sound(pipe)
    sound.start()
    battle = anim_sheet.Battle(player, foe, "player")
    game, emu = battle.game, battle.emu
    try:
        if not sound.rate:
            sys.exit(f"the emulator opened no sound; see {emu.folder / 'mgba.log'}")
        emu.command(f"loadstate {battle.state}")
        kind = struct.unpack("<I", emu.read(battle.symbols["gBattleTypeFlags"], 4))[0]
        emu.write(battle.symbols["gBattleTypeFlags"], struct.pack("<I", kind & ~FIRST_BATTLE))
        for symbol in ("gRngValue", "gRng2Value"):
            emu.write(battle.symbols[symbol], struct.pack("<4I", *range(RNG_SEED, RNG_SEED + 4)))
        events = folder / "events.txt"
        emu.command(f"eventlog {events}")
        emu.command(f"watch {battle.symbols['gMonotypeFeel'] + CRITS:x} 1 crit")
        sound.paced = True
        time.sleep(1.5)  # the game stands still: what is left in the pipe runs out into silence
        sound.kept = bytearray()
        time.sleep(0.3)
        first = int(emu.command("frame"))
        at = battle.symbols["gBattlerControllerFuncs"]  # the menu's function is there now; its low byte is enough to stop on
        action = f"{at:x}:ff:{emu.read(at, 1)[0]:x}"
        flag.touch()
        emu.command("wait 30")
        for ours, theirs in turns:
            for battler, move in enumerate((ours, theirs)):
                mon = battle.symbols["gBattleMons"] + battler * game.battle_mon_size  # as in Battle.record
                emu.write(mon + 6, struct.pack("<H", SPEED_LAST if battler else SPEED_FIRST))
                emu.write(mon + 12, struct.pack("<4H", battle.move_ids[move], 0, 0, 0))
                emu.write(mon + 24 + 6, bytes([SURE_ACCURACY]))
                emu.write(mon + 37, bytes([moves[move][2], 0, 0, 0]))
            emu.command("press A 2 18")  # FIGHT
            emu.command("press A 2 30")  # the move
            # One long command, not a look every few frames: the sound breaks each time the game stands still.
            looks = 0
            while battle.controller(0) != "HandleInputChooseAction":
                looks += 1
                if looks > 20 or emu.command(f"untilany {TOO_LONG} - {action}").endswith(" 0"):  # 0: time ran out
                    sys.exit(f"the turn of {ours} never ended (a faint ends the battle: --hp) ({battle.text()!r})")
            emu.command("wait 20")
        emu.command(f"wait {TAIL_FRAMES}")
        flag.unlink()
        time.sleep(1)
        heard = bytes(sound.kept)
    finally:
        sound.paced = False
        emu.close()

    count = len(list(frames.glob("*.png")))
    part, taken, gaps = cut(heard, sound.channels, sound.rate, count)
    seconds = len(part) / (2 * sound.channels * sound.rate)
    whole = gaps == 0 and count > 0 and seconds > count / FPS - 2 / FPS
    join(frames, part, sound.channels, sound.rate, out)
    signs = [(int(line.split()[0]) - first) / FPS for line in events.read_text().splitlines() if " crit " in line]
    peak = max(map(abs, array.array("h", part)), default=0) / 32768
    said = (f"{out}: {count / FPS:.1f} s ({count} frames), {out.stat().st_size / 1e6:.1f} MB, "
            f"sign of a critical hit: {', '.join(f'at {s:.2f} s' for s in signs) or 'none'}, "
            f"peak {peak:.2f} of full, {taken / sound.rate * 1000:.0f} ms of breaks taken out, {gaps} silences left")
    return said + ("" if whole else "  WARNING: the sound is not whole"), whole


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("turns", nargs="+", metavar="MOVE[/FOEMOVE]", help="one per turn; the foe's is Splash if not named")
    parser.add_argument("--user", default="DRAGONITE", help="the player's species (default %(default)s)")
    parser.add_argument("--target", default="AMPHAROS", help="the foe's species (default %(default)s)")
    parser.add_argument("--item", help="what the player's Pokémon holds, e.g. LEEK (FARFETCHD: Slash always hits critically)")
    parser.add_argument("--hp", type=int, default=0, help="both Pokémon's HP, so that they last for more turns")
    parser.add_argument("--fast", action="store_true", help="with BATTLE SPEED FAST in the options")
    parser.add_argument("--out", type=Path, help="the mp4 (default tests/play/results/clips/MOVE[-fast].mp4)")
    arguments = parser.parse_args()
    if not 0 <= arguments.hp <= 999:
        parser.error("--hp is 1 to 999")

    moves = anim_sheet.move_table()
    known = {plain(key): constant for constant, (name, _, _) in moves.items() for key in (name, constant)}
    turns = []
    for turn in arguments.turns:
        ours, _, theirs = turn.partition("/")
        unknown = [m for m in (ours, theirs or "Splash") if plain(m) not in known]
        if unknown:
            parser.error(f"no such move: {', '.join(unknown)}")
        turns.append((known[plain(ours)], known[plain(theirs or "Splash")]))

    sys.path.insert(0, str(REPO / "agents/mcp"))
    from story_check import SPECIES_IDS
    from play.common import ITEM_IDS
    user, target = (s.upper().replace(" ", "_").removeprefix("SPECIES_") for s in (arguments.user, arguments.target))
    for species in (user, target):
        if species not in SPECIES_IDS:
            parser.error(f"no such species: {species}")
    items = {plain(name): number for name, number in ITEM_IDS.items()}
    if arguments.item and plain(arguments.item) not in items:
        parser.error(f"no such item: {arguments.item}")

    name = "-".join(ours.lower() for ours, _ in turns)[:60] + ("-fast" if arguments.fast else "")
    out = (arguments.out or REPO / f"tests/play/results/clips/{name}.mp4").resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    anim_sheet.Battle.fast, anim_sheet.Battle.hp = arguments.fast, arguments.hp
    anim_sheet.Battle.item = items[plain(arguments.item)] if arguments.item else 0
    with tempfile.TemporaryDirectory(prefix="clip-") as folder:
        said, whole = film(turns, user, target, Path(folder), out)
    print(said)
    sys.exit(0 if whole else 1)


if __name__ == "__main__":
    main()
