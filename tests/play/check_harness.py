"""Self-check of harness.lua's compound commands: uv run tests/play/check_harness.py
Walks a route in the player's bedroom with `path`, hits a wall, waits with `untilany`, and checks the event log
and the crash snapshots. Run it after changing harness.lua."""
# /// script
# dependencies = ["mcp>=1.2", "pillow"]
# ///
import struct
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "agents", "mcp"))  # the emulator server
import mcp_server as gba
import story_check as story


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
        print(f"ok: path, untilany, watch ({len(lines)} events), autostate")
    finally:
        emu.close()


if __name__ == "__main__":
    main()
