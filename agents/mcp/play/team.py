"""Changing who is in the team and what they have: the tools `pc`, `lead` and `use_item` (which also gives and takes
held items), and the exchange aide's picks (send).
Needs common, maps, menus, walking, battles (learn), replies and Game."""

import re
import struct

from .common import ITEM_IDS, ITEM_NAMES, MEGA_STONES, decode, source, squash
from .maps import area
from .game import Game, game
from .replies import report
from .menus import bag_goto, bag_pick, item_id, party_cursor, party_item, party_pick, pc_cursor, start_menu
from .walking import back_to_the_map, free, ready, walk_xy
from .battles import learn

gba = None  # mcp_server, set by play_tools.register()


PC_OPTIONS = re.findall(r"OPTION_\w+", re.search(r"OW_PC_MOVE_ORDER >= GEN_7\n(.*?)#endif" if "OW_PC_MOVE_ORDER            GEN_LATEST" in source("include/config/overworld.h")
                                                  else r"OW_PC_MOVE_ORDER <= GEN_3\n(.*?)#elif", source("src/pokemon_storage_system.c"), re.S)[1])


def pc(name: str, take_out: str = "", put_in: int = 0) -> str:
    """The PC in a Pokémon Center, where catches and trades go when your team is full. Alone it lists what is in
    there. take_out: a Pokémon of your type to bring into the team, by name; put_in: the party number of the one that
    makes room for it. Both at once swap them. Works in any Pokémon Center (`go` there first)."""
    g = game(name)
    if not ready(g):
        return report(g, *g.advance())
    contents = lambda: ("In the PC, of your type: " + (", ".join(n for _, _, n in g.boxed(True)) or "none") +
                        ". Others: " + (", ".join(n for _, _, n in g.boxed(False)) or "none") + ".")
    if not take_out and not put_in:
        return contents() + g.poll()
    a, team = area(g.map_folder()), g.party()
    spot = next(((x, y) for y in range(a.height) for x in range(a.width) if a.tile(x, y)[2] == "MB_PC"), None)
    if spot is None:
        raise gba.ToolError('There is no PC here. go(to="Pokemon Center") first.')
    if take_out and squash(take_out) not in [squash(n) for _, _, n in g.boxed(True)]:
        raise gba.ToolError(f"No {take_out} of your type in there. " + contents())
    if put_in and (not 1 <= put_in <= len(team) or len(team) == 1):
        raise gba.ToolError(f"Give a party number from 1 to {len(team)}, and keep at least one Pokémon.")
    if take_out and not put_in and len(team) == 6:
        raise gba.ToolError("Your team is full: put_in names the one that makes room.")
    walk_xy(g, *spot)
    for _ in range(12):  # "booted up the PC", which PC (the first), "storage system opened"
        if "Task_PCMainMenu" in g.tasks():
            break
        g.e.command("press A 4 40")
    for option, wanted in ((PC_OPTIONS.index("OPTION_DEPOSIT"), put_in), (PC_OPTIONS.index("OPTION_WITHDRAW"), take_out)):
        if not wanted or not g.wait_for("Task_PCMainMenu", 240):
            continue
        g.e.command("wait 20")
        for _ in range(8):  # (its list starts on the last one used, and is a menu.c menu)
            at = struct.unpack("b", g.e.read(g.at["sMenu"] + 2, 1))[0]
            if at == option:
                break
            g.e.command("press DOWN 3 9" if at < option else "press UP 3 9")
        g.e.command("press A 4 150")
        g.snap("screen:pc-" + ("deposit" if option == PC_OPTIONS.index("OPTION_DEPOSIT") else "withdraw"), "The PC's boxes")
        if wanted == put_in:
            for _ in range(8):  # the cursor starts in the party: place 0 on the left, the others below one another
                if g.u8(g.at["sCursorArea"]) == 1 and g.u8(g.at["sCursorPosition"]) == put_in - 1:
                    break
                g.e.command("press DOWN 3 14")
            g.e.command("press A 4 40")   # STORE
            g.e.command("press A 4 60")   # in which box?
            g.e.command("press A 4 120")
        else:
            box, place, _ = next(m for m in g.boxed(True) if squash(m[2]) == squash(take_out))
            if pc_cursor(g, box, place):
                g.e.command("press A 4 40")   # WITHDRAW
                g.e.command("press A 4 120")
        g.e.command("press B 4 40")  # "Continue BOX operations?" No
        g.e.command("press B 4 150")
    back_to_the_map(g)
    now = g.party()
    return (("Done. " if [m["id"] for m in now] != [m["id"] for m in team] else "Nothing changed: work the PC with `interact` and `keys`. ") +
            "Team: " + ", ".join(f"{i}. {m['name']} Lv{m['level']}" for i, m in enumerate(now, 1)) + ". " + contents() + "\n" + report(g, *g.advance()))


