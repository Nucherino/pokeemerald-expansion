# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Check the playthrough tools (play_tools.py) the way an agent uses them: uv run tests/play/check_play.py
From the save at Birch's bag it picks Fire, wins the first battle with `battle`, answers the two
questions, leaves the lab by its mat, walks to Route 101, travels to Oldale with `go`, heals, saves, asks
the shop what it sells, stops and resumes. It first checks, without the emulator, the route planner on the maps
alone, how the game's text and names are read (check_reading), that Ninjask and Shedinja keep a party number
each (check_numbers) and which fights the interviewer is told of (check_interview), then, on the
game it saved, `use_item` with Rare Candies, `fly`, a battle with three moves and `catch` (check_bag), then, on
saves/cable-car.sav, `go` from Mt. Chimney's cable car station (check_cable_car), `go` into the Magma Hideout with and
without the emblem that opens its door, and `heal` from beside Maxie in it (check_hideout),
that no button is lost on a screen that fades or changes (check_settled), `catch` when the lead faints
and who `battle` "auto" says fainted (check_faint), what `catch` says when it did not weaken (check_weaken) and when another battle follows a catch (check_next_battle), that no tool fights a wild Pokémon of your type you lack (check_wanted), a lost or
drawn battle as the tools tell and count it (check_lost), what `state` reads while the game moves its saved data after a
lost battle, on saves/victory-road.sav (check_whiteout), that a read waits at a battle's start (check_battle_start) and is
refused in words that can be followed where the game never has the saved data whole (check_unreadable), choice
boxes as the screen shows them (check_boxes), `go` where the story shuts a road, on saves/wally.sav (check_blocked),
that a reply carries what the game told during a long script: a beaten guardian that joins, an item handed over
(check_told), a long box whole (check_long_text), which Pokémon Center `heal` picks (check_centers), the ways out of
Shoal Cave and up to the Abandoned Ship (check_arrows), `go` to a Gym Leader for a rematch and `state`'s quest line at
the League (check_rematch), `buy` and `heal` in the League's hall
(saves/league.sav), Strength boulders (saves/victory-road.sav) and `catch` with only Master Balls left
(check_faults), a storm's cave up a muddy slope, without and with the Mach Bike (check_muddy_slope), who
stands behind a picture the game chooses at run time: a guardian and your rival (check_pictures), who
may come in: `switch` in a single battle, against twins and in STEVEN's tag battle (check_switch), held items
given and taken and a Mega Evolution, on saves/league.sav (check_mega), and where
`go` must end up: a tile by map, who is there now, a storm's cave, shut doors, the Seafloor Cavern, Petalburg Gym
and the League's rival (check_routes), Fortree's and Mossdeep's Leaders in one call each (check_rooms), and names, `buy` away from a counter, a walking trainer and what the replies
say (check_tools), what a player is asked when its run is over, at a job's Badge and at the Hall of Fame
(check_run_over), the question a Badge's note asks for a team and a report that names one (check_badge_note), that
`state` gives no Badges or money where no game is loaded (check_title), and that each Badge's flag comes from the built
game's table (check_badge_table). The interviewer's question
(ask.txt) reaches a reply once and its answer is filed. About fifteen minutes; `--only check_switch,check_faint` runs
those parts alone (check_bag, check_boxes and check_lost need the save an earlier "main" left in agents/runs).
Run it after changing play_tools.py, play/, harness.lua or mcp_server.py."""

import argparse
import asyncio
import csv
import json
import os
import re
import shutil
import struct
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "agents" / "mcp"))
sys.path.append(str(Path(__file__).resolve().parents[2] / "agents" / "players"))  # bosses.py, the tracker
import play_tools
from play.common import BADGE_PLACE, FIELD_BADGE, FLAG_IDS, ITEM_NAMES, MOVE_NAMES

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

REPO = Path(__file__).resolve().parents[2]
RUN = "check-play"
# A call hands back when its time is up, and a busy machine then fails a long trip (TLS-073): no such limit for the parts
# that run the tools here. The parts that try the limit set their own.
play_tools.CALL_SECONDS = 1800
FIRE = re.findall(r"dynmultipush Route101_Text_Type\w+, TYPE_(\w+)", (REPO / "app/data/maps/Route101/scripts.inc").read_text()).index("FIRE")


def check_planner() -> None:
    """Whole trips on the maps alone, re-planning at every door and edge the way `go` does."""
    def trip(folder: str, start: tuple, wanted: str, can: frozenset) -> list[str]:
        maps = []
        for _ in range(60):
            a = play_tools.area(folder)
            leg = play_tools.plan(folder, start, a.fixed, can, lambda b, came: b.folder == wanted)
            if not leg:
                return maps if leg == () else maps + ["no way"]
            came = a.reach(start[:2], start[2], start[3], a.fixed, can=can)
            exit = next(e for e in a.ways_out(came, can) if (e[0][0], e[0][1], e[1], e[2]) == leg)
            folder, level = leg[3], play_tools.area(leg[3]).tile(exit[3], exit[4])[1]
            start = (exit[3], exit[4], exit[0][2] if level == 15 else level, play_tools.area(folder).water(exit[3], exit[4]))
            maps.append(folder)
        return maps

    none, rocks, all_moves = frozenset(), frozenset({"BREAKABLE_ROCK"}), frozenset({"SURF", "CUTTABLE_TREE", "BREAKABLE_ROCK", "DIVE", "WATERFALL"})
    assert trip("Route104", (19, 67, 3, False), "RustboroCity_Gym", none) == ["PetalburgWoods", "Route104", "RustboroCity", "RustboroCity_Gym"]  # through the door
    assert trip("MauvilleCity", (22, 6, 3, False), "Route113", none) == ["no way"]                  # the rocks on Route 111
    way = trip("MauvilleCity", (22, 6, 3, False), "Route113", rocks)   # Rock Smash, no Go-Goggles: round the desert
    assert way == ["Route111", "Route112", "FieryPath", "Route112", "Route111", "Route113"], way
    assert trip("MauvilleCity", (22, 6, 3, False), "Route113", rocks | {"GO_GOGGLES"}) == ["Route111", "Route113"]  # across it
    assert trip("MauvilleCity", (22, 6, 3, False), "FortreeCity_Gym", all_moves)[-2:] == ["FortreeCity", "FortreeCity_Gym"]  # Surf, ladders, bridges
    assert trip("LilycoveCity", (24, 15, 3, False), "MossdeepCity", all_moves) == ["Route124", "MossdeepCity"]             # a ledge, the beach, the sea
    assert trip("MossdeepCity", (28, 17, 5, False), "EverGrandeCity_PokemonCenter_1F", all_moves)[-2:] == ["EverGrandeCity", "EverGrandeCity_PokemonCenter_1F"]  # the waterfall
    assert trip("MossdeepCity", (28, 17, 5, False), "EverGrandeCity_PokemonCenter_1F", all_moves - {"WATERFALL"}) == ["no way"]
    assert trip("MossdeepCity", (28, 17, 5, False), "SootopolisCity_Gym_1F", all_moves)[-4:] == ["Underwater_Route126", "Underwater_SootopolisCity", "SootopolisCity", "SootopolisCity_Gym_1F"]  # Dive
    assert trip("MauvilleCity", (22, 6, 3, False), "TotemDen", none) == ["Route118", "TotemDen"]  # the gap in the trees
    assert trip("TotemDen", (9, 6, 3, False), "MauvilleCity", none) == ["Route118", "MauvilleCity"]
    # The whole walked way, which says what a flight would leave behind (TLS-070): `trip`'s maps, one search
    from play.maps import walked
    way = walked("Route104", (19, 67, 3, False), play_tools.area("Route104").fixed, none, lambda b, came: b.folder == "RustboroCity_Gym")
    assert [folder for folder, _ in way] == ["Route104", "PetalburgWoods", "Route104", "RustboroCity", "RustboroCity_Gym"], way
    # A wild Pokémon on Victory Road's bridge, right over a player who passes under it: the way goes round to its level (BUG-010).
    bridge, tile = play_tools.area("VictoryRoad_B2F"), (35, 19)
    path, face, exact = bridge.route(tile, 3, tile, False, {tile}, set(), all_moves, level=4)
    assert exact and path and face, (path, face, exact)


def check_reading() -> None:
    """Text the game shows right reaches the player so (TLS-075), without the emulator: the name maps and the decoder."""
    from play.common import ITEM_IDS, decode
    from play.screen import ReadsScreen
    # a name for every number: ORANGE MAIL and CHERI BERRY, given by name in items.h, were "199" and "514"
    assert (ITEM_NAMES[199], ITEM_NAMES[514]) == ("ORANGE_MAIL", "CHERI_BERRY")
    for names, end in ((ITEM_NAMES, ITEM_IDS["FIELD_ARROW"]), (MOVE_NAMES, max(MOVE_NAMES))):
        assert not [n for n in range(end) if n not in names], [n for n in range(end) if n not in names]
    for raw, text in (("7777a2aaff", "19"), ("5556575859ff", "POKéBLOCK"), ("f905a7ff", "Lv6"), ("34a7ff", "Lv6"), ("bbffbcff", "A")):
        assert decode(bytes.fromhex(raw)) == text, (raw, decode(bytes.fromhex(raw)))

    class Field(ReadsScreen):
        """The field's text buffer holding `raw`, whatever screen is up."""
        def __init__(self, raw: str):
            self.at, self.said = {"gStringVar4": 0}, {"gStringVar4": b""}
            self.e = SimpleNamespace(read=lambda at, length: bytes.fromhex(raw + "ff"))

        def in_battle(self) -> bool:
            return False

        def screen(self) -> str:
            return "MainCB2"

    # the summary's stats are no text box (they came as "ラ19 ラ14 ラ21"): a right column, a left one with its HP, a move's PP
    for raw in ("77a2aafe77a2a5fe77a3a2", "77a5a4baa2a1a5fe777777a2aafe777777a2a5", "f906a2a6baa2a6"):
        assert Field(raw).new_text() is None, Field(raw).new_text()
    assert Field("c6e3e2d9e0ed").new_text() == "Lonely"  # words are
    print("ok: stats, POKéBLOCK, Lv and every item and move are read as the screen shows them")


def check_numbers() -> None:
    """Shedinja has its Ninjask's personality value and trainer id: each keeps its own party number (TLS-081), without
    the emulator."""
    import mcp_server as gba
    from play import pokemon
    pokemon.gba = gba
    species = {name: number for number, name in gba.SPECIES_NAMES.items()}

    def slot(name: str, personality: int) -> bytes:
        """A party slot, encrypted as the game holds it (a multiple of 24: the four blocks in their own order)."""
        words = [word ^ personality ^ 7 for word in (species[name], *[0] * 11)]
        return struct.pack("<II11xB12x12I20x", personality, 7, 2, *words)

    class Party(pokemon.ReadsPokemon):
        """A party of these, in this order; the battle's numbers are those of its start (`roster`)."""
        def __init__(self, *mons: bytes):
            self.at, self.fight, self.roster = {"gParties": 0}, False, []
            self.e = SimpleNamespace(read=lambda at, length: b"".join(mons).ljust(length, b"\0"))

        def in_battle(self) -> bool:
            return self.fight

    def numbers(g: Party) -> list[tuple[int, str]]:
        return [(number, m["name"]) for number, m in g.team()]

    other, ninjask, shedinja = slot("HERACROSS", 24), slot("NINJASK", 48), slot("SHEDINJA", 48)
    wanted = [(1, "HERACROSS"), (2, "NINJASK"), (3, "SHEDINJA")]
    g = Party(other, ninjask, shedinja)
    assert numbers(g) == wanted, numbers(g)
    start = [m["id"] for m in g.party()]
    g = Party(shedinja, other, ninjask)  # Shedinja is out: the game lists it first while its party screen is open
    g.fight, g.roster = True, start
    assert numbers(g) == wanted, numbers(g)
    g = Party(slot("STEELIX", 72), other)
    g.fight, g.roster = True, [m["id"] for m in g.party()]
    g.e = Party(other, slot("STEELIX_MEGA", 72)).e  # it Mega Evolved, and another species is the same one still
    assert numbers(g) == [(1, "STEELIX_MEGA"), (2, "HERACROSS")], numbers(g)
    print("ok: Ninjask and Shedinja keep a number each, a Mega keeps its own")


def check_interview() -> None:
    """The interviewer (agents/players/interview.py) is told of the fights the running session played and no others, and
    is not to ask about a fight when there is none (TLS-078), nor between two sessions (TLS-269): the facts it writes,
    with no player and no model."""
    import interview
    kept = interview.RUNS, interview.status, interview.player_lives
    lives = [True]  # no process stands behind the made-up run
    with tempfile.TemporaryDirectory() as made:
        interview.RUNS = Path(made)
        interview.status = lambda name: {"state": "playing", "type": "BUG", "travel": "flyer", "badges": 2, "playtime": 7300}
        interview.player_lives = lambda name: lives[0]
        run, sessions = Path(made) / "one", Path(made) / "one.sessions"
        run.mkdir()
        sessions.mkdir()
        (run / "battles.csv").write_text("start,kind,opponent,outcome,party_after\n" + "".join(
            f"{start},trainer,{who},won,VENIPEDE:20\n" for start, who in ((100, "ROXANNE_1"), (3700, "BRAWLY_1"))))

        def session(number: int, clock: str) -> str:
            reply = {"type": "user", "message": {"content": [{"type": "tool_result", "content": f"Badges 2, play time {clock}."}]}}
            (sessions / f"session-{number}.json").write_text(json.dumps(reply) + "\n")
            told, mark = interview.facts("one")
            assert mark["bosses"] == 2, mark
            return told

        session(2, "0:00")
        told = session(10, "1:00")  # the newest by its number
        assert "BRAWLY_1" in told and "ROXANNE_1" not in told and "no boss fight to ask about" not in told, told
        told = session(11, "2:00")
        assert "boss fight:" not in told and "no boss fight to ask about" in told, told
        assert "\ntopic " in told and "\ntopic fight:" not in told, told
        lives[0] = False  # the session has ended: the fight it played is nobody's to answer for
        told = session(12, "1:00")
        assert "boss fight:" not in told and "no boss fight to ask about" in told, told
        assert "\ntopic " in told and "\ntopic fight:" not in told and "\ntopic looks:" not in told, told
    interview.RUNS, interview.status, interview.player_lives = kept
    print("ok: the interviewer asks only about the running session's fights, else about another topic")


def continued(run: str, save: Path, resume: bool = False) -> tuple:
    """A save continued with the tools in this process, where memory is at hand: (tools, call, the Game).
    resume: on the ROM and the save already in the run's folder."""
    import mcp_server as gba
    if "state" not in gba.mcp._tool_manager._tools:
        play_tools.register(gba)
    tools = {name: tool.fn for name, tool in gba.mcp._tool_manager._tools.items()}

    def call(tool: str, expect: str, **arguments) -> None:
        reply = tools[tool](name=run, **arguments)
        text = " ".join(p for p in reply if isinstance(p, str)) if isinstance(reply, list) else reply
        assert expect in text, f"{tool} {arguments}: wanted {expect!r}, got:\n{text}"

    gba.start(run, save=str(save), resume=resume)
    tools["press"](name=run, buttons="START", times=6, release=30)  # the title screen
    g = play_tools.game(run)
    for _ in range(20):  # CONTINUE, press by press: one A more once the field is up talks to whatever you face
        if g.screen() == "CB2_Overworld":
            break
        tools["press"](name=run, buttons="A", release=45)
    call("advance", "You can move")
    return tools, call, g


def check_settled() -> None:
    """A button pressed while a screen fades, is set up or changes is lost (TLS-084): `keys` came back while the summary
    was still fading in, and the next RIGHT did nothing. On the cable car's save: START, the party, SUMMARY."""
    _, call, g = continued("check-settled", REPO / "agents/mcp/saves/cable-car.sav")

    def page() -> int:  # PokemonSummaryScreenData.currPageIndex (src/pokemon_summary_screen.c): 0 INFO, 1 SKILLS
        return g.u8(g.u32(g.at["sMonSummaryScreen"]) + 0x40C5)

    call("keys", "Task_ShowStartMenu", sequence="START")
    call("keys", "Task_HandleChooseMonInput", sequence="A")
    call("keys", "Task_HandleSelectionMenuInput", sequence="A")  # (pressed into the party screen's fade)
    call("keys", "Task_HandleInput", sequence="A")  # SUMMARY
    call("keys", "Task_HandleInput", sequence="RIGHT")
    assert page() == 1, page()
    for sequence in ("A RIGHT", "A DOWN RIGHT"):  # in one call: into the fade, and while the next Pokémon loads
        call("keys", "Task_HandleSelectionMenuInput", sequence="B")
        call("keys", "Task_HandleInput", sequence=sequence)
        assert page() == 1, (sequence, page())
    call("stop", "Stopped")
    print("ok: a button after the summary opens or changes Pokémon is not lost")


