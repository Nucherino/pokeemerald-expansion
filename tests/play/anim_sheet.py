# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""A move's animation on one sheet, so that a reviewer can see a move without watching a video.

  uv run tests/play/anim_sheet.py Flamethrower Surf "Close Combat" [--user DRAGONITE] [--target AMPHAROS] [--side foe] [--out DIR]
  uv run tests/play/anim_sheet.py Flamethrower --before DIR     # before a change and again after it
  uv run tests/play/anim_sheet.py Flamethrower --fast           # with BATTLE SPEED FAST in the options
  python3 tests/play/anim_sheet.py --list-shared        # no emulator, no build

Each move is played once in a wild battle of the built ROM with battle animations on, at normal speed, or with
--fast with BATTLE SPEED FAST (a battle's frame runs twice; the files' names end in -fast, and the counts are still
frames of the screen). The pictures and the GIF have no sound: what a cry or a fanfare does is heard by a person.
Frame 0 is the frame the move's name is announced; the last is the one where the target's HP bar has stopped moving
(a move that hurts nobody: where its last animation ends). Per move, in DIR (default tests/play/results/anim/):
  MOVE.png  every fourth frame (--step N: every Nth) and the last, each labelled with its number
  MOVE.gif  every second frame at the game's speed, then a short hold on the last one
and one printed line: frames, seconds, the frame the move's animation script starts (the move's name is written
until then), the two paths. --side foe: the user is the wild Pokémon (front sprite) and aims as the game would.

--before DIR keeps what a change is compared with. A run that finds no "before" of a move in DIR keeps its sheet
and GIF there (MOVE-before.png, .gif, and .json: what they were made with) and says so in the move's line. A run
that finds one leaves it as it is, writes its own MOVE.png and MOVE.gif as ever and, next to them,
MOVE-compare.png: the pictures of the same frame number one above the other, "before" over "after", time from left
to right; a picture past the end of the shorter one stays empty, and the last column holds each one's last frame.
Its path is in the move's line. --step, --user and --target must be what the "before" was made with (--side foe has
a "before" of its own). --replace-before keeps this run as the "before" instead. A move named twice is played once.
A "before" that cannot be read (a file cut short) is refused before the emulator starts. DIR: not in agents/results/.

The battle: the game's first one. From saves/route101-bag.sav a starter is chosen, and while the screen fades
both Pokémon are overwritten in memory with the user and the target (both Lv50, so no trainer and no items).
A snapshot at the action menu is loaded again for every move, and the move, the speeds (the user goes first),
a sure accuracy and the random seed are written over it: the same call gives the same frames. The Pokémon
that is not the user only knows Splash.

--list-shared: the moves that play another move's script (app/data/battle_anim_scripts.s): the same label, or
a script that is nothing but a `goto` to it.
"""
import argparse
import json
import re
import shutil
import struct
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
APP = REPO / "app"
FRAMES_PER_SECOND = 59.7275
SHEET_STEP, GIF_STEP, COLUMNS = 4, 2, 6
WIDTH, HEIGHT, LABEL, TOP, GAP = 240, 160, 14, 26, 4  # a sheet's pictures, their numbers, the title's line
END_HOLD_MS = 600  # the GIF's last picture, so that the loop's start is seen
NO_ANNOUNCEMENT, TOO_LONG = 900, 2400  # frames: give up
RNG_SEED = 0x12345678
LEVEL, IV = 50, 31
SPEED_FIRST, SPEED_LAST, SURE_ACCURACY = 999, 1, 12  # a stat stage of 12 is +6


def plain(name: str) -> str:
    """A name without case, spaces and punctuation: "King's Shield" and KINGS_SHIELD are one."""
    return "".join(c for c in name.upper() if c.isalnum())


def move_table() -> dict[str, tuple[str, str, int]]:
    """MOVE_ constant (without the prefix) -> the name the game shows, its animation script's label and its PP."""
    moves = {}
    parts = re.split(r"^    \[MOVE_(\w+)\] =", (APP / "src/data/moves_info.h").read_text(), flags=re.M)
    weather = re.search(r"#define B_PREFERRED_ICE_WEATHER\s+(\w+)", (APP / "include/config/battle.h").read_text()).group(1)
    for constant, block in zip(parts[1::2], parts[2::2]):
        name = re.search(r'\.name = (?:COMPOUND_STRING|_)\("([^"]*)"\)', block)
        script = re.search(r"\.battleAnimScript = ([^\n]*),", block)
        if not script:
            continue
        label = script.group(1)
        chosen = re.fullmatch(r"\(B_PREFERRED_ICE_WEATHER == (\w+)\) \? (\w+) : (\w+)", label)  # Hail and Snowscape
        if chosen:
            label = chosen.group(2 if chosen.group(1) == weather else 3)
        # "10," or "B_UPDATED_MOVE_DATA >= GEN_6 ? 20 : 30,": the newest generation's, but the build is older than Champions
        pp = re.search(r"\.pp = (.*),", block)
        numbers = re.findall(r"\b\d+\b", pp.group(1)) if pp else []
        number = numbers[-1 if "CHAMPIONS" in pp.group(1) else 0] if numbers else 5
        moves[constant] = (name.group(1) if name else constant.replace("_", " ").title(), label, int(number))
    return moves


