# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Lag survey: uv run tests/play/lag_survey.py [MAP_NAME...]   (default: every town, city and route)

Warps to each map with the debug menu, runs about for ten seconds and reports the share of frames the game
dropped. The play clock ticks once per main loop, so loops / frames under 1 is a slow game: text and walking
both drag. Lists the maps over 3%, worst first. Ends with 1 when a map could not be measured (a slow map is a
result, not a fault)."""
import random
import struct
import sys

import story_check as sc

run = sc.Run("WATER", sc.function_names(), sc.move_power_reader((sc.REPO / "pokeemerald.gba").read_bytes(), sc.gba.load_symbols(sc.REPO / "pokeemerald.map")))
run.start()
e = run.emu
clock_at = lambda: struct.unpack("<I", e.read(e.symbols["gSaveBlock2Ptr"], 4))[0] + 0x0E


def clock() -> int:
    h, m, s, v = struct.unpack("<HBBB", e.read(clock_at(), 5))
    return ((h * 60 + m) * 60 + s) * 60 + v


frame = lambda: int(e.command("frame").split()[-1])
names = [n.upper() for n in sys.argv[1:]] or [n for n in sc.MAPS if n in sc.MAP_FOLDERS and "_" not in sc.MAP_FOLDERS[n]]
rows, skipped = [], []
random.seed(1)
for name in names:
    try:
        run.warp(name)
        lags = []
        for _ in range(10):
            c, f = clock(), frame()
            e.command(f"press {random.choice(['LEFT', 'RIGHT', 'UP', 'DOWN'])}+B 58 2")
            lags.append(100 * (1 - (clock() - c) / max(frame() - f, 1)))
        rows.append((sum(lags) / len(lags), max(lags), name))
        print(f"{name:<28}{rows[-1][0]:5.1f}% mean {rows[-1][1]:5.1f}% worst second", flush=True)
        run.press("B", 6)  # out of anything the run walked into
    except Exception as error:  # a map the debug warp can't stand on
        skipped.append(name)
        print(f"{name:<28}skipped: {str(error)[:60]}", flush=True)
print("\nOver 3%:", ", ".join(f"{n} {a:.0f}%" for a, _, n in sorted(rows, reverse=True) if a > 3) or "none")
e.close()
sys.exit(1 if skipped else 0)
