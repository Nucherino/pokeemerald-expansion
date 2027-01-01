"""Self-check of harness.lua's compound commands: uv run tests/play/check_harness.py
Walks a route in the player's bedroom with `path`, hits a wall, waits with `untilany`, and checks the event log
and the crash snapshots, also one taken in the middle of a save (check_snapshot_in_save). Then the story check's fight
driver: the lead faints while the fight goes on (check_fight_sends_next). Run it after changing harness.lua or
story_check.py."""
# /// script
# dependencies = ["mcp>=1.2", "pillow"]
# ///
import struct
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "agents", "mcp"))  # the emulator server
import mcp_server as gba
import story_check as story
from check_save import damage


def check_snapshot_in_save(run: story.Run) -> None:
    """Loading a snapshot taken while the game saves must leave both save slots whole (BUG-009)."""
    emu, save = run.emu, run.emu.folder / "game.sav"
    half = 16  # sectors in half a flash chip: the fault needs a sector of the second half
    counter = emu.symbols["gSaveCounter"]
    for ups in (2, 0):  # one of two saves in a row goes to the second slot, sectors 14 to 27
        run.press("START", release=30)
        run.press("UP", ups)  # up from the top: OPTION, SAVE; the menu remembers it the second time
        before = emu.read(counter, 1)[0]
        reply = emu.command(f"untilany 1200 A !{counter:x}:ff:{before:x}").split()
        assert reply[1] == "1", "the game never saved"
        middle = None
        for _ in range(400):
            left = struct.unpack("<H", emu.read(emu.symbols["gFlashNumRemainingBytes"], 2))[0]
            part = struct.unpack("<H", emu.read(emu.symbols["gSaveDataBuffer"] + 4084, 2))[0]
            sector = (part + run.u32("gLastWrittenSector") % 0x10000) % 14 + 14 * ((before + 1) % 2)
            if sector >= half and 1000 < left < 3000 and not middle:
                middle = emu.folder / "states" / "in-save.ss"
                emu.command(f"savestate {middle}")
            emu.command("wait 1")
        run.press("B", 4, release=30)
        assert not damage(save.read_bytes()), damage(save.read_bytes())
        if middle:
            break
    assert middle, "no snapshot in the middle of a save"
    emu.command(f"loadstate {middle}")
    emu.command("wait 600")  # the save goes on to its end
    assert not damage(save.read_bytes()), f"a snapshot in the middle of a save damaged the save file: {damage(save.read_bytes())}"


def check_fight_sends_next(run: story.Run) -> None:
    """The story check's fight driver sends in the next Pokémon when the lead faints and the fight goes on (TLS-311):
    against Roxanne, and against a wild legendary, where the game first asks "Use next Pokémon?". The lead can only
    fall, the second has fainted already, so the third (the legendary) is the first that can fight, and it wins."""
    emu, symbols, size = run.emu, run.emu.symbols, story.gba.POKEMON_SIZE
    party = symbols["gParties"]
    strong, weak = (emu.read(party + i * size, size) for i in range(2))  # the legendary and the starter
    fainted = weak[:86] + bytes(2) + weak[88:]  # struct Pokemon: hp at 86

    def regirock() -> bool:
        run.warp("DESERT_RUINS", (8, 8))
        run.press("UP", hold=2, release=12); run.press("UP", hold=2, release=12)
        run.press("A", release=60)
        for _ in range(60):
            if run.screen() == "BattleMainCB2":
                return True
            run.press("B", hold=2, release=30)
        return False

    run.sturdy = False  # a sturdy lead cannot faint
    run.move_power = story.move_power_reader((story.REPO / "pokeemerald.gba").read_bytes(), emu.symbols)  # it attacks
    for label, challenge in (("trainer", lambda: run.challenge_roxanne("driver")), ("wild", regirock)):
        for i, mon in enumerate((weak, fainted, strong, weak)):
            emu.write(party + i * size, mon)
        emu.write(symbols["gPartiesCount"], b"\x04")
        run.set_flag(run.badge_flag, False)
        assert challenge(), f"{label}: no battle started {run.problems}"
        for _ in range(200):
            if run.functions.get(run.u32("gBattlerControllerFuncs") & ~1) == "HandleInputChooseAction":
                break
            run.press("B", hold=2, release=20)
        else:
            raise AssertionError(f"{label}: no action menu")
        for battler, move in ((0, story.SPLASH), (1, story.TACKLE)):  # struct BattlePokemon: moves 12, pp 37, hp 42
            mon = symbols["gBattleMons"] + battler * run.battle_mon_size
            emu.write(mon + 12, struct.pack("<4H", *[move] * 4)); emu.write(mon + 37, bytes([20] * 4))
        emu.write(symbols["gBattleMons"] + 6, struct.pack("<H", 999))  # speed: a "no" to the question would get away
        emu.write(symbols["gBattleMons"] + 42, struct.pack("<H", 1))
        run.fight()
        outcome, out = emu.read(symbols["gBattleOutcome"], 1)[0], emu.read(symbols["gBattlerPartyIndexes"], 1)[0]
        assert outcome == 1, f"{label}: the driver left the fight at {run.screen()} with outcome {outcome}, wanted 1 (won)"
        assert out == 2, f"{label}: party member {out + 1} ended the fight, wanted 3, the first that could"
        run.finish_scene(label)
        assert not run.problems, run.problems


