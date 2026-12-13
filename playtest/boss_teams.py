# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Print the team each gym really fields against a type: uv run playtest/boss_teams.py WATER FLYING

Starts a sim battle for each gym and type and reads the opponent's party from memory, so it shows the
swap-in slots as the game builds them (the test build has its own trainer data and cannot).
"""
import struct
import sys

import mcp_server as gba

GYMS = ["ROXANNE_1", "BRAWLY_1", "WATTSON_1", "FLANNERY_1", "NORMAN_1", "WINONA_1", "TATE_AND_LIZA_1", "JUAN_1"]
emu = gba.launch("boss-teams", str(gba.PLAYTEST / "saves" / "route101-bag.sav"))
sim = emu.symbols["gMonotypeSim"]
while struct.unpack("<I", emu.read(emu.symbols["gMain"] + 4, 4))[0] & ~1 != emu.symbols["CB2_Overworld"]:
    emu.command("press A 4 30")
emu.command("wait 60")
trainer_ids = {n: i for i, n in gba.parse_names("include/constants/opponents.h", r"^#define TRAINER_(\w+)\s+(\d+)$").items()}
type_ids = {n: i for i, n in gba.TYPE_NAMES.items()}
for badges, boss in enumerate(GYMS):
    for type_name in sys.argv[1:]:
        request = struct.pack("<BBBbBBHIIB", 1, type_ids[type_name], badges, 0, 3, 0, trainer_ids[boss], 7, 7, 0)
        emu.write(sim + 1, request[1:])
        emu.write(sim, request[:1])
        emu.command("wait 500")
        party = emu.read(emu.symbols["gParties"] + 600, 600)  # the opponent's party is the second block of six
        mons = [gba.describe_pokemon(party[i * 100:(i + 1) * 100], emu.types_of) for i in range(6)]
        print(f"{boss:16}{type_name:9}", ", ".join(m.split(" HP")[0] for m in mons if m), flush=True)
        emu.command(f"until {sim:x} 3 200000 B")
        emu.command("wait 30")
emu.close()
