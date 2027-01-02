# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Smoke test: every monotype x every starter, through the first battle.

Run from the repo root after a build:  uv run tests/play/smoke.py [-j 6] [FIRE WATER ...]

For each case it starts an emulator from saves/route101-bag.sav (standing at
Birch's bag, facing it), picks the type and the starter, and fights the wild
Zigzagoon with the starter's strongest move. It checks:
  - the starter is the one gMonotypeStarters lists, and has the picked type;
  - the battle is won, or the wild Pokémon fled with the starter at 20% HP or less, which the first battle does by
    design so that it cannot be lost (the run says how often);
  - the game gets back to the overworld afterwards.
The first of these games then opens its starter's summary with stray data where a battle's aura leaves it, and
checks that the header stays clean (UI-029).
One more game opens the Pokédex, searches, and checks that A and START in the results lead back to them, and
that B goes from the results to the full list, and only from there out.
No AI involved: it reads the game's state from memory, so it is fast and repeatable.
Each run keeps its screenshots in agents/runs/smoke-TYPE-N/.

If the save stops loading after a change to the save layout, remake it: play to
the bag with the gba MCP tools, save in-game there, and copy game.sav here.
"""

import argparse
import re
import struct
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "agents", "mcp"))  # the emulator server
import mcp_server as gba  # reuse the server's launch() and Emulator

QUICK_ATTACK = int(re.search(r"MOVE_QUICK_ATTACK = (\d+),", (gba.APP / "include/constants/moves.h").read_text()).group(1))

SAVE = gba.SAVES / "route101-bag.sav"
TIMEOUT_FRAMES = 20000  # per stage; a stuck game fails instead of hanging
BATTLE_TIMEOUT_FRAMES = 100000  # a fight with no useful move only ends when PP runs out
LONG_FIGHT_TURNS = 10  # more turns than this against a Lv2 Zigzagoon is worth a look
B_OUTCOME_WON, B_OUTCOME_MON_FLED = 1, 6  # include/constants/battle.h


def verdict(outcome: int, hp: int, max_hp: int) -> tuple[bool, bool, str]:
    """(passed, fled, message) for how the first battle ended; hp and max_hp are the starter's. The wild Pokémon flees
    once the starter has 20% HP or less (AI_FirstBattle, src/battle_ai_main.c), so that end passes too. The percentage
    is GetHealthPercentage's (src/battle_ai_util.c): 100 * hp / maxHP rounded down, so 5 of 24 HP is 20%."""
    if outcome == B_OUTCOME_WON:
        return True, False, ""
    if outcome == B_OUTCOME_MON_FLED and 100 * hp // max_hp <= 20:
        return True, True, ""
    return False, False, f"battle outcome {outcome} (1 = won)"


def passed_line(fled: bool, party: str, turns: int) -> str:
    if turns > LONG_FIGHT_TURNS:
        return f"WARN {'fled' if fled else 'won'}, but took {turns} turns: {party}"
    return f"ok   {'fled: ' if fled else ''}{party} ({turns} turns)"


def fled_summary(results: list[str]) -> str:
    """How many of the cases' lines say that the wild Pokémon fled and the case passed."""
    fled = sum(result.startswith(("ok   fled", "WARN fled")) for result in results)
    return f"{fled} of {len(results)} first battles ended with the wild Pokémon fled (starter at 20% HP or less)"


def function_names() -> dict[int, str]:
    """Address -> name of every function, static ones too (the .map file only lists
    globals, and the battle menu handlers are static). Thumb addresses have bit 0 set."""
    out = subprocess.run(["nm", str(gba.APP / "pokeemerald.elf")], capture_output=True, text=True, check=True).stdout
    return {int(a, 16) & ~1: n for a, kind, n in re.findall(r"^([0-9a-f]{8}) ([tT]) (\w+?)(?:\.lto_priv\.\d+)?$", out, re.M)}  # a release build's names carry that suffix


def menu_types() -> list[str]:
    """The type menu's order, from the Route 101 script."""
    script = (gba.APP / "data/maps/Route101/scripts.inc").read_text()
    return re.findall(r"dynmultipush Route101_Text_Type\w+, TYPE_(\w+)", script)


def starter_table() -> dict[str, list[str]]:
    source = (gba.APP / "src/monotype/data/starters.h").read_text()
    table = source[source.index("gMonotypeStarters"):]
    table = table[:table.index("};")]
    return {t: re.findall(r"SPECIES_(\w+)", row) for t, row in re.findall(r"\[TYPE_(\w+)\]\s*=\s*\{([^}]*)\}", table)}


def species_aliases() -> dict[str, str]:
    """Name -> the name the party reader prints. Some names are aliases of a form:
    SPECIES_SINISTEA = SPECIES_SINISTEA_PHONY, so the reader prints SINISTEA_PHONY."""
    text = (gba.APP / "include/constants/species.h").read_text()
    numbers: dict[str, int] = {}
    for name, value in re.findall(r"^\s+SPECIES_(\w+) = (\w+),", text, re.M):
        number = int(value) if value.isdigit() else numbers.get(value.removeprefix("SPECIES_"))
        if number is not None:
            numbers[name] = number
    return {name: gba.SPECIES_NAMES[number] for name, number in numbers.items()}


def move_power_reader(rom: bytes, symbols: dict[str, int]):
    """sizeof(struct MoveInfo) isn't in the map, so find it: the stride where moves 1-5
    (Pound, Karate Chop, Double Slap, Comet Punch, Mega Punch) have their known powers.
    power is a 9-bit field at the top of the word at offset 8 (include/move.h)."""
    base = symbols["gMovesInfo"] - gba.ROM_START

    def power(stride: int, move: int) -> int:
        return struct.unpack_from("<I", rom, base + stride * move + 8)[0] >> 23

    for stride in range(12, 128, 4):
        if [power(stride, m) for m in range(1, 6)] == [40, 50, 15, 18, 80]:
            return lambda move: power(stride, move)
    sys.exit("Can't find struct MoveInfo's size: the layout in include/move.h changed.")


class Case:
    def __init__(self, emulator: gba.Emulator, functions: dict[int, str]):
        self.emu, self.functions, self.frames = emulator, functions, 0

    def u32(self, symbol: str, offset: int = 0) -> int:
        return struct.unpack("<I", self.emu.read(self.emu.symbols[symbol] + offset, 4))[0]

    def screen(self) -> str:
        return self.functions.get(self.u32("gMain", 4) & ~1, "?")

    def controller(self) -> str:
        return self.functions.get(self.u32("gBattlerControllerFuncs") & ~1, "?")  # battler 0: the player

    def step(self, command: str, limit: int = TIMEOUT_FRAMES) -> None:
        before = int(self.emu.command("frame"))
        self.frames += int(self.emu.command(command)) - before
        if self.frames > limit:
            raise TimeoutError(f"stuck on {self.screen()} / {self.controller()}")

    def until(self, done, command: str, limit: int = TIMEOUT_FRAMES) -> None:
        self.frames = 0
        while not done():
            self.step(command, limit)

    def tasks(self) -> set[str]:
        raw = self.emu.read(self.emu.symbols["gTasks"], 16 * 40)  # struct Task: func, isActive
        return {self.functions.get(struct.unpack_from("<I", raw, i)[0] & ~1) for i in range(0, len(raw), 40) if raw[i + 4]}

    def shot(self, label: str) -> None:
        self.emu.command(f"screenshot {self.emu.folder / 'shots' / label}.png")


def summary_header(case: Case) -> str:
    """The summary put its empty window places on screen too, as window 255: 12 bytes far past gWindows. A battle's aura
    leaves its picture there, which drew stray words over the header (UI-029). Returns "" or what is wrong."""
    emu, case.frames = case.emu, 0
    at = emu.symbols["gWindows"] + 255 * 12  # sizeof(struct Window)
    kept = emu.read(at, 8)
    emu.write(at, struct.pack("<6BH", 0, 0, 0, 30, 1, 0, 192))  # BG0, the top row, palette 0, tiles from 192 on
    for i in range(200):  # through Prof. Birch's talk until START opens the menu; mostly B, and A for the Yes he insists on
        case.step(f"press {'A' if i % 8 == 7 else 'B'} 2 30", 200000)
        case.step("press START 4 40", 200000)
        if "Task_ShowStartMenu" in case.tasks():
            break
    case.step("press A 4 150")   # POKéMON, the menu's first line before the Pokédex
    case.step("press A 4 30")    # the starter
    case.step("press A 4 150")   # SUMMARY
    case.shot("4-summary")
    screen_base = (emu.read(0x04000008, 2)[1] & 0x1F) * 0x800  # BG0CNT
    top = struct.unpack("<30H", emu.read(0x06000000 + screen_base, 60))  # the top row of BG0's map
    emu.write(at, kept)
    stray = sum(1 for tile in top if tile & 0x3FF and not tile >> 12)
    if stray:
        return f"{stray} stray tiles over the summary's header"
    return "" if top[0] >> 12 == 6 else f"the summary did not open ({case.screen()})"  # its title, in the text palette


def run_case(type_name: str, type_index: int, ball: int, expected: str, functions, move_power, aliases, check_summary=False) -> str:
    emu = gba.launch(f"smoke-{type_name.lower()}-{ball}", str(SAVE))
    case = Case(emu, functions)
    try:
        case.until(lambda: case.screen() == "CB2_MainMenu", "press START 4 30")
        case.until(lambda: case.screen() == "CB2_Overworld", "press A 4 30")  # CONTINUE
        case.step("wait 60")
        case.step("press A 2 60")      # check the bag: Birch's "help me" line
        case.step("press A 2 60")      # ...then the type menu
        for _ in range(type_index):
            case.step("press DOWN 4 8")
        case.shot("1-type-menu")
        case.step("press A 4 8")       # pick the type
        case.until(lambda: case.screen() == "CB2_StarterChoose", "wait 10")
        case.step("wait 60")           # the screen fades in on the middle ball
        if ball != 1:
            case.step(f"press {'LEFT' if ball == 0 else 'RIGHT'} 4 30")
        case.shot("2-starter")
        case.until(lambda: case.screen() == "BattleMainCB2", "press A 2 30")  # choose it, YES, into battle

        party = gba.describe_pokemon(emu.read(emu.symbols["gParties"], gba.POKEMON_SIZE), emu.types_of) or "empty party"
        if not party.startswith(aliases.get(expected, expected) + " ") or type_name not in party.split()[-1].split("/"):
            return f"FAIL wrong starter: got {party}, expected {expected} with {type_name}"

        # struct BattlePokemon (include/pokemon.h): moves at 12, pp at 37, level at 44, maxHP at 46.
        battle_mon = emu.read(emu.symbols["gBattleMons"], 48)
        moves = struct.unpack_from("<4H", battle_mon, 12)
        if battle_mon[44] != 5 or f"/{struct.unpack_from('<H', battle_mon, 46)[0]} " not in party:
            return "FAIL struct BattlePokemon changed: update the offsets in smoke.py"
        if expected == "PIKACHU" and QUICK_ATTACK not in moves:  # its only move that hits the rival's Ground starter
            return f"FAIL Pikachu has no Quick Attack: moves {moves}"
        turns = 0

        def fight() -> bool:
            nonlocal turns
            if case.screen() != "BattleMainCB2":
                return True
            controller = case.controller()
            if controller == "HandleInputChooseAction":
                turns += 1
                case.step("press A 2 10")                     # FIGHT
            elif controller == "HandleInputChooseMove":
                # The strongest move that has PP left, as a player would pick.
                pp = emu.read(emu.symbols["gBattleMons"] + 37, 4)
                best = max(range(4), key=lambda i: (pp[i] > 0 and moves[i] > 0, move_power(moves[i])))
                case.step("press UP+LEFT 4 8")                # cursor to slot 1, then over to the best move
                for button in ("RIGHT",) * (best & 1) + ("DOWN",) * (best >> 1):
                    case.step(f"press {button} 4 8")
                case.step("press A 2 10")
            else:
                case.step("press B 2 10")                     # move the battle text along
            return False

        try:
            case.until(fight, "wait 1", BATTLE_TIMEOUT_FRAMES)
        except TimeoutError:
            case.shot("error")
            return f"FAIL no win after {turns} turns: can either side hit the other?"
        outcome = emu.read(emu.symbols["gBattleOutcome"], 1)[0]
        slot = emu.read(emu.symbols["gParties"], gba.POKEMON_SIZE)  # now: Route 101's script heals the party soon after
        case.until(lambda: case.screen() == "CB2_Overworld", "press B 2 20")
        case.step("press B 2 20")
        case.shot("3-after-battle")
        party = gba.describe_pokemon(slot, emu.types_of)
        passed, fled, message = verdict(outcome, *struct.unpack_from("<HH", slot, 86))  # hp, maxHP
        if not passed:
            return f"FAIL {message} after {turns} turns: {party}"
        if check_summary and (wrong := summary_header(case)):
            return f"FAIL {wrong}"
        return passed_line(fled, party, turns)
    except Exception as error:
        case.shot("error")
        return f"FAIL {type(error).__name__}: {error}"
    finally:
        emu.close()


def pokedex_search_case(functions) -> str:
    """The Pokédex's search results: nothing in them closes the Pokédex in one press."""
    emu = gba.launch("smoke-pokedex-search", str(SAVE))
    case = Case(emu, functions)

    def press(button: str, expected: str, after: str) -> None:
        case.step(f"press {button} 4 180")
        if expected not in case.tasks():
            case.shot("error")
            found = ", ".join(sorted(t for t in case.tasks() if t and ("Pok" in t or "Search" in t))) or case.screen()
            raise AssertionError(f"{after}: expected {expected}, got {found}")

    try:
        case.until(lambda: case.screen() == "CB2_MainMenu", "press START 4 30")
        case.until(lambda: case.screen() == "CB2_Overworld", "press A 4 30")  # CONTINUE
        case.step("wait 60")
        # Give the player the POKéDEX (FLAG_SYS_POKEDEX_GET) with many Pokémon seen: dexSeen ends where dexCaught starts.
        info = emu.symbols["gMonotypeHarnessInfo"] - gba.ROM_START
        _, flags_at, badge_flag, _, _, _, dex_at = struct.unpack_from("<7H", emu.rom, info)
        save = case.u32("gSaveBlock1Ptr")
        flag = badge_flag - 6  # include/constants/flags.h: SYSTEM_FLAGS + 1, the badges are + 7
        emu.write(save + flags_at + flag // 8, bytes([emu.read(save + flags_at + flag // 8, 1)[0] | 1 << flag % 8]))
        emu.write(save + dex_at - 100, b"\xff" * 100)
        case.step("press START 4 40")
        press("A", "Task_HandlePokedexInput", "POKéDEX in the start menu")
        press("SELECT", "Task_HandleSearchTopBarInput", "SELECT on the list")
        press("A", "Task_HandleSearchMenuInput", "SEARCH on the top bar")
        for _ in range(6):
            case.step("press DOWN 4 20")          # to OK
        case.step("press A 4 240")                # search...
        case.step("press A 4 180")                # ..."Search completed"
        case.shot("1-results")
        case.step("press START 4 60")
        press("B", "Task_HandleSearchResultsInput", "B in the results' START menu")
        case.step("press A 4 180")                # a result's page
        press("B", "Task_HandleSearchResultsInput", "B on a result's page")
        press("B", "Task_HandlePokedexInput", "B in the results")
        case.shot("2-after-B")
        case.step("press B 4 180")
        if case.screen() != "CB2_Overworld":
            return f"FAIL B on the full list did not close the Pokédex: {case.screen()}"
        return "ok"
    except Exception as error:
        case.shot("error")
        return f"FAIL {type(error).__name__}: {error}"
    finally:
        emu.close()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-j", type=int, default=6, help="emulators at once")
    parser.add_argument("types", nargs="*", help="only these types, e.g. FIRE WATER")
    args = parser.parse_args()

    order, starters = menu_types(), starter_table()
    functions, aliases = function_names(), species_aliases()
    probe = gba.load_symbols(gba.APP / "pokeemerald.map")
    move_power = move_power_reader((gba.APP / "pokeemerald.gba").read_bytes(), probe)
    assert functions.get(probe["BattleMainCB2"] & ~1) == "BattleMainCB2", "nm and the map disagree"

    cases = [(t, order.index(t), ball, starters[t][ball])
             for t in (args.types or order) for ball in range(3)]
    start = time.monotonic()
    with ThreadPoolExecutor(args.j) as pool:
        # The Pokédex case writes into the save through gMonotypeHarnessInfo; a release build drops that unused table.
        search = pool.submit(pokedex_search_case, functions) if "gMonotypeHarnessInfo" in probe else None
        results = list(pool.map(lambda c: (c, run_case(*c, functions, move_power, aliases, c == cases[0])), cases))
    failed = 0
    for (type_name, _, ball, species), result in results:
        failed += result.startswith("FAIL")
        print(f"{type_name:9} {ball} {species:11} {result}")
    searched = search.result() if search else "skipped: this ROM has no harness table (a release build)"
    failed += searched.startswith("FAIL")
    print(f"Pokédex search        {searched}")
    total = len(results) + bool(search)
    print(f"\n{fled_summary([result for _, result in results])}")
    print(f"{total - failed}/{total} passed{'' if search else ', 1 skipped'} in {time.monotonic() - start:.0f}s")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":  # check_smoke.py imports this file for verdict()
    main()