def shared_scripts() -> list[tuple[str, list[str]]]:
    """(script label, the moves that play it) for every script that more than one move plays."""
    bodies: dict[str, list[str]] = {}
    open_labels: list[str] = []  # the labels whose first command has not come yet: one script under several names
    same: dict[str, str] = {}
    for line in (APP / "data/battle_anim_scripts.s").read_text().splitlines():
        line = line.split("@")[0].rstrip()
        label = re.fullmatch(r"(\w+)::?", line)
        if label:
            open_labels.append(label.group(1))
            bodies[label.group(1)] = []
            current = label.group(1)
        elif line.strip() and bodies:
            for other in open_labels[:-1]:
                same[other] = open_labels[-1]
            open_labels = []
            bodies[current].append(line.strip())

    def script_of(label: str) -> str:
        while True:
            label = same.get(label, label)
            body = bodies.get(label, [])
            if len(body) == 1 and body[0].startswith("goto "):
                label = body[0].split()[1]
            else:
                return label

    users: dict[str, list[str]] = {}
    for constant, (name, label, _) in move_table().items():
        if constant != "NONE":
            users.setdefault(script_of(label), []).append(name)
    return sorted(((label, names) for label, names in users.items() if len(names) > 1), key=lambda g: (-len(g[1]), g[0]))


def list_shared() -> None:
    groups = shared_scripts()
    # Max and G-Max moves share by design, and the game never uses them: their scripts are counted, not listed.
    listed = [(label, names) for label, names in groups if not re.match(r"gBattleAnimMove_G?Max", label)]
    for label, names in listed:
        print(f"{label}: {', '.join(names)}")
    print(f"{sum(len(n) for _, n in listed)} moves share {len(listed)} scripts "
          f"(left out: {len(groups) - len(listed)} scripts of Max and G-Max moves)")


