# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Story check: plays every mentor scene and every trial of every type in the emulator.

    uv run playtest/story_check.py [-j 12] [FIRE WATER ...]

One emulator per type. From saves/route101-bag.sav it picks the type, takes the type's legendary at Lv91 from
the debug menu (so it wins every fight), gets all badges, and then, for each of the six mentor scenes and the
three trials, sets the story variable, warps there with the debug menu, walks to the mentor or guardian,
and plays the scene. It checks that the scene advanced its variable (the gift was given, the script ended) and
that a guardian joined the party, and it screenshots every text box into runs/story-TYPE/shots/ and one
contact sheet per type into results/story/TYPE.png, for a person to read.
"""
import argparse
import json
import re
import struct
import subprocess
import sys
import time
from collections import deque
from concurrent.futures import ThreadPoolExecutor

import mcp_server as gba
from PIL import Image

REPO = gba.REPO
CENTERS = ["OldaleTown", "RustboroCity", "SlateportCity", "MauvilleCity", "LilycoveCity", "EverGrandeCity"]
MENTOR_SPOT = (9, 5)
VAR_MONOTYPE_MENTOR, VAR_MONOTYPE_TRIALS, VAR_REPEL_STEP_COUNT = 0x4091, 0x409B, 0x4021


def source(path: str) -> str:
    return (REPO / path).read_text()


MAPS = {name: (int(group), int(num)) for name, num, group in
        re.findall(r"MAP_(\w+)\s*=\s*\((\d+) \| \((\d+) << 8\)\)", source("include/constants/map_groups.h"))}
MAP_FOLDERS = {json.loads(p.read_text())["id"].removeprefix("MAP_"): p.parent.name
               for p in (REPO / "data/maps").glob("*/map.json")}
LAYOUTS = {l["id"]: l for l in json.loads(source("data/layouts/layouts.json"))["layouts"] if "id" in l}
SPECIES_IDS = {name: number for number, name in gba.SPECIES_NAMES.items()}
for alias, name in re.findall(r"^\s+SPECIES_(\w+) = SPECIES_(\w+),", source("include/constants/species.h"), re.M):
    SPECIES_IDS.setdefault(alias, SPECIES_IDS.get(name))
LEGENDARIES = dict(re.findall(r"\[TYPE_(\w+)\]\s*=\s*SPECIES_(\w+),",
                              source("src/monotype.c").split("gMonotypeLegendaries")[1].split("};")[0]))
TRIALS = {t: [(m1, s1), (m2, s2), (m3, s3)] for t, m1, s1, m2, s2, m3, s3 in re.findall(
    r"\[TYPE_(\w+)\]\s*= TRIALS\((\w+), (\w+), \w+, (\w+), (\w+), \w+, (\w+), (\w+)\)", source("src/monotype_trials.c"))}
SUICIDE_MOVES = {int(n) for n in re.findall(r"MOVE_(?:SELF_DESTRUCT|EXPLOSION|MISTY_EXPLOSION|FINAL_GAMBIT|MIND_BLOWN|STEEL_BEAM) = (\d+),", source("include/constants/moves.h"))}
MENU_TYPES = re.findall(r"dynmultipush Route101_Text_Type\w+, TYPE_(\w+)", source("data/maps/Route101/scripts.inc"))


WARP_DESTINATION = int(re.search(r"^([0-9a-f]{8}) b sWarpDestination$", subprocess.run(
    ["nm", str(REPO / "pokeemerald.elf")], capture_output=True, text=True, check=True).stdout, re.M).group(1), 16)


def function_names() -> dict[int, str]:
    out = subprocess.run(["nm", str(REPO / "pokeemerald.elf")], capture_output=True, text=True, check=True).stdout
    return {int(a, 16) & ~1: n for a, kind, n in re.findall(r"^([0-9a-f]{8}) ([tT]) (\w+)$", out, re.M)}


class MapData:
    """A map's collision, and the fixed things standing on it."""

    def __init__(self, folder: str):
        self.json = json.loads(source(f"data/maps/{folder}/map.json"))
        layout = LAYOUTS[self.json["layout"]]
        self.width, self.height = layout["width"], layout["height"]
        self.blocks = (REPO / layout["blockdata_filepath"]).read_bytes()
        self.objects = {(o["x"], o["y"]) for o in self.json["object_events"]}

    def walkable(self, x: int, y: int) -> bool:
        if not (0 <= x < self.width and 0 <= y < self.height) or (x, y) in self.objects:
            return False
        return (struct.unpack_from("<H", self.blocks, 2 * (y * self.width + x))[0] >> 10) & 3 == 0

    def path(self, start: tuple[int, int], target: tuple[int, int]) -> tuple[list[str], str] | None:
        """Steps from start to a tile next to target, and the direction to face it from there."""
        steps = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}
        came = {start: None}
        queue = deque([start])
        while queue:
            here = queue.popleft()
            for face, (dx, dy) in steps.items():
                if (here[0] + dx, here[1] + dy) == target:
                    route = []
                    while came[here]:
                        here, button = came[here]
                        route.append(button)
                    return route[::-1], face
            for button, (dx, dy) in steps.items():
                there = (here[0] + dx, here[1] + dy)
                if there not in came and self.walkable(*there):
                    came[there] = (here, button)
                    queue.append(there)
        return None