def check_cable_car() -> None:
    """`go` from the cable car's station on top of Mt. Chimney (a save made there, Maxie beaten), first with the flags
    of before that battle written into memory: then the two teams shut Jagged Pass, the only way to Lavaridge."""
    _, call, g = continued("check-cable", REPO / "agents/mcp/saves/cable-car.sav")

    def maxie(beaten: bool) -> None:
        for name, value in (("DEFEATED_EVIL_TEAM_MT_CHIMNEY", beaten), ("HIDE_MT_CHIMNEY_TEAM_MAGMA", beaten),
                            ("HIDE_MT_CHIMNEY_TEAM_AQUA", beaten), ("HIDE_MT_CHIMNEY_LAVA_COOKIE_LADY", not beaten)):
            flag = FLAG_IDS["FLAG_" + name]
            at = g.save1() + g.flags_at + flag // 8
            g.e.write(at, bytes([g.u8(at) & ~(1 << flag % 8) | value << flag % 8]))

    maxie(False)
    visited = FLAG_IDS["FLAG_VISITED_LAVARIDGE_TOWN"]  # not a town to fly to, or `go` flies there (TLS-038)
    g.e.write(g.save1() + g.flags_at + visited // 8, bytes([g.u8(g.save1() + g.flags_at + visited // 8) & ~(1 << visited % 8)]))
    call("look", "(6, 6) the cable car's attendant")
    call("go", "No way to Lavaridge Town", to="Lavaridge Town")  # it went "round in a loop" between the door and outside
    call("go", "You are on Route112", to="Route 112", fight=False)  # the ride down, saying Yes
    call("go", "You are on MtChimney_CableCarStation", to="MtChimney_CableCarStation", fight=False)  # and up
    maxie(True)
    call("go", "You are on LavaridgeTown", to="Lavaridge Town", fight=False)  # by the station's door and down Jagged Pass
    call("stop", "Stopped")
    print("ok: the cable car's station: go says no way while the teams shut Jagged Pass, rides both ways, then walks to Lavaridge")


def meet_wild(tools: dict, g, run: str) -> None:
    """Into a battle with a wild Pokémon of this map: the grass can stay empty for a call, as the game's chance has it."""
    reply = ""
    for _ in range(10):
        if g.in_battle():
            break
        reply = tools["go"](name=run, to="wild", fight=False)
    assert g.in_battle() and not g.u32(g.at["gBattleTypeFlags"]) & 8, f"no wild battle:\n{reply}"


def uncatchable(g, move: int) -> int:
    """Make the wild Pokémon of this battle one that all but no Ball holds (Beldum's catch rate, Lv100 against the few Badges),
    that knows only `move`, and yours unhurt, so that no roll before it decides a step. Returns where yours is in memory."""
    mine, foe = (g.at["gBattleMons"] + side * g.battle_mon_size for side in (0, 1))
    g.e.write(mine + g.bm_hp, struct.pack("<H", g.battler(0)["max_hp"]))
    g.e.write(mine + g.bm_status, bytes(4))
    g.e.write(foe, struct.pack("<H", 374))  # SPECIES_BELDUM
    g.e.write(foe + g.bm_level, bytes([100]))
    g.e.write(foe + g.bm_moves, struct.pack("<4H", *[move] * 4))
    g.e.write(foe + g.bm_pp, bytes([40] * 4))
    g.e.write(foe + g.bm_types - 2, bytes(2))  # its Ability, the field before its types: a wild Wynaut's Shadow Tag held yours in
    return mine


def check_bag(save: Path) -> None:
    """`use_item`, `fly` and `catch` on that game, in this process: the items and the 3rd Badge are written into memory."""
    from play.common import ITEM_NAMES
    run = "check-bag"
    tools, call, g = continued(run, save)
    number = {item: i for i, item in ITEM_NAMES.items()}
    key = g.u32(g.save2() + g.key_at) & 0xFFFF
    g.e.write(g.save1() + g.bag_at, struct.pack("<4H", number["RARE_CANDY"], 3 ^ key, number["POTION"], 1 ^ key))  # the Items pocket
    badge = g.badge_flags[FIELD_BADGE["FLY"]]  # the 3rd Badge: `fly`
    at = g.save1() + g.flags_at + badge // 8
    g.e.write(at, bytes([g.u8(at) | 1 << badge % 8]))
    # A Rare Candy with more left shows its stats and stays on the party screen: the tool must end back on the map.
    call("use_item", "You can move", item="RARE_CANDY", pokemon=1)
    call("use_item", "no effect on CYNDAQUIL, HP", item="POTION", pokemon=1)
    call("go", "You are on OldaleTown", to="Oldale Town")
    call("fly", "You flew to OLDALE TOWN", to="Oldale")
    # The Rare Candy took it up one level (to Lv6 or Lv7, as the saved game has it): three moves until Lv9, so the fourth
    # box of the move menu is empty. Each move by its number.
    tools["go"](name=run, to="Route 101", fight=False)
    if not g.in_battle():
        tools["go"](name=run, to="wild", fight=False)
    uncatchable(g, 45)  # a foe that only Growls: a wild Electrike's paralysis once kept Tackle from being used
    foe_hp = [g.at["gBattleMons"] + g.battle_mon_size + field for field in (g.bm_hp, g.bm_max_hp)]
    own = [g.e.read(at, 2) for at in foe_hp]
    for at in foe_hp:  # HP that Tackle cannot take: a knock-out's long reply lost the move's own line (TLS-073)
        g.e.write(at, struct.pack("<H", 999))
    for slot, move in ((3, "Smokescreen"), (2, "Leer"), (1, "Tackle")):  # from 3 to 2 is up, then right
        call("battle", f"Cyndaquil used {move}!", action=f"fight {slot}")
    for at, was in zip(foe_hp, own):  # its own again, for the Pokémon that is caught
        g.e.write(at, was)

    # `catch`, on a wild Pokémon made uncatchable (Beldum's catch rate, Lv100 against the few Badges) that only Growls.
    meet_wild(tools, g, run)
    key = g.u32(g.save2() + g.key_at) & 0xFFFF  # read again: the game moves its save blocks and changes the key
    balls = g.save1() + g.bag_at + 4 * (g.pockets["Items"] + g.pockets["Key Items"])
    g.e.write(balls, struct.pack("<4H", number["POKE_BALL"], 12 ^ key, number["MASTER_BALL"], 1 ^ key))
    mine = uncatchable(g, 45)  # MOVE_GROWL: nothing hurts
    call("catch", "NOT caught, the battle is still on. Balls: 5 thrown, left 7 POKE_BALL.", weaken=False)
    call("catch", "Balls: 2 thrown, left 5 POKE_BALL.", balls=2, weaken=False)
    g.e.write(mine + g.bm_hp, struct.pack("<H", g.battler(0)["max_hp"] // 4))  # nearly down: one Ball a call
    call("catch", "Balls: 1 thrown, left 4 POKE_BALL.", weaken=False)
    call("catch", "Stopped: CYNDAQUIL is at ", weaken=False)
    # A catch whose experience brings a new move to decide on: the Ball is gone, so nothing may say that it was not used.
    # TLS-246: the experience must take Cyndaquil (Lv6 to 9 here, as the saved game has it) to Lv20 exactly, where Quilava
    # learns Flame Wheel: its evolution then asks, and the battle is still on for the `catch` below. Beldum's yield (60)
    # stops at Lv19 from Lv7 up, Bulbasaur's (64) gets to Lv20 from each
    g.e.write(g.at["gBattleMons"] + g.battle_mon_size, struct.pack("<H", 1))  # SPECIES_BULBASAUR
    reply = tools["battle"](name=run, action="ball MASTER_BALL")
    assert "move" in reply and "Nothing was used" not in reply, reply
    # The move screen names the four moves and the new one, and `answer` takes the one to forget, wherever the cursor is
    # (TLS-072: the text alone, and 23 games gave up a move without knowing which)
    mon, new, cursor = g.move_screen()
    assert cursor == 0 and new == g.u8(g.at["gMoveToLearn"]) + 256 * g.u8(g.at["gMoveToLearn"] + 1), (mon, new, cursor)
    for part in (f"{mon['name']} wants to learn {MOVE_NAMES[new]} (", "and knows four moves:", "answer(choice=5) keeps the four",
                 *(f"\n  {i}. {MOVE_NAMES[move]} (" for i, (move, _) in enumerate(mon["moves"], 1))):
        assert part in reply, f"wanted {part!r}, got:\n{reply}"
    call("keys", "the cursor is on line 3", sequence="DOWN DOWN")
    call("answer", f"learned {MOVE_NAMES[new].replace('_', ' ').title()}", choice=2)
    now = [move for move, _ in g.party()[0]["moves"]]
    assert now == [mon["moves"][0][0], new, mon["moves"][2][0], mon["moves"][3][0]], (mon["moves"], now)
    if g.move_screen():  # another new move: 5 keeps the four
        call("answer", "did not learn", choice=5)
        assert [move for move, _ in g.party()[0]["moves"]] == now, g.party()[0]
    lead = g.party()[0]
    assert g.in_battle(), (f"no battle is on after the learned move, so the evolution asked nothing: {lead['name']} reached Lv{lead['level']}, "
                           "and it should be Quilava at Lv20, asking about Flame Wheel. Look at the experience yields (Bulbasaur's, the foe's here) "
                           "and at the levels of Cyndaquil's evolution and of its and Quilava's moves")
    call("catch", ": caught. Balls: 0 thrown, left 3 POKE_BALL.")
    # A Ball that fails, then a knock-out: the bag's own "used the ... Ball" was told after the faint (TLS-030).
    meet_wild(tools, g, run)
    uncatchable(g, 45)
    call("catch", "Balls: 1 thrown, left 2 POKE_BALL.", balls=1, weaken=False)
    foe = g.at["gBattleMons"] + g.battle_mon_size
    g.e.write(foe + g.bm_hp, struct.pack("<H", 1))
    g.e.write(foe + g.bm_level, bytes([2]))  # little experience: no level up, no new move to answer
    attack = next(i for i, (move, pp) in enumerate(g.battler(0)["moves"], 1) if pp and g.damage(move))
    reply = tools["battle"](name=run, action=f"fight {attack}")
    assert "fainted" in reply and "Ball" not in reply and not g.in_battle(), reply
    call("stop", "Stopped")
    print("ok: use_item, fly, battle with three moves, catch, no Ball told after a knock-out")


def check_faint() -> None:
    """`catch` stops when the Pokémon out faints, and `battle` "auto" and a trip's lines say who did; on the cable
    car's save (six Pokémon, Balls)."""
    import mcp_server as gba
    from play.battles import tell
    run = "check-faint"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")
    tools["go"](name=run, to="Route 112", fight=False)
    start = g.e.folder / "states" / "faint.ss"
    g.e.command(f"savestate {start}")
    meet_wild(tools, g, run)
    # The sandstorm takes its last HP at the end of the turn. An attack would not be sure to: a friendly Pokémon may hang on.
    mine = uncatchable(g, 201)  # MOVE_SANDSTORM
    g.e.write(mine + g.bm_hp, struct.pack("<H", 1))
    call("catch", "DRAGONAIR fainted.\nStopped: send another in, then `catch` again.", weaken=False)

    g.e.command(f"loadstate {start}")
    g.e.command("wait 10")
    g.fight = False
    meet_wild(tools, g, run)
    mine = uncatchable(g, 201)
    g.e.write(mine + g.bm_hp, struct.pack("<H", 1))
    g.e.write(mine + g.bm_status, struct.pack("<I", 7))  # asleep, so it can't win first: the sandstorm takes it
    g.e.write(mine + g.battle_mon_size + g.bm_hp, struct.pack("<H", 1))  # and whoever comes in next wins at once
    # Beldum's own types, which its sandstorm spares: with the met one's (a faster Fire one) it fell to its own storm first,
    # and the battle was won with DRAGONAIR still asleep (TLS-086)
    steel, psychic = (next(i for i, name in gba.TYPE_NAMES.items() if name == kind) for kind in ("STEEL", "PSYCHIC"))
    g.e.write(mine + g.battle_mon_size + g.bm_types, bytes([steel, psychic]))
    call("battle", " turns. Fainted: DRAGONAIR.\n", action="auto")
    long = f"Beat GRUNT ({'CARVANHA:30 ' * 12}) in 9 turns. Fainted: DRAGONAIR."
    told = tell(g, [long, "Beat a wild Numel (Lv20) in 2 turns. Fainted: NOIBAT.", "Beat a wild Numel (Lv20) in 1 turns."])
    assert "… Fainted: DRAGONAIR.\n2 wild battles on the way. Fainted: NOIBAT.\n" in told, told
    # ...and a status one of yours is left with (TLS-062: "badly poisoned" turned up with no source)
    told = tell(g, ["Beat a wild Grimer (Lv20) in 2 turns. Status now: EMOLGA badly poisoned.", "Beat a wild Numel (Lv20) in 1 turns."])
    assert "2 wild battles on the way. Status now: EMOLGA badly poisoned.\n" in told, told
    g.e.command(f"loadstate {start}")
    g.e.command("wait 10")
    g.fight, g.battle = False, None
    tools["lead"](name=run, pokemon=3)  # NOIBAT: nothing of its own cures a status, as DRAGONAIR's Shed Skin may
    meet_wild(tools, g, run)
    mine = uncatchable(g, 609)  # Nuzzle, which always paralyzes
    g.e.write(mine + 6, struct.pack("<H", 1))  # its Speed: the foe moves first
    # The foe's Attack: two turns lost to the paralysis, and the third Nuzzle knocked NOIBAT out (1 in 50, TLS-086)
    g.e.write(mine + g.battle_mon_size + 2, struct.pack("<H", 1))
    g.e.write(g.at["gBattleMons"] + g.battle_mon_size + g.bm_hp, struct.pack("<H", 1))
    call("battle", "Status now: NOIBAT paralyzed.", action="auto")
    call("stop", "Stopped")
    print("ok: catch stops when the lead faints; auto and a trip's lines say who fainted and who is left with a status")


def check_weaken() -> None:
    """`catch` sends in one of yours to weaken where the one out can't, says why before it throws any Ball where none can
    (and throws with weaken=False, or unasked where it is far under yours), passes a turn with no attack that could knock
    it out, and says when the weakening hit did; on the cable car's save (six Pokémon)."""
    run = "check-weaken"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")
    tools["go"](name=run, to="Route 112", fight=False)
    meet_wild(tools, g, run)
    import mcp_server as gba
    start = g.e.folder / "states" / "weaken.ss"
    g.e.command(f"savestate {start}")

    def rig(move: int, hp: int = 0) -> int:
        """Back to the start of the battle, the wild Pokémon rigged (and left with `hp` HP, of `hp`)."""
        g.e.command(f"loadstate {start}")
        g.e.command("wait 10")
        g.fight, g.battle = False, None
        mine = uncatchable(g, move)
        if hp:
            for field in (g.bm_hp, g.bm_max_hp):
                g.e.write(mine + g.battle_mon_size + field, struct.pack("<H", hp))
        return mine

    mine = rig(45)  # MOVE_GROWL
    # A move the fight can double (Payback, Venoshock, Revenge) is never the safe weakening hit (TLS-062)
    ids = {name: move for move, name in MOVE_NAMES.items()}
    assert g.damage(ids["TACKLE"]) and not any(g.damage(ids[name]) for name in ("PAYBACK", "VENOSHOCK", "REVENGE")), "a doubled move counts as safe"
    # Far under yours and no one else fit for it (the others are Lv34-39, the wild one Lv100): thrown at as it is, and said
    g.e.write(mine + g.bm_level, bytes([120]))  # 20 levels over it
    had = dict(g.bag()["Poké Balls"])
    reply = tools["catch"](name=run, balls=1)
    for part in ("(Thrown at full HP, as it is 12 or more levels under your DRAGONAIR: DRAGONAIR is 12 or more levels over it and might knock it "
                 "out, and no one else in your party is fit to weaken it", "Balls: 1 thrown, left "):
        assert part in reply, f"wanted {part!r}, got:\n{reply}"
    assert sum(dict(g.bag()["Poké Balls"]).values()) == sum(had.values()) - 1, "the limit of one Ball was not kept"

    # Under half HP, the wild one near its level: one that fits is sent in, weakens it, and the Ball goes (TLS-076)
    ids = {name: number for number, name in gba.TYPE_NAMES.items()}
    mine = rig(45)
    g.e.write(mine + g.battle_mon_size + g.bm_types, bytes([ids["NORMAL"]] * 2))  # its types are the met one's otherwise
    g.e.write(mine + g.battle_mon_size + g.bm_level, bytes([35]))
    g.e.write(mine + g.battle_mon_size + g.bm_hp, struct.pack("<H", 110))
    g.e.write(mine + g.battle_mon_size + g.bm_max_hp, struct.pack("<H", 200))
    g.e.write(mine + g.bm_hp, struct.pack("<H", g.battler(0)["max_hp"] // 4))
    reply = tools["catch"](name=run, balls=1)
    for part in ("(DRAGONAIR was under half HP: ", " was sent in to weaken it.)", "Balls: 1 thrown, left "):
        assert part in reply, f"wanted {part!r}, got:\n{reply}"
    assert g.u8(g.at["gBattlerPartyIndexes"]) and g.battler(1)["hp"] <= 100, "the one sent in did not weaken it"

    # ...but none whose types the wild one hits double: a Dragon one, the party all Dragon
    mine = rig(45, hp=999)
    g.e.write(mine + g.battle_mon_size + g.bm_level, bytes([35]))
    g.e.write(mine + g.battle_mon_size + g.bm_types, bytes([ids["DRAGON"]] * 2))
    g.e.write(mine + g.bm_hp, struct.pack("<H", g.battler(0)["max_hp"] // 4))
    call("catch", "no Ball was thrown: DRAGONAIR was under half HP, and no one else in your party is fit")
    assert not g.u8(g.at["gBattlerPartyIndexes"]), "one weak to it was sent in"

    # Under half HP and every attack of the others would knock it out: no Ball goes (TLS-057)
    mine = rig(45, hp=4)
    g.e.write(mine + g.battle_mon_size + g.bm_types, bytes([ids["NORMAL"]] * 2))
    g.e.write(mine + g.battle_mon_size + g.bm_level, bytes([35]))
    g.e.write(mine + g.bm_hp, struct.pack("<H", g.battler(0)["max_hp"] // 4))
    had = dict(g.bag()["Poké Balls"])
    call("catch", "Stopped: it can't be weakened, so no Ball was thrown: DRAGONAIR was under half HP, and no one else in your party is fit")
    assert dict(g.bag()["Poké Balls"]) == had and g.in_battle() and not g.u8(g.at["gBattlerPartyIndexes"]), "a Ball went before the reason was said"
    call("catch", "Balls: 1 thrown", balls=1, weaken=False)

    # 4 HP, so that every attack might knock it out, and Dig, faster than yours: the Ball can't reach it the next turn,
    # and the attack that passed that turn knocked it out.
    mine = rig(91, hp=4)
    g.e.write(mine + g.battle_mon_size + g.bm_moves - 6, struct.pack("<H", 999))  # Speed
    call("catch", "no Ball was thrown: any attack of DRAGONAIR might knock it out, and no one else in your party is fit")
    reply = tools["catch"](name=run, balls=2, weaken=False)
    for part in ("the battle is still on. Balls: 1 thrown",
                 "Stopped: A Ball can't reach it just now (Dig, Fly and the like), and no attack of yours is safe"):
        assert part in reply, f"wanted {part!r}, got:\n{reply}"

    # Weakening hits that leave it over half HP (999 HP, each hit said to take 200): no Ball goes (TLS-069: all of them did)
    rig(45, hp=999)
    move = next(m for m, pp in g.battler(0)["moves"] if pp and g.damage(m))
    g.damage = lambda m, by=None: 200.0 if m == move else 0.0
    had = dict(g.bag()["Poké Balls"])
    call("catch", "Stopped: it is still over half HP, so no Ball was thrown: three hits were not enough")
    assert dict(g.bag()["Poké Balls"]) == had and g.in_battle() and g.battler(1)["hp"] < 999, "a Ball went after the hits"
    del g.damage

    # An attack worked out as harmless that knocks it out (as an Ability or a critical hit would)
    rig(45, hp=4)
    move = next(m for m, pp in g.battler(0)["moves"] if pp and g.damage(m))
    g.damage = lambda m, by=None: 1.0 if m == move else 0.0
    call("catch", f"DRAGONAIR's {MOVE_NAMES[move]} knocked it out")
    del g.damage

    # With no battle on and no name, `catch` takes a wild one of the run's type, never the nearest of any (TLS-062: a
    # Seedot, a Wingull and a Lairon were caught and sent to the PC). The Pokémon in view are written here.
    from play import wild
    species = {name: number for number, name in gba.SPECIES_NAMES.items()}
    me, asked = g.player(), []
    near, far = ({"wild": species[name], "x": me["x"] + away, "y": me["y"]} for name, away in (("SEEDOT", 1), ("DRATINI", 5)))
    walk, objects, g.status["type"] = wild.go, g.objects, "DRAGON"
    wild.go = lambda name, to, fight=True: asked.append(to) or "Not walked here."
    try:
        g.objects = lambda: [me, near]
        call("catch", "no wild DRAGON Pokémon is in view, so none was walked into")
        assert not asked, asked
        g.objects = lambda: [me, near, far]
        call("catch", "Not walked here.")
        call("catch", "Not walked here.", pokemon="SEEDOT")  # asked for by name: any type
        assert asked == ["DRATINI", "SEEDOT"], asked
    finally:
        wild.go, g.objects = walk, objects
    call("stop", "Stopped")
    print("ok: catch sends one in to weaken, says why it can't before any Ball, throws when told or far under yours, says when its weakening knocked it out; "
          "no knock-out while a Ball can't reach; no name takes one of the run's type")


def check_next_battle() -> None:
    """`catch` says caught where another battle begins before it reads the result (TLS-079): the decision by itself, then in
    a game, on the cable car's save, where the next wild battle is walked into as soon as the Ball has caught. battles.csv
    holds both as their own (TLS-083), and a battle over in one turn, which no `poll` saw, has its row too."""
    import mcp_server as gba
    from play import wild
    from play.battles import settle
    for on, another, has_it, outcome, wanted in (
            (True, False, False, "", "on"), (False, False, False, "won", "won"), (False, False, False, "caught", "caught"),
            (True, True, True, "", "caught"), (False, False, True, "won", "caught"), (True, False, True, "", "caught"),
            (True, True, False, "", "")):
        assert wild.fate(on, another, has_it, outcome) == wanted, (on, another, has_it, outcome, wild.fate(on, another, has_it, outcome))
    run = "check-next"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")
    tools["go"](name=run, to="Route 112", fight=False)
    rows = lambda: list(csv.DictReader(open(g.e.folder / "battles.csv"))) if (g.e.folder / "battles.csv").exists() else []
    meet_wild(tools, g, run)
    g.battle = None  # as `settle` finds one a walk has run into: nothing has booked it yet
    foe = g.at["gBattleMons"] + g.battle_mon_size  # 1 HP, and Normal: none of the run's type, which `settle` would hand back
    g.e.write(foe + g.bm_hp, struct.pack("<H", 1))
    g.e.write(foe + g.bm_types, bytes([next(number for number, name in gba.TYPE_NAMES.items() if name == "NORMAL")] * 2))
    settle(run, g, *g.advance(), [])
    assert [row["outcome"] for row in rows()] == ["won"] and g.battle is None, (rows(), g.battle)
    meet_wild(tools, g, run)
    number = next(i for i, item in ITEM_NAMES.items() if item == "MASTER_BALL")

    def ball() -> None:  # the pocket holds one Master Ball and nothing else (the save blocks move, with a new key)
        key = g.u32(g.save2() + g.key_at) & 0xFFFF
        g.e.write(g.save1() + g.bag_at + 4 * (g.pockets["Items"] + g.pockets["Key Items"]), struct.pack("<2H", number, 1 ^ key) + struct.pack("<2H", 0, key) * (g.pockets["Poké Balls"] - 1))

    ball()
    first, advance, began = g.battler(1), g.advance, []

    def next_battle(*args):
        why, said = advance(*args)
        if not g.in_battle() and not began:
            began.append(True)
            ball()  # a Trial's reward is a Master Ball: the bag holds as many as before the throw
            meet_wild(tools, g, run)
            why, more = advance()
            said += more
        return why, said

    g.advance = next_battle
    try:
        reply = tools["catch"](name=run, ball="MASTER_BALL")
    finally:
        del g.advance
    for part in (f"{first['name']} Lv{first['level']}: caught. Balls: 1 thrown, left 1 MASTER_BALL.",
                 "Another battle began at once", "Battle, your turn"):
        assert part in reply, f"wanted {part!r}, got:\n{reply}"
    assert began and g.in_battle() and first["species"] in g.status["owned"], (began, g.status.get("owned"))
    booked, open_one = rows()[1:], g.battle
    assert [(row["foe"], row["outcome"]) for row in booked] == [(f"{first['name']}:{first['level']}", "caught")], booked
    assert open_one and open_one["start"] >= int(booked[0]["end"]), (open_one, booked)
    call("stop", "Stopped")
    print("ok: catch says caught when another battle follows at once, and throws nothing at it; battles.csv has each, and a one-turn one")


def check_wanted() -> None:
    """No tool fights a wild Pokémon of the run's type that the player lacks (TLS-080). The notice that one is in view is
    not lost in the trips `go` makes itself to a map's trainers (it was, and the Pokémon was fought when walked into), is
    said again once more Balls are in the bag, and one that walks in on a `catch` for another, or is handed back and left,
    is handed back; on the cable car's save, a trainer of Route 112 unbeaten again."""
    import mcp_server as gba
    from play.common import TRAINER_IDS
    run = "check-wanted"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")
    tools["go"](name=run, to="Route 112", fight=False)
    for flag in (g.trainer_flags + TRAINER_IDS["BRICE"], FLAG_IDS["FLAG_HAS_MATCH_CALL"]):  # (no phone call stops the walk)
        at = g.save1() + g.flags_at + flag // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << flag % 8)]))
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")
    objects = g.objects
    seen = {"index": 15, "local": 254, "x": 0, "y": 0, "elevation": 3, "facing": 1, "here": True, "gfx": 0,
            "wild": next(number for number, name in gba.SPECIES_NAMES.items() if name == "DRATINI")}
    g.objects = lambda: objects() + [seen]  # one in view, as if it stood in the far corner
    notice = "A wild DRATINI of your type, which you don't have, is in view"
    call("go", notice, to="Route 112")
    assert not g.beaten("BRICE"), "the walk went on past the notice"
    reply = tools["go"](name=run, to="Route 112")  # asked again: go on
    assert "is in view" not in reply and g.beaten("BRICE"), reply
    at = g.save1() + g.bag_at + 4 * (g.pockets["Items"] + g.pockets["Key Items"]) + 2  # the first Ball's count: ten more
    key = g.u32(g.save2() + g.key_at) & 0xFFFF  # (the counts are stored XORed with it)
    g.e.write(at, struct.pack("<H", (struct.unpack("<H", g.e.read(at, 2))[0] ^ key) + 10 ^ key))
    call("go", notice, to="Route 112")
    g.objects = objects

    g.e.write(g.at["sWildEncountersDisabled"], b"\x00")
    meet_wild(tools, g, run)
    foe = g.at["gBattleMons"] + g.battle_mon_size  # made a Dratini: the grass here holds Sliggoo, and there is one in the party
    g.e.write(foe, struct.pack("<H", seen["wild"]))
    g.e.write(foe + g.bm_types, bytes([next(number for number, name in gba.TYPE_NAMES.items() if name == "DRAGON")] * 2))
    handed = "A wild DRATINI of your type, which you don't have: `catch` it"
    start = g.e.folder / "states" / "wanted.ss"
    g.e.command(f"savestate {start}")
    for tool, arguments in (("catch", {"pokemon": "SEEDOT"}), ("go", {"to": "Route 112"}), ("go", {"to": "Route 112"}),
                            ("train", {}), ("sweep", {})):
        call(tool, handed, **arguments)
        assert g.in_battle(), f"{tool} {arguments} fought it"
    call("stop", "Stopped")
    print("ok: a wild one of the run's type that the player lacks is told of and handed back by catch, go, train and sweep, "
          "never fought")


def check_lost(save: Path) -> None:
    """A lost battle is said, on the game saved above (one Pokémon): by `train`, with and without `move`, and a draw
    (both last Pokémon faint, by the foe's Explosion), which the game whites you out for too, by `train`, on a trip and by
    `catch`; and a drawn boss fight is a loss in the run's books (status.json, the journal, the five-losses rule) and a try
    not won in the tracker (agents/players/bosses.py)."""
    import bosses
    from play import wild
    from play.battles import settle
    from play.common import ITEM_NAMES
    run = "check-lost"
    tools, call, g = continued(run, save)
    tools["go"](name=run, to="Route 101")
    start = g.e.folder / "states" / "lost.ss"
    g.e.command(f"savestate {start}")

    def rig(move: int) -> None:
        """The wild Pokémon of this battle moves first and hits far too hard, with `move`."""
        foe = uncatchable(g, move) + g.battle_mon_size
        g.e.write(foe + g.bm_moves - 10, struct.pack("<H", 999))  # Attack, then Defense and Speed, before the moves
        g.e.write(foe + g.bm_moves - 6, struct.pack("<H", 999))

    def again() -> None:
        g.e.command(f"loadstate {start}")
        g.e.command("wait 10")
        g.fight, g.battle = False, None

    def train(hits: int, line: str, **arguments) -> None:
        again()
        had, walk = g.money(), wild.go

        def rigged(name: str, to: str) -> str:  # `train`'s own walk into the grass, then the battle it met is rigged
            reply = walk(name, to)
            if g.in_battle():
                rig(hits)
            return reply

        wild.go = rigged
        try:
            for _ in range(5):  # the grass can stay empty for a call
                reply = tools["train"](name=run, battles=3, **arguments)
                if "Trained: 0" not in reply:
                    break
        finally:
            wild.go = walk
        said = f"Stopped here:\n{line}You lost and were taken to a Pokémon Center (-¥{had - g.money()}).\n"
        assert had > g.money() and said in reply and "PokemonCenter_1F" in reply, f"wanted {said!r}, got:\n{reply}"
        assert "Trained: 1 wild battles" in reply and "Money:" not in reply, reply

    train(98, "Lost against a wild BELDUM (Lv100) in 1 turns.\n")  # MOVE_QUICK_ATTACK
    train(98, "", move=1)
    train(153, "Drew against a wild BELDUM (Lv100) in 1 turns.\n")  # MOVE_EXPLOSION
    again()
    meet_wild(tools, g, run)
    rig(153)
    reply = settle(run, g, *g.advance(), [])
    assert reply.startswith("You lost and were taken to a Pokémon Center.\n") and "PokemonCenter_1F" in reply, reply

    # `catch`: the Ball fails, then both faint.
    again()
    meet_wild(tools, g, run)
    key = g.u32(g.save2() + g.key_at) & 0xFFFF
    number = next(i for i, item in ITEM_NAMES.items() if item == "POKE_BALL")
    g.e.write(g.save1() + g.bag_at + 4 * (g.pockets["Items"] + g.pockets["Key Items"]), struct.pack("<2H", number, 5 ^ key))
    had = g.money()
    rig(153)
    reply = tools["catch"](name=run, weaken=False)
    said = f"NOT caught, a draw (both last Pokémon fainted): you lost and were taken to a Pokémon Center (-¥{had - g.money()})."
    assert had > g.money() and said in reply and "PokemonCenter_1F" in reply, f"wanted {said!r}, got:\n{reply}"

    # A drawn boss fight: the draw is real; the books are told that the trainer was Roxanne, lost to four times before.
    again()
    meet_wild(tools, g, run)
    g.battle = None
    g.poll()
    g.battle.update(kind="trainer", opponent="ROXANNE_1")
    g.status["losses"]["ROXANNE_1"] = 4
    rig(153)
    reply = tools["battle"](name=run, action="auto")
    reply += g.poll()  # the books are written by now, or are written here
    assert not g.in_battle() and "Drew against" in reply, reply
    status = json.loads((g.e.folder / "status.json").read_text())
    journal = (g.e.folder / "journal.md").read_text()
    assert status["losses"].get("ROXANNE_1") == 5, status["losses"]
    assert "Lost to ROXANNE_1 (a draw): " in journal, journal
    assert "that is loss 5 to ROXANNE_1" in reply, reply
    call("stop", "Stopped")

    # The tracker: a draw is a try not won, it counts to the five losses, and it is no win over the Champion.
    def fight(opponent: str, outcome: str) -> dict:
        return {"kind": "trainer", "opponent": opponent, "outcome": outcome, "party": "A:50", "foe": "B:50", "start": "0", "end": "0"}

    rows = [fight("ROXANNE_1", "drew")] * 5 + [fight("ROXANNE_1", "won"), fight("WALLACE", "drew")]
    got = [t["result"] for t in bosses.tries("fire-average-0-check", rows, "", {"state": "done"})]
    assert got == ["drew"] * 5 + ["won with help", "drew"], got
    print("ok: a lost battle and a draw are said, by `train`, on a trip and by `catch`; a drawn boss fight is a loss")


def check_whiteout() -> None:
    """The game moves its saved data while it loads a map or starts a battle, and a tool that read it there showed 0 Badges and
    money in the millions after a lost fight (TLS-232). A wild battle is lost on Victory Road (8 Badges); the white-out is
    stepped a frame at a time to the Pokémon Center, and at every frame where memory itself reads wrong `state` reads right."""
    run = "check-whiteout"
    tools, _, g = continued(run, REPO / "agents/mcp/saves/victory-road.sav")
    meet_wild(tools, g, run)
    for i in range(1, 6):  # one Pokémon left, so that one knock-out whites you out
        g.e.write(g.at["gParties"] + 100 * i + 86, bytes(2))
    mine = uncatchable(g, 24)  # MOVE_DOUBLE_KICK: twice, as a friend of yours may hang on through one hit
    foe = mine + g.battle_mon_size
    for at, value in ((mine + g.bm_hp, 1), (mine + g.bm_moves - 6, 1), (foe + g.bm_moves - 10, 999), (foe + g.bm_moves - 8, 999),
                      (foe + g.bm_moves - 6, 999), (foe + g.bm_hp, 999), (foe + g.bm_max_hp, 999)):  # Speed: yours 1, its 999
        g.e.write(at, struct.pack("<H", value))
    for _ in range(8):  # until the loss: a friend of yours may dodge or hang on, and in DIG's second turn the foe misses
        reply = tools["battle"](name=run, action="fight 1")
        if "You were overwhelmed" in reply:
            break
    assert "You were overwhelmed" in reply and g.screen() == "CB2_WhiteOut", reply
    money, start = g.money(), g.e.folder / "states" / "white.ss"
    g.e.command(f"savestate {start}")

    every = len(g.badge_flags)

    def raw() -> tuple[int, int]:
        """Badges and money as memory has them now, without the tools' wait for the game."""
        one, two = (g.u32(g.at[name]) for name in ("gSaveBlock1Ptr", "gSaveBlock2Ptr"))
        held = sum(g.u8(one + g.flags_at + flag // 8) >> (flag % 8) & 1 for flag in g.badge_flags)
        return held, g.u32(one + g.money_at) ^ g.u32(two + g.key_at)

    def rewind(attempt: int, frames: int) -> None:
        g.e.command(f"loadstate {start}")
        if attempt:  # other random numbers: the saved data goes to another address
            g.e.write(g.at["gRngValue"], bytes([attempt * 37]) * 16)
        g.e.command(f"wait {frames}")

    for attempt in range(4):  # one time in 32 it is put back where it was, and then nothing reads wrong
        rewind(attempt, 0)
        wrong = []
        for frame in range(1, 300):
            g.e.command("wait 1")
            if raw() != (every, money):
                wrong.append(frame)
            if g.screen() == "CB2_Overworld":
                break
        assert g.screen() == "CB2_Overworld", g.screen()
        if wrong:
            break
    assert wrong, "no frame of the white-out read wrong: does the game still move its saved data there?"
    for frame in wrong:
        rewind(attempt, frame)
        assert raw() != (every, money), frame
        reply = tools["state"](name=run)
        assert ("EverGrandeCity_PokemonCenter_1F" in reply and f"Badges {every} (" in reply and f"¥{money}," in reply
                and "BIRCH" not in reply), f"frame {frame} of the white-out, memory {raw()}:\n{reply}"
    tools["stop"](name=run)
    print(f"ok: a lost fight: `state` reads {every} Badges and ¥{money} on the {len(wrong)} frame(s) of the white-out where memory does not")


def check_battle_start() -> None:
    """At a battle's start the game has its VBlank callback while it moves the saved data and changes the key of money and bag,
    in CB2_InitBattle (TLS-245): a read of the saved game on such a frame first lets the game go on. The frame is made by
    setting the game's screen to CB2_InitBattle in memory, from the field, and the game then runs it."""
    run = "check-battle-start"
    tools, _, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")
    money = g.money()
    g.e.write(g.at["gMain"] + 4, struct.pack("<I", g.at["CB2_InitBattle"] | 1))  # gMain.callback2
    assert g.screen() == "CB2_InitBattle" and g.u32(g.at["gMain"] + 12), "the field has no VBlank callback"  # (vblankCallback)
    read = g.money()
    assert g.screen() != "CB2_InitBattle" and read == money, f"¥{read} of ¥{money}, read on {g.screen()}"
    tools["stop"](name=run)  # (a battle against no one: nothing more to do with this game)
    print("ok: at a battle's start a read of the saved game waits for the game, also where it has its VBlank callback")


def check_unreadable() -> None:
    """A game that never has the saved data in one piece (TLS-245; here its VBlank callback is taken from it in memory) is
    said after the bound, in words that name no command, as each one raises them; once it runs again, all reads as before."""
    from play.game import SAVE_WAIT_FRAMES
    run = "check-unreadable"
    tools, _, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")
    before = tools["state"](name=run).split(", play time")[0]  # (the clock runs on)
    assert "Badges 5" in before, before
    vblank = g.at["gMain"] + 12  # gMain.vblankCallback
    kept = g.e.read(vblank, 4)

    def refused(read) -> str:
        try:
            got = read()
        except play_tools.gba.ToolError as error:
            return str(error)
        raise AssertionError(f"no error, but: {got}")

    g.e.write(vblank, bytes(4))
    frame = int(g.e.command("frame"))
    said = refused(g.money)
    waited = int(g.e.command("frame")) - frame
    assert said.startswith("The saved game can't be read now:") and SAVE_WAIT_FRAMES <= waited < 2 * SAVE_WAIT_FRAMES, (waited, said)
    for tool, arguments in (("state", {}), ("look", {}), ("keys", {"look": True}), ("advance", {}), ("note", {"text": "Check."})):
        assert refused(lambda: tools[tool](name=run, **arguments)).startswith("The saved game can't be read now:"), tool
    named = [word for word in (*tools, "press", "wait", "screenshot") if f"`{word}`" in said]
    assert not named, f"the error names {named}: {said}"
    g.e.write(vblank, kept)
    reply = tools["state"](name=run)
    assert reply.split(", play time")[0] == before, reply
    tools["stop"](name=run)
    print(f"ok: a saved game that can't be read is said after {waited} frames, naming no command, and is read again once the game runs")


def check_blocked() -> None:
    """A road the story shuts, or someone standing in it: `go` names them, and walks nowhere else first. saves/wally.sav
    is a player's game at 2 Badges in Mauville's Pokémon Center: Wally at the Gym's door, the grunts before the cable car."""
    from play.maps import DYNAMIC, SHUT, area, plan, shut_by
    from play.walking import blocked_by
    moves = frozenset({"SURF", "CUTTABLE_TREE", "BREAKABLE_ROCK"})
    for folder, start, wanted, shut_on in (("Route112", (11, 37, 3, False), "MtChimney", "Route112"),
                                           ("FortreeCity", (5, 7, 3, False), "FortreeCity_Gym", "FortreeCity"),
                                           ("LilycoveCity", (24, 15, 3, False), "MossdeepCity", "LilycoveCity")):
        road = area(shut_on)
        road.shut = next(entry[2] for entry in SHUT if entry[0] == shut_on)
        road.reached.clear()
        arrived = lambda b, came: b.folder == wanted
        assert plan(folder, start, set(), moves, arrived) is None, shut_on
        assert shut_by(folder, start, set(), moves, arrived)[0] == shut_on
        road.shut = set()
        road.reached.clear()

    _, call, g = continued("check-blocked", REPO / "agents/mcp/saves/wally.sav")
    phone = FLAG_IDS["FLAG_HAS_MATCH_CALL"]  # off: a phone call stops a walk when the game's chance has it
    g.e.write(g.save1() + g.flags_at + phone // 8, bytes([g.u8(g.save1() + g.flags_at + phone // 8) & ~(1 << phone % 8)]))
    call("go", "You are on MauvilleCity", to="MauvilleCity", fight=False)
    # not in a storm cave: its way out is no short cut (the plan to Petalburg went east, through Route 118's cliff)
    leg = plan("MauvilleCity", (22, 6, 3, False), set(), g.can(), lambda b, came: b.folder == "PetalburgCity")
    assert not DYNAMIC and (not leg or leg[3] != "Route118"), (leg, DYNAMIC)
    who = blocked_by(g, {"MauvilleCity": ((8, 9, 3, False), {(8, 6): 6})}, lambda b, came: b.folder == "MauvilleCity_Gym", None)
    assert who.startswith('WALLY at (8, 6) on MauvilleCity. go(to="MauvilleCity 8,6")'), who
    badge = g.badge_flags[FIELD_BADGE["ROCK_SMASH"]]  # the 3rd Badge: Rock Smash, so that only the grunts are in the way
    at = g.save1() + g.flags_at + badge // 8
    g.e.write(at, bytes([g.u8(at) | 1 << badge % 8]))
    call("go", "No way to MtChimney: two MAGMA grunts before the cable car at (26, 30) on Route112", to="MtChimney", fight=False)
    call("go", "You are on Route111", to="Route 111", fight=False)
    call("go", "WALLY stands before the Gym's door.", to="Gym", fight=False)  # it walked in and out of the city
    call("stop", "Stopped")
    print("ok: a shut road is named; no short cut through a storm cave; Wally from Route 111 to \"Gym\"")


def check_told() -> None:
    """A reply carries what changed, however much was said after it: a trial guardian beaten with `battle` "auto" (it
    joins, to the PC with the cable car save's full party), then an item handed over in a long talk (Steven's letter)."""
    from play.common import ITEM_IDS
    from play.screen import is_news
    assert is_news("CYNDAQUIL learned Ember!", "MAY") and is_news("BRELOOM joined MAY!", "MAY")
    assert not is_news("I learned from our LEADER JUAN!", "MAY") and not is_news("MR. BRINEY's joined us to fish.", "MAY")
    run = "check-told"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")

    def flag(name: str, value: bool) -> None:
        number = FLAG_IDS["FLAG_" + name]
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))

    for var, value in ((0x404E, 3), (0x409B, 0)):  # VAR_MONOTYPE: Flying, whose first guardian waits on Mt. Chimney; no trial done
        g.e.write(g.save1() + g.vars_at + 2 * (var - 0x4000), struct.pack("<H", value))
    call("go", "You are on MtChimney.", to="MtChimney", fight=False)
    call("go", "beside the guardian Skarmory", to="guardian", fight=False)
    call("interact", "Battle, your turn")
    mine = uncatchable(g, 45)  # (only the HP and the moves matter here: the guardian stays what it is)
    foe = mine + g.battle_mon_size
    g.e.write(foe, struct.pack("<H", 227))  # SPECIES_SKARMORY again
    g.e.write(foe + g.bm_level, bytes([36]))
    g.e.write(foe + g.bm_hp, struct.pack("<H", 1))
    reply = tools["battle"](name=run, action="auto")
    for line in ('Skarmory joined ', 'Skarmory went to the PC."', '"TRIAL PASSED! (1 of 3)', '"Obtained the Sky Plate!"'):
        assert line in reply, f"wanted {line!r} after the guardian, got:\n{reply}"
    assert reply.count("went to the PC") == 1, reply

    balls = g.save1() + g.bag_at + 4 * (g.pockets["Items"] + g.pockets["Key Items"])
    g.e.write(balls, bytes(4 * g.pockets["Poké Balls"]))  # no Balls: `go` stops to offer no catch on the way
    flag("HIDE_GRANITE_CAVE_STEVEN", False)  # he waits there again, and the letter is back in the bag
    key = g.u32(g.save2() + g.key_at) & 0xFFFF
    letters = g.save1() + g.bag_at + 4 * (g.pockets["Items"] + len(g.bag()["Key Items"]))
    g.e.write(letters, struct.pack("<2H", ITEM_IDS["LETTER"], 1 ^ key))
    call("fly", "You flew to DEWFORD", to="Dewford")
    call("go", "You are on GraniteCave_StevensRoom", to="GraniteCave_StevensRoom")
    call("go", "facing them", to="Steven", fight=False)
    call("interact", "handed over the Letter.")  # the first of eight boxes: only the last six were kept
    call("stop", "Stopped")
    print("ok: the reply tells of a guardian that joined and of an item handed over")


def check_long_text() -> None:
    """What the game says arrives whole, however long: the storm scientist's last words are what to do, and the reply
    stopped at 217 letters, before them (TLS-025). The same for a talk read on a trip (`go`, cut at 150), and the
    text buffer is read whole (400 bytes cut the longest boxes). On the cable car's save, the storm written into memory."""
    from play.battles import tell
    from play.common import CHARS
    run = "check-long"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")

    def flag(number: int, value: bool = True) -> None:
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))

    flag(FLAG_IDS["FLAG_HAS_MATCH_CALL"], False)  # no phone calls, wild Pokémon or trainers: nothing stops the walk
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")
    g.e.write(g.save1() + g.flags_at + g.trainer_flags // 8, b"\xff" * 100)
    flag(g.badge_flags[BADGE_PLACE["RAIN"]])  # the 8th Badge: he tracks storms now
    flag(FLAG_IDS["FLAG_RECEIVED_CASTFORM"])
    flag(FLAG_IDS["FLAG_HIDE_ROUTE_119_TEAM_AQUA"])  # the Institute is free of Team Aqua
    flag(FLAG_IDS["FLAG_VISITED_FORTREE_CITY"])  # to fly there
    # VAR_REPEL_STEP_COUNT, VAR_ABNORMAL_WEATHER_LOCATION (a drought on Route 115), VAR_WEATHER_INSTITUTE_STATE,
    # VAR_ROUTE119_STATE (your rival no longer waits at the bridge)
    for var, value in ((0x4021, 0x3FFF), (0x4037, 4), (0x40B3, 1), (0x4072, 1)):
        g.e.write(g.save1() + g.vars_at + 2 * (var - 0x4000), struct.pack("<H", value))
    call("go", "You are on MtChimney.", to="MtChimney", fight=False)  # outdoors, to fly
    call("fly", "You flew to FORTREE", to="Fortree")
    call("go", "You are on Route119_WeatherInstitute_2F", to="Route119_WeatherInstitute_2F", fight=False)
    call("go", "facing them", to="WeatherScientist", fight=False)
    call("interact", "No hurry: the drought stays until you have caught or beaten what’s inside.\"")
    talk = '"' + "A talk read on the way, " * 20 + 'and its end."'
    assert tell(g, [talk]).startswith(talk + "\n"), tell(g, [talk])
    code = {char: byte for byte, char in CHARS.items()}
    was = g.e.read(g.at["gStringVar4"], 1000)
    g.e.write(g.at["gStringVar4"], bytes([code["a"]]) * 900 + bytes([code["z"], 0xFF]))  # longer than any box in the game
    g.said["gStringVar4"] = b""
    assert g.new_text() == "a" * 900 + "z"
    g.e.write(g.at["gStringVar4"], was)
    call("stop", "Stopped")
    print("ok: a long box arrives whole, from `interact` and from a trip")


def check_hideout() -> None:
    """The way into Team Magma's hideout (TLS-085) and out again (TLS-077), on the cable car's save. Its door is rock
    until a player with the Magma Emblem steps near it: without the emblem `go` says so; with it, `go` to MAXIE opens
    the door on the way, also after a visit to Jagged Pass that saw the rock (the players' "No way", 34 games). Then
    `heal` from beside Maxie, who fills the corridor to the short way out, so the way is the one that came in."""
    from play.common import ITEM_IDS, TRAINER_IDS
    from play.maps import area
    area.cache_clear()  # the maps as the files have them
    tools, call, g = continued("check-hideout", REPO / "agents/mcp/saves/cable-car.sav")

    def flag(number, value: bool = True) -> None:
        number = FLAG_IDS["FLAG_" + number] if isinstance(number, str) else number
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))

    flag("HAS_MATCH_CALL", False)  # no phone calls, wild Pokémon or trainers: nothing stops a walk
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")
    g.e.write(g.save1() + g.flags_at + g.trainer_flags // 8, b"\xff" * 100)
    g.e.write(g.save1() + g.vars_at + 2 * 0x21, struct.pack("<H", 0x3FFF))  # VAR_REPEL_STEP_COUNT: none walk about either
    flag(g.trainer_flags + TRAINER_IDS["MAXIE_MAGMA_HIDEOUT"], False)
    for i, badge in enumerate(g.badge_flags):
        flag(badge, i < 7)
    flag(0xD4, False)  # Team Magma's raid on Mt. Pyre is to come: no emblem, the guard before the hideout
    flag(0x6F, False)
    flag("HIDE_JAGGED_PASS_MAGMA_GUARD", False)
    flag("HIDE_MAGMA_HIDEOUT_GRUNTS", False)  # Maxie and his grunts are there
    for name in ("DEFEATED_EVIL_TEAM_MT_CHIMNEY", "HIDE_MT_CHIMNEY_TEAM_MAGMA", "HIDE_MT_CHIMNEY_TEAM_AQUA"):
        flag(name)
    jagged = lambda: struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0xC8, 2))[0]  # VAR_JAGGED_PASS_STATE
    assert jagged() == 0, jagged()

    def arrives(expect: str, tool: str, **arguments) -> None:
        for _ in range(4):
            reply = tools[tool](name="check-hideout", **arguments)
            if "Still on the way" not in reply:
                break
        assert expect in reply, f"{tool} {arguments}: wanted {expect!r}, got:\n{reply}"

    arrives("You can move. JaggedPass (13, 8).", "go", to="JaggedPass 13,8")  # the door is rock, as it is all this while
    arrives("No way to MagmaHideout_1F: Team Magma's hideout in the rock face is shut at (16, 18) on JaggedPass. It opens to "
            "the MAGMA EMBLEM", "go", to="MagmaHideout_1F")
    arrives("You can move. MtChimney (", "go", to="MtChimney 14,36")  # off the pass, the rock seen
    flag(0xD4)  # the raid: the emblem is yours, the guard before the hideout gone
    flag("HIDE_JAGGED_PASS_MAGMA_GUARD")
    slot = g.pockets["Items"] + len(g.bag()["Key Items"])  # the first empty one among the Key Items

    def emblem(count: int) -> None:
        item = ITEM_IDS["MAGMA_EMBLEM"] if count else 0
        key = g.u32(g.save2() + g.key_at) & 0xFFFF  # (it and the save blocks move with every map loaded)
        g.e.write(g.save1() + g.bag_at + 4 * slot, struct.pack("<2H", item, count ^ key))

    emblem(1)
    arrives("You can move. MagmaHideout_4F (15, 21).", "go", to="MAXIE")
    assert jagged() == 2, jagged()  # opened on the way, not written
    arrives("Healed at the Pokémon Center and saved, in Lavaridge Town.", "heal")
    # Below the triggers of row 15, where the shortest way to the door steps on none of them: onto one first
    emblem(0)
    g.e.write(g.save1() + g.vars_at + 2 * 0xC8, struct.pack("<H", 0))
    arrives("You can move. JaggedPass (13, 18).", "go", to="JaggedPass 13,18")
    emblem(1)
    g.e.write(g.save1() + g.vars_at + 2 * 0xC8, struct.pack("<H", 1))  # as with the emblem on the way in
    arrives("You can move. MagmaHideout_4F (15, 21).", "go", to="MAXIE")
    assert jagged() == 2, jagged()
    arrives("Healed at the Pokémon Center and saved, in Lavaridge Town.", "heal")
    flag("HIDE_MAGMA_HIDEOUT_GRUNTS")  # beaten: he is gone, and his tile is a way like any other
    g.refresh()
    assert not play_tools.area("MagmaHideout_4F").shut, play_tools.area("MagmaHideout_4F").shut
    call("stop", "Stopped")
    print("ok: the Magma Hideout's door is found with the emblem and named without it, and from beside Maxie heal leaves "
          "by the way that came in")


def check_centers() -> None:
    """Which Pokémon Center to heal at: the shortest way there and back, or `fly` when that is shorter. On the maps
    alone, then on the cable car's save (five Badges, on Mt. Chimney): `heal` flies down instead of walking."""
    from play.maps import area, centers
    area.cache_clear()  # the maps as the files have them, not as the games above left them
    three = frozenset({"CUTTABLE_TREE", "BREAKABLE_ROCK"})
    six = three | {"PUSHABLE_BOULDER", "SURF", "GO_GOGGLES"}

    def best(folder: str, spot: tuple, can: frozenset, flyable: tuple = ()) -> tuple:
        a = area(folder)
        center, flies = centers(folder, (*spot, a.tile(*spot)[1], a.water(*spot)), a.fixed, can, {f"{town}_PokemonCenter_1F" for town in flyable})[0]
        return center.split("_")[0], flies

    # Rustboro is nearer one way, down Route 115's ledges, and six times as far to walk back from
    assert best("MeteorFalls_1F_1R", (27, 14), three) == ("FallarborTown", False)
    assert best("MeteorFalls_1F_1R", (27, 14), three, ("RustboroCity", "FallarborTown")) == ("FallarborTown", True)
    assert best("MtChimney", (12, 6), three) == ("LavaridgeTown", False)
    assert best("Route119", (20, 70), six) == ("FortreeCity", False)
    assert best("Route123", (69, 10), six) == ("FortreeCity", False)  # Mauville is nearer, and ledges lie on the way
    assert best("MtPyre_Summit", (23, 7), six) == ("LilycoveCity", False)
    assert best("Route124", (40, 40), six) == ("MossdeepCity", False)

    _, call, g = continued("check-centers", REPO / "agents/mcp/saves/cable-car.sav")
    call("heal", "Healed at the Pokémon Center and saved, in Lavaridge Town. You flew there.")
    call("stop", "Stopped")
    print("ok: heal picks the Center by the way there and back, flies when that is shorter, and names the town")


def check_arrows() -> None:
    """The two ways out with a behaviour of their own that fire only when you push on while standing on them: Shoal Cave's
    (you come in on that very tile) and the outside stairs of the Abandoned Ship. On the cable car's save."""
    _, call, g = continued("check-arrows", REPO / "agents/mcp/saves/cable-car.sav")
    g.e.write(g.save1() + g.flags_at + g.trainer_flags // 8, b"\xff" * 100)  # no trainers on the way
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")
    g.e.write(g.save1() + g.vars_at + 2 * 0x21, struct.pack("<H", 0x3FFF))  # VAR_REPEL_STEP_COUNT: nor wild Pokémon
    for number, value in ((FLAG_IDS["FLAG_HAS_MATCH_CALL"], 0), (FLAG_IDS["FLAG_VISITED_MOSSDEEP_CITY"], 1)):  # no phone calls; Mossdeep visited, to fly there
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))
    call("go", "You are on Route112", to="Route 112", fight=False)
    call("fly", "You flew to MOSSDEEP", to="Mossdeep")
    call("go", "You are on ShoalCave_LowTideEntranceRoom", to="ShoalCave_LowTideEntranceRoom", fight=False)
    assert (g.player()["x"], g.player()["y"]) == (20, 30), g.player()
    call("heal", "Healed at the Pokémon Center and saved, in Mossdeep City.")  # "going round in a loop"
    call("go", "You are on AbandonedShip_Deck", to="AbandonedShip_Deck", fight=False)  # it stood on the stairs
    call("stop", "Stopped")
    print("ok: go and heal push on out of Shoal Cave's way out and up the Abandoned Ship's stairs")


def check_rematch() -> None:
    """A Gym Leader you have beaten is walked to, however many fights lie on the way, and the reply says whether a
    rematch waits and what Wattson wants first; then the quest line of `state` at the League, before and after the
    Champion. On the cable car's save, with Badges, flags and visited towns written into memory."""
    from play.common import TRAINER_IDS
    from play.story import next_step
    run = "check-rematch"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")

    def flag(number: int, value: bool = True) -> None:
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))

    def visit(leader: str, town: str, expect: str) -> str:
        call("go", "You are on ", to=g.map_folder().split("_")[0], fight=False)  # out of the Gym or the station
        call("fly", "You flew to ", to=town)
        reply = tools["go"](name=run, to=leader)
        assert expect in reply, f"go to {leader}: wanted {expect!r}, got:\n{reply}"
        return reply

    flag(FLAG_IDS["FLAG_HAS_MATCH_CALL"], False)  # no phone calls
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")  # no wild Pokémon: a Repel lets the sea's higher ones by
    g.e.write(g.save1() + g.vars_at + 2 * 0x21, struct.pack("<H", 30000))  # VAR_REPEL_STEP_COUNT
    for trainer in ("JOSH", "TOMMY", "MARC"):  # Roxanne's three wait again: a fight on the way to her
        flag(g.trainer_flags + TRAINER_IDS[trainer], False)
    reply = visit("ROXANNE", "Rustboro", "beside ROXANNE_1, facing them. No rematch yet")  # it ended at "ROXANNE_1 is beaten."
    assert "Beat " in reply, f"no fight on the way, so this step tried nothing:\n{reply}"
    for badge in (5, 6, 7):
        flag(g.badge_flags[badge])
    call("go", "A rematch waits: `interact` and answer Yes.", to="ROXANNE")
    flag(FLAG_IDS["FLAG_DAILY_GYM_REMATCH_1"])
    call("go", "No rematch today", to="ROXANNE")
    visit("NORMAN", "Petalburg", "beside Norman, facing them. A rematch waits")  # (no battle starts his script: by name)
    for name in ("GOT_TM_THUNDERBOLT_FROM_WATTSON", "GOT_BASEMENT_KEY_FROM_WATTSON"):
        flag(FLAG_IDS["FLAG_" + name], False)
    visit("WATTSON", "Mauville", "beside WATTSON_1, facing them. Before his rematch comes his favour")
    call("interact", "Obtained the Basement Key!")  # as the game has it
    call("go", "A rematch waits", to="WATTSON")
    call("interact", "A Yes/No box is open.")
    call("answer", "You can move", choice=2)

    for number in (FLAG_IDS["FLAG_VISITED_EVER_GRANDE_CITY"], FLAG_IDS["FLAG_LANDMARK_POKEMON_LEAGUE"]):  # fly to the League's door
        flag(number)
    call("go", "You are on MauvilleCity", to="MauvilleCity", fight=False)
    call("fly", "You flew to EVER GRANDE", to="Ever Grande")
    call("go", "You are on EverGrandeCity_SidneysRoom", to="SIDNEY", fight=False)
    call("state", "\nNext: SIDNEY and his DARK types. ELITE FOUR beaten: 0 of 4.")  # it read "Next: Next: SIDNEY"
    flag(FLAG_IDS["FLAG_SYS_GAME_CLEAR"])
    call("state", "\nNext: You are the CHAMPION, on another round of the League. SIDNEY")
    # The Hall of Fame, whose script has cleared the Elite Four's flags: reached only by beating the Champion, so asked
    # of the quest line alone, with the flag and without it (the credits still to run).
    g.map_folder = lambda: "EverGrandeCity_HallOfFame"
    for cleared in (True, False):
        flag(FLAG_IDS["FLAG_SYS_GAME_CLEAR"], cleared)
        assert next_step(g).startswith("You are the CHAMPION!") and "SIDNEY" not in next_step(g), next_step(g)
    # After the credits the line goes on (TXT-033): the counts come out of the ROM's placeholders.
    g.map_folder = lambda: "LittlerootTown"
    flag(FLAG_IDS["FLAG_SYS_GAME_CLEAR"])
    for name, value in (("RECEIVED_SS_TICKET", False), ("MENTOR_SAID_GOODBYE", True), ("BIRCH_CLOSED_STUDY", True)):
        flag(FLAG_IDS["FLAG_" + name], value)
    assert next_step(g) == "You are the CHAMPION! Your father has something for you at home in LITTLEROOT TOWN.", next_step(g)
    flag(FLAG_IDS["FLAG_RECEIVED_SS_TICKET"])
    flag(g.trainer_flags + TRAINER_IDS["WALLY_VR_2"])
    assert re.search(rf"Beaten: [0-{len(g.badge_flags) - 1}] of {len(g.badge_flags)}\. Each win earns a BOTTLE CAP\.$", next_step(g)), next_step(g)
    call("stop", "Stopped")
    print("ok: a beaten Leader is walked to, the reply tells of their rematch; the quest line at the League and after the Champion")


def check_faults() -> None:
    """The League hall's nurse and shop, boulders in the way of a player who has Strength's Badge, and `catch` with
    only Master Balls left."""
    from play.common import ITEM_NAMES
    from play.maps import LEAGUE_HALL, area, centers
    from play.services import shop_clerks
    from play.travel import find
    from play.walking import blocked_by

    def quiet(g) -> None:
        """No wild Pokémon walking about (none without the flag that says you have a Pokémon) and no phone calls."""
        for flag in (FLAG_IDS["FLAG_SYS_POKEMON_GET"], FLAG_IDS["FLAG_HAS_MATCH_CALL"]):
            at = g.save1() + g.flags_at + flag // 8
            g.e.write(at, bytes([g.u8(at) & ~(1 << flag % 8)]))
        g.e.command("wait 30")

    # From Victory Road the hall is a Center like any other, once your rival no longer stands before its door
    area.cache_clear()
    road, can = area("VictoryRoad_B1F"), frozenset({"CUTTABLE_TREE", "BREAKABLE_ROCK", "PUSHABLE_BOULDER", "SURF", "DIVE", "WATERFALL"})
    spot = (17, 16, road.tile(17, 16)[1], False)
    assert centers(road.folder, spot, road.fixed, can, hall=True)[0][0] == LEAGUE_HALL
    assert centers(road.folder, spot, road.fixed, can)[0][0] == "EverGrandeCity_PokemonCenter_1F"
    # shops that are no Mart's: their keepers look like anyone
    assert shop_clerks(area("LavaridgeTown_HerbShop")) and len(shop_clerks(area("LilycoveCity_DepartmentStore_2F"))) == 2

    _, call, g = continued("check-league", REPO / "agents/mcp/saves/league.sav")
    quiet(g)
    call("buy", "Bought 1 REVIVE", item="REVIVE")  # the clerk is off screen from the door: "There is no shop clerk here"
    call("heal", "Healed by the nurse in the Pokémon League's hall")  # it went out and flew to Ever Grande's Center
    assert g.map_folder() == LEAGUE_HALL
    call("stop", "Stopped")

    tools, call, g = continued("check-boulders", REPO / "agents/mcp/saves/victory-road.sav")  # B1F (9, 8), 8 Badges
    quiet(g)
    assert LEAGUE_HALL in find(g, "Mart")[1]
    start = g.e.folder / "states" / "boulders.ss"
    g.e.command(f"savestate {start}")

    def again() -> None:  # back to the start, the boulders where they were
        g.e.command(f"loadstate {start}")
        g.e.command("wait 10")

    call("walk_to", "Pushed the boulder at (4, 7) one square west (Strength).\nYou can move. VictoryRoad_B1F (5, 10)", x=5, y=10)
    again()
    call("walk_to", "at (9, 10), and no single push opens it: a puzzle. Strength needs only your Badge", x=9, y=12)
    again()
    reply = tools["go"](name="check-boulders", to="5,10", fight=False)  # the take-off skipped a place on this map
    assert "Pushed the boulder at " in reply and "VictoryRoad_B1F (5, 10)" in reply and "4th Badge" not in reply, reply
    again()
    call("go", "Boulders at (9, 10) were a puzzle (more than one push)", to="9,12", fight=False)
    assert (g.player()["x"], g.player()["y"]) == (9, 12)
    number = 1 + next(i for i, o in enumerate(road.json["object_events"]) if (o["x"], o["y"]) == (9, 10))
    who = blocked_by(g, {road.folder: ((9, 8, 3, False), {(9, 10): number})}, lambda b, came: b.beside(came, (9, 12)) is not None, (9, 12))
    assert who.startswith("PUSHABLE BOULDER at (9, 10) on VictoryRoad_B1F. Strength needs only your Badge"), who
    call("stop", "Stopped")

    tools, call, g = continued("check-balls", REPO / "agents/mcp/saves/cable-car.sav")
    phone = FLAG_IDS["FLAG_HAS_MATCH_CALL"]
    g.e.write(g.save1() + g.flags_at + phone // 8, bytes([g.u8(g.save1() + g.flags_at + phone // 8) & ~(1 << phone % 8)]))
    tools["go"](name="check-balls", to="Route 112", fight=False)
    meet_wild(tools, g, "check-balls")
    key = g.u32(g.save2() + g.key_at) & 0xFFFF
    balls = g.save1() + g.bag_at + 4 * (g.pockets["Items"] + g.pockets["Key Items"])
    master = next(i for i, item in ITEM_NAMES.items() if item == "MASTER_BALL")
    g.e.write(balls, struct.pack("<2H", master, 1 ^ key) + bytes(4 * g.pockets["Poké Balls"] - 4))
    uncatchable(g, 45)
    call("catch", 'Stopped: Only Master Balls are left, and `catch` keeps those until asked: catch(ball="MASTER_BALL")')
    try:
        call("catch", "", ball="ULTRA_BALL")
        raise AssertionError("catch threw a Ball that isn't in the bag")
    except Exception as error:
        assert "No ULTRA_BALL in the bag. Balls you have: MASTER_BALL." in str(error), error
    call("catch", ": caught. Balls: 1 thrown, left none.", ball="Master Ball")
    call("stop", "Stopped")
    print("ok: buy and heal in the League's hall, a boulder pushed or named as a puzzle, catch with only Master Balls")


def check_routes() -> None:
    """Faults of the route finder, seen in players' games (TLS-037 to 047, 053 to 060), on the cable car's save with
    badges, flags and the storm written into memory."""
    from play.common import TRAINER_IDS
    from play.maps import plan
    from play.travel import find
    from play.walking import search
    run = "check-routes"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")

    def flag(number, value: bool = True) -> None:
        number = FLAG_IDS["FLAG_" + number] if isinstance(number, str) else number
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))

    def var(number: int, value: int) -> None:
        g.e.write(g.save1() + g.vars_at + 2 * (number - 0x4000), struct.pack("<H", value))

    def badges(count: int) -> None:
        for i, badge in enumerate(g.badge_flags):
            flag(badge, i < count)

    def refused(tool: str, expect: str, **arguments) -> None:
        try:
            tools[tool](name=run, **arguments)
        except Exception as error:
            assert expect in str(error), f"{tool} {arguments}: wanted {expect!r}, got:\n{error}"
        else:
            raise AssertionError(f"{tool} {arguments} was not refused with {expect!r}")

    def beaten(trainer: str, value: bool) -> None:
        flag(g.trainer_flags + TRAINER_IDS[trainer], value)

    flag("HAS_MATCH_CALL", False)  # no phone calls, wild Pokémon or trainers: nothing stops a walk
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")
    g.e.write(g.save1() + g.flags_at + g.trainer_flags // 8, b"\xff" * 100)
    var(0x4021, 0x3FFF)  # VAR_REPEL_STEP_COUNT: none walk about either

    # A tile with its map's name, from inside a building (TLS-047)
    refused("go", "(25, 8) is off this map", to="25,8")
    call("go", "MtChimney (13, ", to="MtChimney 13,7", fight=False)

    # Who `go` means by a name (TLS-039): the story's, not the first map's. Looked up, not walked to.
    badges(7)
    for done in (0x8B, 0xCF, 0xD4, 0x6F, 0x61, 0x70, 0x7B):  # FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY ... FLAG_RECEIVED_HM_DIVE
        flag(done)
    flag(0x75, False)  # FLAG_DEFEATED_MAGMA_SPACE_CENTER: cleared again by the rival's call soon after it is set (TLS-053)
    var(0x405D, 3)  # VAR_MOSSDEEP_CITY_STATE: the Space Center is over
    for name in ("SOOTOPOLIS_CITY_ARCHIE", "SOOTOPOLIS_CITY_MAXIE"):
        flag("HIDE_" + name)
    flag(0x81, False)  # FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN
    var(0x4037, 0)  # VAR_ABNORMAL_WEATHER_LOCATION: no storm
    assert find(g, "ARCHIE")[:3] == ("tile", "SeafloorCavern_Room9", (17, 42)), find(g, "ARCHIE")
    flag(0x81)
    flag("HIDE_SOOTOPOLIS_CITY_ARCHIE", False)
    assert find(g, "Archie")[:2] == ("person", "SootopolisCity"), find(g, "Archie")
    flag("HIDE_SOOTOPOLIS_CITY_ARCHIE")
    refused("go", "Archie is not out now. The quest log's next step: ", to="ARCHIE")
    refused("go", "No storm is up now, so Marine Cave is shut", to="ARCHIE_MARINE_CAVE")
    var(0x4037, 9)  # rain on Route 105
    flag("HIDE_MARINE_CAVE_ARCHIE", False)
    beaten("ARCHIE_MARINE_CAVE", False)
    assert find(g, "ARCHIE")[:2] == ("person", "MarineCave_End"), find(g, "ARCHIE")
    flag("HIDE_MAUVILLE_GYM_WATTSON")  # after Badge 5 he stands in the city
    flag("HIDE_MAUVILLE_CITY_WATTSON", False)
    assert find(g, "Wattson")[1] == "MauvilleCity", find(g, "Wattson")
    beaten("ARCHIE_MARINE_CAVE", True)

    # A storm's cave: shut without a storm, and with one walked to by its own route's mouth (TLS-044)
    var(0x4037, 0)
    refused("go", "No storm is up now, so Terra Cave is shut", to="TerraCave_End")
    var(0x4037, 7)  # a drought on Route 118 at its east mouth: its west one is shut (TLS-059)
    g.refresh()
    mouth = plan("Route118", (0, 7, 3, False), set(), g.can(), lambda b, came: b.folder == "TerraCave_End")
    assert mouth[:2] == (42, 6), mouth
    var(0x4037, 2)  # a drought on Route 114; Route 118's cliff door is what `go` took before
    var(0x405E, 6)  # VAR_SOOTOPOLIS_CITY_STATE: Wallace has given HM Waterfall
    flag(FLAG_IDS["FLAG_VISITED_FALLARBOR_TOWN"])
    flag("HIDE_TERRA_CAVE_MAXIE")
    call("fly", "You flew to FALLARBOR", to="Fallarbor")
    call("go", "You are on TerraCave_End.", to="TerraCave_End", fight=False)

    # Sootopolis's shut doors are said to be shut, with the quest log's step (TLS-043)
    flag("HIDE_SOOTOPOLIS_CITY_STEVEN")
    flag("HIDE_SOOTOPOLIS_CITY_WALLACE")
    flag(0x133)  # FLAG_STEVEN_GUIDES_TO_CAVE_OF_ORIGIN
    flag(0x9E, False)  # FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE: the Gym's door is shut
    flag(FLAG_IDS["FLAG_VISITED_SOOTOPOLIS_CITY"])
    call("go", "You are on Route114.", to="Route114", fight=False)  # out of the cave, to fly
    call("fly", "You flew to SOOTOPOLIS", to="Sootopolis")
    for to in ("Gym", "JUAN"):
        reply = tools["go"](name=run, to=to, fight=False)
        assert "the GYM's door is shut at (31, 32)" in reply and "The quest log's next step: " in reply and "loop" not in reply, reply
    reply = tools["go"](name=run, to="Cave of Origin", fight=False)  # the old man is back before it until Badge 8
    assert "the CAVE OF ORIGIN is shut at (31, 16)" in reply and "The quest log's next step: " in reply, reply

    # The weather calmed and the two gone: WALLACE stands before the door until he is spoken to (TLS-056)
    flag(0x9E)  # FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE
    flag(0x138, False)  # FLAG_RECEIVED_HM_WATERFALL
    var(0x405E, 5)
    var(0x40D8, 0)  # VAR_SOOTOPOLIS_WALLACE_STATE: the middle
    flag("HIDE_SOOTOPOLIS_CITY_WALLACE", False)
    call("fly", "You flew to SOOTOPOLIS", to="Sootopolis")
    for to in ("Gym", "JUAN"):
        reply = tools["go"](name=run, to=to, fight=False)
        assert "WALLACE bars the GYM's door at (31, 33)" in reply and "loop" not in reply, reply
    flag(0x138)

    # The cave under the sea, not the pocket of water above it (TLS-037)
    flag(FLAG_IDS["FLAG_VISITED_PETALBURG_CITY"])  # to fly there later
    flag("HIDE_UNDERWATER_SEA_FLOOR_CAVERN_STOLEN_SUBMARINE", False)
    flag(0x81, False)  # FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN: the submarine is still there
    flag(FLAG_IDS["FLAG_VISITED_MOSSDEEP_CITY"])
    call("fly", "You flew to MOSSDEEP", to="Mossdeep")
    call("go", "You are on SeafloorCavern_Entrance.", to="Seafloor Cavern", fight=False)
    call("go", 'SeafloorCavern_Entrance is above: go(to="SeafloorCavern_Entrance") surfaces into it', to="Underwater_SeafloorCavern", fight=False)
    call("look", "the stolen submarine's hull")

    # Petalburg's Gym, room after room to Norman (TLS-042)
    call("go", "You are on Route128.", to="Route128", fight=False)  # out of the water, to fly
    call("fly", "You flew to PETALBURG", to="Petalburg")
    badges(4)
    var(0x4085, 6)  # VAR_PETALBURG_GYM_STATE: four Badges, the doors can be opened
    for trainer in ("MARY", "RANDALL", "PARKER", "ALEXIA", "GEORGE", "JODY", "BERKE"):
        beaten(trainer, False)
    call("go", "You are beside Norman", to="NORMAN")

    # A sealed ruin is said to be sealed, and the way into the Sealed Chamber is walked: currents, a dive (TLS-054)
    badges(len(g.badge_flags))
    flag(0xE4, False)  # FLAG_REGI_DOORS_OPENED
    flag(FLAG_IDS["FLAG_SYS_BRAILLE_DIG"], False)
    call("go", "You are on PetalburgCity.", to="PetalburgCity", fight=False)
    flag(FLAG_IDS["FLAG_VISITED_FORTREE_CITY"])
    call("fly", "You flew to FORTREE", to="Fortree")
    call("go", "the door of the ANCIENT TOMB is shut at (7, 55) on Route120. It is SEALED", to="AncientTomb", fight=False)
    flag(FLAG_IDS["FLAG_VISITED_PACIFIDLOG_TOWN"])
    call("fly", "You flew to PACIFIDLOG", to="Pacifidlog")
    for _ in range(3):
        reply = tools["go"](name=run, to="SealedChamber_OuterRoom", fight=False)
        if "Still on the way" not in reply:
            break
    assert "You are on SealedChamber_OuterRoom. " in reply and "DIG" in reply, reply

    # A search of a room stops when the call's time is up, and the next call goes on with it (TLS-060)
    call("go", "You are on PetalburgCity.", to="PetalburgCity", fight=False)
    here = g.player()
    g.deadline = 0
    assert search(g, (-9, -9)) is None, "the search ran past its deadline"
    looked = len(g.unfinished["seen"])
    assert search(g, (-9, -9)) is None and len(g.unfinished["seen"]) > looked > 1, (looked, g.unfinished)
    assert (g.player()["x"], g.player()["y"]) == (here["x"], here["y"])
    # ...the player's next session too, which starts the tools anew: it began the search over (TLS-068)
    looked, g.pending = len(g.unfinished["seen"]), {"target": ("person", "PetalburgCity", 0, "X"), "number": 0, "spot": (-9, -9)}
    g.keep_search()
    again = type(g)(g.e)
    again.deadline = 0
    assert again.pending == g.pending and search(again, (-9, -9)) is None and len(again.unfinished["seen"]) > looked, (looked, again.unfinished)
    assert not g.search_file.exists()  # (its snapshots have changed since)
    g.deadline, g.unfinished, g.pending = float("inf"), None, None

    def arrives(expect: str, **arguments) -> None:
        for _ in range(4):
            reply = tools["go"](name=run, fight=False, **arguments)
            if "Still on the way" not in reply:
                break
        assert expect in reply, f"go {arguments}: wanted {expect!r}, got:\n{reply}"

    # The legendaries of the Cave of Origin and the Sky Pillar's top are listed from where `go` leaves you, farther off
    # than the game has spawned them (TLS-064)
    flag(0x41, False)  # FLAG_DEFEATED_ORIGIN_LEGEND
    var(0x405E, 6)  # VAR_SOOTOPOLIS_CITY_STATE: all is over there, and the old man stands aside
    flag("HIDE_SOOTOPOLIS_CITY_WALLACE")
    flag("HIDE_SOOTOPOLIS_CITY_STEVEN")
    for folder in ("CaveOfOrigin_Entrance", "CaveOfOrigin_1F", "CaveOfOrigin_B1F", "SootopolisCity"):  # the grunts at the spot
        for trainer in play_tools.area(folder).trainers.values():
            beaten(trainer, True)
    call("fly", "You flew to SOOTOPOLIS", to="Sootopolis")
    arrives("You are on CaveOfOrigin_B1F.", to="CaveOfOrigin_B1F")
    reply = tools["look"](name=run)  # (radius 8: it stands ten tiles below the mouth)
    assert re.search(r"- \(9, 13\) \w+, a legendary of your type \(farther than you see: go\(to=", reply), reply
    var(0x40CA, 0)  # VAR_SKY_PILLAR_STATE: the floors are whole
    flag(0x137)  # FLAG_WALLACE_GOES_TO_SKY_PILLAR: its door is open
    flag("HIDE_SKY_PILLAR_TOP_RAYQUAZA", False)
    flag("HIDE_SKY_PILLAR_TOP_RAYQUAZA_STILL")
    arrives("You are on SootopolisCity.", to="SootopolisCity")
    call("fly", "You flew to PACIFIDLOG", to="Pacifidlog")
    arrives("You are on SkyPillar_Top.", to="SkyPillar_Top")
    call("look", "(14, 7) ")
    call("look", "your type's own legendary")

    # A handback names the map and tile; the second in a row without a step gives the trip up (TLS-068)
    arrives("You are on PacifidlogTown.", to="PacifidlogTown")
    call("fly", "You flew to MOSSDEEP", to="Mossdeep")
    seconds, play_tools.CALL_SECONDS = play_tools.CALL_SECONDS, 0
    stood = g.player()
    at = f"MossdeepCity ({stood['x']}, {stood['y']})"
    call("go", f"(Now on {at}.)", to="TATE", fight=False)
    call("go", f"two calls in a row ran out of time without a step from {at}: working out the way took the whole call", to="TATE", fight=False)
    call("go", "Still on the way", to="TATE", fight=False)  # counted afresh
    # ...so does a third call that runs out on one tile, though none stood still there: the way leads back to it
    stood = g.player()
    g.stalled = (g.stalled[0], [(("MossdeepCity", stood["x"], stood["y"]), False)] * 2)
    call("go", "three calls ran out of time on MossdeepCity", to="TATE", fight=False)
    play_tools.CALL_SECONDS = seconds
    # ...and a Leader behind a puzzle costs one search of the whole world a leg, not three (it outlasted the call)
    from play import travel
    planned, walk_xy, plans, first = travel.plan, travel.walk_xy, [], []

    def counted(*args):
        plans.append(planned(*args))
        return plans[-1]

    def one_leg(game, *args):
        first.append(len(plans))  # the searches made before the first walk
        play_tools.CALL_SECONDS = 0
        game.deadline = 0
        return walk_xy(game, *args)

    travel.plan, travel.walk_xy, play_tools.CALL_SECONDS = counted, one_leg, 20
    try:
        tools["go"](name=run, to="TATE", fight=False)
    finally:
        travel.plan, travel.walk_xy, play_tools.CALL_SECONDS = planned, walk_xy, seconds
    assert first[0] == 2 and plans[0] is None and plans[1], (first, plans[:4])

    # Rusturf Tunnel's triggers by its rocks are no floor switches: `go` stepped from one to the next, call after call (TLS-067)
    flag(FLAG_IDS["FLAG_VISITED_RUSTBORO_CITY"])
    flag("HIDE_MAUVILLE_GYM_WATTSON", False)
    flag("HIDE_MAUVILLE_CITY_WATTSON")
    arrives("You are on MossdeepCity.", to="MossdeepCity")
    call("fly", "You flew to RUSTBORO", to="Rustboro")
    arrives("RusturfTunnel (22, 4)", to="RusturfTunnel 22,4")
    arrives("You are beside WATTSON", to="WATTSON")
    # ...and before Rock Smash's Badge the rocks are said to shut the road
    arrives("You are on RustboroCity.", to="RustboroCity")  # out of Wattson's Gym
    call("fly", "You flew to RUSTBORO", to="Rustboro")
    arrives("RusturfTunnel (6, 9)", to="RusturfTunnel 6,9")
    badges(2)
    flag(0xBD, False)  # FLAG_DELIVERED_STEVEN_LETTER: no boat round by Slateport
    call("go", "No way to VerdanturfTown yet. Breakable rocks shut the road.", to="VerdanturfTown", fight=False)
    flag(0xBD)
    badges(len(g.badge_flags))
    arrives("You are on RustboroCity.", to="RustboroCity")

    # The rival at the League's door, asked for as "Pokemon League" from Victory Road (TLS-040)
    for number in (FLAG_IDS["FLAG_VISITED_EVER_GRANDE_CITY"], FLAG_IDS["FLAG_LANDMARK_POKEMON_LEAGUE"], 0x45):  # ..., FLAG_LEAGUE_GATE_OPEN
        flag(number)
    call("fly", "You flew to EVER GRANDE", to="Ever Grande")
    var(0x40C3, 3)  # VAR_VICTORY_ROAD_1F_STATE: Wally's fight at its entrance is over
    flag(0x35A)  # FLAG_HIDE_VICTORY_ROAD_ENTRANCE_WALLY
    flag(FLAG_IDS["FLAG_SYS_POKEMON_GET"], False)  # no wild Pokémon walk about (on the water either)
    call("go", "VictoryRoad_1F (38, 5)", to="VictoryRoad_1F 38,5", fight=False)  # by the way out to the League's side
    flag(FLAG_IDS["FLAG_SYS_POKEMON_GET"])
    call("go", "Your rival before the League's door:", to="Pokemon League")
    call("stop", "Stopped")
    print("ok: go to a tile by map, to who is there now, into a storm's cave and the Seafloor Cavern, through Petalburg Gym, "
          "past the League's rival, into the Sealed Chamber, through Rusturf Tunnel; shut doors are said to be shut; a room's "
          "search hands back; a far legendary is listed; a trip that takes no step is given up")


def check_rooms() -> None:
    """The two Gyms whose way changes as you walk it, Fortree's gates and Mossdeep's statues and pads: `go` reaches the
    Leader in one call by the way rooms.py works out, without walking.search, which took up to 90 seconds a call and
    began again after every fight (TLS-068). From the door, from inside, and out again; on the cable car's save."""
    from play import travel
    from play.common import TRAINER_IDS
    run = "check-rooms"
    _, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")

    def flag(number: int, value: bool = True) -> None:
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))

    for badge in g.badge_flags[:6]:
        flag(badge)
    for town in ("FORTREE_CITY", "MOSSDEEP_CITY"):
        flag(FLAG_IDS["FLAG_VISITED_" + town])
    for name in ("RECEIVED_DEVON_SCOPE", "HIDE_FORTREE_CITY_KECLEON"):
        flag(FLAG_IDS["FLAG_" + name])
    flag(FLAG_IDS["FLAG_HAS_MATCH_CALL"], False)
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")
    for gym, leader in (("FortreeCity_Gym", "WINONA_1"), ("MossdeepCity_Gym", "TATE_AND_LIZA_1")):
        for trainer in play_tools.area(gym).trainers.values():  # no fights: they are other checks' business
            flag(g.trainer_flags + TRAINER_IDS[trainer], trainer != leader)

    def searched(*args):
        raise AssertionError(f"the room was searched by walking it, on {g.map_folder()}")

    search, travel.search = travel.search, searched
    try:
        for gym, leader, others in (("FortreeCity_Gym", "WINONA_1", ("HUMBERTO", "DARIUS", "FLINT")),
                                    ("MossdeepCity_Gym", "TATE_AND_LIZA_1", ("BLAKE", "SYLVIA", "NICHOLAS"))):
            call("go", f"You are on {gym}", to=gym, fight=False)
            began = time.monotonic()
            call("go", f"You are beside {leader}", to=leader)
            print(f"{leader} from the door: one call, {time.monotonic() - began:.0f} s")
            for trainer in others:  # each from where the last one left the gates and statues
                call("go", f"You are beside {trainer}", to=trainer, fight=False)
            call("go", f"You are beside {leader}", to=leader, fight=False)
            town = gym.removesuffix("_Gym")
            call("go", f"You are on {town}.", to=town, fight=False)
    finally:
        travel.search = search
    call("stop", "Stopped")
    print("ok: Fortree's gates and Mossdeep's statues are worked out, not searched")


def check_tools() -> None:
    """Nine faults of the tools themselves (TLS-031 to 036, 045, 046, 052), on the cable car's save with badges, flags, the
    bag and the money written into memory."""
    from play import travel
    from play.common import BRAILLE, ITEM_IDS, MOVE_NAMES, TRAINER_IDS, VAR_IDS
    from play.menus import party_pick, start_menu
    from play.services import TOWNS
    from play.story import next_step
    from play.travel import find
    run = "check-tools"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")

    def flag(number, value: bool = True) -> None:
        number = FLAG_IDS["FLAG_" + number] if isinstance(number, str) else number
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))

    def var(name: str, value: int) -> None:
        g.e.write(g.save1() + g.vars_at + 2 * (VAR_IDS[name] - 0x4000), struct.pack("<H", value))

    def refused(tool: str, expect: str, **arguments) -> str:
        try:
            tools[tool](name=run, **arguments)
        except Exception as error:
            assert expect in str(error), f"{tool} {arguments}: wanted {expect!r}, got:\n{error}"
            return str(error)
        raise AssertionError(f"{tool} {arguments} was not refused with {expect!r}")

    def money(amount: int) -> None:
        g.e.write(g.save1() + g.money_at, struct.pack("<I", amount ^ g.u32(g.save2() + g.key_at)))

    flag("HAS_MATCH_CALL", False)  # no phone calls, wild Pokémon or trainers: nothing stops a walk
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")
    g.e.write(g.save1() + g.flags_at + g.trainer_flags // 8, b"\xff" * 100)
    var("VAR_REPEL_STEP_COUNT", 0x3FFF)
    for town in range(16):  # everywhere visited, to fly there
        flag(FLAG_IDS["FLAG_VISITED_" + TOWNS[town]])

    assert find(g, "TOTEM DEN") == ("tile", "TotemDen", (9, 6), "the TOTEM DEN")  # the game's text names it (TLS-058)

    # The Badges by name (TLS-032), and the quest log's LEGENDS entry said to be one (TLS-052)
    call("state", "Badges 5 (Stone, Knuckle, Dynamo, Heat, Balance), ¥")
    for badge in g.badge_flags[5:]:
        flag(badge)
    for number in (0x41, 0x1BB, 0x1BC, 0x1BD, 0x1BE, 0x1BF, 0x45, FLAG_IDS["FLAG_SYS_GAME_CLEAR"]):  # no legend faced, the League shut
        flag(number, False)
    assert "LEGENDS entry (`keys` \"START\", QUESTS" in next_step(g), next_step(g)
    for badge in g.badge_flags[5:]:
        flag(badge, False)

    # A trainer who walks round a room is met (TLS-033: "beside them, facing them" from across the room, and nothing)
    var("VAR_JAGGED_PASS_STATE", 2)
    flag("HIDE_JAGGED_PASS_MAGMA_GUARD")
    call("go", "You are on MagmaHideout_2F_1R.", to="MagmaHideout_2F_1R", fight=False)
    grunt = g.trainer_flags + TRAINER_IDS["GRUNT_MAGMA_HIDEOUT_5"]
    for wait in (7, 53, 101):  # at different points of their round
        flag(grunt)
        call("go", "You can move. MagmaHideout_2F_1R (19, 19)", to="19,19", fight=False)
        flag(grunt, False)
        g.e.command(f"wait {wait}")
        call("go", "GRUNT_MAGMA_HIDEOUT_5 is beaten.", to="GRUNT_MAGMA_HIDEOUT_5")

    # Names as the game, the replies and the players write them (TLS-046); the rival where the story has them (TLS-034)
    assert find(g, "Captain Stern")[3] == "CaptStern", find(g, "Captain Stern")
    assert find(g, "LAVARIDGE CITY")[1] == {"LavaridgeTown"}, find(g, "LAVARIDGE CITY")
    assert find(g, "WALLY_VR_1")[1] == "VictoryRoad_1F", find(g, "WALLY_VR_1")
    assert find(g, "MAY_EVER_GRANDE")[1] == "EverGrandeCity", find(g, "MAY_EVER_GRANDE")
    assert find(g, "mentor")[1].endswith("_PokemonCenter_1F"), find(g, "mentor")
    reply = refused("go", "Close: MagmaHideout_", to="MagmaHideout_B1F")
    assert "todo" not in reply + tools["go"].__doc__, reply
    var("VAR_ROUTE110_STATE", 0)  # the fight on Route 110 still to come: `go` sailed to May's house
    assert find(g, "MAY")[:3] == ("tile", "Route110", (34, 56)), find(g, "MAY")
    var("VAR_ROUTE110_STATE", 1)
    flag(0x37A)  # Team Aqua has left the Weather Institute: the fight on Route 119 is next
    var("VAR_ROUTE119_STATE", 0)
    assert find(g, "MAY")[:2] == ("tile", "Route119"), find(g, "MAY")
    var("VAR_ROUTE119_STATE", 1)
    refused("go", "MAY waits nowhere now", to="MAY")
    flag(0x37A, False)

    # `buy` away from a counter walks to the town's shop, or names the nearest (TLS-045)
    call("go", "You are on MtChimney.", to="MtChimney")  # out of the cave, to fly (wild Pokémon are back in it)
    call("fly", "You flew to OLDALE", to="Oldale")
    call("go", "You are on OldaleTown_PokemonCenter_1F.", to="OldaleTown_PokemonCenter_1F", fight=False)
    money(20000)
    call("buy", "(Walked to OldaleTown_Mart.)\nThis clerk sells: ", item="?")
    # ...and says why it sells nothing (TLS-031: "Bought 0 TM01 for ¥0")
    call("buy", "Bought 1 TM01 for ¥", item="TM01")
    call("buy", "Nothing bought: you already have TM01 Swift", item="TM01")
    call("buy", "One is all there is to buy", item="TM15", quantity=4)
    money(10)
    call("buy", "Can't buy 1 POTION: it costs ¥200 and you have ¥10.", item="POTION")
    call("go", "You are on OldaleTown.", to="OldaleTown", fight=False)
    call("fly", "You flew to DEWFORD", to="Dewford")
    refused("buy", 'Dewford Town has no shop. The nearest: go(to="', item="POKE_BALL")

    # TLS-068: a trip cut in its clearing of a map said neither where it stood nor that nothing moved; one cut in a room's
    # search says how far the search is
    walking = travel.clear_map, travel.plan, travel.search
    travel.clear_map = lambda *args: travel.TIME_UP

    def spot() -> str:
        me = g.player()
        return f"{g.map_folder()} ({me['x']}, {me['y']})"

    at, g.stalled = spot(), None
    call("go", f"Call `go` again. (Now on {at}.)", to="Route101")
    call("go", f"two calls in a row ran out of time without a step from {at}", to="Route101")
    travel.clear_map = walking[0]
    call("go", "You are on DewfordTown_PokemonCenter_1F.", to="DewfordTown_PokemonCenter_1F", fight=False)

    def cut(game, spot, limit=1500):
        game.unfinished = {"seen": set(range(42)), "folder": game.map_folder(), "start": spot}

    travel.plan, travel.search = lambda *args: None, cut
    g.stalled = None
    call("go", f"(Now on {spot()}; the way through this room is being walked out, 42 places tried so far, and goes on from there.)",
         to="nurse", fight=False)
    travel.plan, travel.search = walking[1:]
    g.pending = g.unfinished = None
    call("go", "You are on DewfordTown.", to="DewfordTown", fight=False)

    # `heal` that cannot get there says why of the Center it chose, not of the last one it tried (TLS-036)
    walk, asked = travel.go, []
    g.status["maps"] = ["PetalburgCity_PokemonCenter_1F", "RustboroCity_PokemonCenter_1F", "SlateportCity_PokemonCenter_1F"]

    def shut(name: str, to: str, fight: bool = True) -> str:
        asked.append(to)
        return f"Something blocks the way to {to}: MAXIE at (1, 1) on MtChimney. Beat them.\nYou can move."

    travel.go = shut
    try:
        reply = tools["heal"](name=run)
    finally:
        travel.go = walk
    assert "blocks the way to Pokemon Center: MAXIE" in reply and len(asked) == 2, (reply, asked)

    # The WAILMER's line does not send players to the hideout (TLS-052)
    flag("TEAM_AQUA_ESCAPED_IN_SUBMARINE", False)
    from play.services import TOWNS
    for town in TOWNS[TOWNS.index("MOSSDEEP_CITY"):] + ["PACIFIDLOG_TOWN"]:  # not to fly past them
        flag(FLAG_IDS["FLAG_VISITED_" + town], False)
    call("fly", "You flew to LILYCOVE", to="Lilycove")
    call("go", "not the hideout first", to="Route124", fight=False)
    call("go", "LilycoveCity (74, 13)", to="LilycoveCity 74,13", fight=False)  # the WAILMER are tiles, not people: `look` marks them (TLS-062)
    call("look", "Shut by the story (X): (76, 12) Team Aqua's WAILMER in the water")

    # `heal` whose Center is shut tries the visited one with the shortest way there and back, not the first by name, and
    # says it flew (TLS-061: from the Weather Institute to Dewford, past Mauville)
    g.status["maps"] = ["MauvilleCity_PokemonCenter_1F", "DewfordTown_PokemonCenter_1F"]

    def first_shut(name: str, to: str, fight: bool = True) -> str:
        return shut(name, to) if to == "Pokemon Center" else walk(name, to, fight)

    travel.go = first_shut
    try:
        call("heal", "in Mauville City. You flew there.")
    finally:
        travel.go = walk

    # TLS-062. A TM over the move that was chosen: that one goes, and no later trip is told of it again
    tm = ITEM_IDS["TM01"]
    can = g.tm_learners(tm)
    number, had = next((n, m["moves"]) for n, m in g.team() if m["name"] in can and len(m["moves"]) == 4)
    call("use_item", "", item="TM01", pokemon=number, forget=3)
    moves = [MOVE_NAMES[move] for move, _ in dict(g.team())[number]["moves"]]
    assert moves == [MOVE_NAMES[had[0][0]], MOVE_NAMES[had[1][0]], "SWIFT", MOVE_NAMES[had[3][0]]] and not g.learned, (moves, g.learned)

    # The naming screen is said to be one, with the way out that keeps the old name (a run typed A's looking for it)
    start_menu(g, 1)
    party_pick(g, 1)
    for _ in range(2):  # SUMMARY, then A on its first page renames
        g.e.command("press A 4 90")
    nick = g.party()[0]["name"]
    call("keys", "The naming screen is up", sequence="A")
    call("keys", "", sequence="B*12 START A")
    assert "Naming" not in g.screen(), (g.screen(), g.tasks())
    assert g.party()[0]["name"] == nick, (nick, g.party()[0]["name"])
    for _ in range(8):  # back out of the summary, the party and the START menu
        if g.screen() == "CB2_Overworld" and not any("StartMenu" in task for task in g.tasks()):
            break
        call("keys", "", sequence="B WAIT")

    # A braille sign is read as braille (GO UP HERE came as "Ôç ぅá ÒÌëÌわ"): its bytes where `braillemessage` puts them
    g.said["gStringVar4"] = b""
    g.e.write(g.at["gStringVar4"], next(code for code, text in BRAILLE.items() if text == "GO UP HERE.") + b"\xff")
    assert g.new_text() == "(In braille) GO UP HERE.", g.said["gStringVar4"]

    # A town's triggers are no floor switches: with no way on, `go` says so where it stands (from Littleroot with two
    # Badges it walked from trigger to trigger for sixty legs, and never took the boat)
    call("go", "You are on MauvilleCity.", to="MauvilleCity", fight=False)
    call("fly", "You flew to LITTLEROOT", to="Littleroot")
    for badge in g.badge_flags[2:]:
        flag(badge, False)
    flag(0xBD, False)  # FLAG_DELIVERED_STEVEN_LETTER: no boat to Slateport
    stood = g.player()
    call("go", "No way to MauvilleCity yet", to="MauvilleCity", fight=False)
    now = g.player()
    assert (now["x"], now["y"]) == (stood["x"], stood["y"]), (stood, now)

    # `state` says the quest log's line whole while a trial is open: where its guardian stands, who has the key (TLS-071)
    for i, badge in enumerate(g.badge_flags):
        flag(badge, i < 7)
    for done in (0x7B, 0x81, FLAG_IDS["FLAG_VISITED_SOOTOPOLIS_CITY"], 0x133, 0x137):  # FLAG_RECEIVED_HM_DIVE, FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN, FLAG_VISITED_SOOTOPOLIS_CITY, FLAG_STEVEN_GUIDES_TO_CAVE_OF_ORIGIN, FLAG_WALLACE_GOES_TO_SKY_PILLAR
        flag(done)
    flag(0x9E, False)  # FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE
    var("VAR_MOSSDEEP_CITY_STATE", 3)
    var("VAR_SKY_PILLAR_STATE", 0)
    var("VAR_SOOTOPOLIS_CITY_STATE", 3)
    kind, g.status["type"] = g.status.get("type"), "ELECTRIC"
    var("VAR_MONOTYPE_TRIALS", 0)
    call("state", "0 of 3. Next: ROTOM, waiting in Route110. It stands by the CYCLING ROAD's north gate, just below MAUVILLE CITY.")
    var("VAR_MONOTYPE_TRIALS", 1)
    g.status["type"] = "ELECTRIC"  # (the books write the save's type back after each call)
    call("state", "1 of 3. Next: EELEKTROSS, waiting in NewMauville_Inside. WATTSON in MAUVILLE CITY has the key to that place.")
    # ...and New Mauville's locked door is said to shut the road, with who has its key (three game hours lost there)
    var("VAR_NEW_MAUVILLE_STATE", 0)
    call("go", "New Mauville's door is locked at (4, 1) on NewMauville_Entrance. WATTSON in Mauville City has the key",
         to="NewMauville_Inside", fight=False)
    g.status["type"] = kind
    call("stop", "Stopped")
    print("ok: badges by name, a walking trainer met, names and the rival, `buy` from anywhere and why not, `heal`'s reason "
          "and its next Center, the WAILMER's line, a TM's forgotten move, the naming screen, a braille sign, a town's triggers, the open trial's whole line")


async def main() -> None:
    check_planner()
    check_reading()
    check_numbers()
    check_interview()
    server = StdioServerParameters(command="uv", args=["run", "--quiet", "agents/mcp/mcp_server.py"],
                                   cwd=REPO, env={"DISPLAY": os.environ.get("DISPLAY", ":0")})
    async with stdio_client(server) as (read, write), ClientSession(read, write) as session:
        await session.initialize()

        async def call(tool: str, expect: str, **arguments) -> str:
            """Call a tool; its text must contain `expect`."""
            result = await session.call_tool(tool, {"name": RUN, **arguments})
            text = " ".join(c.text for c in result.content if c.type == "text")
            assert not result.is_error and expect in text, f"{tool} {arguments}: wanted {expect!r}, got:\n{text}"
            return text

        await call("start", "Started", save=str(REPO / "agents/mcp/saves/route101-bag.sav"))
        await call("press", "frame", buttons="START", times=6, release=30)  # the title screen
        # CONTINUE, press by press until the field is up: a fixed count sometimes had one A over, which opened Birch's bag
        syms = (REPO / "agents/runs" / RUN / "game.syms").read_text()  # (callback2 holds the function's address, Thumb bit set)
        overworld = struct.pack("<I", int(re.search(r"^(\w+) \w CB2_Overworld$", syms, re.M)[1], 16) | 1).hex()
        for _ in range(20):
            if (await call("read_memory", "", where="gMain+4", length=4)).strip() == overworld:
                break
            await call("press", "frame", buttons="A", release=45)
        await call("advance", "You can move. Route101")
        assert "birchs bag" in await call("look", "@")
        await call("interact", "Which type of POKéMON will you train?")     # the text, then the type menu
        await call("keys", "Task_HandleStarterChooseInput", sequence=f"DOWN*{FIRE} A")  # keys reads on to the next thing asked
        await call("keys", "", sequence="A", look=False)
        await call("keys", "", sequence="A", look=False)
        text = await call("advance", "Battle, your turn")
        assert "FIRE" in text and "Foe: ZIGZAGOON Lv2 [NORMAL] HP about 100%" in text, text
        await call("type_chart", "x4", attack="FIRE", defender="GRASS/STEEL")
        for _ in range(8):
            text = await call("battle", "", action="fight 1")
            if "fainted" in text:
                break
        assert "gained" in text and "Yes/No box" in text, text  # the battle ended; Birch asks about a nickname
        await call("keys", "My kid, MAY", sequence="B")
        await call("keys", "", sequence="A")
        await call("advance", "You can move. LittlerootTown_ProfessorBirchsLab")
        text = await call("state", "Badges 0")
        assert "/35" in text, text  # one line a Pokémon: moves as name/type/power/PP
        # before the Pokédex no Mart has Balls, and `state` must not send the player to one
        assert "Poké Balls: none (Oldale's Mart sells them only after the Pokédex" in text, text
        await call("walk_to", "You can move. LittlerootTown (7, 17)", x=6, y=12)  # the mat needs a push: out to the town
        await call("walk_to", "LittlerootTown (10, 0)", x=10, y=0)
        await call("steps", "Route101 (10, 19)", path="U")                         # over the edge of the map
        await call("todo", "Every trainer on Route101 is beaten")
        for _ in range(6):  # a wild Pokémon may walk into the way: run from it and go on
            text = await call("go", "", to="Pokemon Center")
            if "You are on OldaleTown_PokemonCenter_1F" in text:
                break
            if "Battle, your turn" in text:
                await call("battle", "", action="run")
        else:
            raise AssertionError(f"go never got to the Pokémon Center:\n{text}")
        await call("heal", "Healed at the Pokémon Center and saved")
        await call("save", "saved the game")
        await call("go", "You are on OldaleTown_Mart", to="Mart")
        await call("buy", "This clerk sells: ", item="?")
        # the TM list says who can learn, as the shop's screen does; Cyndaquil can learn Swift, not Psybeam
        text = await call("buy", "TM01 Swift ¥1000 (CYNDAQUIL)", item="TM")
        assert "TM15 Psybeam ¥1000 (nobody)" in text, text
        await call("buy", "Nobody in your party can learn TM15 Psybeam.", item="TM15")
        await call("go", "Route101", to="Route 101")
        await call("note", "Noted", text="Check: reached Route 101.")
        for _ in range(3):  # the grass can stay empty for one call: the spawns follow the RNG, which a rebuild moves
            text = await call("train", "Trained: ", move=1, battles=2)              # wild battles in one call (it may end mid-battle, hurt)
            if "Trained: 0" not in text:
                break
        assert "Trained: 0" not in text, text
        await call("sweep", "Party: ")                                              # no trainers here: the tool's empty round
        await call("bug", "Reported", text="Check: a test report.")
        await call("bug", "Reported", text="Check: a test idea.", kind="idea")
        await call("bug", "Reported", text="Check: the bag could be clearer.", kind="ui")
        await call("bug", 'kind is "bug"', text="Check: a wrong kind.", kind="rant")
        await call("bug", "score out of 10", text="Check: fun so far.", kind="review")
        await call("bug", "7 is not allowed", text="7/10. Check: fun so far.", kind="review")
        await call("bug", "Reported", text="8/10. Check: fun so far.", kind="review")
        # The interviewer's question (TLS-074): an empty or unreadable one is nothing, a real one comes with the next
        # reply, once, and its answer goes to interview.md, not bugs.md
        folder = REPO / "agents/runs" / RUN
        for nothing in (b"", b"\xff\xfe\x00"):
            (folder / "ask.txt").write_bytes(nothing)
            assert "NOTE:" not in await call("state", "Route101"), nothing
        (folder / "ask.txt").write_text("Was the last\nfight fair?\n")
        await call("state", "NOTE: someone who has not seen your game asks: Was the last fight fair? Answer now with bug(kind=\"interview\")")
        assert "NOTE:" not in await call("state", "Route101") and not (folder / "ask.txt").exists()
        reports = (folder / "bugs.md").read_text()
        await call("bug", "Reported", text="Check: quite fair.", kind="interview")
        assert (folder / "interview.md").read_text().endswith("] Q: Was the last fight fair? | A: Check: quite fair.\n")
        assert (folder / "bugs.md").read_text() == reports and not (folder / "ask.asked.txt").exists()
        await call("wait", "frame", frames=1900)                                    # past a snapshot (every 1800 frames)
        await call("stop", "Stopped")
        await call("start", "Back at the last snapshot", resume=True)
        await call("state", "Route101 (")
        await call("notes", "reached Route 101")
        await call("stop", "Stopped")
        rows = (REPO / "agents/runs" / RUN / "battles.csv").read_text().splitlines()
        assert len(rows) >= 2 and ",wild,,0,CYNDAQUIL:5,ZIGZAGOON:2," in rows[1] and ",won," in rows[1], rows
        print("ok: planner, look, walk_to, steps, go, heal, save, buy, interact, advance, battle, train, sweep, bug, keys, state, todo, type_chart, note, resume, battles.csv")


def check_muddy_slope() -> None:
    """The storm cave on the east of Route 115 lies above a muddy slope: `go` names the Mach Bike without it, and with
    it rides up and gets off again. Every other storm cave and dark patch is in reach on the maps without a slope."""
    from play.common import ITEM_IDS
    from play.maps import STORMS, area, plan
    area.cache_clear()
    moves = frozenset({"SURF", "CUTTABLE_TREE", "BREAKABLE_ROCK", "DIVE", "WATERFALL"})
    slopes_only = []
    for route, x, y, sea in STORMS:
        spot = (x, y if sea else y + 1)
        there = lambda b, came: b.folder == route and b.beside(came, spot) is not None
        if plan("FortreeCity", (5, 7, 3, False), set(), moves, there) is None:
            slopes_only.append((route, spot))
            assert plan("FortreeCity", (5, 7, 3, False), set(), moves | {"MACH_BIKE"}, there) is not None, (route, spot)
    assert slopes_only == [("Route115", (36, 11))], slopes_only

    run = "check-slope"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")

    def put(at: int, value: int) -> None:
        g.e.write(at, struct.pack("<H", value))

    phone = FLAG_IDS["FLAG_HAS_MATCH_CALL"]  # off, as are wild Pokémon and trainers: nothing but the road stops the walk
    g.e.write(g.save1() + g.flags_at + phone // 8, bytes([g.u8(g.save1() + g.flags_at + phone // 8) & ~(1 << phone % 8)]))
    g.e.write(g.save1() + g.flags_at + g.trainer_flags // 8, b"\xff" * 100)
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")
    put(g.save1() + g.vars_at + 2 * 0x21, 0x3FFF)  # VAR_REPEL_STEP_COUNT: none walk about either
    put(g.save1() + g.vars_at + 2 * 0x37, 4)       # VAR_ABNORMAL_WEATHER_LOCATION: Route 115, east

    def keys(with_bike: bool) -> None:
        kept = [(i, n) for i, n in g.bag()["Key Items"] if i not in (ITEM_IDS["MACH_BIKE"], ITEM_IDS["ACRO_BIKE"])]
        kept += [(ITEM_IDS["MACH_BIKE"], 1)] * with_bike
        key = g.u32(g.save2() + g.key_at) & 0xFFFF
        pocket = b"".join(struct.pack("<2H", i, n ^ key) for i, n in kept)
        pocket += struct.pack("<2H", 0, key) * (g.pockets["Key Items"] - len(kept))
        g.e.write(g.save1() + g.bag_at + 4 * g.pockets["Items"], pocket)

    keys(False)
    call("go", "You are on MtChimney.", to="MtChimney", fight=False)  # outdoors, to fly
    call("fly", "You flew to RUSTBORO", to="Rustboro")
    call("go", "No way to the storm's cave mouth: the road goes up a muddy slope, and only the MACH BIKE", to="storm", fight=False)
    call("go", "You are on Route115.", to="Route115", fight=False)
    call("walk_to", "only the MACH BIKE climbs one", x=28, y=7)
    keys(True)
    call("go", "The storm's cave mouth is right above you.", to="storm", fight=False)
    me = g.player()
    assert (me["x"], me["y"]) == (36, 11) and g.u8(g.at["gPlayerAvatar"]) & 1, (me, "on foot again")
    call("walk_to", "You can move. Route115 (28, 11)", x=28, y=11)  # and down the slope again, on foot
    call("stop", "Stopped")
    print("ok: go rides the Mach Bike up the muddy slope to Route 115's storm cave, and says so without one")


def check_pictures() -> None:
    """A person or Pokémon whose picture a variable chooses is named, not "var 5": the Flying guardian on Mt. Chimney
    (the variables written into memory), and your rival, before Lilycove's Department Store and in a blocked road."""
    from play.walking import blocked_by
    run = "check-pictures"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")

    def flag(number: int, value: bool = True) -> None:
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))

    flag(FLAG_IDS["FLAG_HAS_MATCH_CALL"], False)  # no phone calls, wild Pokémon or trainers: nothing stops a walk
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")
    g.e.write(g.save1() + g.flags_at + g.trainer_flags // 8, b"\xff" * 100)
    # VAR_REPEL_STEP_COUNT, then VAR_MONOTYPE: Flying, whose first guardian waits on Mt. Chimney; no trial done
    for var, value in ((0x4021, 0x3FFF), (0x404E, 3), (0x409B, 0)):
        g.e.write(g.save1() + g.vars_at + 2 * (var - 0x4000), struct.pack("<H", value))
    call("go", "You are on MtChimney.", to="MtChimney", fight=False)
    call("go", "beside SKARMORY, facing them", to="Skarmory", fight=False)  # it looked for a wild one in the grass
    call("look", ") SKARMORY, your type's guardian: go(to=\"guardian\")")  # it read "var 5"
    # Asked from another map, where the variables hold other pictures: who it is comes from the map and the save.
    store = lambda b, came: b.folder == "LilycoveCity_DepartmentStore_1F"
    who = blocked_by(g, {"LilycoveCity": ((24, 15, 3, False), {(27, 7): 17})}, store, None)
    assert who.startswith("your rival MAY at (27, 7) on LilycoveCity."), who  # it read "VAR at (27, 7)"
    from play.story import shows
    assert shows(g, "TerraCave_End", 0) == ("a Pokémon", "a storm's legendary")
    flag(FLAG_IDS["FLAG_VISITED_LILYCOVE_CITY"])  # to fly there
    flag(FLAG_IDS["FLAG_HIDE_LILYCOVE_CITY_RIVAL"], False)
    call("fly", "You flew to LILYCOVE", to="Lilycove")
    call("go", "You can move. LilycoveCity (27, 9)", to="27,9", fight=False)
    call("look", "(27, 7) your rival MAY")  # it read "var 0"
    call("go", "beside your rival MAY, facing them", to="may", fight=False)  # it set out for Route 103's MAY
    call("stop", "Stopped")
    print("ok: a picture chosen at run time is named: a guardian, your rival, in `look`, `go` and a blocked road")


def check_boxes(save: Path) -> None:
    """A choice box is reported as the screen shows it, also where the game writes its own lines: the PC's, the spray's."""
    from play.common import ITEM_IDS
    tools, call, g = continued("check-boxes", save)
    pc = next((x, y) for a in [play_tools.area(g.map_folder())] for y in range(a.height) for x in range(a.width) if a.tile(x, y)[2] == "MB_PC")
    tools["walk_to"](name="check-boxes", x=pc[0], y=pc[1])
    call("interact", "1. SOMEONE’S PC  2. ")  # it read "1. EXIT": the list the box's number names, not the lines the game wrote
    lines = g.choices()
    assert len(lines) == 3 and lines[1].endswith("’s PC") and lines[2] == "LOG OFF", lines
    # A box with text the tool cannot read (here a dot of another colour in its first line) is never given as a list.
    task = next(i for i, name in enumerate(g.functions.get(g.u32(g.at["gTasks"] + i * g.task_size) & ~1, "") for i in range(16))
                if name == "Task_HandleMultichoiceInput" and g.u8(g.at["gTasks"] + i * g.task_size + 4))
    window = g.u8(g.at["gTasks"] + task * g.task_size + 8 + 2 * 6)
    dot = g.u32(g.at["gWindows"] + 12 * window + 8) + 32 * 1 + 4 * 3  # the second tile of its top row
    was = g.e.read(dot, 1)
    g.e.write(dot, b"\x44")
    call("advance", "cannot read in full. Its lines on screen (# unread): # / ")
    assert g.choices() == [], g.choices()
    g.e.write(dot, was)
    call("advance", "answer LOG OFF and use the `pc` tool")
    call("answer", "Storage System opened", choice=1)
    call("keys", "3. LOG OFF", sequence="B")
    call("answer", "You can move", choice=3)
    # A repel wearing off with two kinds in the bag: it read PETALBURG, SLATEPORT, EXIT.
    key = g.u32(g.save2() + g.key_at) & 0xFFFF
    g.e.write(g.save1() + g.bag_at, struct.pack("<4H", ITEM_IDS["REPEL"], 1 ^ key, ITEM_IDS["SUPER_REPEL"], 1 ^ key))
    g.e.write(g.save1() + g.vars_at + 2 * 0x21, struct.pack("<H", 1))  # VAR_REPEL_STEP_COUNT: one step left
    call("steps", "1. Repel  2. Super Repel  3. CANCEL", path="D")
    call("answer", "You can move", choice=3)
    call("stop", "Stopped")
    print("ok: the PC's and the spray's choice boxes are reported as the screen shows them")


def check_switch() -> None:
    """`switch` lets in only who the game will: not the one out, not your other Pokémon's pick, not the fainted, in a
    single battle, against twins and in STEVEN's tag battle, whose party screen stands in another order. On the cable
    car's save. Every move on the field is Splash; a faint is 1 HP and a foe's Sandstorm."""
    from play.common import TRAINER_IDS
    run = "check-switch"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")

    def flag(number: int, value: bool = True) -> None:
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))

    def still(faints: bool = False) -> None:
        """Nothing on the field does anything, but with `faints`: your first Pokémon goes down at the end of the turn."""
        for b in range(g.u8(g.at["gBattlersCount"])):
            at = g.at["gBattleMons"] + b * g.battle_mon_size
            g.e.write(at + g.bm_moves, struct.pack("<4H", *[201 if faints and b == 1 else 150] * 4))  # MOVE_SANDSTORM, MOVE_SPLASH
            g.e.write(at + g.bm_pp, bytes([40] * 4))
        if faints:
            g.e.write(g.at["gBattleMons"] + g.bm_hp, struct.pack("<H", 1))

    def down(*places: int) -> None:
        for place in places:  # HP 0 in the party itself
            g.e.write(g.at["gParties"] + place * 100 + 86, bytes(2))

    def no(expect: str, action: str) -> None:
        try:
            reply = tools["battle"](name=run, action=action)
        except Exception as error:
            assert expect in str(error), f"{action}: wanted {expect!r}, got {error}"
        else:
            raise AssertionError(f"{action}: wanted a refusal with {expect!r}, got:\n{reply}")

    def state(file: str, load: bool = True) -> None:
        g.e.command(f"{'load' if load else 'save'}state {g.e.folder / 'states' / file}")
        g.e.command("wait 10")
        g.fight = False

    flag(FLAG_IDS["FLAG_HAS_MATCH_CALL"], False)  # no phone calls
    state("start.ss", load=False)
    call("go", "You are on Route112", to="Route 112", fight=False)
    meet_wild(tools, g, run)
    uncatchable(g, 150)  # Splash
    no("DRAGONAIR is out already. Can come in: 2. SLIGGOO, 3. NOIBAT", "switch 1")
    call("battle", "What will Sliggoo do?", action="switch 2")

    # "Use next Pokémon?" answered No: a flight, sure or hopeless by the two Speeds. After a failed one the game does not ask
    # again: it goes straight to the choice of who comes in (BattleScript_HandleFaintedMon, data/battle_scripts_1.s; TLS-086)
    for speeds, expect, then in (((100, 1), "You got away safely!", "You can move"), ((1, 999), "get away!", "the game asks who comes in")):
        state("start.ss")
        call("go", "You are on Route112", to="Route 112", fight=False)
        meet_wild(tools, g, run)
        mine = uncatchable(g, 201)
        g.e.write(mine + g.bm_hp, struct.pack("<H", 1))
        for side, speed in enumerate(speeds):
            g.e.write(mine + side * g.battle_mon_size + 6, struct.pack("<H", speed))
        call("battle", "Use next Pokémon?", action="fight 1")
        reply = tools["battle"](name=run, action="run")
        assert expect in reply and then in reply, (speeds, reply)
    call("battle", "Sliggoo!", action="switch 2")

    state("start.ss")  # after a faint, one against one
    call("go", "You are on Route112", to="Route 112", fight=False)
    meet_wild(tools, g, run)
    g.e.write(uncatchable(g, 201) + g.bm_hp, struct.pack("<H", 1))  # MOVE_SANDSTORM takes the last HP
    call("battle", 'Use next Pokémon? battle(action="switch N") sends one in', action="fight 1")  # was "seems to wait" (TLS-041)
    no("That one has fainted. Can come in: 2. SLIGGOO", "switch 1")
    # the send-in line changes with the foe's HP ("Go! X!", "You're in charge, X!"): only the name is expected
    call("battle", "Sliggoo!", action="switch 2")

    state("start.ss")
    g.e.write(g.save1() + g.flags_at + g.trainer_flags // 8, b"\xff" * 100)  # nobody else stops the walk
    flag(g.trainer_flags + TRAINER_IDS["GINA_AND_MIA_1"], False)
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")
    g.e.write(g.save1() + g.vars_at + 2 * 0x21, struct.pack("<H", 0x3FFF))  # VAR_REPEL_STEP_COUNT: none walk about either
    call("go", "You are on Route112", to="Route 112", fight=False)
    call("fly", "You flew to PETALBURG", to="Petalburg")
    call("go", "You are on Route104", to="Route 104", fight=False)
    call("go", "facing them", to="GINA_AND_MIA_1", fight=False)
    call("interact", "Double battle. It is DRAGONAIR's turn")
    state("twins.ss", load=False)
    still()
    no("SLIGGOO is out already. Can come in: 3. NOIBAT, 4. DRAGALGE", "switch 2")  # "Choose a POKéMON" for ever
    call("battle", "It is SLIGGOO's turn", action="switch 3")
    no("NOIBAT is already coming in for your other Pokémon. Can come in: 4. DRAGALGE", "switch 3")
    g.picked = None  # a pick the tool doesn't know of: the game turns it down, and the screen is left
    call("battle", "(Not switched, and your turn is not spent: Noibat has already been selected.)", action="switch 3")
    assert g.screen() == "BattleMainCB2", g.screen()
    call("battle", "Dragalge!", action="switch 4")

    state("twins.ss")
    down(3, 4, 5)
    still(faints=True)
    call("battle", "It is SLIGGOO's turn", action="fight 1")
    call("battle", "Able to fight: 3. NOIBAT Lv36 HP 85/85.", action="fight 1")
    no("SLIGGOO is out already. Can come in: 3. NOIBAT.", "switch 2")
    call("battle", "Noibat!", action="switch 3")

    state("twins.ss")
    down(2, 3, 4, 5)
    still(faints=True)
    call("battle", "It is SLIGGOO's turn", action="fight 1")
    call("battle", "DRAGONAIR fainted and no one is left to send in", action="fight 1")
    no("No one is left to come in", "switch 2")

    state("start.ss")
    g.e.write(g.save1() + g.flags_at + g.trainer_flags // 8, b"\xff" * 100)
    g.e.write(g.at["sWildEncountersDisabled"], b"\x01")
    g.e.write(g.save1() + g.vars_at + 2 * 0x21, struct.pack("<H", 0x3FFF))
    flag(FLAG_IDS["FLAG_VISITED_MOSSDEEP_CITY"])
    flag(FLAG_IDS["FLAG_HIDE_MOSSDEEP_CITY_SPACE_CENTER_2F_STEVEN"], False)
    call("go", "You are on Route112", to="Route 112", fight=False)
    call("fly", "You flew to MOSSDEEP", to="Mossdeep")
    call("go", "You are on MossdeepCity_SpaceCenter_2F", to="MossdeepCity_SpaceCenter_2F", fight=False)
    call("go", "MossdeepCity_SpaceCenter_2F (2, 8)", to="1,8", fight=False)
    call("interact", "rocket fuel")
    call("interact", "A Yes/No box is open.")
    call("answer", "You pick who fights", choice=1)
    g.wait_for("Task_HandleChooseMonInput")
    g.e.command("wait 40")
    for button in ("A", "A", "RIGHT", "A", "A", "DOWN", "LEFT", "A", "A", "START", "A"):  # ENTER three (two columns of cards), then CONFIRM
        g.e.command(f"press {button} 4 40")
    for _ in range(8):
        tools["advance"](name=run)
        if g.in_battle() and "Input" in g.controller(0):
            break
    assert [m["name"] for m in g.party()] == ["DRAGONAIR", "SLIGGOO", "NOIBAT"], g.party()
    state("tag.ss", load=False)
    for number, name in ((2, "Sliggoo"), (3, "Noibat")):  # it picked STEVEN's, then sent in the wrong one
        state("tag.ss")
        still()
        call("battle", f"What will {name} do?", action=f"switch {number}")

    state("tag.ss")
    still(faints=True)
    call("battle", "Able to fight: 2. SLIGGOO Lv35 HP 100/100, 3. NOIBAT Lv36 HP 85/85.", action="fight 1")  # "Able to fight: ."
    call("battle", "Sliggoo!", action="switch 2")

    state("tag.ss")
    down(1, 2)
    still(faints=True)
    call("battle", "You have no Pokémon left to send in: your partner fights on alone.", action="fight 1")
    no("No one is left to come in", "switch 2")
    call("stop", "Stopped")
    print("ok: switch refuses the one out and the fainted, sends in the number asked for in STEVEN's tag battle, says when no one is left")


def check_mega() -> None:
    """The Mega Evolution a player has from the second trial on (TLS-063): the one-time line on what to do with the
    stone, `use_item` giving and taking held items, "fight N mega" and `battle` "auto" Mega Evolving. On the League's
    save, which has the Mega Ring, STEELIXITE in the bag and a STEELIX in the PC; a wild battle on Victory Road."""
    run = "check-mega"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/league.sav")

    def no(expect: str, tool: str, **arguments) -> None:
        try:
            reply = tools[tool](name=run, **arguments)
        except Exception as error:
            assert expect in str(error), f"{tool} {arguments}: wanted {expect!r}, got {error}"
        else:
            raise AssertionError(f"{tool} {arguments}: wanted a refusal with {expect!r}, got:\n{reply}")

    g.status.pop("mega_told", None)  # (said by the advance that `continued` made)
    call("advance", 'nobody holds your STEELIXITE: your STEELIX is in the PC: at a Pokémon Center pc(take_out="STEELIX")')
    reply = tools["advance"](name=run)
    assert "MEGA RING" not in reply, f"said twice:\n{reply}"
    # Said again once the species is in the team (TLS-065: once, and 17 of 50 games never Mega Evolved)
    call("pc", "nobody holds your STEELIXITE: use_item(item=\"STEELIXITE\", pokemon=6) gives it to your STEELIX", take_out="STEELIX", put_in=5)
    reply = tools["advance"](name=run)
    assert "MEGA RING" not in reply, f"said twice:\n{reply}"
    # ...and what a younger one in the team has to become first, or that there is none
    from play.replies import mega_slot, stone_owner
    party, boxed = g.party, g.boxed
    g.party, g.boxed = lambda: [{"name": "TYNAMO", "egg": False, "item": 0}], lambda own: []
    near, give = stone_owner(g, "EELEKTROSSITE")
    assert near == 2 and "TYNAMO at Lv39 into EELEKTRIK, EELEKTRIK with a THUNDER_STONE into EELEKTROSS" in give, (near, give)
    g.party = lambda: []
    assert stone_owner(g, "EELEKTROSSITE") == (4, "it is for EELEKTROSS, and you have none, in the team or the PC")
    g.party, g.boxed = party, boxed
    assert "no Pokémon of yours holds its Mega Stone" in mega_slot(g), mega_slot(g)
    no("STEELIXITE only works on STEELIX: DUGTRIO can't use it", "use_item", item="STEELIXITE", pokemon=1)
    call("use_item", "STEELIX now holds SOFT_SAND.", item="SOFT_SAND", pokemon=6, hold=True)
    no('already holds SOFT_SAND: use_item(item="take", pokemon=6)', "use_item", item="STEELIXITE", pokemon=6)
    call("use_item", "Took SOFT_SAND back from STEELIX", item="take", pokemon=6)
    no("STEELIX holds nothing.", "use_item", item="take", pokemon=6)
    call("use_item", "STEELIX now holds STEELIXITE.", item="STEELIXITE", pokemon=6)  # a Mega Stone needs no hold=True
    assert ITEM_NAMES[g.party()[5]["item"]] == "STEELIXITE", g.party()[5]
    # At a boss: who holds the Mega and in which slot, beside them and as their fight starts (TLS-065)
    hall = g.e.folder / "states" / "hall.ss"
    g.e.command(f"savestate {hall}")
    call("go", "You are on EverGrandeCity_SidneysRoom", to="SIDNEY", fight=False)
    call("go", "(Mega: your STEELIX in slot 6 holds its Mega Stone; `auto` does not send it out for that: lead(pokemon=6)",
         to="SIDNEY", fight=False)
    reply = tools["interact"](name=run)
    for _ in range(5):
        if g.in_battle():
            break
        reply = tools["advance"](name=run)
    assert g.in_battle() and '(Mega: your STEELIX in slot 6 holds its Mega Stone; battle(action="switch 6") sends it in' in reply, reply
    reply = tools["advance"](name=run)
    assert "(Mega:" not in reply, f"said twice:\n{reply}"
    g.e.command(f"loadstate {hall}")
    g.e.command("wait 10")
    g.fight, g.battle = False, None
    call("lead", "Order now: 1. STEELIX", pokemon=6)
    call("go", "You are on VictoryRoad_1F", to="Victory Road", fight=False)
    meet_wild(tools, g, run)

    def rig(hp: int) -> None:
        """A foe that only Splashes, with `hp` HP, and a Defense that lets no three hits take 999 (TLS-073: whichever
        wild Pokémon was met, `repeat=3` gets its three turns)."""
        uncatchable(g, 150)
        foe = g.at["gBattleMons"] + g.battle_mon_size
        g.e.write(foe + 4, struct.pack("<H", 999))  # its Defense
        for field in (g.bm_hp, g.bm_max_hp):
            g.e.write(foe + field, struct.pack("<H", hp))

    rig(999)
    start = g.e.folder / "states" / "mega.ss"
    g.e.command(f"savestate {start}")

    def again(hp: int = 999) -> None:
        g.e.command(f"loadstate {start}")
        g.e.command("wait 10")
        g.fight, g.battle = False, None
        tools["advance"](name=run)
        rig(hp)

    again()
    call("state", "(can Mega Evolve: fight N mega)")
    reply = tools["battle"](name=run, action="fight 3 mega")
    assert "Steelix has Mega Evolved into Mega Steelix!" in reply and "Yours: STEELIX_MEGA" in reply and "can Mega" not in reply, reply
    assert g.battler(0)["name"] == "STEELIX_MEGA", g.battler(0)
    no("has Mega Evolved in this battle already", "battle", action="fight 3 mega")
    again()  # `repeat` goes on after the Mega Evolution: it is the same Pokémon
    pp = g.battler(0)["moves"][2][1]
    call("battle", "Mega Evolved", action="fight 3 mega", repeat=3)
    assert g.battler(0)["moves"][2][1] == pp - 3, (pp, g.battler(0)["moves"])
    again(hp=1)
    call("battle", "Steelix has Mega Evolved into Mega Steelix!", action="auto")

    # Two fights in one reply, as a trip's: your Mega Evolutions are one counted line, not one under the other (TLS-066)
    from play.battles import auto_battle
    from play.replies import with_news
    told: list[str] = []
    for _ in range(2):
        again(hp=1)  # (its `advance` drains the news)
        auto_battle(run, g)
        told, g.news = told + g.news, []
    g.news = told
    reply = with_news(g, None, "Two fights.")
    assert "Steelix Mega Evolved in 2 of these fights." in reply and "has Mega Evolved" not in reply, (told, reply)
    call("stop", "Stopped")
    print("ok: held items are given and taken, the stone's line is said again when its species comes, a boss's holder is "
          "named, `fight N mega` and `auto` Mega Evolve, two fights' Mega lines are one")


def check_replies() -> None:
    """What a reply says when the game is not waiting on the player, or on a plain screen (TLS-038, 041, 048 to 051),
    on the cable car's save. The scripted scene is written into a link buffer nothing else uses."""
    from play.common import CHARS
    from play.replies import report
    from play.story import next_step
    run = "check-replies"
    tools, call, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")

    def scene(script: bytes, text: str = "") -> None:
        """Start a field script; `{text}` in it stands for the address of a message."""
        at = g.at["gBlockRecvBuffer"]
        codes = {char: code for code, char in reversed(list(CHARS.items()))}
        g.e.write(at + 64, bytes(codes[char] for char in text) + b"\xff")
        g.e.write(at, script.replace(b"{text}", struct.pack("<I", at + 64)))
        context = g.at["sGlobalScriptContext"]
        g.e.write(context + 8, struct.pack("<I", at))  # scriptPtr
        g.e.write(context + 1, b"\x01")  # SCRIPT_MODE_BYTECODE
        g.e.write(g.at["sGlobalScriptContextStatus"], b"\x00")
        g.e.write(g.at["sLockFieldControls"], b"\x01")

    # TLS-041: a scene that says nothing for 25 seconds is played on, not "the game seems to wait for you".
    scene(bytes([0x69, 0x28]) + struct.pack("<H", 1500) + bytes([0x6B, 0x02]))  # lockall, delay, releaseall, end
    call("advance", "You can move")
    # TLS-050: what is said after a fight the automatic battler ends is in the reply.
    scene(bytes([0x69, 0xB6]) + struct.pack("<HBHHBH", 263, 2, 0, 0, 0, 0)  # setwildbattle: a Lv2 Zigzagoon
          + bytes([0xB7, 0x0F, 0]) + b"{text}" + bytes([0x09, 4, 0x6B, 0x02]),  # dowildbattle, msgbox
          "THE SCENE GOES ON AFTER THE FIGHT.")
    call("advance", "What will")
    call("battle", '"THE SCENE GOES ON AFTER THE FIGHT."', action="auto")

    # TLS-048: MainCB2 is the title screen too, and the party screen's own line is not part of a flight.
    assert "move screen" not in report(g, "screen: MainCB2", [])
    # TLS-038: a far place is flown to first; a call whose time is up says so, and the next one goes on.
    call("go", "You are on Route112", to="Route 112", fight=False)
    from play.common import FLAG_IDS
    number = FLAG_IDS["FLAG_HAS_MATCH_CALL"]  # no phone calls on the way
    g.e.write(g.save1() + g.flags_at + number // 8, bytes([g.u8(g.save1() + g.flags_at + number // 8) & ~(1 << number % 8)]))
    from play import travel  # TLS-055 and 070: an explorer's `go` flies only where the walk would meet no trainer
    from play.common import TRAINER_IDS
    trainers = g.save1() + g.flags_at + g.trainer_flags // 8

    def beaten(trainer: str, value: bool) -> None:
        number = g.trainer_flags + TRAINER_IDS[trainer]
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))

    g.e.write(trainers, bytes(100))
    assert travel.far_town(g, {"PetalburgCity_Gym"}), "a flyer flies to Petalburg from Route 112"
    os.environ["PLAY_TRAVEL"] = "explorer"
    assert travel.far_town(g, {"PetalburgCity_Gym"}) == "", "an explorer walks while there are trainers on the way"
    g.e.write(trainers, b"\xff" * 100)
    assert travel.far_town(g, {"PetalburgCity_Gym"}), "an explorer flies with every trainer beaten"
    beaten("TIANA", False)  # on Route 102, which the walk from Mauville to Petalburg crosses and the flight passes over
    assert travel.far_town(g, {"PetalburgCity_Gym"}) == "", "one trainer left on the way, and it walks"
    beaten("TIANA", True)
    seconds, play_tools.CALL_SECONDS = play_tools.CALL_SECONDS, 0
    call("go", "Still on the way to NORMAN: this call's time is up. Call `go` again.", to="NORMAN", fight=False)
    play_tools.CALL_SECONDS = seconds
    reply = tools["go"](name=run, to="NORMAN", fight=False)
    assert "(Flew to PETALBURG CITY: it leaves no trainer you have not beaten behind.)" in reply and "facing them" in reply, reply
    assert "Do what with" not in reply, reply
    del os.environ["PLAY_TRAVEL"]

    # TLS-062: a turn's lines are not cut to six (the foe's move and "badly poisoned" fell off), and what the CONTINUE
    # screen leaves in the text's buffer is no line (it stopped the first walk)
    turn = ["The wild Drakloak used Tackle!", "It doesn’t affect Houndstone…", "Houndstone used Play Rough!", "It’s super effective!",
            "The wild Drakloak fainted!", "Houndstone gained 1307 Exp. Points!", "The rest of your team gained Exp. Points!",
            "Houndstone grew to Lv. 47!"]
    assert all(f'"{line}"' in report(g, "free", turn) for line in turn), report(g, "free", turn)
    talk = [f"A box of talk, number {i}." for i in range(8)]
    assert talk[1] not in report(g, "free", talk) and talk[2] in report(g, "free", talk), report(g, "free", talk)
    codes = {char: code for code, char in reversed(list(CHARS.items()))}
    g.said["gStringVar4"] = b""
    g.e.write(g.at["gStringVar4"], bytes(codes[char] for char in "BADGES") + b"\xff")
    assert g.new_text() is None, "the CONTINUE screen's label read as a line"

    # TLS-051: the battle report says what holds yours in.
    call("go", "You are on PetalburgCity", to="Petalburg", fight=False)
    call("go", "You are on Route102", to="Route 102", fight=False)
    meet_wild(tools, g, run)
    mine = uncatchable(g, 328)  # MOVE_SAND_TOMB
    foe = g.at["gBattleMons"] + g.battle_mon_size
    g.e.write(foe + 2, struct.pack("<H", 1))  # its Attack
    for field in (g.bm_hp, g.bm_max_hp):  # HP no hit takes away: a fight won here never got to the trap (TLS-073)
        g.e.write(foe + field, struct.pack("<H", 999))
    for _ in range(8):  # it can miss
        reply = tools["battle"](name=run, action="fight 1")
        if "trapped (Sand Tomb)" in reply:
            break
        g.e.write(mine + g.bm_hp, struct.pack("<H", g.battler(0)["max_hp"]))
        g.e.write(foe + g.bm_hp, struct.pack("<H", g.battler(1)["max_hp"]))
    assert "trapped (Sand Tomb)" in reply, reply
    call("battle", "trapped (Sand Tomb)", action="switch 2")

    # TLS-049: nothing plays on inside `heal`'s refusal in the League, and the beaten Champion is not named as next.
    g.map_folder = lambda: "EverGrandeCity_ChampionsRoom"
    g.e.write(g.at["sLockFieldControls"], b"\x01")
    call("heal", "a scene or a battle is running")
    for number in [*g.badge_flags, *range(0x4FB, 0x4FF), g.trainer_flags + TRAINER_IDS["WALLACE"]]:
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) | 1 << number % 8]))
    assert "WALLACE is beaten" in next_step(g), next_step(g)
    del g.map_folder
    call("stop", "Stopped")

    # TLS-050: a grunt a story script fights is not the name of the one you talk to.
    museum, pass_ = play_tools.area("SlateportCity_OceanicMuseum_2F").trainers, play_tools.area("JaggedPass").trainers
    assert not any("CaptStern" in label for label in museum), museum
    assert "GRUNT_JAGGED_PASS" in pass_.values(), pass_
    print("ok: scenes play on, their lines are kept, far trips fly first and hand back in time, and replies name no screen, "
          "trainer or fight that is not there")