def main() -> None:
    run = story.Run("FIRE", story.function_names(), lambda move: 0)
    emu, symbols = run.emu, run.emu.symbols
    try:
        run.start()
        # The player's bedroom: nobody walks about in it, so only walls can block a step.
        area = story.MapData("LittlerootTown_BrendansHouse_2F")
        spot = next((x, y) for y in range(1, 12) for x in range(1, 12)
                    if all(area.walkable(x + dx, y + dy) and (x + dx, y + dy) not in area.objects for dx in range(3) for dy in range(3)))
        run.warp("LITTLEROOT_TOWN_BRENDANS_HOUSE_2F", spot)
        log, states = emu.folder / "events.log", emu.folder / "states" / "auto.ss"
        log.unlink(missing_ok=True); states.parent.mkdir(exist_ok=True)
        player = emu.read(symbols["gPlayerAvatar"] + 5, 1)[0]
        coords = symbols["gObjectEvents"] + player * run.object_size + run.coords_at
        emu.command(f"eventlog {log}")  # command() raises on an "err" reply and drops the "ok"
        emu.command(f"watch {coords:x} 4 position")
        emu.command(f"watch *{symbols['gSaveBlock1Ptr']:x}+4 2 map")  # behind a pointer: the map's group and number
        emu.command(f"autostate {states} 30")
        x, y = run.position()

        reply = emu.command(f"path {coords:x} RRDD").split()
        assert reply[1:3] == ["4", "done"] and run.position() == (x + 2, y + 2), reply
        reply = emu.command(f"path {coords:x} BLL").split()  # running
        assert reply[1:3] == ["2", "done"] and run.position() == (x, y + 2), reply
        reply = emu.command(f"path {coords:x} {'U' * 30}").split()  # the wall is in the way
        assert reply[2] == "blocked" and int(reply[1]) < 30, reply
        raw_x = emu.read(coords, 1)[0]  # as the game stores it: the map's border is added to x and y
        reply = emu.command(f"path {coords:x} DDDD {coords:x}:ff:{raw_x:x} {coords:x}:ff:fe").split()
        assert reply[2:4] == ["stop", "1"] and reply[1] == "0", reply  # condition 1 is already true: stops before a step

        frame = int(emu.command("frame"))
        reply = emu.command(f"untilany 50 - {coords:x}:ff:fe").split()  # never true: times out
        assert reply[1] == "0" and int(reply[0]) - frame == 50, reply
        reply = emu.command(f"untilany 50 B !{coords:x}:ff:fe").split()
        assert reply[1] == "1" and int(reply[0]) - frame <= 52, reply

        lines = log.read_text().splitlines()
        assert lines[0].endswith("start") and sum("position" in line for line in lines) >= 6, lines
        assert not any(" map " in line for line in lines), lines  # we never left the room
        snapshots = [p for p in (states.with_name("auto.ss.0"), states.with_name("auto.ss.1")) if p.exists()]
        assert len(snapshots) == 2, snapshots
        emu.command(f"path {coords:x} DD")
        emu.command(f"loadstate {max(snapshots, key=lambda p: p.stat().st_mtime)}")
        emu.command("autostate - 0")
        emu.command("wait 60")
        check_snapshot_in_save(run)
        check_fight_sends_next(run)
        print(f"ok: path, untilany, watch ({len(lines)} events), autostate, a snapshot in the middle of a save, "
              "the fight driver's next Pokémon")
    finally:
        emu.close()


if __name__ == "__main__":
    main()
