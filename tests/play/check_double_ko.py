# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""A double battle goes on after a knock-out (BUG-017): uv run tests/play/check_double_ko.py

Tate and Liza against the player's last two Pokémon. The turn's last action knocks one of them out, so nobody is sent
out and the menu comes at once, while the left foe still plays its knock-out animation (Whiscash's, a long one). The
other one's move and target are chosen as fast as the buttons go. The target cursor's blink used to cut that animation
off, and the first status move after it (a damaging one does not wait) stood still for ever on "The opposing Claydol
used Amnesia!". The turn is played three times from one snapshot. One game, FIRE; no AI involved.
"""
import struct
import sys

import story_check as story

SPEED, MOVES, PP, HP = 6, 12, 37, 42  # struct BattlePokemon (include/pokemon.h)
TRIES = 3                             # now and then the cursor comes after the animation
PARTY_HP = 86                         # struct Pokemon
AMNESIA = int(story.re.search(r"MOVE_AMNESIA = (\d+),", story.source("include/constants/moves.h")).group(1))
TURN_FRAMES = 12000                   # a turn here takes about 3500


def main() -> str:
    run = story.Run("FIRE", story.function_names(), lambda move: 0)
    emu, symbols, functions = run.emu, run.emu.symbols, run.functions

    def write(battler: int, at: int, data: bytes) -> None:
        emu.write(symbols["gBattleMons"] + battler * run.battle_mon_size + at, data)

    def hp(battler: int) -> int:
        return struct.unpack("<H", emu.read(symbols["gBattleMons"] + battler * run.battle_mon_size + HP, 2))[0]

    def chooser() -> tuple[int, str] | None:
        """Which of the player's battlers is asked for something, and by which function."""
        for battler in (0, 2):
            control = functions.get(run.u32("gBattlerControllerFuncs", 4 * battler) & ~1, "?")
            if control.startswith("HandleInputChoose"):
                return battler, control
        return None

    def choose() -> set[int]:
        """Press A until the turn's choices are made. Returns the foes the cursor stood on."""
        aimed, idle = set(), 0
        while idle < 20:
            asked = chooser()
            idle = 0 if asked else idle + 1
            if asked and asked[1] == "HandleInputChooseTarget":
                aimed.add(emu.read(symbols["gMultiUsePlayerCursor"], 1)[0])
            emu.command("press A 1 1" if asked else "wait 1")
        return aimed

    def next_menu() -> bool:
        """Let the turn play. False: it never ended."""
        start = int(emu.command("frame"))
        while not chooser():  # B moves the text along
            if int(emu.command("frame")) - start > TURN_FRAMES:
                return False
            emu.command("press B 1 1")
        return True

    def knock_out_and_go_on() -> str:
        """The turn of the knock-out and the one after it. Returns "" or what is wrong."""
        choose()
        if not next_menu():
            return "the turn of the knock-out never ended"
        last = [battler for battler in (0, 2) if hp(battler)]
        assert len(last) == 1, f"standing: {last}"
        write(last[0], HP, struct.pack("<H", 999))
        write(last[0], MOVES, struct.pack("<4H", *[story.STRUGGLE] * 4))  # it asks for a target
        assert choose(), "nobody asked for a target"
        return "" if next_menu() else "the battle stands still in the turn after it"

    try:
        run.start()
        party = symbols["gParties"]
        assert len(run.party()) >= 2, run.party()
        for i in range(2, len(run.party())):  # two can fight
            emu.write(party + i * story.gba.POKEMON_SIZE + PARTY_HP, bytes(2))
        folder, spot = story.BOSSES["TATE_AND_LIZA_1"]
        run.warp("MOSSDEEP_CITY_GYM", (spot[0], spot[1] + 1))
        run.press("UP", hold=2, release=12)
        run.press("A", release=30)
        for _ in range(200):
            if run.screen() == "BattleMainCB2" and chooser():
                break
            run.press("B", hold=2, release=30)
        else:
            return f"FAIL the battle did not start ({run.screen()})"
        assert emu.read(symbols["gBattlersCount"], 1)[0] == 4 and hp(0) and hp(2), "not a double battle of two against two"

        # Only the slow foe on the right hurts: whoever of yours it hits falls, and that ends the turn.
        # (Written now, and not later: the foes pick their next move before the menu is there.)
        for battler, move, speed in ((0, story.SPLASH, 90), (1, AMNESIA, 80), (2, story.SPLASH, 70), (3, story.STRUGGLE, 1)):
            write(battler, MOVES, struct.pack("<4H", *[move] * 4))
            write(battler, PP, bytes([20] * 4))
            write(battler, SPEED, struct.pack("<H", speed))
            if battler in (0, 2):
                write(battler, HP, struct.pack("<H", 1))
        write(1, 0, struct.pack("<H", story.SPECIES_IDS["WHISCASH"]))  # its animation is a long one: Claydol's is over before the menu
        ready = emu.folder / "states" / "ready.ss"
        ready.parent.mkdir(exist_ok=True)
        emu.command(f"savestate {ready}")
        for i in range(TRIES):
            emu.command(f"loadstate {ready}")
            emu.command(f"wait {1 + 7 * i}")  # other random numbers
            if wrong := knock_out_and_go_on():
                run.shot("stuck")
                text = story.decode(emu.read(symbols["gDisplayedStringBattle"], 60))
                return f"FAIL try {i + 1}: {wrong}; the text is {text!r}"
        return f"ok: the battle went on after the knock-out, {TRIES} of {TRIES} times"
    finally:
        emu.close()


if __name__ == "__main__":
    result = main()
    print(result)
    sys.exit(result.startswith("FAIL"))