class Battle:
    """One emulator, standing at the action menu of a wild battle (the first one). `player` and `foe` are species constants."""

    fast = False  # BATTLE SPEED in the options; set before an emulator is made (--fast)
    item, hp = 0, 0  # what the player's Pokémon holds, and both Pokémon's HP (0: their own), for clip.py

    def __init__(self, player: str, foe: str, side: str):
        import story_check  # reads the game's sources and the build: not needed for --list-shared
        from story_check import Run, gba
        from play.common import CHARS, MOVE_NAMES, decode

        self.decode, self.gba = decode, gba
        self.letters = {char: code for code, char in reversed(CHARS.items())}
        self.move_ids = {name: number for number, name in MOVE_NAMES.items()}
        self.attacker = 1 if side == "foe" else 0
        self.shot_every = GIF_STEP  # 1 for a sheet that shows frames the GIF skips
        functions = story_check.function_names()

        class Game(Run):  # the story check's buttons and screen names, without its own set-up
            def __init__(game):
                game.functions = functions
                game.emu = gba.launch(f"anim-{side}", str(gba.SAVES / "route101-bag.sav"))
                info = game.emu.symbols["gMonotypeHarnessInfo"] - gba.ROM_START
                game.battle_mon_size = struct.unpack_from("<6H", game.emu.rom, info)[5]

        self.game = Game()
        self.emu = self.game.emu
        self.symbols = self.emu.symbols
        self.state = self.emu.folder / "states" / "menu.ss"
        self.frames_folder = self.emu.folder / "frames"
        self.start(player, foe, story_check)

    def controller(self, battler: int) -> str:
        return self.game.functions.get(self.game.u32("gBattlerControllerFuncs", 4 * battler) & ~1, "?")

    def pokemon(self, species: int, name: str, trainer_id: int, item: int = 0) -> bytes:
        """A struct Pokemon (include/pokemon.h): Lv50, perfect IVs, no EVs, a neutral nature, Splash."""
        info = self.symbols["gSpeciesInfo"] - self.gba.ROM_START + species * self.gba.SPECIES_INFO_SIZE
        hp, attack, defense, speed, sp_attack, sp_defense = self.emu.rom[info:info + 6]
        stat = lambda base: (2 * base + IV) * LEVEL // 100 + 5
        max_hp = self.hp or (2 * hp + IV) * LEVEL // 100 + LEVEL + 10
        personality = 240  # male; a multiple of 24, so the four substructs are stored in their own order
        while (trainer_id >> 16 ^ trainer_id & 0xFFFF ^ personality >> 16 ^ personality & 0xFFFF) < 16:
            personality += 24 * 256  # not shiny
        growth = struct.pack("<HH", species, item) + struct.pack("<I", LEVEL ** 3 | 0xFF << 21) + struct.pack("<BBH", 0, 70, 4 | 0xFF << 6)
        attacks = struct.pack("<4H4B", self.move_ids["SPLASH"], 0, 0, 0, 40, 0, 0, 0)
        ivs = struct.pack("<BBHI", 0, 0, LEVEL, 0x3FFFFFFF)
        secure = (growth + attacks).ljust(24, b"\0") + bytes(12) + ivs.ljust(12, b"\0")
        words = struct.unpack("<12I", secure)
        checksum = sum((w & 0xFFFF) + (w >> 16) for w in words) & 0xFFFF
        nickname = bytes(self.letters[c] for c in name).ljust(10, b"\xff")
        box = struct.pack("<II", personality, trainer_id) + nickname + struct.pack("<BB", 2, 0b10) + b"\xff" * 7 + bytes(1)
        box += struct.pack("<HH", checksum, 0) + struct.pack("<12I", *(w ^ personality ^ trainer_id for w in words))
        party = struct.pack("<IBB7H", 0, LEVEL, 0xFF, max_hp, max_hp, stat(attack), stat(defense), stat(speed), stat(sp_attack), stat(sp_defense))
        assert len(box + party) == self.gba.POKEMON_SIZE
        return box + party

    def start(self, player: str, foe: str, story_check) -> None:
        game, emu = self.game, self.emu
        for _ in range(200):  # the title, CONTINUE
            if game.screen() == "CB2_Overworld":
                break
            game.press("START", release=20)
            game.press("A", release=20)
        emu.command("wait 200")
        options = game.u32("gSaveBlock2Ptr")
        trainer_id = struct.unpack("<I", emu.read(options + 0x0A, 4))[0]
        bits = struct.unpack("<H", emu.read(options + 0x14, 2))[0]
        bits = bits & ~(7 | 1 << 10 | 1 << 12) | 1 | self.fast << 12  # text speed MID, battle scenes on, BATTLE SPEED
        emu.write(options + 0x14, struct.pack("<H", bits))

        party = self.symbols["gParties"]
        foes = party + 6 * self.gba.POKEMON_SIZE  # gParties[B_TRAINER_OPPONENT_A]
        self.names = [s.replace("_", " ").title()[:10] for s in (player, foe)]  # nicknames, by battler
        mons = [self.pokemon(story_check.SPECIES_IDS[s], name, trainer_id, item)
                for s, name, item in zip((player, foe), self.names, (self.item, 0))]
        emu.write(foes, bytes(self.gba.POKEMON_SIZE))
        game.press("A", 2, release=60)                  # the bag, the type menu
        emu.command("wait 90")
        game.press("A", release=30)                     # the first type: it does not matter
        for frame in range(3000):                       # a starter, YES: the game makes both Pokémon...
            if emu.read(foes + 19, 1)[0] & 2:
                break
            emu.command("press A 1 0" if frame % 30 == 0 else "wait 1")
        else:
            sys.exit("the first battle never started")
        emu.write(party, mons[0])                       # ...swapped in the same frame, before the battle reads them
        emu.write(foes, mons[1])
        for _ in range(300):
            if game.screen() == "BattleMainCB2" and self.controller(0) == "HandleInputChooseAction":
                break
            game.press("B", hold=2, release=20)
        else:
            sys.exit(f"the battle never reached the action menu ({game.screen()} / {self.controller(0)})")
        emu.command("wait 60")
        emu.command(f"savestate {self.state}")

    def record(self, move: str, name: str, pp: int) -> tuple[list[Path | None], str]:
        """Play one move from the action menu. Returns the pictures of the frames from the announcement on (None
        where none was taken) up to the end (no pictures if there is nothing to see), and a warning ("" if all
        went well)."""
        game, emu = self.game, self.emu
        emu.command(f"loadstate {self.state}")
        shutil.rmtree(self.frames_folder, ignore_errors=True)
        self.frames_folder.mkdir()
        attacker, target = self.attacker, 1 - self.attacker
        move_id = self.move_ids[move]
        for battler in (0, 1):
            mon = self.symbols["gBattleMons"] + battler * game.battle_mon_size  # struct BattlePokemon: speed 6, moves 12, stages 24, pp 37
            emu.write(mon + 6, struct.pack("<H", SPEED_FIRST if battler == attacker else SPEED_LAST))
        mon = self.symbols["gBattleMons"] + attacker * game.battle_mon_size
        emu.write(mon + 12, struct.pack("<4H", move_id, 0, 0, 0))
        emu.write(mon + 24 + 6, bytes([SURE_ACCURACY]))
        emu.write(mon + 37, bytes([pp, 0, 0, 0]))
        # The wild Pokémon has chosen already (Splash, aimed at itself). gChosenMoveByBattler is left so: the game
        # sees that the move in the slot is another one and picks that move's target itself (HandleAction_UseMove).
        for symbol in ("gRngValue", "gRng2Value"):
            emu.write(self.symbols[symbol], struct.pack("<4I", RNG_SEED, RNG_SEED + 1, RNG_SEED + 2, RNG_SEED + 3))

        game.press("A", hold=2, release=2)  # FIGHT
        for _ in range(60):
            if self.controller(0) == "HandleInputChooseMove":
                break
            emu.command("wait 1")
        emu.command("wait 8")
        emu.command("press A 2 0")

        announced = plain(self.names[attacker]) + "USED" + plain(name)  # the other one can use Splash too
        for _ in range(NO_ANNOUNCEMENT):
            if announced in plain(self.text()):
                break
            emu.command("wait 1")
        else:
            return [], f"never announced (last text: {self.text()!r})"

        shots: list[Path | None] = []
        self.script_frame = None  # the first frame of the move's own animation script
        ours, played, moved, in_bar, bar_end, own_end, fainted_for = True, False, False, False, None, 0, 0
        for frame in range(TOO_LONG):
            if frame % self.shot_every == 0:
                shots.append(self.frames_folder / f"{frame:04d}.png")
                emu.command(f"screenshot {shots[-1]}")
            else:
                shots.append(None)
            text = plain(self.text())
            if "USED" in text:
                ours = announced in text  # the other one's Splash is not part of the move
            attacking = self.controller(attacker) == "Controller_DoMoveAnimation"
            played, moved = played or attacking, moved or attacking
            if ours and emu.read(self.symbols["gAnimScriptActive"], 1)[0]:
                own_end = frame
                if attacking and self.script_frame is None:
                    self.script_frame = frame
            if self.controller(target) == "Controller_WaitForHealthBar" and (moved or in_bar):
                bar_end, in_bar, moved = frame, True, False  # a bar without the move before it: a burn, say
            else:
                in_bar = False
            if ours and self.controller(attacker) == "Controller_WaitForHealthBar":
                own_end = frame
            hps = [emu.read(self.symbols["gBattleMons"] + b * game.battle_mon_size + 42, 2) for b in (0, 1)]
            fainted_for = fainted_for + 1 if bytes(2) in hps and not in_bar else 0  # no action menu after a faint
            # The turn is over; or the target was hurt and the other one is moving (a charging move has not yet).
            if frame > 8 and (self.controller(0) == "HandleInputChooseAction" or fainted_for > 30) or (bar_end is not None and not ours):
                break
            emu.command("wait 1")
        else:
            if bar_end is None:
                return shots, "the turn never ended"

        end = min((bar_end if bar_end is not None else own_end) + 1, len(shots) - 1)
        if end % GIF_STEP:
            end += 1 if end + 1 < len(shots) else -1
        if not played:
            return [], "no animation played: the move failed, missed or had no effect on the target"
        return shots[:end + 1], ""

    def text(self) -> str:
        return self.decode(self.emu.read(self.symbols["gDisplayedStringBattle"], 96))