class Run:
    def __init__(self, type_name: str, functions: dict[int, str], move_power):
        self.type, self.functions, self.move_power = type_name, functions, move_power
        self.emu = gba.launch(f"story-{type_name.lower()}", str(gba.PLAYTEST / "saves" / "route101-bag.sav"))
        self.shots, self.problems, self.sheet = 0, [], []
        info = self.emu.symbols["gMonotypeHarnessInfo"] - gba.ROM_START
        self.warp_destination = WARP_DESTINATION
        self.vars_at, self.flags_at, self.badge_flag, self.object_size, self.coords_at = struct.unpack_from("<5H", self.emu.rom, info)

    # --- the emulator ---
    def press(self, buttons: str, times: int = 1, hold: int = 4, release: int = 8) -> None:
        for _ in range(times):
            self.emu.command(f"press {buttons} {hold} {release}")

    def u32(self, symbol: str, offset: int = 0) -> int:
        return struct.unpack("<I", self.emu.read(self.emu.symbols[symbol] + offset, 4))[0]

    def screen(self) -> str:
        return self.functions.get(self.u32("gMain", 4) & ~1, "?")

    def shot(self, label: str, keep: bool = True) -> None:
        self.shots += 1
        path = self.emu.folder / "shots" / f"{self.shots:03d}-{label}.png"
        self.emu.command(f"screenshot {path}")
        if keep:
            self.sheet.append((label, path))

    def var(self, var: int, value: int | None = None) -> int:
        at = self.u32("gSaveBlock1Ptr") + self.vars_at + 2 * (var - 0x4000)
        if value is not None:
            self.emu.write(at, struct.pack("<H", value))
        return struct.unpack("<H", self.emu.read(at, 2))[0]

    def set_flag(self, flag: int) -> None:
        at = self.u32("gSaveBlock1Ptr") + self.flags_at + flag // 8
        self.emu.write(at, bytes([self.emu.read(at, 1)[0] | 1 << flag % 8]))

    def position(self) -> tuple[int, int]:
        player = self.emu.read(self.emu.symbols["gPlayerAvatar"] + 5, 1)[0]
        x, y = struct.unpack("<2h", self.emu.read(self.emu.symbols["gObjectEvents"] + player * self.object_size + self.coords_at, 4))
        return x - 7, y - 7  # MAP_OFFSET

    def party(self) -> list[str]:
        mons = [gba.describe_pokemon(self.emu.read(self.emu.symbols["gParties"] + i * gba.POKEMON_SIZE, gba.POKEMON_SIZE), self.emu.types_of) for i in range(6)]
        return [m for m in mons if m]

    # --- the game ---
    def debug_menu(self) -> None:
        self.press("B", 2, release=20)
        self.press("R+START", hold=6, release=40)

    def warp(self, map_name: str, spot: tuple[int, int] | None = None) -> None:
        """Warp with the debug menu: to the map's first warp, or to an exact tile."""
        group, num = MAPS[map_name]
        self.debug_menu()
        self.press("A", release=30); self.press("DOWN"); self.press("A", release=30)  # Utilities > Warp to map warp
        self.press("UP", group, release=6); self.press("A", release=20)
        self.press("UP", num, release=6); self.press("A", release=20)
        self.press("A", hold=2, release=2)                                             # warp 0
        if spot:  # while the screen fades: "no warp, these coordinates" (struct WarpData)
            self.emu.write(self.warp_destination + 2, struct.pack("<bxhh", -1, *spot))
        self.emu.command("wait 200")
        self.var(VAR_REPEL_STEP_COUNT, 250)  # no wild battles on the way

    def walk_to(self, folder: str, target: tuple[int, int]) -> bool:
        """Walk next to target and face it. Checks every step against the game's own position."""
        area = MapData(folder)
        area.objects.discard(self.position())
        for _ in range(60):
            here = self.position()
            found = area.path(here, target)
            if found is None:
                self.problems.append(f"{folder}: no path from {here} to {target}")
                return False
            route, face = found
            if not route:
                self.press(face, hold=2, release=12)
                return True
            self.press(route[0], hold=16, release=6)
            if self.position() == here:  # only turned, or something is in the way
                self.press(route[0], hold=16, release=6)
                if self.position() == here:
                    dx, dy = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}[route[0]]
                    area.objects.add((here[0] + dx, here[1] + dy))  # a person, or a tile the layout calls free: go around
        self.problems.append(f"{folder}: gave up walking to {target} at {self.position()}")
        return False

    def read_text(self, label: str, boxes: int) -> None:
        """Screenshot each text box of a scene, advancing with B (which never starts a new conversation)."""
        for i in range(boxes):
            self.emu.command("wait 70")
            self.shot(f"{label}-{i + 1:02d}")
            self.press("B", release=20)

    def fight(self) -> None:
        turn = 0
        for _ in range(4000):
            if self.screen() != "BattleMainCB2":
                return
            controller = self.functions.get(self.u32("gBattlerControllerFuncs") & ~1, "?")
            if controller == "HandleInputChooseAction":
                self.press("A", hold=2, release=10)
            elif controller == "HandleInputChooseMove":
                moves = struct.unpack_from("<4H", self.emu.read(self.emu.symbols["gBattleMons"], 48), 12)
                pp = self.emu.read(self.emu.symbols["gBattleMons"] + 37, 4)
                ranked = sorted((i for i in range(4) if pp[i] and moves[i] not in SUICIDE_MOVES and self.move_power(moves[i])),
                                key=lambda i: -self.move_power(moves[i]))
                best = ranked[turn // 3 % len(ranked)] if ranked else 0  # the next one down every third turn: the foe may be immune
                turn += 1
                self.press("UP"); self.press("LEFT")  # to the first slot (together, only one of them counts)
                for button in ("RIGHT",) * (best & 1) + ("DOWN",) * (best >> 1):
                    self.press(button)
                self.press("A", hold=2, release=10)
            else:
                self.press("B", hold=2, release=10)
        mons = self.emu.read(self.emu.symbols["gBattleMons"], 200)
        names = {int(n): name for name, n in re.findall(r"MOVE_(\w+) = (\d+),", source("include/constants/moves.h"))}
        self.problems.append("a battle did not end: moves " + ", ".join(
            f"{names.get(m, m)} {pp}pp" for m, pp in zip(struct.unpack_from("<4H", mons, 12), mons[37:41])))

    def start(self) -> None:
        self.press("START", 6, release=30); self.press("A", 8, release=45)             # title, CONTINUE
        self.press("A", 2, release=60); self.emu.command("wait 90")                    # the bag, the type menu
        self.press("DOWN", MENU_TYPES.index(self.type), release=10)
        self.press("A", release=30)
        for _ in range(100):
            if self.screen() == "CB2_StarterChoose":
                break
            self.emu.command("wait 10")
        self.emu.command("wait 60")
        self.press("LEFT", release=30)
        for ball in range(3):                                                          # each ball's picture
            self.shot(f"starter-{ball}", keep=False)
            self.press("RIGHT", release=30)
        self.press("A", release=120)
        self.shot("starter-chosen", keep=False)
        for _ in range(400):                                                           # starter, YES, the first battle
            if self.screen() == "BattleMainCB2":
                break
            self.press("A", hold=2, release=30)
        self.fight()
        for _ in range(100):                                                           # back to the map: Birch's lab
            if self.screen() == "CB2_Overworld":
                break
            self.press("B", hold=2, release=20)
        self.press("A", 60, release=50); self.press("B", 8, release=50)                 # his speech; B closes a repeat
        # The type's legendary at Lv91, to the front of the party.
        number = SPECIES_IDS[LEGENDARIES[self.type]] - 1
        self.shot("setup-lab", keep=False)
        self.debug_menu(); self.press("DOWN", 3); self.press("A", release=30); self.press("DOWN"); self.press("A", release=30)
        for digit in (number % 10, number // 10 % 10, number // 100 % 10, number // 1000):
            self.press("UP", digit, release=6); self.press("RIGHT", release=10)
        self.shot("setup-species", keep=False)
        self.press("A", release=20); self.press("RIGHT", release=10); self.press("UP", 9, release=6)
        self.shot("setup-level", keep=False)
        self.press("A", 3, release=90); self.press("B", 4, release=40)
        self.shot("setup-done", keep=False)
        base = self.emu.symbols["gParties"]
        first, second = self.emu.read(base, gba.POKEMON_SIZE), self.emu.read(base + gba.POKEMON_SIZE, gba.POKEMON_SIZE)
        self.emu.write(base, second); self.emu.write(base + gba.POKEMON_SIZE, first)
        for badge in range(8):
            self.set_flag(self.badge_flag + badge)
        flags = self.u32("gSaveBlock1Ptr") + self.flags_at
        self.emu.write(flags + 0x500 // 8, b"\xff" * ((0x860 - 0x500) // 8))  # every trainer beaten: none stops the player
        if "Lv91" not in " ".join(self.party()[:1]):
            self.problems.append(f"setup: lead is {self.party()[:1]}, wanted {LEGENDARIES[self.type]} at Lv91")

    def mentor_scene(self, scene: int) -> None:
        folder = CENTERS[scene] + "_PokemonCenter_1F"
        self.var(VAR_MONOTYPE_MENTOR, scene)
        self.warp(json.loads(source(f"data/maps/{folder}/map.json"))["id"].removeprefix("MAP_"))
        self.shot(f"mentor{scene + 1}-00-room")
        if not self.walk_to(folder, MENTOR_SPOT):
            return
        self.press("A", release=30)
        self.read_text(f"mentor{scene + 1}", 16)
        self.press("B", 6, release=40)
        if self.var(VAR_MONOTYPE_MENTOR) != scene + 1:
            self.problems.append(f"mentor scene {scene + 1}: the scene did not finish (variable is {self.var(VAR_MONOTYPE_MENTOR)})")

    def trial(self, stage: int) -> None:
        map_name, species = TRIALS[self.type][stage]
        folder = MAP_FOLDERS[map_name]
        guardian = next(o for o in json.loads(source(f"data/maps/{folder}/map.json"))["object_events"] if o["script"] == "Common_EventScript_TrialGuardian")
        self.var(VAR_MONOTYPE_TRIALS, stage)
        before = len(self.party())
        area, (gx, gy) = MapData(folder), (guardian["x"], guardian["y"])
        sides = [(face, (gx - dx, gy - dy)) for face, (dx, dy) in (("UP", (0, -1)), ("DOWN", (0, 1)), ("LEFT", (-1, 0)), ("RIGHT", (1, 0)))
                 if area.walkable(gx - dx, gy - dy)]
        if not sides:
            self.problems.append(f"trial {stage + 1} ({species} at {map_name}): no free tile next to the guardian")
            return
        face, spot = sides[0]
        self.warp(map_name, spot)
        if self.position() != spot:
            self.problems.append(f"trial {stage + 1} ({species} at {map_name}): arrived at {self.position()}, not {spot}")
        self.press(face, hold=2, release=12)
        self.shot(f"trial{stage + 1}-00-guardian")
        self.press("A", release=120)
        self.shot(f"trial{stage + 1}-01")
        for _ in range(200):
            if self.screen() == "BattleMainCB2":
                break
            self.press("B", hold=2, release=30)
        else:
            self.problems.append(f"trial {stage + 1} ({species} at {map_name}): no battle started")
            return
        self.emu.command("wait 200")
        self.shot(f"trial{stage + 1}-02-battle")
        self.fight()
        for _ in range(100):
            if self.screen() == "CB2_Overworld":
                break
            self.press("B", hold=2, release=20)
        self.read_text(f"trial{stage + 1}", 22)
        self.press("B", 6, release=40)
        if self.var(VAR_MONOTYPE_TRIALS) != stage + 1:
            self.problems.append(f"trial {stage + 1} ({species} at {map_name}): not passed (variable is {self.var(VAR_MONOTYPE_TRIALS)})")
        party = self.party()
        if len(party) != min(before + 1, 6) and before < 6:
            self.problems.append(f"trial {stage + 1}: {species} did not join: {party}")

    def contact_sheet(self) -> None:
        """All kept screenshots on one page, 6 across, text boxes only for the dialogue."""
        seen, tiles = None, []
        for label, path in self.sheet:
            image = Image.open(path).convert("RGB")
            tile = image if label.endswith(("room", "guardian", "battle", "lost")) else image.crop((0, 104, 240, 160))
            if tile.tobytes() == seen:  # the text had ended: the same box again
                continue
            seen = tile.tobytes()
            tiles.append(tile)
        across = 5  # every tile is a 240x56 cell; whole screens are shrunk to fit one
        sheet = Image.new("RGB", (across * 240, -(-len(tiles) // across) * 56), "black")
        for i, tile in enumerate(tiles):
            if tile.size == (240, 160):
                tile = tile.resize((84, 56))
            sheet.paste(tile, (i % across * 240 + (240 - tile.width) // 2, i // across * 56))
        out = gba.PLAYTEST / "results" / "story"
        out.mkdir(parents=True, exist_ok=True)
        sheet.save(out / f"{self.type}.png")


def run(type_name: str, functions, move_power, scenes: str) -> list[str]:
    case = Run(type_name, functions, move_power)
    try:
        case.start()
        if "m" in scenes:
            for scene in range(6):
                case.mentor_scene(scene)
        if "t" in scenes:
            for stage in range(3):
                case.trial(stage)
        case.problems.append("party: " + "; ".join(case.party()))
    except Exception as error:
        case.shot("error")
        case.problems.append(f"FAIL {type(error).__name__}: {error}")
    finally:
        case.contact_sheet()
        case.emu.close()
    return case.problems


def move_power_reader(rom: bytes, symbols: dict[str, int]):
    base = symbols["gMovesInfo"] - gba.ROM_START
    power = lambda stride, move: struct.unpack_from("<I", rom, base + stride * move + 8)[0] >> 23
    for stride in range(12, 128, 4):
        if [power(stride, m) for m in range(1, 6)] == [40, 50, 15, 18, 80]:
            return lambda move: power(stride, move)
    sys.exit("Can't find struct MoveInfo's size.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-j", type=int, default=12, help="emulators at once")
    parser.add_argument("--scenes", default="mt", help="m: mentor scenes, t: trials")
    parser.add_argument("types", nargs="*", help="only these types")
    args = parser.parse_args()
    functions = function_names()
    move_power = move_power_reader((REPO / "pokeemerald.gba").read_bytes(), gba.load_symbols(REPO / "pokeemerald.map"))
    types = args.types or sorted(TRIALS)
    start = time.monotonic()
    with ThreadPoolExecutor(args.j) as pool:
        results = list(pool.map(lambda t: (t, run(t, functions, move_power, args.scenes)), types))
    bad = 0
    for type_name, problems in results:
        issues = [p for p in problems if not p.startswith("party: ")]
        bad += bool(issues)
        print(f"{type_name:9} {'ok  ' if not issues else 'FAIL'} {problems[-1] if problems else ''}")
        for issue in issues:
            print(f"          - {issue}")
    print(f"\n{len(results) - bad}/{len(results)} types clean in {time.monotonic() - start:.0f}s; sheets in playtest/results/story/")
    sys.exit(1 if bad else 0)


main()
