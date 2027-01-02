"""The smoke test's verdict on how the first battle ended: python3 tests/play/check_smoke.py

No ROM and no emulator, and plain python3 is enough: the emulator server that smoke.py imports is stood in for.
"""

import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
# What smoke.py reads from the server while it loads.
sys.modules["mcp_server"] = types.SimpleNamespace(APP=HERE.parents[1] / "app", SAVES=HERE, Emulator=object)
import smoke

assert smoke.verdict(1, 20, 20) == (True, False, ""), "a win passes"
assert smoke.verdict(6, 4, 20) == (True, True, ""), "fled with 20% HP passes as fled"
assert smoke.verdict(6, 5, 24) == (True, True, ""), "5 of 24 HP is 20% to the game, which rounds down"
assert smoke.verdict(6, 21, 100) == (False, False, "battle outcome 6 (1 = won)"), "fled with 21% HP is a fault"
assert smoke.verdict(2, 0, 20) == (False, False, "battle outcome 2 (1 = won)"), "a lost battle is a fault"

lines = [smoke.passed_line(True, "TORCHIC", 7), smoke.passed_line(True, "TORCHIC", 11),
         smoke.passed_line(False, "TORCHIC", 2), "FAIL battle outcome 6 (1 = won) after 3 turns: TORCHIC"]
assert "fled" in lines[0] and "fled" in lines[1] and "fled" not in lines[2], lines
assert smoke.fled_summary(lines).startswith("2 of 4 "), smoke.fled_summary(lines)
assert smoke.fled_summary(lines[2:]).startswith("0 of 2 "), smoke.fled_summary(lines[2:])

print("all checks passed")