def check_run_over() -> None:
    """What the tools say when a run is over (TLS-244), on the cable car's save with Badges and the game-clear flag written
    into memory: a game that its job ended at a Badge is asked for a review of the part it played, with how far that was; one
    that reached the Hall of Fame, by the flag or the room, for one of the whole game, in the same bytes as before."""
    from play import books
    run = "check-run-over"
    tools, _, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")

    def over(asked: str) -> str:
        return (f"\n\nRUN OVER: the run has reached its goal. First your review of {asked}, bug(kind=\"review\"): your score out of 10 "
                "written like 8/10 (7 is not allowed), the best and the worst of it, and whether your team felt powerful against strong "
                "bosses. Then a last note with `note`, and end with your summary.")

    whole, every = over("the whole game"), len(g.badge_flags)

    def part(badges: int) -> str:
        return over(f"the part of the game you played (Badges: {badges} of {every})")

    def game_at(badges: int, cleared: bool = False) -> None:
        """A game still being played, with this many Badges, the Hall of Fame reached or not."""
        for number, value in [(flag, i < badges) for i, flag in enumerate(g.badge_flags)] + [(g.clear_flag, cleared)]:
            at = g.save1() + g.flags_at + number // 8
            g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))
        g.status.update(state="playing", badges=badges, progress_at=g.playtime())  # (not stuck, and no Badge just won)
        g.warning = ""

    kept = books.UNTIL_BADGES
    try:
        # `job`: the Badge the players' job names (PLAY_UNTIL_BADGES), one past the last when it names none
        books.UNTIL_BADGES = 3
        for badges in (3, 4):  # through the tool a player calls
            game_at(badges)
            reply = tools["state"](name=run)
            assert reply.endswith(part(badges)) and "whole game" not in reply, reply
        game_at(3, cleared=True)
        reply = tools["state"](name=run)
        assert reply.endswith(whole), reply
        game_at(2)
        assert g.poll() == "" and g.status["state"] == "playing", g.status["state"]
        for job, badges, cleared, said in ((1, 1, False, part(1)), (every, every, False, part(every)), (every, every, True, whole),
                                          (every + 1, every, True, whole)):
            books.UNTIL_BADGES = job
            game_at(badges, cleared)
            reply = g.poll()
            assert reply == said, (job, badges, cleared, reply)
        game_at(every)  # no Badge named: all Badges end nothing
        assert g.poll() == "" and g.status["state"] == "playing", g.status["state"]
        books.UNTIL_BADGES, g.map_folder = 3, lambda: "EverGrandeCity_HallOfFame"  # its room, whatever the flag says
        game_at(3)
        reply = g.poll()
        assert reply == whole, reply
        del g.map_folder
        game_at(3)
        g.status.update(state="stuck", why="a reason")
        reply = g.poll()
        assert reply == "\n\nRUN OVER: this run is recorded as stuck (a reason). Write a last note with `note`, and end with your summary.", reply
    finally:
        books.UNTIL_BADGES = kept
    tools["stop"](name=run)
    print("ok: a run ended at its job's Badge is asked about the part it played, one that reached the Hall of Fame about the whole game")


