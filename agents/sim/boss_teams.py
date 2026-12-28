# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Print the team each gym really fields against a type: uv run agents/sim/boss_teams.py WATER FLYING

For other bosses, name them with the badges the player has: ... FIRE BRENDAN_ROUTE_110_MUDKIP=2 WALLY_VR_1=8
(the rival's and Wally's teams are built from the player's type, and grow from fight to fight).
Add --moves to list each Pokémon's moves.

Starts a sim battle for each gym and type and reads the opponent's party from memory, so it shows the
swap-in slots as the game builds them (the test build has its own trainer data and cannot).
"""
import struct
import sys

import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mcp"))  # the emulator server
import mcp_server as gba
from play.common import MOVE_NAMES  # counted: names given by another's name too (check_sets.py)

# Where the moves block sits among a Pokémon's four encrypted blocks, by personality % 24 (see describe_pokemon).
BLOCK_ORDERS = "GAEM GAME GEAM GEMA GMAE GMEA AGEM AGME AEGM AEMG AMGE AMEG EGAM EGMA EAGM EAMG EMGA EMAG MGAE MGEA MAGE MAEG MEGA MEAG".split()


def moves_of(slot: bytes) -> str:
    personality, ot_id = struct.unpack_from("<II", slot, 0)
    words = [word ^ personality ^ ot_id for word in struct.unpack_from("<12I", slot, 32)]
    first = BLOCK_ORDERS[personality % 24].index("A") * 3
    moves = [words[first] & 0x7FF, words[first] >> 16 & 0x7FF, words[first + 1] & 0x7FF, words[first + 1] >> 16 & 0x7FF]
    return " " + "/".join(MOVE_NAMES.get(move, str(move)) for move in moves if move)


show_moves = "--moves" in sys.argv
sys.argv = [arg for arg in sys.argv if arg != "--moves"]
GYMS = ["ROXANNE_1", "BRAWLY_1", "WATTSON_1", "FLANNERY_1", "NORMAN_1", "WINONA_1", "TATE_AND_LIZA_1", "JUAN_1"]
emu = gba.launch("boss-teams", str(gba.SAVES / "route101-bag.sav"))
sim = emu.symbols["gMonotypeSim"]
while struct.unpack("<I", emu.read(emu.symbols["gMain"] + 4, 4))[0] & ~1 != emu.symbols["CB2_Overworld"]:
    emu.command("press A 4 30")
emu.command("wait 60")
trainer_ids = {n: i for i, n in gba.parse_names("include/constants/opponents.h", r"^#define TRAINER_(\w+)\s+(\d+)$").items()}
type_ids = {n: i for i, n in gba.TYPE_NAMES.items()}
bosses = [arg.split("=") for arg in sys.argv[1:] if "=" in arg] or [(boss, badges) for badges, boss in enumerate(GYMS)]
for boss, badges in bosses:
    for type_name in (arg for arg in sys.argv[1:] if "=" not in arg):
        request = struct.pack("<BBBbBBHIIB", 1, type_ids[type_name], int(badges), 0, 3, 0, trainer_ids[boss], 7, 7, 0)
        emu.write(sim + 1, request[1:])
        emu.write(sim, request[:1])
        emu.command("wait 500")
        party = emu.read(emu.symbols["gParties"] + 600, 600)  # the opponent's party is the second block of six
        mons = [gba.describe_pokemon(party[i * 100:(i + 1) * 100], emu.types_of) for i in range(6)]
        print(f"{boss[:24]:25}{type_name:9}", ", ".join(m.split(" HP")[0] + (moves_of(party[i * 100:]) if show_moves else "")
                                                         for i, m in enumerate(mons) if m), flush=True)
        emu.command(f"until {sim:x} 3 200000 B")
        emu.command("wait 30")
emu.close()