def send(g: Game, choice: int) -> str:
    """In the PC opened by the exchange aide: walk the cursor to the Pokémon `report` listed as `choice` and pick it."""
    mons = g.to_send()
    if not 1 <= choice <= len(mons):
        raise gba.ToolError(f"Give a number from 1 to {len(mons)}.")
    box, place, name = mons[choice - 1]
    picked = g.u8(g.at["sExchangeCount"])
    if not pc_cursor(g, box, place):
        return f"The cursor didn't reach {name}. Pick with `keys`.\n" + report(g, *g.advance())
    g.e.command("press A 4 40")  # its little menu, SELECT on top
    g.e.command("press A 4 40")
    if picked < 2:
        g.e.command("press A 4 30")  # past "1 of 3 picked"
    return f"Picked {name}.\n" + report(g, *g.advance())


def lead(name: str, pokemon: int) -> str:
    """Put party Pokémon `pokemon` (numbered as `state` lists them) first: it goes out first in a battle,
    and `train` trains it. START > POKéMON > SWITCH, in one call. Not during a battle."""
    g = game(name)
    if g.in_battle() or not ready(g):
        raise gba.ToolError("Not now: finish the battle or the text first.")
    before = [(m["name"], m["level"], m["hp"]) for m in g.party()]
    if not 2 <= pokemon <= len(before):
        raise gba.ToolError(f"Give a party number from 2 to {len(before)}.")
    if not start_menu(g, 1) or not party_pick(g, pokemon):
        raise gba.ToolError("The party screen didn't open. " + report(g, *g.advance()))
    g.e.command("press UP 3 9")  # the little menu ends SWITCH, ITEM, CANCEL, and UP from the top wraps to the end
    g.e.command("press UP 3 9")
    g.e.command("press UP 3 9")
    g.e.command("press A 4 20")
    party_cursor(g, 0, second=True)
    g.e.command("press A 4 90")
    ready(g)
    after = [(m["name"], m["level"], m["hp"]) for m in g.party()]
    if after[0] != before[pokemon - 1]:
        return "The switch didn't go through. Order now: " + ", ".join(f"{i}. {m[0]} Lv{m[1]}" for i, m in enumerate(after, 1)) + ". Try `keys`."
    return "Order now: " + ", ".join(f"{i}. {m[0]} Lv{m[1]}" for i, m in enumerate(after, 1)) + "."


def take_item(g: Game, pokemon: int) -> str:
    """The held item of party Pokémon `pokemon` back into the bag."""
    mon = g.party()[pokemon - 1]
    held = ITEM_NAMES.get(mon["item"], str(mon["item"]))
    if not mon["item"]:
        raise gba.ToolError(f"{mon['name']} holds nothing.")
    if held.endswith("_MAIL"):
        raise gba.ToolError(f"{mon['name']} holds mail, which this tool does not take: work the party screen with `keys`.")
    if not party_item(g, pokemon, 1):
        return "The item menu didn't open. Work it with `keys`; B goes back.\n" + report(g, *g.advance())
    g.e.command("wait 30")
    said = decode(g.e.read(g.at["gStringVar4"], 200))
    back_to_the_map(g)
    done = not g.party()[pokemon - 1]["item"]
    return (f"Took {held} back from {mon['name']}: it is in your bag." if done else f"{mon['name']} still holds {held}. The game said: {said}") + "\n" + report(g, *g.advance())