def check_title() -> None:
    """Where no game is loaded, `state` says so and gives no number of one (TLS-259: after the credits a player read
    "Badges 0, ¥0" and the story's first step, and took its save for lost). On the cable car's save, by the game's soft
    reset, which the credits end in too: just after it, when memory holds no save, and at the title screen; continued,
    `state` reads the game again."""
    run = "check-title"
    tools, _, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")
    before = tools["state"](name=run).split("\n")[0]
    assert "Badges 5" in before, before

    def unloaded(where: str) -> None:
        reply = tools["state"](name=run)
        assert reply.startswith("No game is loaded yet") and not any(word in reply for word in ("Badges", "¥", "Next:")), f"{where}:\n{reply}"

    tools["press"](name=run, buttons="A+B+START+SELECT", hold=8, release=60)
    unloaded("just after the reset")
    for _ in range(20):
        if "Task_TitleScreenPhase3" in g.tasks():
            break
        tools["press"](name=run, buttons="START", release=30)
    assert "Task_TitleScreenPhase3" in g.tasks(), g.tasks()
    unloaded("at the title screen")
    for _ in range(20):
        if g.screen() == "CB2_Overworld":
            break
        tools["press"](name=run, buttons="A", release=45)
    tools["advance"](name=run)
    reply = tools["state"](name=run)
    assert reply.split("\n")[0] == before and "\nNext: " in reply, reply
    tools["stop"](name=run)
    print("ok: at the title screen and after a reset `state` says that no game is loaded, and reads it again once continued")


