# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Hand check of a trial, scripted: uv run playtest/trial_check.py
From the Route 101 save: pick Fire, get all badges and a Lv61 Charizard from the debug menu, warp to Fiery Path,
beat the guardian, and screenshot every text box after the battle (runs/trial-check/shots/)."""
import mcp_server as gba

emu = gba.launch("trial-check", str(gba.PLAYTEST / "saves" / "route101-bag.sav"))
def press(buttons, times=1, hold=4, release=8):
    for _ in range(times):
        emu.command(f"press {buttons} {hold} {release}")
shot = lambda label: emu.command(f"screenshot {emu.folder / 'shots' / label}.png")
press("START", 6, release=30); press("A", 8, release=45)
press("A", 2, release=60); emu.command("wait 90"); press("DOWN", release=10)      # the type menu: Fire
press("A", 100, release=50); press("B", 8, release=50)                             # starter, battle, Birch's lab
press("R+START", hold=6, release=40); press("DOWN", 8); press("A", release=30)
press("DOWN", 11); press("A", release=30); press("B", release=30)                   # Toggle All badges
press("DOWN", 3); press("A", release=30); press("DOWN"); press("A", release=30)
press("UP", 5, release=6); press("A", release=20); press("RIGHT", release=10); press("UP", 6, release=6)
press("A", 3, release=90); press("B", 4, release=40)                                # Charizard Lv61
press("R+START", hold=6, release=40); press("A", release=30); press("DOWN"); press("A", release=30)   # Utilities: warp
press("UP", 24, release=6); press("A", release=20); press("UP", 14, release=6); press("A", 2, release=150)
shot("0-fiery-path"); print(gba.describe_pokemon(emu.read(emu.symbols["gParties"] + gba.POKEMON_SIZE, gba.POKEMON_SIZE), emu.types_of))
press("RIGHT", hold=18, release=10); press("UP", hold=90, release=10)
press("A", 40, release=110)                                                          # talk, fight, the starter faints
press("B", release=30); press("RIGHT", release=15); press("A", 14, release=110)      # send Charizard, attack
for i in range(22):
    shot(f"{i + 1:02d}"); press("A", release=130)
print(gba.describe_pokemon.__name__, "done")