def sheet_frames(count: int, step: int) -> list[int]:
    """The numbers of the frames on a sheet: every step-th and the last, with the bar at rest."""
    frames = [*range(0, count, step)]
    if frames[-1] != count - 1:
        frames.append(count - 1)
    return frames


def cell(i: int) -> tuple[int, int]:
    """Where a sheet has its i-th number; the picture is LABEL lower."""
    return GAP + i % COLUMNS * (WIDTH + GAP), TOP + i // COLUMNS * (HEIGHT + LABEL + GAP)


def write_sheet(path: Path, title: str, shots: list[Path | None], step: int) -> None:
    from PIL import Image, ImageDraw, ImageFont

    frames = sheet_frames(len(shots), step)
    columns = min(COLUMNS, len(frames))
    sheet = Image.new("RGB", (max(columns * (WIDTH + GAP) + GAP, 720), TOP + -(-len(frames) // COLUMNS) * (HEIGHT + LABEL + GAP)), (32, 32, 40))
    draw = ImageDraw.Draw(sheet)
    draw.text((GAP, 4), title, fill="white", font=ImageFont.load_default(16))
    for i, frame in enumerate(frames):
        x, y = cell(i)
        draw.text((x, y), str(frame), fill=(255, 220, 90), font=ImageFont.load_default(12))
        with Image.open(shots[frame]) as picture:
            sheet.paste(picture.convert("RGB"), (x, y + LABEL))
    sheet.save(path)


def write_compare(path: Path, then: dict, then_sheet: Path, title: str, shots: list[Path | None], step: int) -> None:
    """The "before" and this run on one sheet: the same frame numbers one above the other. The pictures from before
    are cut out of its sheet; `then` is what its .json holds."""
    from PIL import Image, ImageDraw, ImageFont

    counts = (then["frames"], len(shots))
    places = {frame: i for i, frame in enumerate(sheet_frames(counts[0], step))}  # on the sheet from before
    pairs = [(frame, frame) for frame in range(0, max(counts), step)]
    if all(frame >= count or frame == count - 1 for frame, count in zip(pairs[-1], counts)):
        pairs.pop()  # as on a plain sheet: it holds nothing that the column of the last frames does not
    pairs.append((counts[0] - 1, counts[1] - 1))  # each one's last
    top, row = TOP + 20, HEIGHT + LABEL + GAP  # a title line for each
    block = 2 * row + 12  # room between one pair of rows and the next
    size = (max(min(COLUMNS, len(pairs)) * (WIDTH + GAP) + GAP, 960), top + -(-len(pairs) // COLUMNS) * block)
    sheet = Image.new("RGB", size, (32, 32, 40))
    draw = ImageDraw.Draw(sheet)
    colours = ((130, 200, 255), (255, 220, 90))
    for half, (word, text) in enumerate((("before", then["title"]), ("after", title))):
        draw.text((GAP, 4 + 20 * half), f"{word}: {text}", fill=colours[half], font=ImageFont.load_default(16))
    with Image.open(then_sheet) as picture:
        old = picture.convert("RGB")
    for i, pair in enumerate(pairs):
        x = GAP + i % COLUMNS * (WIDTH + GAP)
        for half, (word, frame) in enumerate(zip(("before", "after"), pair)):
            y = top + i // COLUMNS * block + half * row
            over = frame >= counts[half]
            note = f"{word}: ended at {counts[half] - 1}" if over else f"{word} {frame}" + (" (last)" if i == len(pairs) - 1 else "")
            draw.text((x, y), note, fill=colours[half], font=ImageFont.load_default(12))
            if over:
                continue
            if half:
                with Image.open(shots[frame]) as picture:
                    sheet.paste(picture.convert("RGB"), (x, y + LABEL))
            else:
                left, upper = cell(places[frame])
                sheet.paste(old.crop((left, upper + LABEL, left + WIDTH, upper + LABEL + HEIGHT)), (x, y + LABEL))
    sheet.save(path)


def can_be_read(path: Path) -> bool:
    """Whether the whole of a picture or a GIF can be read, every frame and not only its head. Nothing is drawn."""
    from PIL import Image

    try:
        data = path.read_bytes()
        if data.startswith(b"GIF8") and not data.endswith(b";"):  # Pillow takes a GIF cut between two frames
            return False
        with Image.open(path) as picture:
            for frame in range(getattr(picture, "n_frames", 1)):
                if frame:
                    picture.seek(frame)
                picture.convert("RGB")  # the size alone is in the head, which a file cut short still has
    except Exception:  # whatever Pillow raises for a broken file: OSError, ValueError, IndexError, zlib.error...
        return False
    return True


def unfit_before(kept: Path, made_with: dict) -> str:
    """Why this run cannot be compared with the "before" at `kept` (a path without its suffix) and what to do; "" if it
    can, or if there is none."""
    sheet, gif, notes = (kept.with_suffix(suffix) for suffix in (".png", ".gif", ".json"))
    if not sheet.exists() and not notes.exists():
        return ""
    keep_new = "--replace-before keeps this run as the new \"before\""
    for picture in (sheet, gif):
        if not can_be_read(picture):
            return f"{picture} is missing or cannot be read: {keep_new}"
    try:
        then = json.loads(notes.read_text())
        whole = (isinstance(then["frames"], int) and then["frames"] > 0 and isinstance(then["title"], str)
                 and all(key in then for key in made_with))
    except (OSError, ValueError, KeyError, TypeError):
        whole = False
    if not whole:
        return f"{notes} is missing or cannot be read, so the picture and its .json are not both whole: {keep_new}"
    other = [f"--{key} {then[key]}" for key, value in made_with.items() if then[key] != value]
    return f"{sheet} was made with {' '.join(other)}: run as then, or --replace-before" if other else ""


def keep_or_compare(kept: Path, stem: Path, shots: list[Path | None], title: str, made_with: dict, replace: bool) -> str:
    """With --before, after a move's sheet and GIF are written at `stem`: keep them as the "before" at `kept`, or draw
    both on one sheet. Returns what the move's line says about it."""
    sheet, gif, notes = (kept.with_suffix(suffix) for suffix in (".png", ".gif", ".json"))
    compare = stem.with_name(f"{stem.name}-compare.png")
    if replace or not (sheet.exists() or notes.exists()):
        notes.unlink(missing_ok=True)  # written last: a "before" cut short is not taken for a whole one
        shutil.copyfile(stem.with_suffix(".png"), sheet)
        shutil.copyfile(stem.with_suffix(".gif"), gif)
        notes.write_text(json.dumps({**made_with, "frames": len(shots), "title": title}))
        compare.unlink(missing_ok=True)  # it showed a "before" that is gone
        return f", before kept: {sheet}"
    write_compare(compare, json.loads(notes.read_text()), sheet, title, shots, made_with["step"])
    return f", compare: {compare} (before: {sheet})"


def write_gif(path: Path, shots: list[Path | None]) -> None:
    from PIL import Image

    pictures = []
    for shot in shots[::GIF_STEP]:
        with Image.open(shot) as picture:
            pictures.append(picture.convert("RGB").resize((480, 320), Image.NEAREST))
    # GIF times are in hundredths of a second: round the running total, so the whole keeps the game's speed.
    at = [round(i * GIF_STEP * 100 / FRAMES_PER_SECOND) for i in range(len(pictures) + 1)]
    times = [(b - a) * 10 for a, b in zip(at, at[1:])]
    times[-1] += END_HOLD_MS
    pictures[0].save(path, save_all=True, append_images=pictures[1:], duration=times, loop=0)


def folder(text: str) -> Path:
    """A folder an option names. An empty one (a shell variable that is not set) would be the current folder."""
    if not text.strip():
        raise argparse.ArgumentTypeError("the folder's name is empty")
    return Path(text)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("moves", nargs="*", metavar="MOVE", help='"Close Combat" or CLOSE_COMBAT')
    parser.add_argument("--user", default="DRAGONITE", help="species that uses the move (default %(default)s)")
    parser.add_argument("--target", default="AMPHAROS", help="species it hits (default %(default)s: no immunities, few resistances)")
    parser.add_argument("--side", choices=("player", "foe"), default="player", help="whose the user is")
    parser.add_argument("--fast", action="store_true", help="film with BATTLE SPEED FAST; the files' names end in -fast")
    parser.add_argument("--step", type=int, default=SHEET_STEP, help="the sheet shows every Nth frame (default %(default)s)")
    parser.add_argument("--out", type=Path, default=REPO / "tests/play/results/anim")
    parser.add_argument("--before", type=folder, metavar="DIR", help="keep the sheets from before a change there, or compare with them")
    parser.add_argument("--replace-before", action="store_true", help="keep this run as the \"before\", in place of the one there")
    parser.add_argument("--list-shared", action="store_true", help="moves that share an animation script")
    arguments = parser.parse_args()
    if arguments.list_shared:
        return list_shared()
    if not arguments.moves:
        parser.error("name at least one move, or --list-shared")
    if arguments.step < 1:
        parser.error("--step is at least 1")
    if arguments.replace_before and not arguments.before:
        parser.error("--replace-before needs --before DIR")

    moves = move_table()
    known = {plain(key): constant for constant, (name, _, _) in moves.items() for key in (name, constant)}
    unknown = [m for m in arguments.moves if plain(m) not in known]
    if unknown:
        parser.error(f"no such move: {', '.join(unknown)}")

    sys.path.insert(0, str(REPO / "agents/mcp"))
    from story_check import SPECIES_IDS
    user, target = (s.upper().replace(" ", "_").removeprefix("SPECIES_") for s in (arguments.user, arguments.target))
    for species in (user, target):
        if species not in SPECIES_IDS:
            parser.error(f"no such species: {species}")

    constants = [known[plain(m)] for m in arguments.moves]
    suffix = ("-foe" if arguments.side == "foe" else "") + ("-fast" if arguments.fast else "")
    made_with = {"step": arguments.step, "user": user, "target": target}
    before = arguments.before.resolve() if arguments.before else None
    if before:  # said now, not after the moves have been played
        if before.is_relative_to((REPO / "agents/results").resolve()):
            parser.error("--before: agents/results/ holds stored evidence, name another folder")
        try:
            before.mkdir(parents=True, exist_ok=True)
        except FileExistsError:
            parser.error(f"--before: {before} is not a folder")
        except OSError as error:
            parser.error(f"--before: the folder {before} cannot be made ({error.strerror})")
        constants = list(dict.fromkeys(constants))  # a second play, of the same frames, would be compared with the first
        for constant in constants:
            why = "" if arguments.replace_before else unfit_before(before / f"{constant.lower()}{suffix}-before", made_with)
            if why:
                parser.error(why)

    out = arguments.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    player, foe = (target, user) if arguments.side == "foe" else (user, target)
    Battle.fast = arguments.fast
    battle = Battle(player, foe, arguments.side)
    if arguments.step % GIF_STEP:
        battle.shot_every = 1
    failed = False
    try:
        for constant in constants:
            name, _, pp = moves[constant]
            shots, warning = battle.record(constant, name, pp)
            if not shots:
                print(f"{name}: {warning}")
                failed = True
                continue
            stem = out / (constant.lower() + suffix)
            frames, seconds = len(shots), len(shots) / FRAMES_PER_SECOND
            script = "" if battle.script_frame is None else f", animation from frame {battle.script_frame}"
            title = (f"{name}   {user.replace('_', ' ').title()}{' (foe)' if arguments.side == 'foe' else ''} -> "
                     f"{target.replace('_', ' ').title()}{'   BATTLE SPEED FAST' if arguments.fast else ''}   "
                     f"{frames} frames, {seconds:.1f} s{script}" + (f"   ({warning})" if warning else ""))
            write_sheet(stem.with_suffix(".png"), title, shots, arguments.step)
            write_gif(stem.with_suffix(".gif"), shots)
            compared = "" if not before else keep_or_compare(before / f"{stem.name}-before", stem, shots, title,
                                                             made_with, arguments.replace_before)
            print(f"{name}: {frames} frames, {seconds:.1f} s{script}, {stem.with_suffix('.png')} {stem.with_suffix('.gif')}"
                  + compared + (f"  WARNING: {warning}" if warning else ""), flush=True)
            failed = failed or bool(warning)
    finally:
        battle.emu.close()
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