def check_badge_note() -> None:
    """The note after a Badge asks one of the owner's three questions in turn (TLS-263), and `bug` takes the team's word; on
    the cable car's save, with the Badges written into memory."""
    from play import books
    run = "check-badge-note"
    tools, _, g = continued(run, REPO / "agents/mcp/saves/cable-car.sav")
    questions = {"story": "Tell the story so far in two sentences: what has happened, and why you are going where you are going.",
                 "text": "Quote the line of text that was hardest to understand, and say what you took it to mean. If every line was clear, say so.",
                 "maps": "Name the one place you remember best or got lost in, and say why."}
    kept, asked = (books.UNTIL_BADGES, books.ASK_HINTS), []
    try:
        books.UNTIL_BADGES, books.ASK_HINTS = len(g.badge_flags) + 1, True  # a player's job; typed here, no note would be given
        for badges in (1, 2, 3):
            for i, badge in enumerate(g.badge_flags):
                at, bit = g.save1() + g.flags_at + badge // 8, badge % 8
                g.e.write(at, bytes([g.u8(at) & ~(1 << bit) | (i < badges) << bit]))
            g.status.update(state="playing", badges=badges - 1, progress_at=g.playtime())
            note = g.poll()
            named = [team for team, question in questions.items() if f'bug(kind="review", team="{team}"), no score needed: {question}' in note]
            assert f"NOTE: Badge {badges} is yours." in note and 'bug(kind="ui")' in note and len(named) == 1, note
            assert sum(question in note for question in questions.values()) == 1, note
            asked += named
    finally:
        books.UNTIL_BADGES, books.ASK_HINTS = kept
    assert sorted(asked) == sorted(questions), asked

    def report(expect: str, **arguments) -> None:
        reply = tools["bug"](name=run, **arguments)
        assert expect in reply, f"{arguments}: wanted {expect!r}, got: {reply}"

    bugs = g.e.folder / "bugs.md"
    bugs.unlink(missing_ok=True)
    report("score out of 10", text="Check: no score.", kind="review")
    report("team is one of ", text="Check: an unknown team.", kind="review", team="tools")
    report("7 is not allowed", text="7/10. Check: a score in a team's answer.", kind="review", team="story")
    assert not bugs.exists(), bugs.read_text()
    report("Reported", text="8/10. Check: the Badge's review.", kind="review")
    for team in asked:
        report("Reported", text=f"Check: the answer for {team}.", kind="review", team=team)
    report("Reported", text="9/10. Check: the last review.", kind="review")  # the team's answers do not count against it
    report("Already reported twice", text="9/10. Check: a third review.", kind="review")
    lines = bugs.read_text().splitlines()
    assert len(lines) == 5 and lines[0].endswith("] (review) 8/10. Check: the Badge's review."), lines
    assert all(line.endswith(f"] (review) [{team}] Check: the answer for {team}.") for team, line in zip(asked, lines[1:4])), lines
    tools["stop"](name=run)
    print("ok: three Badges ask the three questions, and a report is filed with and without a team")