def give_item(g: Game, which: int, pokemon: int) -> str:
    """Item `which` from the bag to party Pokémon `pokemon` to hold, or why that can't be."""
    mon, item = g.party()[pokemon - 1], ITEM_NAMES.get(which, str(which))
    pocket = next(name for name, items in g.bag().items() if any(i == which for i, _ in items))
    if pocket in ("Key Items", "TMs") or item.endswith("_MAIL"):
        raise gba.ToolError(f"{item} is not something a Pokémon can be given to hold with this tool.")
    if mon["egg"]:
        raise gba.ToolError("An Egg can't hold anything.")
    if item in MEGA_STONES and mon["name"] not in MEGA_STONES[item]:
        raise gba.ToolError(f"{item} only works on {' or '.join(sorted(MEGA_STONES[item]))}: {mon['name']} can't use it, so it was not given.")
    if mon["item"]:
        held = ITEM_NAMES.get(mon["item"], str(mon["item"]))
        raise gba.ToolError(f'{mon["name"]} already holds {held}: use_item(item="take", pokemon={pokemon}) takes it back first.')
    if not party_item(g, pokemon, 0) or bag_goto(g, which) is None:
        return ["The bag didn't open on that item. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
    for _ in range(4):  # a press too soon after the bag appears is lost
        g.e.command("press A 4 20")
        if "Task_BagMenu_HandleInput" not in g.tasks():
            break
    g.e.command("wait 90")
    said = decode(g.e.read(g.at["gStringVar4"], 200))  # "was given the X to hold", or why not
    back_to_the_map(g)
    if g.party()[pokemon - 1]["item"] != which:
        return f"{mon['name']} was not given {item}. The game said: {said}\n" + report(g, *g.advance())
    note = ""
    if item in MEGA_STONES:
        ring = ITEM_IDS["MEGA_RING"] in [i for i, _ in g.bag()["Key Items"]]
        note = (' In battle, battle(action="fight N mega") Mega Evolves it' if ring else " It Mega Evolves in battle once you have the MEGA RING") + "."
    return f"{mon['name']} now holds {item}.{note}\n" + report(g, *g.advance())


def use_item(name: str, item: str, pokemon: int = 1, forget: int = 0, hold: bool = False):
    """Outside battle: use an item from your bag on a party Pokémon: medicine, a TM, an evolution stone, a
    Rare Candy, a Repel. item: its name as `state` shows it ("POTION", "TM_DIG"). pokemon: the party number.
    forget: for a TM when the Pokémon knows four moves, the move (1-4) it gives up; 0 gives up its weakest.
    It also gives things to hold: a Mega Stone is always given (to the species it is for), anything else with
    hold=True ("SILK_SCARF"). item="take" takes back what that Pokémon holds."""
    g = game(name)
    if not ready(g):
        return "(Nothing was used: the game wants something else first.)\n" + report(g, *g.advance())
    if re.match(r"HM_?\d*", item.strip().upper()):  # (Dec 18: six runs took "can't be learned" for a closed road)
        return ("HMs are not taught in this hack and are not needed: Cut, Rock Smash, Strength, Surf, Dive and Waterfall work with the Badges alone, "
                "for a team of any type. `go` uses them on the way; `fly` flies." + g.poll())
    if not 1 <= pokemon <= len(g.party()):
        raise gba.ToolError(f"Give a party number from 1 to {len(g.party())}.")
    if squash(item) == "take":
        return take_item(g, pokemon)
    which = item_id(g, item.split())
    if hold or ITEM_NAMES.get(which) in MEGA_STONES:
        return give_item(g, which, pokemon)
    count = lambda: sum(n for items in g.bag().values() for i, n in items if i == which)
    before = count()
    if not start_menu(g, 2) or not bag_pick(g, which):
        return ["The bag didn't open on that item. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
    g.e.command("press A 4 20")  # USE, the first entry of the item's menu
    if g.wait_for("Task_ShowTMHMContainedMessage", 90):
        # A TM: "Booted up a TM." waits for a button with no text printing, then "It contained X. Teach X to a
        # Pokémon?" (Unanswered, the tool backed out and nothing was learned: 8 of 10 runs on Dec 18.)
        g.e.command("press A 4 20")
        for _ in range(6):
            if g.wait_for("YesOrNo|YesNo", 60):
                break
            g.e.command("press A 4 20")
        g.e.command("press A 4 20")
    on_one = g.wait_for("Task_HandleChooseMonInput", 240) and party_pick(g, pokemon)
    why, said = g.advance()
    # A Rare Candy with more of them in the bag shows two pages of stats that wait for a button with no text. Left to
    # the Bs below, they turned a new move down and ran out before the menus were closed (the START menu stayed open).
    for _ in range(3):
        if not any("LevelUpStats" in t for t in g.tasks()):
            break
        g.e.command("press A 4 40")
        why, more = g.advance()
        said += more
    told = list(getattr(g, "learned", []))
    for _ in range(4):  # "replace a move?" (a TM, a level from a Rare Candy), answered as asked
        if not ("YesNo" in why or "ReplaceMove" in why) or not learn(g, " ".join(said[-4:]), forget or None):
            break
        why, more = g.advance()
        said += more
    g.learned = told  # said here, in the game's own words: a later trip told it again (TLS-062)
    if why.startswith("screen") or why == "waiting" or re.search("ChooseMon|BagMenu|StartMenu", why):  # (the bag again: "not compatible")
        back_to_the_map(g)  # nothing more is asked (or it had no effect): close the bag and the menu
        why, more = g.advance()
        said += more
    note = ""
    # (not while a question is still open, as Ether's "Restore which move?"; a TM is never used up)
    if free(g) and count() == before and which in ITEM_IDS.values() and not re.match("[TH]M", ITEM_NAMES.get(which, "")):
        on = ""
        if on_one:  # the game's own "It won't have any effect." doesn't reach the text the tool reads
            m = g.party()[pokemon - 1]
            on = f" on {m['name']}, HP {m['hp']}/{m['max_hp']}" + ("" if m["hp"] else ": it has fainted, so use a REVIVE on it first")
        note = f"(The item was not used up: it had no effect{on}.{'' if on_one else ' To give it to the Pokémon to hold: hold=True.'})\n"
    return note + report(g, why, said)