def check_badge_table() -> None:
    """The tools take each Badge's flag from the built game's table gBadgeFlags, never by counting on from the first
    (TLS-313). On a copy of the built game whose table's fifth row points at a flag nothing sets, with that flag set and
    Norman's own clear: the fifth Badge counts, Winona's Gym is next and Surf works. Then a made-up ninth Badge, a
    stand-in table over the same game: the count, the first missing one and Surf's Badge follow it. On the cable car's
    save."""
    import mcp_server as gba
    run, save = "check-badge-table", REPO / "agents/mcp/saves/cable-car.sav"
    tools, _, g = continued(run, save)
    fifth = g.e.symbols["gBadgeFlags"] - gba.ROM_START + 2 * BADGE_PLACE["BALANCE"]
    folder = g.e.folder
    tools["stop"](name=run)
    spare, ninth = FLAG_IDS["FLAG_BADGE14_GET"], FLAG_IDS["FLAG_BADGE13_GET"]  # no Gym gives them and nothing sets them
    rom = bytearray((folder / "game.gba").read_bytes())
    struct.pack_into("<H", rom, fifth, spare)
    (folder / "game.gba").write_bytes(rom)
    for snapshot in (folder / "states").glob("auto.ss*"):  # to the title, for CONTINUE
        snapshot.unlink()
    tools, _, g = continued(run, save, resume=True)

    def flag(number: int, value: bool = True) -> None:
        at = g.save1() + g.flags_at + number // 8
        g.e.write(at, bytes([g.u8(at) & ~(1 << number % 8) | value << number % 8]))

    flag(FLAG_IDS["FLAG_BADGE05_GET"], False)  # Norman's own
    flag(spare)
    for name in ("HIDE_ROUTE_119_TEAM_AQUA", "VISITED_FORTREE_CITY", "RECEIVED_DEVON_SCOPE", "KECLEON_FLED_FORTREE"):
        flag(FLAG_IDS["FLAG_" + name])  # what stands before WINONA in the story
    g.e.write(g.save1() + g.vars_at + 2 * 0xA1, bytes(2))  # VAR_MONOTYPE_GYM_TIPS: no advice heard
    reply = tools["state"](name=run)
    for said in ("Badges 5 (Stone, Knuckle, Dynamo, Heat, Balance), ¥", "Next: Earn your sixth BADGE. WINONA’s GYM is in FORTREE CITY.",
                 "inside Fortree City's Pokémon Center"):
        assert said in reply, f"wanted {said!r}:\n{reply}"
    assert "SURF" in g.can(), g.can()
    flag(spare, False)
    assert g.badges() == 4 and "SURF" not in g.can(), (g.badges(), g.can())

    surf = FIELD_BADGE["SURF"]
    g.badge_flags = g.badge_flags[:surf] + (ninth,) + g.badge_flags[surf:]  # nine rows: the new Badge is the one Surf asks for
    for number in g.badge_flags:
        flag(number, number != ninth)
    assert (g.badges(), g.first_missing()) == (8, surf) and "SURF" not in g.can(), (g.badges(), g.first_missing(), g.can())
    flag(ninth)
    assert (g.badges(), g.first_missing()) == (9, 9) and "SURF" in g.can(), (g.badges(), g.first_missing(), g.can())
    reply = tools["state"](name=run)
    assert "Badges 9 (Stone, " in reply, reply
    tools["stop"](name=run)
    print("ok: each Badge's flag comes from the built game's table: a moved row and a ninth Badge are counted, and the next Gym follows")


def on_save(check) -> None:
    """A check that plays on from the save made at Oldale's Center by main(): on a copy, as `start` empties its folder."""
    with tempfile.TemporaryDirectory() as folder:
        check(Path(shutil.copy(REPO / "agents/runs" / RUN / "game.sav", folder)))


PARTS = {  # in the order they run
    "main": lambda: asyncio.run(main()), "check_bag": lambda: on_save(check_bag), "check_cable_car": check_cable_car,
    "check_hideout": check_hideout, "check_settled": check_settled, "check_boxes": lambda: on_save(check_boxes),
    "check_faint": check_faint, "check_weaken": check_weaken, "check_next_battle": check_next_battle, "check_wanted": check_wanted,
    "check_lost": lambda: on_save(check_lost), "check_whiteout": check_whiteout, "check_battle_start": check_battle_start,
    "check_unreadable": check_unreadable, "check_blocked": check_blocked, "check_told": check_told,
    "check_long_text": check_long_text, "check_centers": check_centers, "check_arrows": check_arrows, "check_rematch": check_rematch,
    "check_faults": check_faults, "check_muddy_slope": check_muddy_slope, "check_pictures": check_pictures,
    "check_switch": check_switch, "check_routes": check_routes, "check_rooms": check_rooms, "check_tools": check_tools,
    "check_replies": check_replies, "check_mega": check_mega, "check_run_over": check_run_over, "check_title": check_title,
    "check_badge_note": check_badge_note, "check_badge_table": check_badge_table}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", type=lambda text: text.split(","), metavar="NAME,NAME",
                        help=f"these parts and no others, one named twice runs twice: {', '.join(PARTS)}")
    only = parser.parse_args().only
    if unknown := [name for name in only or [] if name not in PARTS]:
        parser.error(f"no part named {', '.join(unknown)}; there are {', '.join(PARTS)}")
    for name in only or PARTS:
        PARTS[name]()
